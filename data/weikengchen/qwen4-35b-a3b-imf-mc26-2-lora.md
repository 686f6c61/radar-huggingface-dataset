# weikengchen/Qwen4-35B-A3B-IMF-MC26.2-LoRA

## Resumen

Qwen4-35B-A3B-IMF-MC26.2-LoRA es un adaptador PEFT de tipo LoRA (rango 32) desarrollado por weikengchen sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos. El adaptador no busca ser un asistente generalista, sino que esta deliberadamente anclado a un objetivo de produccion concreto: el desarrollo de mods para Minecraft 26.2 sobre Fabric, dentro del ecosistema ImagineMoreFun (IMF), empleando el harness de herramientas MCP de IMF Studio.

El modelo resuelve un problema muy especifico: los asistentes genericos alucinan con APIs obsoletas de Minecraft (Yarn de 1.20/1.21, clases y firmas de metodos que ya no existen) y con esquemas de herramientas que no conocen. Este adaptador se entrena directamente contra los esquemas MCP reales de mcdev-mcp, imf-tools y DebugBridge, y contra las APIs de ImagineMoreFun, MonkeyCraft y ImagineFunUtils, de modo que el modelo produce codigo Java 25 compilable y llamadas de herramienta validas sin necesidad de reescribir el prompt de sistema.

La relevancia del adaptador radica en su receta de post-entrenamiento en dos etapas (SFT multi-turno con tool calling y DPO a nivel de paso) y en su empaquetado lossless en un unico checkpoint r=32. Segun los datos del autor, reduce la tasa de fallos no resueltos en un 66,7% y la tasa de colapso de etiquetas think vacias en un 93,7% frente al modelo base, en un benchmark de 120 tareas con compilacion javac real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4MoeForConditionalGeneration |
| Parametros totales | 35.000 millones (modelo base); adaptador LoRA de rango 32 sobre 520 tensores |
| Parametros activos | 3.000 millones (modelo base MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso max_length=24576) |
| Tipos de cuantizacion | no disponible para el adaptador; el benchmark se ejecuto con cuantizacion Sushi-STQ-4bpw del modelo base |
| Idiomas soportados | ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE con atencion hibrida: proyecciones densas QSA (q_proj, k_proj, v_proj, o_proj) y proyecciones de atencion lineal GatedDeltaNet (in_proj_qkv, in_proj_z, out_proj), ademas de un MLP de experto compartido. El LoRA cubre 520 tensores en las 40 capas del modelo. Se congelan estrictamente el embedding PLE de 3-gramas (38,19 GiB), los 256 expertos enrutados switch_mlp, la torre de vision y la cabeza MTP, de forma que todo el delta del adaptador recae en bloques densos y de experto compartido de alta precision.

El entrenamiento se realizo con ms-swift 4.7.0.dev0 sobre una NVIDIA H200 NVL de 140 GB en dos etapas. La primera es un SFT multi-turno con etiquetas think y tool calling sobre 227 trayectorias verificadas (755 turnos de asistente, ninguno con etiquetas think vacias), con r=16, alpha=32, lr=4e-5, max_length=24576 y 2 epocas (train_loss=1.163). La segunda es un DPO a nivel de paso en politica con 310 pares de preferencia que contrastan pasos verificados frente a alucinaciones reales del modelo base y desvios de herramientas en serie; ambos lados del par llevan bloques think no vacios para evitar el atajo de colapso. Se uso r=16, alpha=32, beta=0.1, rpo_alpha=0.1, lr=4e-6 y 1 epoca. Finalmente, los dos adaptadores se fusionaron de forma lossless mediante concatenacion de matrices de bloque en un unico checkpoint r=32, lora_alpha=32.

## Capacidades

