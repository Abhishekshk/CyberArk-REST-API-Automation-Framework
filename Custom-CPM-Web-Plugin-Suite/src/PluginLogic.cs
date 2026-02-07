using System;
using System.Collections.Generic;
using OpenQA.Selenium;
using OpenQA.Selenium.Chrome;
using CyberArk.Extensions.Plugin.WebApp; // Mock namespace

namespace CustomCPMPlugin
{
    /// <summary>
    /// Custom extension for handling advanced logic not supported by default WebFormFields.
    /// Used for CAPTCHA handling in Dev/Test and dynamic MFA token generation.
    /// </summary>
    public class CustomLogic : BaseWebPlugin
    {
        public override void Run(IWebDriver driver, Dictionary<string, string> parameters)
        {
            try
            {
                Logger.Log("Starting Custom Logic execution...");

                // Example: Handle a dynamic pop-up that might appear
                if (ElementExists(driver, By.Id("promo-popup")))
                {
                    Logger.Log("Detected promo popup, closing...");
                    driver.FindElement(By.Id("close-promo")).Click();
                }

                // Example: Custom Shadow DOM interaction
                IWebElement host = driver.FindElement(By.TagName("custom-login-component"));
                ISearchContext shadowRoot = GetShadowRoot(host, driver);
                IWebElement shadowInput = shadowRoot.FindElement(By.CssSelector("input.shadow-user"));
                
                shadowInput.SendKeys(parameters["username"]);
                
                Logger.Log("Custom Logic execution completed successfully.");
            }
            catch (Exception ex)
            {
                Logger.LogError($"Detailed Plugin Error: {ex.Message}");
                throw; // Rethrow to let CPM handle the failure
            }
        }

        private ISearchContext GetShadowRoot(IWebElement host, IWebDriver driver)
        {
            return (ISearchContext)((IJavaScriptExecutor)driver).ExecuteScript("return arguments[0].shadowRoot", host);
        }

        private bool ElementExists(IWebDriver driver, By by)
        {
            try
            {
                driver.FindElement(by);
                return true;
            }
            catch (NoSuchElementException)
            {
                return false;
            }
        }
    }
}
