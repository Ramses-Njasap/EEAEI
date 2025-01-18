// document.addEventListener("DOMContentLoaded", () => {
//     // Simulate fetching data from the backend
//     const progressDataList = [
//         { name: "Task 1", percentage: 45 },
//         { name: "Task 2", percentage: 70 },
//         { name: "Task 3", percentage: 30 },
//         { name: "Task 4", percentage: 85 }
//     ];

//     const container = document.querySelector("body");

//     progressDataList.forEach(progressData => {
//         // Create elements dynamically
//         const progressContainer = document.createElement("div");
//         progressContainer.classList.add("progress-container");

//         const progressHeader = document.createElement("div");
//         progressHeader.classList.add("progress-header");
//         const nameSpan = document.createElement("span");
//         nameSpan.textContent = progressData.name;
//         const percentageSpan = document.createElement("span");
//         percentageSpan.textContent = `${progressData.percentage}%`;
//         progressHeader.appendChild(nameSpan);
//         progressHeader.appendChild(percentageSpan);

//         const progressBar = document.createElement("div");
//         progressBar.classList.add("progress-bar");

//         const progressBarInner = document.createElement("div");
//         progressBarInner.classList.add("progress-bar-inner");
//         progressBarInner.style.width = `${progressData.percentage}%`;
//         const progressPercentageText = document.createElement("span");
//         progressPercentageText.classList.add("progress-percentage");
//         progressPercentageText.textContent = `${progressData.percentage}%`;
//         progressBarInner.appendChild(progressPercentageText);
//         progressBar.appendChild(progressBarInner);

//         progressContainer.appendChild(progressHeader);
//         progressContainer.appendChild(progressBar);

//         container.appendChild(progressContainer);
//     });
// });