- Generacion de codigo Java 25 para mods de Minecraft 26.2 sobre Fabric Loader 0.19.3+ y Fabric API 0.158+, con mappings oficiales de Mojang.
- Tool calling contra los esquemas MCP de mcdev-mcp (mc_search, mc_get_class, mc_get_method, mc_find_refs, mc_find_hierarchy), imf-tools (imf_search_code, imf_read_file, imf_read_guide, imf_ecosystem_api) y DebugBridge (bridge_status, bridge_snapshot, bridge_screen_inspect, bridge_client_logs, bridge_imf_state, bridge_imaginefun_api, bridge_execute).
- Razonamiento multi-paso con etiquetas think y batching paralelo de llamadas de herramienta, lo que reduce el numero de turnos de asistente.
- Inspeccion en vivo de clientes Minecraft mediante el sandbox Groovy 5 de DebugBridge.
- Migracion de codigo legacy de 1.20/1.21 (Yarn) a APIs modernas de 26.2 (GuiGraphicsExtractor con colores ARGB explicitos, Identifier.fromNamespaceAndPath, FontDescription.Resource, records ClickEvent y HoverEvent).
- Conocimiento profundo de ImagineMoreFun, MonkeyCraft / Monkeycraft API e ImagineFunUtils.
- Capacidades multilingues limitadas a ingles y chino.
- Capacidad de vision heredada del modelo base, aunque la torre visual permanece congelada durante el entrenamiento del adaptador.

## Casos de uso

- Desarrollo de mods Fabric para Minecraft 26.2: el modelo genera clases Java 25 compilables con javac contra Fabric API 0.158+, lo que permite integrarlo en un pipeline de build que valide la compilacion antes de fusionar cambios.
- Migracion de mods legacy: dado un mod escrito para 1.20/1.21 con Yarn, el adaptador reescribe las APIs obsoletas a sus equivalentes de 26.2, tarea en la que el benchmark del autor reporta un 100% de exito final en el Tier C.
- Agente de exploracion de codigo descompilado: usando el embudo mc_search, mc_get_class y mc_get_method, el modelo localiza clases y firmas dentro del codigo descompilado del juego sin que el desarrollador tenga que navegar manualmente.
- Depuracion en vivo con DebugBridge: el modelo inspecciona el estado del cliente, captura snapshots de pantalla y ejecuta scripts Groovy 5 en un sandbox para verificar el comportamiento de un mod en ejecucion.
- Integracion con el ecosistema IMF: consulta de recetas, guias y APIs del ecosistema mediante imf_read_guide e imf_ecosystem_api para construir mods compatibles con ImagineMoreFun y MonkeyCraft.
- Asistente de HUD y arquitectura de mods: el adaptador esta entrenado en la arquitectura de ImagineMoreFun y en la construccion de HUD, por lo que puede proponer estructuras de clases y componentes de interfaz coherentes con ese ecosistema.
- Automatizacion de tareas de QA sobre mods: combinando compilacion javac y verificacion en sandbox Groovy, el modelo puede ejecutar ciclos de reparacion (repair_rounds) sobre codigo generado antes de entregarlo.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 120 tareas con solapamiento cero con el entrenamiento, evaluadas con compilacion javac real contra Minecraft 26.2 + Fabric 0.158.0+26.2 y verificacion en sandbox Groovy 5 (repair_rounds=1), con el modelo base cuantizado a Sushi-STQ-4bpw, Looped OFF, KV cache BF16 y reasoning_effort="high".

| Metrica | Base Qwen4-35B-A3B | Adaptador v2 | Delta |
|---|---|---|---|
| Tasa de exito final (120 tareas) | 92,50% (111/120) | 97,50% (117/120) | -66,7% fallos no resueltos |
| Pass@1 completo (120 tareas) | 72,50% (87/120) | 78,33% (94/120) | +5,83% |
| Compilacion javac a la primera (75 tareas ABC) | 74,67% (56/75) | 90,67% (68/75) | +16,00% |
| Pass@1 a final (75 tareas ABC) | 68,00% a 93,33% | 77,33% a 98,67% (74/75) | +9,33% Pass@1 / +5,34% final |
| Pass@1 a final (45 tareas DEF) | 80,00% a 91,11% | 80,00% a 95,56% (43/45) | +4,45% final |
| Turnos de asistente (120 tareas) | 972 | 790 | -18,7% |
| Tasa de colapso con etiquetas think vacias | 21,09% (205/972) | 1,65% (13/790) | -93,7% |

