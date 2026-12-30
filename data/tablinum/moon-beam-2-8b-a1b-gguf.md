# tablinum/Moon-Beam-2-8B-A1B-GGUF

## Resumen
Moon-Beam 2 · 8B-A1B es un modelo de lenguaje de tipo MoE (mixture of experts) con arquitectura "looped" (reciclado de bloques), desarrollado por tablinum y publicado en Hugging Face. El modelo completo tiene 7.895.760.800 parámetros, con alrededor de 1.000 millones activos por token (de ahí la denominación A1B), lo que reduce el coste computacional por paso de decodificación frente a un modelo denso de 8B. La ventana de contexto soportada llega hasta 3 millones de tokens (3M), extendida mediante YaRN.

Esta ficha corresponde a la versión GGUF cuantizada del modelo base tablinum/Moon-Beam-2-8B-A1B, lista para ejecutarse en llama.cpp y en el runtime terrabeam del mismo autor. La propuesta principal no es solo el modelo, sino la combinación con un "session ledger" que mejora la recuperación de información en conversaciones larguísimas: según la model card, sobre el conjunto Staircase (100 tareas entre 8K y 3M tokens) el modelo en solitario resuelve 8/100 tareas y 77/100 cuando el ledger está activo.

Es relevante ahora porque propone una vía alternativa para el manejo de contexto extremo (3M tokens) en un modelo de 8B, con licencia MIT y distribución en GGUF, lo que facilita pruebas locales y despliegues propios sin depender de APIs cerradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bloques "looped" (reciclado) |
| Parametros totales | 7.895.760.800 (aproximadamente 8B) |
| Parametros activos | Aproximadamente 1B (A1B) |
| Longitud de contexto | Hasta 3M tokens (3.000.000); YaRN almacenado en el archivo |
| Tipos de cuantizacion | GGUF (perfiles estándar como Q4_K_M y variantes LOOP de dos pasadas; catálogo completo en el repositorio) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base tablinum/Moon-Beam-2-8B-A1B) |

## Arquitectura y entrenamiento
Moon-Beam 2 emplea una arquitectura MoE con reciclado de bloques ("looped"): los mismos bloques de transformador se aplican más de una vez, lo que permite escalar profundidad efectiva sin aumentar el número total de parámetros almacenados. Con aproximadamente 1B de parámetros activos por token sobre 7,9B totales, el coste de inferencia por paso es comparable a un modelo de 1B denso, mientras que la capacidad del modelo completo se acerca a un 8B.

El contexto se extiende hasta 3M tokens mediante YaRN, con los parámetros de escalado embebidos en el propio archivo GGUF, de modo que el usuario no necesita configurar nada. Existen dos variantes de distribución: archivos "single-pass" (ejecutables con llama.cpp estándar) y archivos "-LOOP" de dos pasadas, que requieren el build mbloop-b2 de llama.cpp. La model card no detalla datos de entrenamiento (número de tokens, composición del dataset, si hubo RLHF o DPO), por lo que estos datos no están disponibles.

Una innovación destacada es el "session ledger" implementado en el harness (runtime terrabeam): cuando las peticiones superan 8.192 caracteres, el ledger mantiene un registro estructurado de la conversación que ayuda al modelo a localizar pasajes relevantes. Según la model card, con el pasaje correcto aportado directamente el modelo resuelve 99/100 tareas de Staircase, lo que sugiere que el cuello de botella está en la recuperación, no en la lectoescritura.

