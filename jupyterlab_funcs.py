"""مولّد تلقائياً — مكتبة jupyterlab لـ APL.

جوبيتر لاب.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jupyterlab، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUPYTERLAB_FUNCS = {
    "جوبيتر_لاب_بروسير_تشيك_بروسير_اب": "jupyterlab.browser_check.BrowserApp",
    "جوبيتر_لاب_بروسير_تشيك_بروسير_اب_ينيتياليز_سيتينجس": "jupyterlab.browser_check.BrowserApp.initialize_settings",
    "جوبيتر_لاب_بروسير_تشيك_بروسير_اب_ينيتياليز_هاندليرس": "jupyterlab.browser_check.BrowserApp.initialize_handlers",
    "جوبيتر_لاب_بروسير_تشيك_سجل_خطأ_هاندلير": "jupyterlab.browser_check.LogErrorHandler",
    "جوبيتر_لاب_بروسير_تشيك_سجل_خطأ_هاندلير_صفّي": "jupyterlab.browser_check.LogErrorHandler.filter",
    "جوبيتر_لاب_بروسير_تشيك_سجل_خطأ_هاندلير_يميت": "jupyterlab.browser_check.LogErrorHandler.emit",
    "جوبيتر_لاب_بروسير_تشيك_شغّل_اسينك_بروسيس": "jupyterlab.browser_check.run_async_process",
    "جوبيتر_لاب_بروسير_تشيك_شغّل_بروسير": "jupyterlab.browser_check.run_browser",
    "جوبيتر_لاب_بروسير_تشيك_شغّل_بروسير_تزامن": "jupyterlab.browser_check.run_browser_sync",
    "جوبيتر_لاب_بروسير_تشيك_شغّل_تيست": "jupyterlab.browser_check.run_test",
    "جوبيتر_لاب_بروسير_تشيك_شغّل_تيست_اسينك": "jupyterlab.browser_check.run_test_async",
    "جوبيتر_لاب_جالاتا_كونفيجور_جوبيتير_سيرفير": "jupyterlab.galata.configure_jupyter_server",
    "جوبيتر_لاب_ديبوجلوج_ديبوج_سجل_ملف_ميكسين": "jupyterlab.debuglog.DebugLogFileMixin",
    "جوبيتر_لاب_ديبوجلوج_ديبوج_سجل_ملف_ميكسين_ديبوج_تسجيل": "jupyterlab.debuglog.DebugLogFileMixin.debug_logging",
    "جوبيتر_لاب_سيرفيريكستينسيون_حمّل_جوبيتير_سيرفير_يكستينسيون": "jupyterlab.serverextension.load_jupyter_server_extension",
    "جوبيتر_لاب_فيديراتيد_لابيكستينسيونس_بويلد_لابيكستينسيون": "jupyterlab.federated_labextensions.build_labextension",
    "جوبيتر_لاب_فيديراتيد_لابيكستينسيونس_ديفيلوب_لابيكستينسيون": "jupyterlab.federated_labextensions.develop_labextension",
    "جوبيتر_لاب_فيديراتيد_لابيكستينسيونس_ديفيلوب_لابيكستينسيون_بي": "jupyterlab.federated_labextensions.develop_labextension_py",
    "جوبيتر_لاب_فيديراتيد_لابيكستينسيونس_واتش_لابيكستينسيون": "jupyterlab.federated_labextensions.watch_labextension",
    "جوبيتر_لاب_كوريكونفيج_بجوين": "jupyterlab.coreconfig.pjoin",
    "جوبيتر_لاب_كوريكونفيج_كور_إعداد": "jupyterlab.coreconfig.CoreConfig",
    "جوبيتر_لاب_كوريكونفيج_كور_إعداد_أضف": "jupyterlab.coreconfig.CoreConfig.add",
    "جوبيتر_لاب_كوريكونفيج_كور_إعداد_احذف": "jupyterlab.coreconfig.CoreConfig.remove",
    "جوبيتر_لاب_كوريكونفيج_كور_إعداد_امسح_باكاجيس": "jupyterlab.coreconfig.CoreConfig.clear_packages",
    "جوبيتر_لاب_كوماندس_اب_خيارات": "jupyterlab.commands.AppOptions",
    "جوبيتر_لاب_كوماندس_اقرأ_باكاج": "jupyterlab.commands.read_package",
    "جوبيتر_لاب_كوماندس_بجوين": "jupyterlab.commands.pjoin",
    "جوبيتر_لاب_كوماندس_بروجريس_بروسيس": "jupyterlab.commands.ProgressProcess",
    "جوبيتر_لاب_كوماندس_بروجريس_بروسيس_انتظار": "jupyterlab.commands.ProgressProcess.wait",
    "جوبيتر_لاب_كوماندس_بويلد": "jupyterlab.commands.build",
    "جوبيتر_لاب_كوماندس_بويلد_تشيك": "jupyterlab.commands.build_check",
    "جوبيتر_لاب_كوماندس_تشيك_يكستينسيون": "jupyterlab.commands.check_extension",
    "جوبيتر_لاب_كوماندس_جلب_اب_دير": "jupyterlab.commands.get_app_dir",
    "جوبيتر_لاب_كوماندس_جلب_اب_فيرسيون": "jupyterlab.commands.get_app_version",
    "جوبيتر_لاب_كوماندس_جلب_اب_معلومات": "jupyterlab.commands.get_app_info",
    "جوبيتر_لاب_كوماندس_جلب_لاتيست_كومباتيبل_باكاج_فيرسيونس": "jupyterlab.commands.get_latest_compatible_package_versions",
    "جوبيتر_لاب_كوماندس_جلب_وركسباسيس_دير": "jupyterlab.commands.get_workspaces_dir",
    "جوبيتر_لاب_كوماندس_جلب_وسير_سيتينجس_دير": "jupyterlab.commands.get_user_settings_dir",
    "جوبيتر_لاب_كوماندس_حدّث_يكستينسيون": "jupyterlab.commands.update_extension",
    "جوبيتر_لاب_كوماندس_ديدوب_يارن": "jupyterlab.commands.dedupe_yarn",
    "جوبيتر_لاب_كوماندس_ديسابل_يكستينسيون": "jupyterlab.commands.disable_extension",
    "جوبيتر_لاب_كوماندس_قائمة_يكستينسيونس": "jupyterlab.commands.list_extensions",
    "جوبيتر_لاب_كوماندس_قفل_ستاتوس": "jupyterlab.commands.LockStatus",
    "جوبيتر_لاب_كوماندس_قفل_يكستينسيون": "jupyterlab.commands.lock_extension",
    "جوبيتر_لاب_كوماندس_كلين": "jupyterlab.commands.clean",
    "جوبيتر_لاب_كوماندس_لينك_باكاج": "jupyterlab.commands.link_package",
    "جوبيتر_لاب_كوماندس_واتش": "jupyterlab.commands.watch",
    "جوبيتر_لاب_كوماندس_واتش_باكاجيس": "jupyterlab.commands.watch_packages",
    "جوبيتر_لاب_كوماندس_واتش_ديف": "jupyterlab.commands.watch_dev",
    "جوبيتر_لاب_كوماندس_ونلوك_يكستينسيون": "jupyterlab.commands.unlock_extension",
    "جوبيتر_لاب_كوماندس_ونلينك_باكاج": "jupyterlab.commands.unlink_package",
    "جوبيتر_لاب_كوماندس_ونينستال_يكستينسيون": "jupyterlab.commands.uninstall_extension",
    "جوبيتر_لاب_كوماندس_ينابل_يكستينسيون": "jupyterlab.commands.enable_extension",
    "جوبيتر_لاب_كوماندس_ينستال_يكستينسيون": "jupyterlab.commands.install_extension",
    "جوبيتر_لاب_كوماندس_ينسور_اب": "jupyterlab.commands.ensure_app",
    "جوبيتر_لاب_كوماندس_ينسور_ديف": "jupyterlab.commands.ensure_dev",
    "جوبيتر_لاب_كوماندس_ينسور_كور": "jupyterlab.commands.ensure_core",
    "جوبيتر_لاب_كوماندس_ينسور_نود_مودوليس": "jupyterlab.commands.ensure_node_modules",
    "جوبيتر_لاب_لاباب_لاب_اب": "jupyterlab.labapp.LabApp",
    "جوبيتر_لاب_لاباب_لاب_اب_ينيتياليز": "jupyterlab.labapp.LabApp.initialize",
    "جوبيتر_لاب_لاباب_لاب_اب_ينيتياليز_تيمبلاتيس": "jupyterlab.labapp.LabApp.initialize_templates",
    "جوبيتر_لاب_لاباب_لاب_اب_ينيتياليز_هاندليرس": "jupyterlab.labapp.LabApp.initialize_handlers",
    "جوبيتر_لاب_لاباب_لاب_بويلد_اب": "jupyterlab.labapp.LabBuildApp",
    "جوبيتر_لاب_لاباب_لاب_بويلد_اب_بدء": "jupyterlab.labapp.LabBuildApp.start",
    "جوبيتر_لاب_لاباب_لاب_كلين_اب": "jupyterlab.labapp.LabCleanApp",
    "جوبيتر_لاب_لاباب_لاب_كلين_اب_بدء": "jupyterlab.labapp.LabCleanApp.start",
    "جوبيتر_لاب_لاباب_لاب_كلين_اب_خيارات": "jupyterlab.labapp.LabCleanAppOptions",
    "جوبيتر_لاب_لاباب_لاب_ليسينسيس_اب": "jupyterlab.labapp.LabLicensesApp",
    "جوبيتر_لاب_لاباب_لاب_مسار_اب": "jupyterlab.labapp.LabPathApp",
    "جوبيتر_لاب_لاباب_لاب_مسار_اب_بدء": "jupyterlab.labapp.LabPathApp.start",
    "جوبيتر_لاب_لاباب_لاب_وركسباك_اب": "jupyterlab.labapp.LabWorkspaceApp",
    "جوبيتر_لاب_لاباب_لاب_وركسباك_اب_بدء": "jupyterlab.labapp.LabWorkspaceApp.start",
    "جوبيتر_لاب_لاباب_لاب_وركسباك_قائمة_اب": "jupyterlab.labapp.LabWorkspaceListApp",
    "جوبيتر_لاب_لاباب_لاب_وركسباك_يكسبورت_اب": "jupyterlab.labapp.LabWorkspaceExportApp",
    "جوبيتر_لاب_لاباب_لاب_وركسباك_يمبورت_اب": "jupyterlab.labapp.LabWorkspaceImportApp",
    "جوبيتر_لاب_لابيكستينسيونس_أساس_يكستينسيون_اب": "jupyterlab.labextensions.BaseExtensionApp",
    "جوبيتر_لاب_لابيكستينسيونس_أساس_يكستينسيون_اب_بدء": "jupyterlab.labextensions.BaseExtensionApp.start",
    "جوبيتر_لاب_لابيكستينسيونس_أساس_يكستينسيون_اب_ديبريكاتيون_وارنينج": "jupyterlab.labextensions.BaseExtensionApp.deprecation_warning",
    "جوبيتر_لاب_لابيكستينسيونس_أساس_يكستينسيون_اب_شغّل_تاسك": "jupyterlab.labextensions.BaseExtensionApp.run_task",
    "جوبيتر_لاب_لابيكستينسيونس_بويلد_لاب_يكستينسيون_الياس": "jupyterlab.labextensions.BuildLabExtensionAlias",
    "جوبيتر_لاب_لابيكستينسيونس_بويلد_لاب_يكستينسيون_الياس_بارس_كوماند_سطر": "jupyterlab.labextensions.BuildLabExtensionAlias.parse_command_line",
    "جوبيتر_لاب_لابيكستينسيونس_بويلد_لاب_يكستينسيون_الياس_بدء": "jupyterlab.labextensions.BuildLabExtensionAlias.start",
    "جوبيتر_لاب_لابيكستينسيونس_تشيك_لاب_يكستينسيونس_اب": "jupyterlab.labextensions.CheckLabExtensionsApp",
    "جوبيتر_لاب_لابيكستينسيونس_تشيك_لاب_يكستينسيونس_اب_شغّل_تاسك": "jupyterlab.labextensions.CheckLabExtensionsApp.run_task",
    "جوبيتر_لاب_لابيكستينسيونس_حدّث_لاب_يكستينسيون_اب": "jupyterlab.labextensions.UpdateLabExtensionApp",
    "جوبيتر_لاب_لابيكستينسيونس_حدّث_لاب_يكستينسيون_اب_شغّل_تاسك": "jupyterlab.labextensions.UpdateLabExtensionApp.run_task",
    "جوبيتر_لاب_لابيكستينسيونس_ديسابل_لاب_يكستينسيونس_اب": "jupyterlab.labextensions.DisableLabExtensionsApp",
    "جوبيتر_لاب_لابيكستينسيونس_ديسابل_لاب_يكستينسيونس_اب_شغّل_تاسك": "jupyterlab.labextensions.DisableLabExtensionsApp.run_task",
    "جوبيتر_لاب_لابيكستينسيونس_ديفيلوب_لاب_يكستينسيون_الياس": "jupyterlab.labextensions.DevelopLabExtensionAlias",
    "جوبيتر_لاب_لابيكستينسيونس_ديفيلوب_لاب_يكستينسيون_الياس_بارس_كوماند_سطر": "jupyterlab.labextensions.DevelopLabExtensionAlias.parse_command_line",
    "جوبيتر_لاب_لابيكستينسيونس_ديفيلوب_لاب_يكستينسيون_الياس_بدء": "jupyterlab.labextensions.DevelopLabExtensionAlias.start",
    "جوبيتر_لاب_لابيكستينسيونس_قائمة_لاب_يكستينسيونس_اب": "jupyterlab.labextensions.ListLabExtensionsApp",
    "جوبيتر_لاب_لابيكستينسيونس_قائمة_لاب_يكستينسيونس_اب_شغّل_تاسك": "jupyterlab.labextensions.ListLabExtensionsApp.run_task",
    "جوبيتر_لاب_لابيكستينسيونس_قفل_لاب_يكستينسيونس_اب": "jupyterlab.labextensions.LockLabExtensionsApp",
    "جوبيتر_لاب_لابيكستينسيونس_قفل_لاب_يكستينسيونس_اب_شغّل_تاسك": "jupyterlab.labextensions.LockLabExtensionsApp.run_task",
    "جوبيتر_لاب_لابيكستينسيونس_لاب_يكستينسيون_اب": "jupyterlab.labextensions.LabExtensionApp",
    "جوبيتر_لاب_لابيكستينسيونس_لاب_يكستينسيون_اب_بدء": "jupyterlab.labextensions.LabExtensionApp.start",
    "جوبيتر_لاب_لابيكستينسيونس_لينك_لاب_يكستينسيون_اب": "jupyterlab.labextensions.LinkLabExtensionApp",
    "جوبيتر_لاب_لابيكستينسيونس_لينك_لاب_يكستينسيون_اب_شغّل_تاسك": "jupyterlab.labextensions.LinkLabExtensionApp.run_task",
    "جوبيتر_لاب_لابيكستينسيونس_واتش_لاب_يكستينسيون_الياس": "jupyterlab.labextensions.WatchLabExtensionAlias",
    "جوبيتر_لاب_لابيكستينسيونس_واتش_لاب_يكستينسيون_الياس_بارس_كوماند_سطر": "jupyterlab.labextensions.WatchLabExtensionAlias.parse_command_line",
    "جوبيتر_لاب_لابيكستينسيونس_واتش_لاب_يكستينسيون_الياس_بدء": "jupyterlab.labextensions.WatchLabExtensionAlias.start",
    "جوبيتر_لاب_لابيكستينسيونس_ونلوك_لاب_يكستينسيونس_اب": "jupyterlab.labextensions.UnlockLabExtensionsApp",
    "جوبيتر_لاب_لابيكستينسيونس_ونلوك_لاب_يكستينسيونس_اب_شغّل_تاسك": "jupyterlab.labextensions.UnlockLabExtensionsApp.run_task",
    "جوبيتر_لاب_لابيكستينسيونس_ونلينك_لاب_يكستينسيون_اب": "jupyterlab.labextensions.UnlinkLabExtensionApp",
    "جوبيتر_لاب_لابيكستينسيونس_ونلينك_لاب_يكستينسيون_اب_شغّل_تاسك": "jupyterlab.labextensions.UnlinkLabExtensionApp.run_task",
    "جوبيتر_لاب_لابيكستينسيونس_ونينستال_لاب_يكستينسيون_اب": "jupyterlab.labextensions.UninstallLabExtensionApp",
    "جوبيتر_لاب_لابيكستينسيونس_ونينستال_لاب_يكستينسيون_اب_شغّل_تاسك": "jupyterlab.labextensions.UninstallLabExtensionApp.run_task",
    "جوبيتر_لاب_لابيكستينسيونس_ينابل_لاب_يكستينسيونس_اب": "jupyterlab.labextensions.EnableLabExtensionsApp",
    "جوبيتر_لاب_لابيكستينسيونس_ينابل_لاب_يكستينسيونس_اب_شغّل_تاسك": "jupyterlab.labextensions.EnableLabExtensionsApp.run_task",
    "جوبيتر_لاب_لابيكستينسيونس_ينستال_لاب_يكستينسيون_اب": "jupyterlab.labextensions.InstallLabExtensionApp",
    "جوبيتر_لاب_لابيكستينسيونس_ينستال_لاب_يكستينسيون_اب_شغّل_تاسك": "jupyterlab.labextensions.InstallLabExtensionApp.run_task",
    "جوبيتر_لاب_هاندليرس_اناونسيمينتس_أبداً_تشيك_فور_حدّث": "jupyterlab.handlers.announcements.NeverCheckForUpdate",
    "جوبيتر_لاب_هاندليرس_اناونسيمينتس_تشيك_فور_حدّث": "jupyterlab.handlers.announcements.CheckForUpdate",
    "جوبيتر_لاب_هاندليرس_اناونسيمينتس_تشيك_فور_حدّث_ABC": "jupyterlab.handlers.announcements.CheckForUpdateABC",
    "جوبيتر_لاب_هاندليرس_اناونسيمينتس_تشيك_فور_حدّث_هاندلير": "jupyterlab.handlers.announcements.CheckForUpdateHandler",
    "جوبيتر_لاب_هاندليرس_اناونسيمينتس_تشيك_فور_حدّث_هاندلير_جلب": "jupyterlab.handlers.announcements.CheckForUpdateHandler.get",
    "جوبيتر_لاب_هاندليرس_اناونسيمينتس_تشيك_فور_حدّث_هاندلير_ينيتياليز": "jupyterlab.handlers.announcements.CheckForUpdateHandler.initialize",
    "جوبيتر_لاب_هاندليرس_اناونسيمينتس_فورمات_تاريخ_ووقت": "jupyterlab.handlers.announcements.format_datetime",
    "جوبيتر_لاب_هاندليرس_اناونسيمينتس_نوتيفيكاتيون": "jupyterlab.handlers.announcements.Notification",
    "جوبيتر_لاب_هاندليرس_اناونسيمينتس_نيوس_هاندلير": "jupyterlab.handlers.announcements.NewsHandler",
    "جوبيتر_لاب_هاندليرس_اناونسيمينتس_نيوس_هاندلير_جلب": "jupyterlab.handlers.announcements.NewsHandler.get",
    "جوبيتر_لاب_هاندليرس_اناونسيمينتس_نيوس_هاندلير_ينيتياليز": "jupyterlab.handlers.announcements.NewsHandler.initialize",
    "جوبيتر_لاب_هاندليرس_بلوجين_ماناجير_هاندلير_بلوجين_هاندلير": "jupyterlab.handlers.plugin_manager_handler.PluginHandler",
    "جوبيتر_لاب_هاندليرس_بلوجين_ماناجير_هاندلير_بلوجين_هاندلير_بوست": "jupyterlab.handlers.plugin_manager_handler.PluginHandler.post",
    "جوبيتر_لاب_هاندليرس_بلوجين_ماناجير_هاندلير_بلوجين_هاندلير_جلب": "jupyterlab.handlers.plugin_manager_handler.PluginHandler.get",
    "جوبيتر_لاب_هاندليرس_بلوجين_ماناجير_هاندلير_بلوجين_هاندلير_ينيتياليز": "jupyterlab.handlers.plugin_manager_handler.PluginHandler.initialize",
    "جوبيتر_لاب_هاندليرس_بويلد_هاندلير_بويلد_هاندلير": "jupyterlab.handlers.build_handler.BuildHandler",
    "جوبيتر_لاب_هاندليرس_بويلد_هاندلير_بويلد_هاندلير_احذف": "jupyterlab.handlers.build_handler.BuildHandler.delete",
    "جوبيتر_لاب_هاندليرس_بويلد_هاندلير_بويلد_هاندلير_بوست": "jupyterlab.handlers.build_handler.BuildHandler.post",
    "جوبيتر_لاب_هاندليرس_بويلد_هاندلير_بويلد_هاندلير_جلب": "jupyterlab.handlers.build_handler.BuildHandler.get",
    "جوبيتر_لاب_هاندليرس_بويلد_هاندلير_بويلد_هاندلير_ينيتياليز": "jupyterlab.handlers.build_handler.BuildHandler.initialize",
    "جوبيتر_لاب_هاندليرس_بويلد_هاندلير_بويلدير": "jupyterlab.handlers.build_handler.Builder",
    "جوبيتر_لاب_هاندليرس_بويلد_هاندلير_بويلدير_بويلد": "jupyterlab.handlers.build_handler.Builder.build",
    "جوبيتر_لاب_هاندليرس_بويلد_هاندلير_بويلدير_جلب_ستاتوس": "jupyterlab.handlers.build_handler.Builder.get_status",
    "جوبيتر_لاب_هاندليرس_بويلد_هاندلير_بويلدير_كانسيل": "jupyterlab.handlers.build_handler.Builder.cancel",
    "جوبيتر_لاب_هاندليرس_خطأ_هاندلير_خطأ_هاندلير": "jupyterlab.handlers.error_handler.ErrorHandler",
    "جوبيتر_لاب_هاندليرس_خطأ_هاندلير_خطأ_هاندلير_جلب": "jupyterlab.handlers.error_handler.ErrorHandler.get",
    "جوبيتر_لاب_هاندليرس_خطأ_هاندلير_خطأ_هاندلير_ينيتياليز": "jupyterlab.handlers.error_handler.ErrorHandler.initialize",
    "جوبيتر_لاب_هاندليرس_يكستينسيون_ماناجير_هاندلير_يكستينسيون_هاندلير": "jupyterlab.handlers.extension_manager_handler.ExtensionHandler",
    "جوبيتر_لاب_هاندليرس_يكستينسيون_ماناجير_هاندلير_يكستينسيون_هاندلير_بوست": "jupyterlab.handlers.extension_manager_handler.ExtensionHandler.post",
    "جوبيتر_لاب_هاندليرس_يكستينسيون_ماناجير_هاندلير_يكستينسيون_هاندلير_جلب": "jupyterlab.handlers.extension_manager_handler.ExtensionHandler.get",
    "جوبيتر_لاب_هاندليرس_يكستينسيون_ماناجير_هاندلير_يكستينسيون_هاندلير_ينيتياليز": "jupyterlab.handlers.extension_manager_handler.ExtensionHandler.initialize",
    "جوبيتر_لاب_وتيلس_جوبيتيرلاب_ديبريكاتيون": "jupyterlab.utils.jupyterlab_deprecation",
    "جوبيتر_لاب_وتيلس_ديبريكاتيد": "jupyterlab.utils.deprecated",
    "جوبيتر_لاب_يكستينسيونس_بيبي_بروكسيد_ترانسبورت": "jupyterlab.extensions.pypi.ProxiedTransport",
    "جوبيتر_لاب_يكستينسيونس_بيبي_بروكسيد_ترانسبورت_ضبط_بروكسي": "jupyterlab.extensions.pypi.ProxiedTransport.set_proxy",
    "جوبيتر_لاب_يكستينسيونس_بيبي_بروكسيد_ترانسبورت_ماك_كونيكتيون": "jupyterlab.extensions.pypi.ProxiedTransport.make_connection",
    "جوبيتر_لاب_يكستينسيونس_بيبي_بي_PI_يكستينسيون_ماناجير": "jupyterlab.extensions.pypi.PyPIExtensionManager",
    "جوبيتر_لاب_يكستينسيونس_بيبي_بي_PI_يكستينسيون_ماناجير_جلب_لاتيست_فيرسيون": "jupyterlab.extensions.pypi.PyPIExtensionManager.get_latest_version",
    "جوبيتر_لاب_يكستينسيونس_بيبي_بي_PI_يكستينسيون_ماناجير_جلب_نورماليزيد_اسم": "jupyterlab.extensions.pypi.PyPIExtensionManager.get_normalized_name",
    "جوبيتر_لاب_يكستينسيونس_بيبي_بي_PI_يكستينسيون_ماناجير_قائمة_باكاجيس": "jupyterlab.extensions.pypi.PyPIExtensionManager.list_packages",
    "جوبيتر_لاب_يكستينسيونس_بيبي_بي_PI_يكستينسيون_ماناجير_ونينستال": "jupyterlab.extensions.pypi.PyPIExtensionManager.uninstall",
    "جوبيتر_لاب_يكستينسيونس_بيبي_بي_PI_يكستينسيون_ماناجير_يس_ونينستال_الويد": "jupyterlab.extensions.pypi.PyPIExtensionManager.is_uninstall_allowed",
    "جوبيتر_لاب_يكستينسيونس_بيبي_بي_PI_يكستينسيون_ماناجير_يس_ينستال_الويد": "jupyterlab.extensions.pypi.PyPIExtensionManager.is_install_allowed",
    "جوبيتر_لاب_يكستينسيونس_بيبي_بي_PI_يكستينسيون_ماناجير_ينستال": "jupyterlab.extensions.pypi.PyPIExtensionManager.install",
    "جوبيتر_لاب_يكستينسيونس_جلب_بيبي_ماناجير": "jupyterlab.extensions.get_pypi_manager",
    "جوبيتر_لاب_يكستينسيونس_جلب_ريدونلي_ماناجير": "jupyterlab.extensions.get_readonly_manager",
    "جوبيتر_لاب_يكستينسيونس_ريدونلي_اقرأ_فقط_يكستينسيون_ماناجير": "jupyterlab.extensions.readonly.ReadOnlyExtensionManager",
    "جوبيتر_لاب_يكستينسيونس_ريدونلي_اقرأ_فقط_يكستينسيون_ماناجير_جلب_لاتيست_فيرسيون": "jupyterlab.extensions.readonly.ReadOnlyExtensionManager.get_latest_version",
    "جوبيتر_لاب_يكستينسيونس_ريدونلي_اقرأ_فقط_يكستينسيون_ماناجير_قائمة_باكاجيس": "jupyterlab.extensions.readonly.ReadOnlyExtensionManager.list_packages",
    "جوبيتر_لاب_يكستينسيونس_ريدونلي_اقرأ_فقط_يكستينسيون_ماناجير_ونينستال": "jupyterlab.extensions.readonly.ReadOnlyExtensionManager.uninstall",
    "جوبيتر_لاب_يكستينسيونس_ريدونلي_اقرأ_فقط_يكستينسيون_ماناجير_يس_ينستال_الويد": "jupyterlab.extensions.readonly.ReadOnlyExtensionManager.is_install_allowed",
    "جوبيتر_لاب_يكستينسيونس_ريدونلي_اقرأ_فقط_يكستينسيون_ماناجير_ينستال": "jupyterlab.extensions.readonly.ReadOnlyExtensionManager.install",
    "جوبيتر_لاب_يكستينسيونس_ماناجير_اكتيون_نتيجة": "jupyterlab.extensions.manager.ActionResult",
    "جوبيتر_لاب_يكستينسيونس_ماناجير_بلوجين_ماناجير": "jupyterlab.extensions.manager.PluginManager",
    "جوبيتر_لاب_يكستينسيونس_ماناجير_بلوجين_ماناجير_بلوجين_لوكس": "jupyterlab.extensions.manager.PluginManager.plugin_locks",
    "جوبيتر_لاب_يكستينسيونس_ماناجير_بلوجين_ماناجير_خيارات": "jupyterlab.extensions.manager.PluginManagerOptions",
    "جوبيتر_لاب_يكستينسيونس_ماناجير_بلوجين_ماناجير_ديسابل": "jupyterlab.extensions.manager.PluginManager.disable",
    "جوبيتر_لاب_يكستينسيونس_ماناجير_بلوجين_ماناجير_ينابل": "jupyterlab.extensions.manager.PluginManager.enable",
    "جوبيتر_لاب_يكستينسيونس_ماناجير_يكستينسيون_باكاج": "jupyterlab.extensions.manager.ExtensionPackage",
    "جوبيتر_لاب_يكستينسيونس_ماناجير_يكستينسيون_ماناجير": "jupyterlab.extensions.manager.ExtensionManager",
    "جوبيتر_لاب_يكستينسيونس_ماناجير_يكستينسيون_ماناجير_جلب_سيمفير_فيرسيون": "jupyterlab.extensions.manager.ExtensionManager.get_semver_version",
    "جوبيتر_لاب_يكستينسيونس_ماناجير_يكستينسيون_ماناجير_جلب_لاتيست_فيرسيون": "jupyterlab.extensions.manager.ExtensionManager.get_latest_version",
    "جوبيتر_لاب_يكستينسيونس_ماناجير_يكستينسيون_ماناجير_جلب_نورماليزيد_اسم": "jupyterlab.extensions.manager.ExtensionManager.get_normalized_name",
    "جوبيتر_لاب_يكستينسيونس_ماناجير_يكستينسيون_ماناجير_خيارات": "jupyterlab.extensions.manager.ExtensionManagerOptions",
    "جوبيتر_لاب_يكستينسيونس_ماناجير_يكستينسيون_ماناجير_ريفريش": "jupyterlab.extensions.manager.ExtensionManager.refresh",
    "جوبيتر_لاب_يكستينسيونس_ماناجير_يكستينسيون_ماناجير_قائمة_باكاجيس": "jupyterlab.extensions.manager.ExtensionManager.list_packages",
    "جوبيتر_لاب_يكستينسيونس_ماناجير_يكستينسيون_ماناجير_قائمة_يكستينسيونس": "jupyterlab.extensions.manager.ExtensionManager.list_extensions",
    "جوبيتر_لاب_يكستينسيونس_ماناجير_يكستينسيون_ماناجير_ميتاداتا": "jupyterlab.extensions.manager.ExtensionManagerMetadata",
    "جوبيتر_لاب_يكستينسيونس_ماناجير_يكستينسيون_ماناجير_ونينستال": "jupyterlab.extensions.manager.ExtensionManager.uninstall",
    "جوبيتر_لاب_يكستينسيونس_ماناجير_يكستينسيون_ماناجير_يس_ونينستال_الويد": "jupyterlab.extensions.manager.ExtensionManager.is_uninstall_allowed",
    "جوبيتر_لاب_يكستينسيونس_ماناجير_يكستينسيون_ماناجير_يس_ينستال_الويد": "jupyterlab.extensions.manager.ExtensionManager.is_install_allowed",
    "جوبيتر_لاب_يكستينسيونس_ماناجير_يكستينسيون_ماناجير_ينستال": "jupyterlab.extensions.manager.ExtensionManager.install",
    "جوبيتر_لاب_يكستينسيونس_ماناجير_يكستينسيونس_ذاكرة_مؤقتة": "jupyterlab.extensions.manager.ExtensionsCache",
}

JUPYTERLAB_CONSTS = {
    "جوبيتر_لاب_كوريكونفيج_HERE": "jupyterlab.coreconfig.HERE",
    "جوبيتر_لاب_كوماندس_DEV_DIR": "jupyterlab.commands.DEV_DIR",
    "جوبيتر_لاب_كوماندس_GREEN_OK": "jupyterlab.commands.GREEN_OK",
    "جوبيتر_لاب_كوماندس_GREEN_ينابليد": "jupyterlab.commands.GREEN_ENABLED",
    "جوبيتر_لاب_كوماندس_HERE": "jupyterlab.commands.HERE",
    "جوبيتر_لاب_كوماندس_PIN_بريفيكس": "jupyterlab.commands.PIN_PREFIX",
    "جوبيتر_لاب_كوماندس_RED_X": "jupyterlab.commands.RED_X",
    "جوبيتر_لاب_كوماندس_RED_ديسابليد": "jupyterlab.commands.RED_DISABLED",
    "جوبيتر_لاب_كوماندس_REPO_ROOT": "jupyterlab.commands.REPO_ROOT",
    "جوبيتر_لاب_كوماندس_YARN_PATH": "jupyterlab.commands.YARN_PATH",
    "جوبيتر_لاب_كوماندس_YARN_افتراضي_ريجيستري": "jupyterlab.commands.YARN_DEFAULT_REGISTRY",
    "جوبيتر_لاب_لاباب_CORE_NOTE": "jupyterlab.labapp.CORE_NOTE",
    "جوبيتر_لاب_لاباب_DEV_DIR": "jupyterlab.labapp.DEV_DIR",
    "جوبيتر_لاب_لاباب_DEV_NOTE": "jupyterlab.labapp.DEV_NOTE",
    "جوبيتر_لاب_لاباب_HERE": "jupyterlab.labapp.HERE",
    "جوبيتر_لاب_لابيكستينسيونس_HERE": "jupyterlab.labextensions.HERE",
    "جوبيتر_لاب_لابيكستينسيونس_فيرسيون": "jupyterlab.labextensions.VERSION",
    "جوبيتر_لاب_لابيكستينسيونس_لابيكستينسيون_كوماند_وارنينج": "jupyterlab.labextensions.LABEXTENSION_COMMAND_WARNING",
    "جوبيتر_لاب_هاندليرس_اناونسيمينتس_جوبيتيرلاب_LAST_ريليس_URL": "jupyterlab.handlers.announcements.JUPYTERLAB_LAST_RELEASE_URL",
    "جوبيتر_لاب_هاندليرس_اناونسيمينتس_جوبيتيرلاب_ريليس_URL": "jupyterlab.handlers.announcements.JUPYTERLAB_RELEASE_URL",
    "جوبيتر_لاب_هاندليرس_اناونسيمينتس_يسو8601_فورمات": "jupyterlab.handlers.announcements.ISO8601_FORMAT",
    "جوبيتر_لاب_هاندليرس_خطأ_هاندلير_تيمبلات": "jupyterlab.handlers.error_handler.TEMPLATE",
}

IMPORT_MODULES = ['jupyterlab', 'jupyterlab.browser_check', 'jupyterlab.commands', 'jupyterlab.coreconfig', 'jupyterlab.debuglog', 'jupyterlab.extensions', 'jupyterlab.extensions.manager', 'jupyterlab.extensions.pypi', 'jupyterlab.extensions.readonly', 'jupyterlab.federated_labextensions', 'jupyterlab.galata', 'jupyterlab.handlers.announcements', 'jupyterlab.handlers.build_handler', 'jupyterlab.handlers.error_handler', 'jupyterlab.handlers.extension_manager_handler', 'jupyterlab.handlers.plugin_manager_handler', 'jupyterlab.labapp', 'jupyterlab.labextensions', 'jupyterlab.serverextension', 'jupyterlab.utils']
IMPORT_CHECK = r"(?<![\w.])(?:jupyterlab)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUPYTERLAB_HELP = [
    "# jupyterlab - جوبيتر لاب",
]

_JUPYTERLAB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jupyterlab_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUPYTERLAB_CONSTS:
        return JUPYTERLAB_CONSTS[word]
    if word in JUPYTERLAB_FUNCS:
        return JUPYTERLAB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUPYTERLAB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUPYTERLAB_TOKEN.sub(_jupyterlab_replace, text)