Desglose por tier:

| Tier | Dominio | Tareas | Base Pass@1 a final | v2 Pass@1 a final |
|---|---|---|---|---|
| A | APIs core de Minecraft 26.2 (javac) | 25 | 72,0% a 96,0% | 92,0% a 96,0% |
| B | Descubrimiento con mcdev-mcp descompilado (javac) | 35 | 60,0% a 91,4% | 62,9% a 100,0% (35/35) |
| C | Migracion legacy 1.20/1.21 a 26.2 (javac) | 15 | 80,0% a 93,3% | 86,7% a 100,0% (15/15) |
| D | Arquitectura e HUD de ImagineMoreFun (javac/QA) | 15 | 100,0% a 100,0% | 93,3% a 100,0% (15/15) |
| E | Inspeccion en vivo con DebugBridge y Groovy 5 | 15 | 60,0% a 80,0% | 60,0% a 86,7% (13/15) |
| F | Integracion de ImagineFunUtils y Monkeycraft API | 15 | 80,0% a 93,3% | 86,7% a 100,0% (15/15) |

## Requisitos de hardware

- El adaptador ocupa 0,2 GB en disco; el modelo base Qwen4-35B-A3B requiere VRAM muy superior, no disponible en la informacion proporcionada.
- El entrenamiento se realizo en una NVIDIA H200 NVL de 140 GB, lo que da una idea del orden de magnitud de memoria necesaria para trabajar con el modelo base en BF16.
- El benchmark se ejecuto con cuantizacion Sushi-STQ-4bpw del modelo base, lo que sugiere que la inferencia practica requiere tecnicas de cuantizacion agresivas.
- No se dispone de datos sobre si el modelo base cabe en GPU de consumo (RTX 4090, etc.) ni sobre modelos concretos recomendados para inferencia.
- Opciones de despliegue: el adaptador se carga con transformers + peft; no se documentan opciones para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. El modelo base Qwen4-35B-A3B sirve como referencia interna (los deltas de la tabla de benchmarks), pero no se aportan resultados de otros adaptadores o modelos especializados en desarrollo de mods de Minecraft con los que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El adaptador esta anclado a Minecraft 26.2, Java 25, Fabric Loader 0.19.3+, Fabric API 0.158+ y mappings oficiales de Mojang; no es un asistente generalista y su rendimiento fuera de ese objetivo no esta garantizado.
- Depende del harness MCP de IMF Studio: los esquemas de herramientas de mcdev-mcp, imf-tools y DebugBridge son parte del entrenamiento, por lo que cambios en esos esquemas pueden degradar el comportamiento.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- Riesgo de alucinacion fuera del dominio entrenado; el propio autor documenta alucinaciones del modelo base en APIs y pasos de herramienta, que el DPO intenta corregir pero no elimina.
- El Tier E (inspeccion en vivo con DebugBridge y Groovy 5) es el de menor rendimiento final (86,7%), lo que indica mayor fragilidad en tareas de ejecucion en vivo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene sus propias condiciones que deben verificarse por separado.
- El adaptador congela el embedding PLE, los expertos enrutados, la torre de vision y la cabeza MTP, por lo que no mejora capacidades de vision ni de generacion multimodal.
- El modelo base es un MoE de 35.000 millones de parametros, lo que implica requisitos de memoria elevados para produccion.
- No se han publicado datos de sesgos, latencia ni throughput en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/weikengchen/Qwen4-35B-A3B-IMF-MC26.2-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de post-entrenamiento: https://huggingface.co/datasets/weikengchen/IMF-MC26.2-Agent-PostTrain
- ImagineMoreFun: https://github.com/use-ai-for-mc/imagine-more-fun
- MonkeyCraft: https://github.com/use-ai-for-mc/monkeycraft
- ImagineFunUtils: https://modrinth.com/mod/imaginefunutils
