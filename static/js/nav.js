// Get the source and target ul elements
const ulNavLinks = document.getElementById("ulNavLinks");
const ulSideNavLinks = document.getElementById("ulSideNavLinks");

// Get all li elements inside the ulNavLinks
const _liElements = ulNavLinks.querySelectorAll("li");

// Style and move each li element to ulSideNavLinks
_liElements.forEach(li => {
    li.style.padding = "10px"; // Add padding to each li
    li.style.borderBottom = "1px solid #ccc"; // Add a border between items
    li.style.cursor = "pointer"; // Change cursor to pointer for better UX
    li.style.color = "blue"; // Change text color

    // Select the <a> element inside the li
    const aTag = li.querySelector("a");

    if (aTag) {
        aTag.style.color = "blue"; // Change the link text color
        aTag.style.textDecoration = "none"; // Remove underline from links
        aTag.style.display = "block"; // Make <a> a block element to fill the <li> width
        aTag.style.padding = "5px 10px"; // Optional: padding inside <a>
    }

    // Append the styled li element to the target ul
    ulSideNavLinks.appendChild(li);
});

// Optionally style the ulSideNavLinks (e.g., remove bullets)
ulSideNavLinks.style.listStyleType = "none";
ulSideNavLinks.style.padding = "0";
ulSideNavLinks.style.margin = "0";