 // Game state variables
      let secretNumber;
      let attemptsLeft;
      const maxAttempts = 5;

      // Initialize or reset the game loop
      function initGame() {
        secretNumber = Math.floor(Math.random() * 50) + 1;
        attemptsLeft = maxAttempts;

        document.getElementById("userGuess").value = "";
        document.getElementById("feedbackMsg").innerText = "";
        document.getElementById("feedbackMsg").style.color = "#2c3e50";
        document.getElementById("attemptsMsg").innerText =
          `Attempts remaining: ${attemptsLeft}`;
        document.getElementById("game-controls").style.display = "block";
        document.getElementById("resetBtn").style.display = "none";
      }

      // Core Game Logic using conditional statements
      function checkGuess() {
        const guessInput = document.getElementById("userGuess");
        const feedback = document.getElementById("feedbackMsg");
        const attemptsDisplay = document.getElementById("attemptsMsg");
        const guess = parseInt(guessInput.value);

        // Input validation checks
        if (isNaN(guess) || guess < 1 || guess > 50) {
          feedback.innerText = "Please enter a number between 1 and 50!";
          feedback.style.color = "#e67e22";
          return;
        }

        attemptsLeft--;

        // Conditional branching for game state evaluations
        if (guess === secretNumber) {
          feedback.innerText = `🎉 Correct! The number was ${secretNumber}.`;
          feedback.style.color = "#2ecc71";
          endGame();
        } else if (attemptsLeft === 0) {
          feedback.innerText = `💥 Game Over! The correct number was ${secretNumber}.`;
          feedback.style.color = "#e74c3c";
          endGame();
        } else if (guess < secretNumber) {
          feedback.innerText = "Too low! Try a higher number.";
          feedback.style.color = "#3498db";
        } else {
          feedback.innerText = "Too high! Try a lower number.";
          feedback.style.color = "#3498db";
        }

        if (attemptsLeft > 0 && guess !== secretNumber) {
          attemptsDisplay.innerText = `Attempts remaining: ${attemptsLeft}`;
        } else if (attemptsLeft === 0 || guess === secretNumber) {
          attemptsDisplay.innerText = "";
        }
      }

      function endGame() {
        document.getElementById("game-controls").style.display = "none";
        document.getElementById("resetBtn").style.display = "block";
      }

      // Run on page load
      initGame();
      