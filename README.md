<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Search Hub</title>
  <style>
    body {
      font-family: Arial, sans-serif;
      margin: 0;
      padding: 0;
      background: #f5f5f5;
      display: flex;
      justify-content: center;
      align-items: flex-start;
      min-height: 100vh;
    }

    .container {
      width: 100%;
      max-width: 700px;
      margin: 40px auto;
      background: #fff;
      padding: 20px;
      box-shadow: 0 4px 10px rgba(0,0,0,0.1);
      border-radius: 8px;
    }

    h1 {
      text-align: center;
      margin-bottom: 20px;
    }

    .form-group {
      margin-bottom: 15px;
    }

    input, select, button {
      width: 100%;
      padding: 12px;
      font-size: 16px;
      border: 1px solid #ccc;
      border-radius: 4px;
    }

    button {
      background-color: #007bff;
      color: white;
      border: none;
      cursor: pointer;
    }

    button:hover {
      background-color: #0056b3;
    }

    .results {
      margin-top: 20px;
    }

    .result-item {
      padding: 10px;
      border-bottom: 1px solid #eee;
    }

    .result-item:last-child {
      border-bottom: none;
    }

    .result-item a {
      color: #007bff;
      text-decoration: none;
    }

    .result-item a:hover {
      text-decoration: underline;
    }

    .footer {
      text-align: center;
      font-size: 12px;
      color: #777;
      margin-top: 20px;
    }
  </style>
</head>
<body>
  <div class="container">
    <h1>Local File Search</h1>

    <div class="form-group">
      <input type="text" id="search-input" placeholder="Search something...">
    </div>

    <div class="form-group">
      <select id="file-type">
        <option value="all">All</option>
        <option value="audio">Audio</option>
        <option value="video">Video</option>
        <option value="image">Image</option>
        <option value="document">Document</option>
        <option value="archive">Archive</option>
        <option value="software">Software</option>
      </select>
    </div>

    <div class="form-group">
      <button id="search-button">Search</button>
    </div>

    <div class="results" id="results-container">
      <!-- Results will appear here -->
    </div>

    <div class="footer">
      <p>Developed with ❤️ by You</p>
    </div>
  </div>

  <script>
    const fileDatabase = [
      { name: "Song1.mp3", type: "audio" },
      { name: "MovieClip.mp4", type: "video" },
      { name: "Report.pdf", type: "document" },
      { name: "Image1.jpg", type: "image" },
      { name: "AppInstaller.apk", type: "software" },
      { name: "Archive.zip", type: "archive" },
    ];

    const baseUrl = "https://madeforyou.example.com/";

    function searchFiles() {
      const query = document.getElementById("search-input").value.toLowerCase();
      const fileType = document.getElementById("file-type").value;
      const resultsContainer = document.getElementById("results-container");

      const results = fileDatabase.filter(file => {
        const matchesQuery = file.name.toLowerCase().includes(query);
        const matchesType = fileType === "all" || file.type === fileType;
        return matchesQuery && matchesType;
      });

      resultsContainer.innerHTML = results.length
        ? results.map(file =>
            `<div class="result-item">
              <a href="${baseUrl + encodeURIComponent(file.name)}" target="_blank">${file.name}</a> (${file.type})
            </div>`).join("")
        : `<div class="result-item">No results found.</div>`;
    }

    document.getElementById("search-button").addEventListener("click", searchFiles);
    document.getElementById("search-input").addEventListener("keypress", e => {
      if (e.key === "Enter") searchFiles();
    });
  </script>
</body>
</html>
