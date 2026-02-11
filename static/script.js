async function shorten() {
    const url = document.getElementById("urlInput").value;

    const response = await fetch("/shorten", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ url })
    });

    const data = await response.json();

    document.getElementById("result").innerHTML =
        `Short URL: <a href="${data.short_url}" target="_blank">${data.short_url}</a>`;
}