## Capacidades
- Generación de texto conversacional en inglés, con modo de razonamiento (thinking) activado.
- Razonamiento en problemas extensos: la model card recomienda reservar al menos 32K tokens de salida para problemas difíciles.
- Recuperación de información en contextos extremadamente largos (hasta 3M tokens) con soporte de YaRN.
- Funcionamiento sin el ledger (single-pass) o con el ledger (terrabeam) sobre las mismas conversaciones.
- Compatibilidad con API de estilo OpenAI servida por terrabeam en `http://127.0.0.1:8080/v1`, lo que facilita la integración con aplicaciones cliente.
- Compatible con llama.cpp (archivos single-pass) y con el build mbloop-b2 (archivos dos pasadas).
- Soporte de muestreo recomendado: temperatura 1,0, top-p 0,95 y top-k 20 (desaconseja decodificación greedy o bajan temperatura por riesgo de bucles de repetición).
- Capacidad "self-check" / RalphLoop y swarm mencionada en la model card solo como característica de la familia Preview Moon-Beam 1.5; no se distribuye en esta versión.

## Casos de uso
- Análisis de hilos extensos de atención al cliente: empresas que gestionan conversaciones de miles de mensajes y necesitan responder "¿cuál es el presupuesto actual?" citando el mensaje exacto, aprovechando el ledger (activado en peticiones de 8.192 caracteres o más) y la ventana de 3M tokens.
- Auditoría de documentos largos en un entorno cerrado: contratos, informes o transcripciones de decenas de miles de palabras en los que se pregunta por un dato puntual; el contexto de 3M tokens permite pasar documentos completos y consultar su contenido sin trocear.
- Sistemas de memoria de chatbots de larga duración: productos en los que el historial de usuario crece durante meses y el modelo debe recordar cambios, decisiones o preferencias a lo largo del tiempo.
- Pruebas de investigación sobre gestión de contexto en LLMs: el modelo sirve como base para experimentar con harnesses de memoria porque la model card expone los resultados de Staircase y ofrece un benchmark público (tablinum/staircase).
- Despliegues locales en Mac con Apple silicon o Linux con GPU consumer: gracias a los archivos GGUF (por ejemplo Q4_K_M) y a la integración con terrabeam, es viable ejecutarlo en portátiles o estaciones de trabajo con presupuesto limitado de VRAM.
- Integración en pipelines con API OpenAI: al servirse en `http://127.0.0.1:8080/v1`, cualquier aplicación que use el formato OpenAI puede apuntar al servidor de terrabeam sin cambios en el cliente.
- Evaluación comparativa de MoE y arquitecturas looped: útil como caso de estudio para investigadores que quieren medir la eficiencia de un modelo MoE de 8B con 1B activos en cargas de contexto largo.

## Benchmarks y rendimiento
La información proporcionada incluye únicamente resultados del conjunto Staircase (100 tareas con longitudes entre 8K y 3M tokens), no resultados estándar tipo MMLU, HumanEval o GSM8K.

| Evaluación | Sin ledger | Con ledger |
|---|---|---|
| Staircase (100 tareas, 8K–3M tokens) | 8/100 | 77/100 |
| Staircase con pasaje correcto dado directamente | – | 99/100 |

Desglose por tramo de longitud con el ledger activo (de 8K a 3M): 9, 10, 8, 10, 6, 9, 9, 6, 5 y 5 tareas resueltas sobre 10 por tramo. Sin el ledger, desglose correspondiente: 2, 2, 1, 0, 1, 0, 0, 0, 1 y 1.

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware
- VRAM estimada para inferencia: no hay cifras publicadas en la información disponible; como orientación, un modelo de 7,9B en Q4_K_M ocupa aproximadamente 5 GB en disco, más la caché KV.
- La model card no indica cifras concretas de VRAM ni de GPUs recomendadas.
- La tarjeta de modelo menciona una biblioteca de referencia adicional de 6,6 GB descargada en la primera ejecución (se puede omitir con `--no-engram`).
- Compatible con Apple silicon (Linux o macOS) mediante el instalador de terrabeam.
- En Windows: los archivos de dos pasadas no se pueden ejecutar nativamente todavía (falta paquete llama.cpp); se recomienda WSL 2 o bien usar un archivo single-pass con llama.cpp b13002.
- Opciones de despliegue: terrabeam (instalación con un script `curl | sh` o PowerShell), llama.cpp (build b13002 para single-pass, build mbloop-b2 para archivos -LOOP), y servidor compatible con la API de OpenAI en `http://127.0.0.1:8080/v1`.
- Ajustes sugeridos para llama.cpp: `-c 1048576 -ctk q8_0 -ctv q8_0 -fa on -np 1 --temp 1.0 --top-p 0.95 --top-k 20`.
- Latencia y throughput: no disponibles.
- Riesgo de bucles de repetición con decodificación greedy o baja temperatura en razonamientos largos: usar los ajustes de muestreo recomendados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento relevante | Disponibilidad |
|---|---|---|---|---|---|
| Moon-Beam 2 (8B-A1B) | ~8B totales / ~1B activos | hasta 3M tokens | MIT | 77/100 en Staircase con ledger; 8/100 sin ledger | GGUF en Hugging Face; safetensors en el modelo base |
| Moon-Beam 1.5 (8B-A1B, Preview) | ~8B / ~1B (según model card) | no disponible | no disponible | model card señala razonamiento de una sola pasada, swarm y RalphLoop con 31% menos thinking | GGUF en Hugging Face (actualización más reciente de la familia) |
| Ling-3.0-tiny | no disponible | no disponible | no disponible | referencia citada para ajustes de muestreo recomendados | Hugging Face (inclusionAI) |

