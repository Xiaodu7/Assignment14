# Module 14 Reflection

I first tested the calculator in the browser. I created an addition with 8 and 2, then changed the second number to 5 and checked that the result was still 13 after refreshing. I used the same steps in a Playwright test. I also tested what a user sees when they enter only one number or try to open the dashboard before logging in.

The hardest part was getting the app through GitHub Actions after it worked locally. Playwright could not install Chromium on the original runner, so I switched the test job to Ubuntu 24.04. Later, the login page loaded after I upgraded to Python 3.11, but the authentication tests caught a problem with the old Redis client. That showed me why checking one page is only a first step. After fixing the client and updating the image dependencies, the tests, security scan, and Docker Hub deployment all passed.
