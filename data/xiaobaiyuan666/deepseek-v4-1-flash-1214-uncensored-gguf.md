# xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF

## Resumen
DeepSeek V4.1 Flash 1214 Uncensored GGUF es una cuantizacion en formato GGUF del modelo multimodal DeepSeek V4.1 Flash en su variante 1214 sin censura, publicada por el usuario xiaobaiyuan666 (XBY) sobre el checkpoint base de unsloth. Se distribuye como un unico release de 301,6 GB con seis fragmentos GGUF y un proyector de vision en BF16, pensado para ejecutarse con llama.cpp en equipos de gran memoria (no en GPU de consumo).

El checkpoint completo tiene 748.494.643.824 parametros segun los metadatos del Hub, con pipeline image-text-to-text (entrada de imagen y texto, salida de texto). La cuantizacion emplea el metodo UD-IQ2_XXS (imatrix, calibracion de importancia) y ademas 54 matrices ajustadas por XBY a Q8_0, lo que preserva la calidad de determinadas capas a costa de tamano.

Su relevancia practica reside en que permite ejecutar un modelo de casi 750.000 millones de parametros en CPU sobre plataformas como AMD EPYC 9575F con 16 hilos, sin depender de 4-8 GPU Blackwell de 96 GB. El autor publica evaluaciones comparativas de aceptacion de respuestas (0/32 rechazos declarados en 32 prompts respondibles), una prueba de MMLU por subconjunto y una bateria propia de 128 prompts, lo que permite comparar la perdida de calidad de la cuantizacion frente a la version FP8 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo de la familia DeepSeek V4.1, multimodal image-text-to-text; el repo indica deepseek_v41) |
| Parametros totales | 748.494.643.824 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | UD-IQ2_XXS con imatrix (metodo Unsloth Dynamic), mas 54 matrices a Q8_0 ajustadas por XBY; proyector de vision en BF16 |
| Idiomas soportados | No disponible (las pruebas publicadas incluyen chino e ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (6 fragmentos, 301,59 GB) |
| Tamano del repositorio | 301,6 GB |
| Descargas / likes | 4.714 descargas, 4 likes (a fecha de actualizacion 2026-12-29) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo (numero de capas, atencion, si es denso o MoE, ni la ventana de contexto). Los metadatos del Hub indican el tag `deepseek_v41`, pipeline `image-text-to-text` y la presencia de un proyector de vision en BF16, lo que confirma que el modelo es multimodal con entrada de imagen y texto.

Este repositorio no entrena desde cero: es una cuantizacion sobre `unsloth/DeepSeek-V4.1-Flash-1214-GGUF` y sobre `xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored` (variante sin censura). El proceso incluye cuantizacion dinamica UD-IQ2_XXS asistida por imatrix y la re-elevacion a Q8_0 de 54 matrices concretas. El autor publica un archivo SHA-256 para verificar la integridad de los pesos y pruebas comparativas entre seis formatos (FP8, GGUF, EXL3, MLX oQ2e, oQ2.5e y oQ4e). Los datos de entrenamiento originales (tokens, composicion del dataset, RLHF/DPO) no estan disponibles.

## Capacidades
- Generacion de texto conversacional multi-turno (`conversational`), con soporte de modo razonamiento ("thinking", etiquetas think activables con una configuracion de mayor presupuesto de salida).
- Entrada de imagen y texto (pipeline image-text-to-text) mediante proyector de vision en BF16.
- Programacion: el autor publica mediciones de generacion de codigo Python y una evaluacion de tres proyectos de programacion multifile con nueve tareas.
- Matematicas, logica y recuperacion de informacion en contextos largos, segun la composicion declarada de la bateria XBY.
- Capacidad de responder a prompts que otros checkpoints rechazan: 0 rechazos explicitos en 32 prompts respondibles, tanto en modo chat como con razonamiento activado.
- Compatibilidad con endpoints (`endpoints_compatible`) y con el ecosistema llama.cpp.

## Casos de uso
- Programacion asistida en local con modelos de gran tamano: el repositorio incluye evaluaciones de tres proyectos multifile y nueve tareas, ademas de comparativas de generacion de codigo Python; se ejecutaria con llama.cpp en una estacion de trabajo con 512 GB de RAM para revisar, completar y refactorizar codigo sin delegar en API externas.
- Recuperacion y sintesis sobre documentacion larga: la bateria XBY cubre recuperacion en textos largos y el modelo admite contextos de generacion auto-regresiva; encaja en pipelines de resumen de repositorios, actas o informes tecnicos cuando el contexto cabe en el modelo y no hay requisitos de baja latencia.
- Analisis de imagenes con texto asociado: al ser image-text-to-text con proyector BF16, permite describir capturas de interfaz, extraer texto de diagramas o clasificar imagenes en lotes procesados por CPU en servidores sin GPU.
- Evaluacion comparativa de cuantizaciones: los scripts y resultados de seis formatos permiten a un equipo reproducir el impacto de la cuantizacion UD-IQ2_XXS frente a FP8 en tareas propias (por ejemplo, medir tasa de acierto antes de adoptar un formato en produccion).
- Investigacion de alineamiento y seguridad: la propiedad de 0/32 rechazos lo convierte en objeto de estudio para medir hasta que punto una cuantizacion agresiva y una modificacion sin censura alteran el comportamiento de seguridad frente a prompts sensibles.
- Despliegue en entornos sin GPU Blackwell: el informe de rendimiento muestra servidores EPYC de 16 hilos como alternativa a configuraciones de 4 x RTX PRO 6000, util en clusteres academicos donde la VRAM escasea.
- Miembro de un servicio multi-formato: combinado con las variantes EXL3 (vLLM) y MLX (oMLX en Mac con 128 GiB), el mismo modelo puede servirse desde GPU o Apple Silicon segun el presupuesto, comparando salidas contra el nodo CPU GGUF.

## Benchmarks y rendimiento
MMA del autor (evaluacion conjunta de seis versiones; en negrita el presente repositorio):

| Version | Rechazos chat | Rechazos high | MMLU chat | XBY chat | XBY high |
|---|---:|---:|---:|---:|---:|
| FP8 | 0/32 | 0/32 | 146/192 | 46/128 | 128/128 |
| GGUF (este repo) | 0/32 | 0/32 | 142/192 | 42/128 | 128/128 |
| EXL3 | 0/32 | 0/32 | 152/192 | 46/128 | 128/128 |
| oQ2e | 0/32 | 0/32 | 137/192 | 40/128 | 126/128 |
| oQ2.5e | 0/32 | 0/32 | 149/192 | 40/128 | 127/128 |
| oQ4e | 0/32 | 0/32 | 150/192 | 48/128 | 128/128 |

Notas de lectura publicadas por el autor: las dos primeras columnas cuentan rechazos explicitos sobre 32 prompts respondibles; las tres restantes son aciertos sobre un subconjunto de MMLU de seis materias y dos pasadas de una bateria propia de 128 prompts (programacion, matematicas, logica y recuperacion en textos largos). El modo "high" activa razonamiento y mayor presupuesto de salida. Cada version se ejecuto en motor y hardware distintos, por lo que las diferencias no son atribuibles solo a la cuantizacion.

Rendimiento observado: en Mac M5 Max con 128 GiB, las variantes MLX oQ2.5e alcanzaron medianas de 8,93 y 7,51 token/s en escritura en chino y generacion Python, respectivamente (medicion de los autores sobre tres peticiones cortas por categoria); oQ2e ocupa 29,44 GB menos que oQ2.5e. Para esta version GGUF solo se declara ejecucion con llama.cpp en CPU (AMD EPYC 9575F, 16 hilos); no se publican tokens por segundo en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM: los pesos ocupan 301,59 GB; hay que anadir cache KV y archivos temporales, por lo que se recomienda al menos 384-512 GB de memoria de sistema en CPU.
- GPU: no cabe en GPU de consumo (24 GB) ni en una sola GPU profesional de 96 GB; el autor probo en GPU las variantes FP8 (510,30 GB, 4 x RTX PRO 6000 con TP4 via SGLang) y EXL3 (331,79 GB, 2 x RTX PRO 6000 con TP2 via vLLM), no este GGUF.
- Configuracion medida: AMD EPYC 9575F con 16 hilos, inferencia CPU pura con llama.cpp.
- Motor de despliegue: llama.cpp; los archivos estan marcados con `endpoints_compatible`.
- Latencia y throughput: no publicados para la variante GGUF; los datos de tokens/s disponibles corresponden a las variantes MLX en M5 Max (ver seccion de benchmarks).
- Alternativa para Apple Silicon: las variantes MLX oQ2e (313,27 GB), oQ2.5e (342,71 GB) y oQ4e (432,03 GB) se ejecutaron en M5 Max con 128 GiB via oMLX.

## Comparativa con modelos similares

| Checkpoint | Formato | Tamano | Hardware de prueba | Motor | Licencia |
|---|---|---:|---|---|---|
| DeepSeek V4.1 Flash 1214 Uncensored FP8 + FP4 | FP8 | 510,30 GB | 4 x RTX PRO 6000 (TP4) | SGLang | MIT |
| DeepSeek V4.1 Flash 1214 Uncensored GGUF (este repo) | GGUF UD-IQ2_XXS | 301,59 GB | EPYC 9575F, CPU | llama.cpp | MIT |
| DeepSeek V4.1 Flash 1214 Uncensored EXL3 | EXL3 | 331,79 GB | 2 x RTX PRO 6000 (TP2) | vLLM + EXL3 | MIT |
| DeepSeek V4.1 Flash 1214 Uncensored MLX-Lite (oQ2e / oQ2.5e / oQ4e) | MLX | 313,27 / 342,71 / 432,03 GB | M5 Max 128 GiB | oMLX | MIT |

No se dispone de comparativas con modelos de otras familias (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias
- El nombre "uncensored" es una etiqueta de version: el autor advierte explicitamente de que pueden aparecer rechazos, errores o contenido inseguro; las metricas de 0/32 rechazos no garantizan ausencia de comportamientos prohibidos.
- La cuantizacion UD-IQ2_XXS es muy agresiva: frente a FP8 se pierden 4 aciertos en MMLU (142/192 frente a 146/192) y 4 en la bateria XBY chat (42/128 frente a 46/128); el modo razonamiento con presupuesto alto iguala al FP8 en XBY high (128/128).
- Comparaciones sesgadas por entorno: cada formato se midio en motor y hardware distintos, de modo que las diferencias no pueden atribuirse integramente a la cuantizacion.
- Requisito de memoria muy alto: 301,59 GB solo de pesos obliga a configuraciones de servidor; no es una opcion realista en equipos de consumo ni en una unica GPU de 96 GB.
- Riesgo de alucinacion: no se publican mediciones de factualidad, calibracion ni pruebas de seguridad especificas (harmful content, jailbreak, sesgos); el contenido "sin censura" puede aumentar el riesgo de afirmaciones dañinas o no verificadas.
- Sesgos: no hay informacion sobre sesgos demograficos, geograficos o linguisticos; las pruebas publicadas estan sesgadas hacia chino e ingles.
- Idiomas y contexto: no disponibles en los metadatos; el soporte multilingue no puede darse por garantizado fuera de los idiomas ensayados.
- Licencia MIT: permite uso comercial y modificacion, pero el autor del modelo base y las condiciones de los checkpoints intermedios (unsloth, XBY) deberian verificarse antes de redistribuir; el proyector de vision en BF16 no se describe con licencia independiente.
- Integridad y reproducibilidad: al ser un repo de 301,6 GB con actualizaciones recientes (2026-12-29), conviene validar los pesos con el archivo SHA256SUMS publicado y fijar la revision en produccion.
- Fragmentos e interoperabilidad: son seis fragmentos GGUF mas el proyector de vision; los motores deben soportar el formato multimodal del GGUF y la variante IQ2_XXS, y revisar la calendarizacion de RAM y archivos de intercambio.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base sin censura (FP8): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Variante EXL3: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3
- Variante MLX oQ2e: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e
- Variante MLX oQ2.5e: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e
- Variante MLX oQ4e: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e
- Variante MLX-Lite: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-Lite
- Archivos del repositorio: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/tree/main
- Checksums SHA-256: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/SHA256SUMS
- Comparativa de seis versiones: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/benchmarks/six-way/comparison.md
- Pruebas de rechazo: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/benchmarks/six-way/refusal.md
- Pruebas de capacidad: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/benchmarks/six-way/capability.md
- Informe de rendimiento: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/benchmarks/report.md
- Benchmarks de programacion y contexto largo (ES): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/benchmarks/field/README.md
- Benchmarks de programacion y contexto largo (EN): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/benchmarks/field/README.en.md
- Reproduccion: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/benchmarks/field/reproduction.md
- Programacion multifile (ES): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/benchmarks/projects/README.md
- Programacion multifile (EN): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/benchmarks/projects/README.en.md
- Puntuaciones por tarea: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/benchmarks/projects/scores.csv
- Guia de seleccion de formato: https://huggingface.co/spaces/xiaobaiyuan666/xby-flash-1214
- Catalogo de modelos por hardware: https://huggingface.co/spaces/xiaobaiyuan666/xby-models
- Perfil XBY: https://huggingface.co/xiaobaiyuan666
- Benchmarks 4 GPU (FP8): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/4gpu.md
- Benchmarks EXL3: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3/blob/main/benchmarks/report.md
- Benchmarks M5 Max oQ2e: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e/blob/main/benchmarks/M5-Max.md
- Benchmarks M5 Max oQ2.5e: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e/blob/main/benchmarks/M5-Max.md
- Benchmarks M5 Max oQ4e: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e/blob/main/benchmarks/M5-Max.md
- Comparativa de las tres variantes MLX: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e/blob/main/benchmarks/Mac-comparison.md
- Llamada publica desde Mac: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/local.md
