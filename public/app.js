const feedGrid = document.getElementById('feedGrid');
const statusMsg = document.getElementById('statusMsg');
const refreshBtn = document.getElementById('refreshBtn');

async function fetchNews() {
    feedGrid.innerHTML = '<div class="loading-spinner">Fetching latest threat intelligence...</div>';
    statusMsg.textContent = 'Updating...';
    
    try {
        const response = await fetch('/api/news');
        if (!response.ok) throw new Error("Network response was not ok");
        const result = await response.json();
        
        if (result.success) {
            renderFeed(result.data);
            statusMsg.textContent = `Last updated: ${new Date().toLocaleTimeString()} | ${result.data.length} items`;
        } else {
            throw new Error(result.message || 'Unknown error');
        }
    } catch (error) {
        console.error('Error fetching news:', error);
        feedGrid.innerHTML = '<div class="loading-spinner" style="color: var(--danger)">Failed to load feeds. Is the server running?</div>';
        statusMsg.textContent = 'Update failed';
    }
}

function renderFeed(articles) {
    feedGrid.innerHTML = '';
    
    if (!articles || articles.length === 0) {
        feedGrid.innerHTML = '<div class="loading-spinner">No updates available.</div>';
        return;
    }

    articles.forEach(article => {
        const card = document.createElement('a');
        card.href = article.link;
        card.target = '_blank';
        card.rel = 'noopener noreferrer';
        card.className = 'card';

        let dateStr = 'Unknown Date';
        if (article.pubDate) {
            const d = new Date(article.pubDate);
            if (!isNaN(d)) {
                dateStr = d.toLocaleDateString(undefined, { month: 'short', day: 'numeric', year: 'numeric' });
            }
        }

        // Extremely aggressive simple string shortening since some rss payload can be huge
        let cleanText = stripHtmlTags(article.contentSnippet);
        if (cleanText.length > 140) {
            cleanText = cleanText.substring(0, 140) + '...';
        }

        card.innerHTML = `
            <div class="card-source">${article.source}</div>
            <h3 class="card-title">${article.title}</h3>
            <p class="card-snippet">${cleanText}</p>
            <div class="card-footer">
                <span>${dateStr}</span>
            </div>
        `;
        
        feedGrid.appendChild(card);
    });
}

function stripHtmlTags(str) {
    if ((str===null) || (str===''))
        return '';
    else
        str = str.toString();
    return str.replace(/<[^>]*>/g, '');
}

refreshBtn.addEventListener('click', fetchNews);

// Trigger fetch on load
fetchNews();
