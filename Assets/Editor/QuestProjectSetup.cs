using System.IO;
using UnityEditor;
using UnityEditor.Build;
using UnityEngine;
using UnityEngine.Rendering;

namespace Grimclaw.Editor
{
    /// <summary>
    /// Applique les réglages de base pour Meta Quest 3 (Android, IL2CPP, ARM64, Vulkan, Linear).
    /// S'exécute automatiquement une seule fois à la première ouverture du projet,
    /// puis reste disponible dans le menu Grimclaw.
    /// </summary>
    [InitializeOnLoad]
    public static class QuestProjectSetup
    {
        // Fichier témoin versionné : empêche de réappliquer les réglages à chaque ouverture.
        const string MarkerPath = "ProjectSettings/Grimclaw.QuestSetupApplied.txt";

        // Hypothèses (à ajuster) : identifiant Android et nom affiché.
        const string ApplicationId = "com.koliaux.grimclaw";
        const string CompanyName = "koliaux";
        const string ProductName = "Grimclaw";

        static QuestProjectSetup()
        {
            if (File.Exists(MarkerPath)) return;
            EditorApplication.delayCall += () =>
            {
                Apply();
                File.WriteAllText(MarkerPath,
                    "Réglages Quest 3 appliqués par Assets/Editor/QuestProjectSetup.cs.\n" +
                    "Supprimez ce fichier pour les réappliquer automatiquement.\n");
            };
        }

        [MenuItem("Grimclaw/Appliquer les réglages Quest 3")]
        public static void Apply()
        {
            var android = NamedBuildTarget.Android;

            PlayerSettings.companyName = CompanyName;
            PlayerSettings.productName = ProductName;
            PlayerSettings.SetApplicationIdentifier(android, ApplicationId);

            // Quest 3 : IL2CPP + ARM64 uniquement (exigé par le Meta Horizon Store).
            PlayerSettings.SetScriptingBackend(android, ScriptingImplementation.IL2CPP);
            PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

            // Horizon OS demande au minimum l'API Android 32 (Android 12L).
            PlayerSettings.Android.minSdkVersion = AndroidSdkVersions.AndroidApiLevel32;
            PlayerSettings.Android.targetSdkVersion = AndroidSdkVersions.AndroidApiLevelAuto;

            // Rendu : espace de couleur linéaire et Vulkan seul.
            PlayerSettings.colorSpace = ColorSpace.Linear;
            PlayerSettings.SetUseDefaultGraphicsAPIs(BuildTarget.Android, false);
            PlayerSettings.SetGraphicsAPIs(BuildTarget.Android, new[] { GraphicsDeviceType.Vulkan });

            // Le casque gère lui-même l'orientation ; on fige en paysage.
            PlayerSettings.defaultInterfaceOrientation = UIOrientation.LandscapeLeft;

            AssetDatabase.SaveAssets();
            Debug.Log("[Grimclaw] Réglages Quest 3 appliqués (Android / IL2CPP / ARM64 / Vulkan / Linear).");
        }

        [MenuItem("Grimclaw/Basculer la plateforme sur Android")]
        public static void SwitchToAndroid()
        {
            EditorUserBuildSettings.SwitchActiveBuildTarget(BuildTargetGroup.Android, BuildTarget.Android);
        }
    }
}
