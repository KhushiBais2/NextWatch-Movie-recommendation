document.addEventListener('DOMContentLoaded', () => {
    const searchInput = document.getElementById('movieSearch');
    const resultsSection = document.getElementById('resultsSection');
    const dynamicHeading = document.getElementById('dynamicHeading');
    const loadingSpinner = document.getElementById('loadingSpinner');
    const recoRow = document.getElementById('recoRow');
    const defaultRows = document.getElementById('defaultRows');

    const genrePillsContainer = document.getElementById('genrePillsContainer');
    const minYearSelect = document.getElementById('minYear');
    const maxYearSelect = document.getElementById('maxYear');
    const lengthSelect = document.getElementById('lengthSelect');

    const API_BASE = 'http://localhost:8000';
    // const API_BASE = 'http://127.0.0.1:8000';

    // --- State and Filter Logic ---
    const genresList = [
        "Adventure", "Fantasy", "Animation", "Drama", "Horror",
        "Action", "Comedy", "History", "Western", "Thriller",
        "Crime", "Documentary", "Science Fiction", "Mystery",
        "Music", "Romance", "Family", "War", "TV Movie"
    ];
    let includedGenres = new Set();
    let excludedGenres = new Set();
    let filterMinYear = null;
    let filterMaxYear = null;
    let filterLength = null;

    // Initialize sidebar
    function initSidebar() {
        // Populate Genres
        genresList.forEach(genre => {
            const pill = document.createElement('div');
            pill.className = 'genre-pill';
            pill.textContent = genre;
            pill.addEventListener('click', () => handlePillClick(pill, genre));
            genrePillsContainer.appendChild(pill);
        });

        // Populate Years (1967 to 2026)
        for (let y = 1967; y <= 2026; y++) {
            const opt1 = document.createElement('option');
            opt1.value = y; opt1.textContent = y;
            minYearSelect.appendChild(opt1);

            const opt2 = document.createElement('option');
            opt2.value = y; opt2.textContent = y;
            maxYearSelect.appendChild(opt2);
        }

        minYearSelect.addEventListener('change', (e) => {
            filterMinYear = e.target.value ? parseInt(e.target.value) : null;
            triggerFilter();
        });

        maxYearSelect.addEventListener('change', (e) => {
            filterMaxYear = e.target.value ? parseInt(e.target.value) : null;
            triggerFilter();
        });

        lengthSelect.addEventListener('change', (e) => {
            filterLength = e.target.value || null;
            triggerFilter();
        });
    }

    function handlePillClick(pillElement, genre) {
        if (includedGenres.has(genre)) {
            // Move to excluded
            includedGenres.delete(genre);
            excludedGenres.add(genre);
            pillElement.classList.remove('included');
            pillElement.classList.add('excluded');
        } else if (excludedGenres.has(genre)) {
            // Remove completely
            excludedGenres.delete(genre);
            pillElement.classList.remove('excluded');
        } else {
            // Add to included
            includedGenres.add(genre);
            pillElement.classList.add('included');
        }
        triggerFilter();
    }

    let filterTimeout;
    function triggerFilter() {
        clearTimeout(filterTimeout);
        // If no filters are active, return to default home page
        if (includedGenres.size === 0 && excludedGenres.size === 0 && !filterMinYear && !filterMaxYear && !filterLength) {
            defaultRows.classList.remove('hidden');
            resultsSection.classList.add('hidden');
            return;
        }

        filterTimeout = setTimeout(() => {
            applyFilters();
        }, 400); // debounce API call just in case they click fast
    }

    async function applyFilters() {
        defaultRows.classList.add('hidden');
        resultsSection.classList.remove('hidden');
        recoRow.innerHTML = '';
        loadingSpinner.classList.remove('hidden');
        dynamicHeading.textContent = "Filtered Results";

        const payload = {
            included_genres: Array.from(includedGenres),
            excluded_genres: Array.from(excludedGenres),
            min_year: filterMinYear,
            max_year: filterMaxYear,
            length_category: filterLength
            // industry: currentTab === 'all' ? null : currentTab
        };

        try {
            const res = await fetch(`${API_BASE}/api/filter`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            });

            const data = await res.json();
            loadingSpinner.classList.add('hidden');

            if (!res.ok) throw new Error("Filter Failed");

            if (data.movies && data.movies.length > 0) {
                renderCarouselGrid(data.movies, recoRow);
                updateHero(data.movies[0]);
            } else {
                recoRow.innerHTML = '<p>No movies matched your strict filters!</p>';
            }
        } catch (e) {
            loadingSpinner.classList.add('hidden');
            recoRow.innerHTML = `<p style="color:#ef4444; font-weight:500;">Oops! ${e.message}</p>`;
        }
    }


    // --- Initial Fetch ---
    async function fetchInitialMovies() {
        try {
            const res = await fetch(`${API_BASE}/api/movies`);
            if (res.ok) {
                const data = await res.json();
                populateRows(data.movies);
                if (data.movies.length > 0) {
                    updateHero(data.movies[0]);
                }
            }
        } catch (e) {
            console.warn("Could not fetch movies for rows.");
        }
    }

    function updateHero(movie) {
        const heroContent = document.querySelector('.hero-content');
        if (!heroContent) return;
        heroContent.innerHTML = `
            <h2>${movie.title}</h2>
            <div style="margin-bottom: 1rem; display:flex; gap:10px; font-weight:bold;">
                <span style="background:var(--accent-purple); padding:2px 8px; border-radius:4px;">${movie.platform || 'NextWatch Original'}</span>
                <span>${movie.release_year}</span>
                <span>★ ${movie.rating}</span>
                <span>${movie.runtime || ''}</span>
            </div>
            <p>${movie.overview || 'A cinematic masterpiece.'}</p>
            <p style="color:#eab308; font-style:italic; margin-bottom:2rem;">"${movie.tagline}"</p>
            <div class="hero-buttons">
                <button class="btn-play">▶ Play Now</button>
                <button class="btn-info">ⓘ More Info</button>
            </div>
        `;
    }

    function populateRows(movies) {
        const trendingRow = document.getElementById('trendingRow');
        const actionRow = document.getElementById('actionRow');
        const romanceRow = document.getElementById('romanceRow');

        const trending = movies.slice(1, 16);
        const action = movies.filter(m => m.genres.includes("Action") || m.genres.includes("Adventure")).slice(0, 15);
        const romance = movies.filter(m => m.genres.includes("Romance") || m.genres.includes("Drama") || m.genres.includes("Comedy")).slice(0, 15);

        renderCarousel(trending, trendingRow);
        renderCarousel(action, actionRow);
        renderCarousel(romance, romanceRow);
    }

    function getPlatformColor(platform) {
        if (platform === 'Netflix') return '#E50914';
        if (platform === 'Hulu') return '#1ce783';
        if (platform === 'Disney+') return '#113CCF';
        if (platform === 'Amazon Prime') return '#00A8E1';
        if (platform === 'HBO Max') return '#5822b4';
        return 'var(--accent-purple)';
    }

    function createCardHTML(movie) {
        const pColor = getPlatformColor(movie.platform);
        return `
            <div class="poster-wrapper">
                <div class="platform-badge" style="background:${pColor};">${movie.platform}</div>
                <img src="${movie.poster_url}" alt="${movie.title}" class="movie-poster" onerror="this.src='https://images.unsplash.com/photo-1485846234645-a62644f84728?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=400&w=300'">
                <div class="hover-glass">
                    <div class="overview-text">${(movie.overview && movie.overview !== "No overview available.") ? movie.overview.substring(0, 100) + '...' : ''}</div>
                    <div class="budget-text">${movie.budget !== "Unknown Budget" ? 'Budget: ' + movie.budget : ''}</div>
                </div>
                <div class="rating-badge"><span>★</span> ${movie.rating}</div>
            </div>
            <div class="movie-meta-bottom">
                <div class="movie-title">${movie.title}</div>
                <div class="movie-year">${movie.release_year || "2024"} • ${movie.genres.split(" ")[0] || "Misc"}</div>
            </div>
        `;
    }

    function renderCarousel(movies, container) {
        container.innerHTML = '';
        movies.forEach(movie => {
            const card = document.createElement('div');
            card.className = 'movie-card';
            card.innerHTML = createCardHTML(movie);
            container.appendChild(card);
        });
    }

    // Identical but wrapped for results grid
    function renderCarouselGrid(movies, container) {
        container.innerHTML = '';
        movies.forEach(movie => {
            const card = document.createElement('div');
            // We use standard movie card class! The container controls flex wrapping.
            card.className = 'movie-card';
            card.style.flex = "0 0 200px";
            card.innerHTML = createCardHTML(movie);
            container.appendChild(card);
        });
    }

    initSidebar();
    fetchInitialMovies();

    // Text bar Search overrides filters visually (temporarily)
    let searchTimeout;
    searchInput.addEventListener('input', (e) => {
        clearTimeout(searchTimeout);
        const query = e.target.value.trim();

        if (query.length < 2) {
            if (includedGenres.size === 0 && excludedGenres.size === 0) {
                resultsSection.classList.add('hidden');
                defaultRows.classList.remove('hidden');
            } else {
                triggerFilter(); // restore filters
            }
            return;
        }

        searchTimeout = setTimeout(() => {
            handleSearch(query);
        }, 500);
    });

    async function handleSearch(query) {
        defaultRows.classList.add('hidden');
        resultsSection.classList.remove('hidden');
        recoRow.innerHTML = '';
        loadingSpinner.classList.remove('hidden');
        dynamicHeading.textContent = `Because you searched for ${query}`;

        try {
            const res = await fetch(`${API_BASE}/api/recommend?movie_title=${encodeURIComponent(query)}`);
            const data = await res.json();

            loadingSpinner.classList.add('hidden');

            if (!res.ok) throw new Error(data.detail || 'Error fetching.');

            if (data.recommendations && data.recommendations.length > 0) {
                renderCarouselGrid(data.recommendations, recoRow);
                updateHero(data.recommendations[0]);
            } else {
                recoRow.innerHTML = '<p>No matching recommendations found.</p>';
            }
        } catch (e) {
            loadingSpinner.classList.add('hidden');
            recoRow.innerHTML = `<p style="color:#ef4444; font-weight:500;">Oops! ${e.message}</p>`;
        }
    }
});
