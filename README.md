Last updated: 2026-12-02

# مكتبة viztracer للغة APL

تتبع وتصور التنفيذ. كلمات عربية للغة APL تلف حزمة Python الحقيقية `viztracer`.

## التثبيت

```
عمار مكتبة تحميل viztracer
```

أو من داخل مشروعك:

```apl
استورد viztracer
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `viztracer`، فلازم تكون متسطبة:

```
pip install viztracer
```

## الكلمات اللي بتضيفها

**180 عنصراً عربياً** (الدوال: 172، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيز_تريسر_اتاتش_إيقاف_اتاتش` | `viztracer.attach.stop_attach` | دالة |
| `فيز_تريسر_اتاتش_اتاتش_ستاتوس` | `viztracer.attach.AttachStatus` | دالة |
| `فيز_تريسر_اتاتش_بدء_اتاتش` | `viztracer.attach.start_attach` | دالة |
| `فيز_تريسر_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_تيست` | `viztracer.attach_process.add_code_to_python_process.test` | دالة |
| `فيز_تريسر_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_جد_هيلبير_سكريبت` | `viztracer.attach_process.add_code_to_python_process.find_helper_script` | دالة |
| `فيز_تريسر_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_جلب_تارجيت_فيلينام` | `viztracer.attach_process.add_code_to_python_process.get_target_filename` | دالة |
| `فيز_تريسر_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_شغّل_بيثون_كود_لينوكس` | `viztracer.attach_process.add_code_to_python_process.run_python_code_linux` | دالة |
| `فيز_تريسر_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_شغّل_بيثون_كود_ماك` | `viztracer.attach_process.add_code_to_python_process.run_python_code_mac` | دالة |
| `فيز_تريسر_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_شغّل_بيثون_كود_نوافذ` | `viztracer.attach_process.add_code_to_python_process.run_python_code_windows` | دالة |
| `فيز_تريسر_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_مين` | `viztracer.attach_process.add_code_to_python_process.main` | دالة |
| `فيز_تريسر_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_يس_بيثون_64_بيت` | `viztracer.attach_process.add_code_to_python_process.is_python_64bit` | دالة |
| `فيز_تريسر_اتاتش_ونينستال_اتاتش` | `viztracer.attach.uninstall_attach` | دالة |
| `فيز_تريسر_باتش_باتش_سباونيد_بروسيس` | `viztracer.patch.patch_spawned_process` | دالة |
| `فيز_تريسر_باتش_باتش_سوبروسيس` | `viztracer.patch.patch_subprocess` | دالة |
| `فيز_تريسر_باتش_باتش_مولتيبروسيسينج` | `viztracer.patch.patch_multiprocessing` | دالة |
| `فيز_تريسر_باتش_سباون_بروسيس` | `viztracer.patch.SpawnProcess` | دالة |
| `فيز_تريسر_باتش_سباون_بروسيس_شغّل` | `viztracer.patch.SpawnProcess.run` | دالة |
| `فيز_تريسر_باتش_صفّي_ارجس` | `viztracer.patch.filter_args` | دالة |
| `فيز_تريسر_باتش_ينستال_كل_هوكس` | `viztracer.patch.install_all_hooks` | دالة |
| `فيز_تريسر_ريبورت_بويلدير_جلب_جسون` | `viztracer.report_builder.get_json` | دالة |
| `فيز_تريسر_ريبورت_بويلدير_ريبورت_بويلدير` | `viztracer.report_builder.ReportBuilder` | دالة |
| `فيز_تريسر_ريبورت_بويلدير_ريبورت_بويلدير_اليجن_يفينتس` | `viztracer.report_builder.ReportBuilder.align_events` | دالة |
| `فيز_تريسر_ريبورت_بويلدير_ريبورت_بويلدير_بريبار_جسون` | `viztracer.report_builder.ReportBuilder.prepare_json` | دالة |
| `فيز_تريسر_ريبورت_بويلدير_ريبورت_بويلدير_برينت_ميساجيس` | `viztracer.report_builder.ReportBuilder.print_messages` | دالة |
| `فيز_تريسر_ريبورت_بويلدير_ريبورت_بويلدير_جلب_ساورك_فروم_فيلينام` | `viztracer.report_builder.ReportBuilder.get_source_from_filename` | دالة |
| `فيز_تريسر_ريبورت_بويلدير_ريبورت_بويلدير_جينيرات_ريبورت` | `viztracer.report_builder.ReportBuilder.generate_report` | دالة |
| `فيز_تريسر_ريبورت_بويلدير_ريبورت_بويلدير_حمّل_جسونس` | `viztracer.report_builder.ReportBuilder.load_jsons` | دالة |
| `فيز_تريسر_ريبورت_بويلدير_ريبورت_بويلدير_ساف` | `viztracer.report_builder.ReportBuilder.save` | دالة |
| `فيز_تريسر_ريبورت_بويلدير_ريبورت_بويلدير_كومبين_جسون` | `viztracer.report_builder.ReportBuilder.combine_json` | دالة |
| `فيز_تريسر_سيلماجيك_حمّل_يبيثون_يكستينسيون` | `viztracer.cellmagic.load_ipython_extension` | دالة |
| `فيز_تريسر_فكومبريسور_ديكومبريس` | `viztracer.vcompressor.decompress` | دالة |
| `فيز_تريسر_فكومبريسور_كومبريس` | `viztracer.vcompressor.compress` | دالة |
| `فيز_تريسر_فونكتري_فونك_تري` | `viztracer.functree.FuncTree` | دالة |
| `فيز_تريسر_فونكتري_فونك_تري_أضف_يفينت` | `viztracer.functree.FuncTree.add_event` | دالة |
| `فيز_تريسر_فونكتري_فونك_تري_أول_تس` | `viztracer.functree.FuncTree.first_ts` | دالة |
| `فيز_تريسر_فونكتري_فونك_تري_أول_نود` | `viztracer.functree.FuncTree.first_node` | دالة |
| `فيز_تريسر_فونكتري_فونك_تري_نود` | `viztracer.functree.FuncTreeNode` | دالة |
| `فيز_تريسر_فونكتري_فونك_تري_نود_ادوبت` | `viztracer.functree.FuncTreeNode.adopt` | دالة |
| `فيز_تريسر_فونكتري_فونك_تري_نود_حسب_تيميستامب` | `viztracer.functree.FuncTree.node_by_timestamp` | دالة |
| `فيز_تريسر_فونكتري_فونك_تري_نود_يس_انسيستور` | `viztracer.functree.FuncTreeNode.is_ancestor` | دالة |
| `فيز_تريسر_فونكتري_فونك_تري_نود_يس_سام` | `viztracer.functree.FuncTreeNode.is_same` | دالة |
| `فيز_تريسر_فونكتري_فونك_تري_نورماليز` | `viztracer.functree.FuncTree.normalize` | دالة |
| `فيز_تريسر_فونكتري_فونك_تري_يس_سام` | `viztracer.functree.FuncTree.is_same` | دالة |
| `فيز_تريسر_فونكتري_فونك_تري_ينوردير_ترافيرس` | `viztracer.functree.FuncTree.inorder_traverse` | دالة |
| `فيز_تريسر_فيزبلوجين_فيز_بلوجين_أساس` | `viztracer.vizplugin.VizPluginBase` | دالة |
| `فيز_تريسر_فيزبلوجين_فيز_بلوجين_أساس_سوبورت_فيرسيون` | `viztracer.vizplugin.VizPluginBase.support_version` | دالة |
| `فيز_تريسر_فيزبلوجين_فيز_بلوجين_أساس_ميساج` | `viztracer.vizplugin.VizPluginBase.message` | دالة |
| `فيز_تريسر_فيزبلوجين_فيز_بلوجين_خطأ` | `viztracer.vizplugin.VizPluginError` | دالة |
| `فيز_تريسر_فيزبلوجين_فيز_بلوجين_ماناجير` | `viztracer.vizplugin.VizPluginManager` | دالة |
| `فيز_تريسر_فيزبلوجين_فيز_بلوجين_ماناجير_اسيرت_سوكسيس` | `viztracer.vizplugin.VizPluginManager.assert_success` | دالة |
| `فيز_تريسر_فيزبلوجين_فيز_بلوجين_ماناجير_تيرمينات` | `viztracer.vizplugin.VizPluginManager.terminate` | دالة |
| `فيز_تريسر_فيزبلوجين_فيز_بلوجين_ماناجير_ريسولف` | `viztracer.vizplugin.VizPluginManager.resolve` | دالة |
| `فيز_تريسر_فيزبلوجين_فيز_بلوجين_ماناجير_كوماند` | `viztracer.vizplugin.VizPluginManager.command` | دالة |
| `فيز_تريسر_فيزبلوجين_فيز_بلوجين_ماناجير_يفينت` | `viztracer.vizplugin.VizPluginManager.event` | دالة |
| `فيز_تريسر_فيزتراسير_جلب_تراسير` | `viztracer.viztracer.get_tracer` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير` | `viztracer.viztracer.VizTracer` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_أضف_جارباج_كوليكتيون` | `viztracer.viztracer.VizTracer.add_garbage_collection` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_أضف_فاريابل` | `viztracer.viztracer.VizTracer.add_variable` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_أضف_فونك_يكسيك` | `viztracer.viztracer.VizTracer.add_func_exec` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_إيقاف` | `viztracer.viztracer.VizTracer.stop` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_بارس` | `viztracer.viztracer.VizTracer.parse` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_بدء` | `viztracer.viztracer.VizTracer.start` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_تيرمينات` | `viztracer.viztracer.VizTracer.terminate` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_ريجيستير_جلوبال` | `viztracer.viztracer.VizTracer.register_global` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_ريجيستير_يكسيت` | `viztracer.viztracer.VizTracer.register_exit` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_ريستور_برينت` | `viztracer.viztracer.VizTracer.restore_print` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_ساف` | `viztracer.viztracer.VizTracer.save` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_سجل_فار` | `viztracer.viztracer.VizTracer.log_var` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_سجل_يفينت` | `viztracer.viztracer.VizTracer.log_event` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_سجل_ينستانت` | `viztracer.viztracer.VizTracer.log_instant` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_شغّل` | `viztracer.viztracer.VizTracer.run` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_شيلد_يجنور` | `viztracer.viztracer.VizTracer.shield_ignore` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_ضبط_افتيرفورك` | `viztracer.viztracer.VizTracer.set_afterfork` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_فورك_ساف` | `viztracer.viztracer.VizTracer.fork_save` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_لابيل_ملف_إلى_اكتب` | `viztracer.viztracer.VizTracer.label_file_to_write` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_وفيرلود_برينت` | `viztracer.viztracer.VizTracer.overload_print` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_يكسيت_راوتين` | `viztracer.viztracer.VizTracer.exit_routine` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_ينابل_ثريد_تراسينج` | `viztracer.viztracer.VizTracer.enable_thread_tracing` | دالة |
| `فيز_تريسر_فيزتراسير_فيز_تراسير_ينستال` | `viztracer.viztracer.VizTracer.install` | دالة |
| `فيز_تريسر_فيزكاونتير_فيز_كاونتير` | `viztracer.vizcounter.VizCounter` | دالة |
| `فيز_تريسر_فيزلوجينج_فيز_تسجيل_هاندلير` | `viztracer.vizlogging.VizLoggingHandler` | دالة |
| `فيز_تريسر_فيزلوجينج_فيز_تسجيل_هاندلير_ضبط_تراسير` | `viztracer.vizlogging.VizLoggingHandler.setTracer` | دالة |
| `فيز_تريسر_فيزلوجينج_فيز_تسجيل_هاندلير_يميت` | `viztracer.vizlogging.VizLoggingHandler.emit` | دالة |
| `فيز_تريسر_فيزوبجيكت_فيز_وبجيكت` | `viztracer.vizobject.VizObject` | دالة |
| `فيز_تريسر_فيزيفينت_فيز_يفينت` | `viztracer.vizevent.VizEvent` | دالة |
| `فيز_تريسر_فيوير_بيرفيتو_هاندلير` | `viztracer.viewer.PerfettoHandler` | دالة |
| `فيز_تريسر_فيوير_بيرفيتو_هاندلير_دو_GET` | `viztracer.viewer.PerfettoHandler.do_GET` | دالة |
| `فيز_تريسر_فيوير_تشدير_تيمب` | `viztracer.viewer.chdir_temp` | دالة |
| `فيز_تريسر_فيوير_ديريكتوري_فيوير` | `viztracer.viewer.DirectoryViewer` | دالة |
| `فيز_تريسر_فيوير_ديريكتوري_فيوير_إنشاء_سيرفير` | `viztracer.viewer.DirectoryViewer.create_server` | دالة |
| `فيز_تريسر_فيوير_ديريكتوري_فيوير_جلب_لينك` | `viztracer.viewer.DirectoryViewer.get_link` | دالة |
| `فيز_تريسر_فيوير_ديريكتوري_فيوير_شغّل` | `viztracer.viewer.DirectoryViewer.run` | دالة |
| `فيز_تريسر_فيوير_ديريكتوري_فيوير_كلين_سيرفيرس` | `viztracer.viewer.DirectoryViewer.clean_servers` | دالة |
| `فيز_تريسر_فيوير_ديريكتوري_هاندلير` | `viztracer.viewer.DirectoryHandler` | دالة |
| `فيز_تريسر_فيوير_ديريكتوري_هاندلير_دو_GET` | `viztracer.viewer.DirectoryHandler.do_GET` | دالة |
| `فيز_تريسر_فيوير_ديريكتوري_هاندلير_سيند_رأس` | `viztracer.viewer.DirectoryHandler.send_head` | دالة |
| `فيز_تريسر_فيوير_ديريكتوري_هاندلير_قائمة_ديريكتوري` | `viztracer.viewer.DirectoryHandler.list_directory` | دالة |
| `فيز_تريسر_فيوير_سيرفير_ثريد` | `viztracer.viewer.ServerThread` | دالة |
| `فيز_تريسر_فيوير_سيرفير_ثريد_شغّل` | `viztracer.viewer.ServerThread.run` | دالة |
| `فيز_تريسر_فيوير_سيرفير_ثريد_عرض` | `viztracer.viewer.ServerThread.view` | دالة |
| `فيز_تريسر_فيوير_سيرفير_ثريد_نوتيفي_اكتيف` | `viztracer.viewer.ServerThread.notify_active` | دالة |
| `فيز_تريسر_فيوير_سيرفير_ثريد_يس_بورت_ين_وس` | `viztracer.viewer.ServerThread.is_port_in_use` | دالة |
| `فيز_تريسر_فيوير_فيز_فيوير_TCP_سيرفير` | `viztracer.viewer.VizViewerTCPServer` | دالة |
| `فيز_تريسر_فيوير_فيز_فيوير_TCP_سيرفير_هاندل_مهلة` | `viztracer.viewer.VizViewerTCPServer.handle_timeout` | دالة |
| `فيز_تريسر_فيوير_فيوير_مين` | `viztracer.viewer.viewer_main` | دالة |
| `فيز_تريسر_فيوير_هتب_هاندلير` | `viztracer.viewer.HttpHandler` | دالة |
| `فيز_تريسر_فيوير_هتب_هاندلير_سجل_ميساج` | `viztracer.viewer.HttpHandler.log_message` | دالة |
| `فيز_تريسر_فيوير_هتب_هاندلير_نهاية_هيديرس` | `viztracer.viewer.HttpHandler.end_headers` | دالة |
| `فيز_تريسر_فيوير_هتمل_هاندلير` | `viztracer.viewer.HtmlHandler` | دالة |
| `فيز_تريسر_فيوير_هتمل_هاندلير_دو_GET` | `viztracer.viewer.HtmlHandler.do_GET` | دالة |
| `فيز_تريسر_فيوير_يكستيرنال_بروسيسور_بروسيس` | `viztracer.viewer.ExternalProcessorProcess` | دالة |
| `فيز_تريسر_فيوير_يكستيرنال_بروسيسور_بروسيس_إيقاف` | `viztracer.viewer.ExternalProcessorProcess.stop` | دالة |
| `فيز_تريسر_فيوير_يكستيرنال_بروسيسور_هاندلير` | `viztracer.viewer.ExternalProcessorHandler` | دالة |
| `فيز_تريسر_فيوير_يكستيرنال_بروسيسور_هاندلير_دو_GET` | `viztracer.viewer.ExternalProcessorHandler.do_GET` | دالة |
| `فيز_تريسر_كود_مونكي_است_ترانسفورمير` | `viztracer.code_monkey.AstTransformer` | دالة |
| `فيز_تريسر_كود_مونكي_است_ترانسفورمير_انسخ_نود_ويث_حمّل` | `viztracer.code_monkey.AstTransformer.copy_node_with_load` | دالة |
| `فيز_تريسر_كود_مونكي_است_ترانسفورمير_جلب_أضف_فاريابل_نود` | `viztracer.code_monkey.AstTransformer.get_add_variable_node` | دالة |
| `فيز_تريسر_كود_مونكي_است_ترانسفورمير_جلب_أضف_فونك_يكسيك_نود` | `viztracer.code_monkey.AstTransformer.get_add_func_exec_node` | دالة |
| `فيز_تريسر_كود_مونكي_است_ترانسفورمير_جلب_اسيجن_تارجيتس` | `viztracer.code_monkey.AstTransformer.get_assign_targets` | دالة |
| `فيز_تريسر_كود_مونكي_است_ترانسفورمير_جلب_اسيجن_تارجيتس_ويث_اتر` | `viztracer.code_monkey.AstTransformer.get_assign_targets_with_attr` | دالة |
| `فيز_تريسر_كود_مونكي_است_ترانسفورمير_جلب_اسيجن_سجل_نوديس` | `viztracer.code_monkey.AstTransformer.get_assign_log_nodes` | دالة |
| `فيز_تريسر_كود_مونكي_است_ترانسفورمير_جلب_نص_من_يكسبر` | `viztracer.code_monkey.AstTransformer.get_string_of_expr` | دالة |
| `فيز_تريسر_كود_مونكي_است_ترانسفورمير_جلب_ينسترومينت_نود` | `viztracer.code_monkey.AstTransformer.get_instrument_node` | دالة |
| `فيز_تريسر_كود_مونكي_است_ترانسفورمير_جلب_ينسترومينت_نود_حسب_نود` | `viztracer.code_monkey.AstTransformer.get_instrument_node_by_node` | دالة |
| `فيز_تريسر_كود_مونكي_است_ترانسفورمير_فيسيت_اسيجن` | `viztracer.code_monkey.AstTransformer.visit_Assign` | دالة |
| `فيز_تريسر_كود_مونكي_است_ترانسفورمير_فيسيت_ان_اسيجن` | `viztracer.code_monkey.AstTransformer.visit_AnnAssign` | دالة |
| `فيز_تريسر_كود_مونكي_است_ترانسفورمير_فيسيت_اوج_اسيجن` | `viztracer.code_monkey.AstTransformer.visit_AugAssign` | دالة |
| `فيز_تريسر_كود_مونكي_است_ترانسفورمير_فيسيت_ريس` | `viztracer.code_monkey.AstTransformer.visit_Raise` | دالة |
| `فيز_تريسر_كود_مونكي_است_ترانسفورمير_فيسيت_فور` | `viztracer.code_monkey.AstTransformer.visit_For` | دالة |
| `فيز_تريسر_كود_مونكي_است_ترانسفورمير_فيسيت_فونكتيون_ديف` | `viztracer.code_monkey.AstTransformer.visit_FunctionDef` | دالة |
| `فيز_تريسر_كود_مونكي_ساورك_بروسيسور` | `viztracer.code_monkey.SourceProcessor` | دالة |
| `فيز_تريسر_كود_مونكي_ساورك_بروسيسور_بروسيس` | `viztracer.code_monkey.SourceProcessor.process` | دالة |
| `فيز_تريسر_كود_مونكي_ساورك_بروسيسور_سطر_ترانسفورم` | `viztracer.code_monkey.SourceProcessor.line_transform` | دالة |
| `فيز_تريسر_كود_مونكي_ساورك_بروسيسور_سطر_ترانسفورم_شرط` | `viztracer.code_monkey.SourceProcessor.line_transform_condition` | دالة |
| `فيز_تريسر_كود_مونكي_ساورك_بروسيسور_ينلين_ترانسفورم` | `viztracer.code_monkey.SourceProcessor.inline_transform` | دالة |
| `فيز_تريسر_كود_مونكي_ساورك_بروسيسور_ينلين_ترانسفورم_شرط` | `viztracer.code_monkey.SourceProcessor.inline_transform_condition` | دالة |
| `فيز_تريسر_كود_مونكي_كود_مونكي` | `viztracer.code_monkey.CodeMonkey` | دالة |
| `فيز_تريسر_كود_مونكي_كود_مونكي_أضف_ساورك_بروسيسور` | `viztracer.code_monkey.CodeMonkey.add_source_processor` | دالة |
| `فيز_تريسر_كود_مونكي_كود_مونكي_أضف_ينسترومينت` | `viztracer.code_monkey.CodeMonkey.add_instrument` | دالة |
| `فيز_تريسر_كود_مونكي_كود_مونكي_كومبيل` | `viztracer.code_monkey.CodeMonkey.compile` | دالة |
| `فيز_تريسر_مزخرف_تراك_اند_ساف` | `viztracer.decorator.trace_and_save` | دالة |
| `فيز_تريسر_مزخرف_سجل_سبارس` | `viztracer.decorator.log_sparse` | دالة |
| `فيز_تريسر_مزخرف_يجنور_فونكتيون` | `viztracer.decorator.ignore_function` | دالة |
| `فيز_تريسر_مين_فيز_UI` | `viztracer.main.VizUI` | دالة |
| `فيز_تريسر_مين_فيز_UI_إنشاء_بارسير` | `viztracer.main.VizUI.create_parser` | دالة |
| `فيز_تريسر_مين_فيز_UI_اتاتش` | `viztracer.main.VizUI.attach` | دالة |
| `فيز_تريسر_مين_فيز_UI_اتاتش_ينستاليد` | `viztracer.main.VizUI.attach_installed` | دالة |
| `فيز_تريسر_مين_فيز_UI_انتظار_تشيلدرين_فينيش` | `viztracer.main.VizUI.wait_children_finish` | دالة |
| `فيز_تريسر_مين_فيز_UI_بارس` | `viztracer.main.VizUI.parse` | دالة |
| `فيز_تريسر_مين_فيز_UI_حمّل_إعداد_ملف` | `viztracer.main.VizUI.load_config_file` | دالة |
| `فيز_تريسر_مين_فيز_UI_ساف` | `viztracer.main.VizUI.save` | دالة |
| `فيز_تريسر_مين_فيز_UI_سيرتش_ملف` | `viztracer.main.VizUI.search_file` | دالة |
| `فيز_تريسر_مين_فيز_UI_شغّل` | `viztracer.main.VizUI.run` | دالة |
| `فيز_تريسر_مين_فيز_UI_شغّل_ديكومبريس` | `viztracer.main.VizUI.run_decompress` | دالة |
| `فيز_تريسر_مين_فيز_UI_شغّل_كود` | `viztracer.main.VizUI.run_code` | دالة |
| `فيز_تريسر_مين_فيز_UI_شغّل_كوماند` | `viztracer.main.VizUI.run_command` | دالة |
| `فيز_تريسر_مين_فيز_UI_شغّل_كومبريس` | `viztracer.main.VizUI.run_compress` | دالة |
| `فيز_تريسر_مين_فيز_UI_شغّل_كومبين` | `viztracer.main.VizUI.run_combine` | دالة |
| `فيز_تريسر_مين_فيز_UI_شغّل_مودول` | `viztracer.main.VizUI.run_module` | دالة |
| `فيز_تريسر_مين_فيز_UI_شغّل_نص` | `viztracer.main.VizUI.run_string` | دالة |
| `فيز_تريسر_مين_فيز_UI_شو_فيرسيون` | `viztracer.main.VizUI.show_version` | دالة |
| `فيز_تريسر_مين_فيز_UI_ونينستال` | `viztracer.main.VizUI.uninstall` | دالة |
| `فيز_تريسر_مين_فيز_UI_يكسيت_راوتين` | `viztracer.main.VizUI.exit_routine` | دالة |
| `فيز_تريسر_مين_مين` | `viztracer.main.main` | دالة |
| `فيز_تريسر_وتيل_بيد_يكسيستس` | `viztracer.util.pid_exists` | دالة |
| `فيز_تريسر_وتيل_حجم_فمت` | `viztracer.util.size_fmt` | دالة |
| `فيز_تريسر_وتيل_سام_سطر_برينت` | `viztracer.util.same_line_print` | دالة |
| `فيز_تريسر_وتيل_فرام_ستاك_يملك_فونك` | `viztracer.util.frame_stack_has_func` | دالة |
| `فيز_تريسر_وتيل_فريد_ملف_اسم` | `viztracer.util.unique_file_name` | دالة |
| `فيز_تريسر_وتيل_كولور_برينت` | `viztracer.util.color_print` | دالة |
| `فيز_تريسر_وتيل_كومبار_فيرسيون` | `viztracer.util.compare_version` | دالة |
| `فيز_تريسر_وتيل_وقت_نص_إلى_وس` | `viztracer.util.time_str_to_us` | دالة |
| `فيز_تريسر_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_IS_LINUX` | `viztracer.attach_process.add_code_to_python_process.IS_LINUX` | ثابت |
| `فيز_تريسر_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_IS_MAC` | `viztracer.attach_process.add_code_to_python_process.IS_MAC` | ثابت |
| `فيز_تريسر_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_IS_نوافذ` | `viztracer.attach_process.add_code_to_python_process.IS_WINDOWS` | ثابت |
| `فيز_تريسر_فيزبلوجين_TYPE_تشيكينج` | `viztracer.vizplugin.TYPE_CHECKING` | ثابت |
| `فيز_تريسر_فيزيفينت_TYPE_تشيكينج` | `viztracer.vizevent.TYPE_CHECKING` | ثابت |
| `فيز_تريسر_وتيل_ERROR_اكسيس_دينيد` | `viztracer.util.ERROR_ACCESS_DENIED` | ثابت |
| `فيز_تريسر_وتيل_STILL_اكتيف` | `viztracer.util.STILL_ACTIVE` | ثابت |
| `فيز_تريسر_وتيل_بروسيس_QUERY_ليميتيد_ينفورماتيون` | `viztracer.util.PROCESS_QUERY_LIMITED_INFORMATION` | ثابت |