La comparativa es limitada porque no se dispone de datos públicos comparables de benchmarks estándar para Moon-Beam 2. No se han identificado en la información proporcionada otros modelos de 8B-A1B con contexto de 3M tokens y licencia MIT.

## Limitaciones y advertencias
- Idiomas: la model card solo declara inglés; no hay evidencia de calidad multilingüe.
- Riesgo de alucinación: no se han publicado estudios de fiabilidad ni benchmarks de veracidad; en tareas de recuperación sobre contextos largos el modelo en solitario solo resuelve 8/100 tareas de Staircase, por lo que sin el ledger la utilidad práctica en contexto extremo es baja.
- El ledger solo se activa en peticiones de 8.192 caracteres o más; con hilos cortos no aporta nada.
- Dependencia del mapa "LOOP" de llama.cpp (build mbloop-b2) para los archivos de dos pasadas; sin ese build, hay que usar archivos single-pass.
- En Windows no hay soporte nativo para archivos de dos pasadas; hay que recurrir a WSL 2 o a single-pass.
- Advertencia explícita contra decodificación greedy o temperatura baja: pueden provocar bucles de repetición en razonamientos largos.
- Licencia MIT: permisiva para uso comercial y modificación, con la obligación de mantener el aviso de copyright y la licencia; no se han identificado restricciones adicionales en la información disponible.
- La versión estable de la familia señalada por el propio autor es Moon-Beam 1.5 (Preview), que recorta el pensamiento en un 31% y repara los GGUFs de 1 bit de Lite-Beam v3; conviene evaluar si Moon-Beam 2 es la versión adecuada para producción.
- No hay información sobre sesgos ni sobre datos de entrenamiento (composición, filtrado, posibles contaminaciones).
- Los cuantizados de 1 bit (Lite-Beam) presentan problemas que la tarjeta del autor señala como corregidos en la versión 1.5 v3; no usar cuantizados de 1 bit sin verificar.

## Enlaces
- Repositorio GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Modelo base (pesos completos): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Version 1.5 (Preview, GGUF): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-GGUF
- Formato y variantes del 1.5: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B#available-formats
- Paper: https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html
- Dataset Staircase: https://huggingface.co/datasets/tablinum/staircase
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Documentación de harnesses: https://github.com/chadstthomas-svg/terrabeam/blob/master/docs/harnesses.md
- Build mbloop-b2 de llama.cpp: https://github.com/chadstthomas-svg/llama.cpp/releases/tag/mbloop-b2
- llama.cpp b13002: https://github.com/ggml-org/llama.cpp/releases/tag/b13002
- Ling-3.0-tiny (referencia de ajustes de muestreo): https://huggingface.co/inclusionAI/Ling-3.0-tiny
