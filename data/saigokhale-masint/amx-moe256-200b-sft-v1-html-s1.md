# saigokhale-masint/amx-moe256-200b-sft-v1-html-s1

## Resumen

`amx-moe256-200b-sft-v1-html-s1` es un checkpoint de investigación publicado por el usuario `saigokhale-masint` sobre el modelo base `karipulli/amx-moe256-200b-sft-v1`. Se trata de un ajuste fino (SFT) orientado a la generación de páginas HTML/CSS a partir de descripciones estructuradas, entrenado con datos derivados de WebSight v0.1. El modelo emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 480 millones de parámetros totales y unos 20 millones activos por token, combinada con un esquema de difusión por bloques (block diffusion) que emite bloques de 64 tokens en 8 pasadas de denoising.

El interés principal del checkpoint es metodológico: demuestra que un modelo pequeño puede aprender a producir respuestas con la forma correcta (bloques HTML bien delimitados) partiendo de un base que no lo hacía en absoluto (0/20 respuestas en bloque HTML antes del ajuste frente a 20/20 después). Sin embargo, el propio autor advierte de que el HTML generado es sintácticamente incorrecto: ninguno de los 20 casos evaluados pasa una validación con html5lib. Es, por tanto, un punto de partida para investigación sobre difusión de bloques aplicada a código y HTML, no un generador utilizable en producción.

El modelo se distribuye en formato safetensors (exportación de ScalarXLM) junto con un pack binario para el motor AMX, y hereda la licencia del modelo base, que es de tipo "other" sin mayor especificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con block diffusion; 6 capas (3 de atención lineal, 3 de ventana deslizante), d_model 320 |
| Parametros totales | Aproximadamente 480M |
| Parametros activos | Aproximadamente 20M por token |
| Longitud de contexto | No disponible de forma explícita; el entrenamiento usa bloques de 64 tokens y la evaluación genera hasta 640 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los datos de entrenamiento son HTML/CSS y filas de chat en inglés) |
| Licencia | other (hereda la del modelo base) |
| Formato de pesos | safetensors (exportación ScalarXLM) y pack binario AMX (`packB.bin`, `packB.idx`) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base, sin cambios: una mezcla de expertos con 256 expertos más 2 compartidos distribuidos en 3 capas, seleccionando 4 expertos por cada bloque de 64 tokens. El modelo tiene 6 capas en total, 3 de atención lineal y 3 de ventana deslizante, con una dimensión de modelo de 320 y un vocabulario de 16.000 tokens. La innovación clave es el esquema de block diffusion: el modelo no genera token a token, sino que escribe bloques de 64 tokens en 8 pasadas de denoising, con una tasa de máscara uniforme entre 0,125 y 1 durante el entrenamiento y pérdida calculada únicamente sobre los tokens enmascarados del asistente.

El ajuste fino se realizó sobre 10.221 filas de chat (6,67 millones de tokens) barajadas: 10.000 filas HTML construidas mediante código a partir de WebSight v0.1 (revisión b11f8172, licencia CC-BY-4.0), filtrando páginas de entre 150 y 600 tokens sin scripts y que superasen una comprobación estática. Las filas son de dos tipos: "outline → page" (un esquema con título, secciones, encabezados y enlaces como entrada, la página como respuesta) y "fill the gap" (se elimina un elemento como nav, section, list o form y se pide reconstruirlo). Además se incluyeron 221 filas de los datos de entrenamiento sft-v1 del modelo base (20% de los tokens) para limitar el olvido. El entrenamiento usó AdamW en bf16, learning rate 1e-4 con decaimiento coseno, 13 pasos de warmup, 271 pasos totales (una pasada sobre los datos), batch de 1 × 2 × 12.288 tokens, clip de gradiente 2, sin weight decay, y se ejecutó en 1 GPU en aproximadamente 1 minuto.

## Capacidades

- Generación de HTML/CSS a partir de esquemas estructurados (outline → page) y reconstrucción de elementos HTML a partir de contexto (fill the gap).
- Formato de salida consistente: el modelo produce respuestas dentro de un bloque de código HTML en el 100% de los casos evaluados (20/20), frente al 0% del modelo base.
- Generación por bloques mediante difusión: emite bloques de 64 tokens con 8 pasadas de denoising, lo que permite explorar decodificación paralela.
- No se ha documentado soporte de tool calling, function calling, capacidades de agente ni razonamiento multi-paso.
- No se ha documentado capacidad multilingüe más allá del inglés implícito en los datos de entrenamiento.
- No se ha documentado capacidad de visión, audio, thinking mode ni ninguna otra modalidad.

## Casos de uso

- Investigación sobre block diffusion en generación de código: el checkpoint sirve como referencia experimental para estudiar por qué un modelo de difusión por bloques de este tamaño produce respuestas con forma correcta pero sintaxis incorrecta, y para comparar con decodificación autoregresiva token a token.
- Base para futuras iteraciones de SFT sobre HTML: el modelo ya produce bloques HTML bien delimitados (20/20 en la evaluación), lo que lo convierte en un punto de partida razonable para un segundo stage de ajuste con datos más amplios o con objetivos de pérdida que penalicen errores sintácticos.
- Estudio de olvido catastrófico en ajustes finos pequeños: los datos incluyen un 20% de filas del dominio original para limitar el olvido, y las métricas de validación de sft-v1 (2,050 en base frente a 2,126 en este modelo) permiten medir el compromiso entre la nueva tarea y la retención.
- Evaluación de motores de inferencia AMX: el repo incluye el pack binario `packB.bin` y `packB.idx` para el servidor de estudiantes de AMX, útil para probar el pipeline de exportación `export_b0file.py` y la ruta de ejecución del motor.
- Referencia para pipelines de filtrado de datasets HTML: la construcción de las 10.000 filas (filtrado por longitud 150-600 tokens, ausencia de scripts y validación estática) documenta un procedimiento reproducible de curación de datos a partir de WebSight.
- Docencia y divulgación sobre arquitecturas MoE con difusión por bloques: el tamaño reducido (480M parámetros totales, 20M activos) permite ejecutar y analizar el modelo en hardware modesto, lo que facilita demostraciones didácticas del mecanismo de enrutamiento de expertos y del proceso de denoising.

## Benchmarks y rendimiento

Los únicos datos publicados son pérdidas de validación de block diffusion con máscaras fijas (comparables solo con otros modelos de block diffusion) y una comprobación de generación sobre 20 prompts retenidos con límite de 640 tokens.

| Metrica | base (sft-v1) | tras 1k filas (sin mezcla) | este modelo |
|---|---|---|---|
| Perdida HTML val (100 filas retenidas) | 3,970 | 2,250 | 1,890 |
| Perdida sft-v1 val (134 filas) | 2,050 | 2,166 | 2,126 |

| Comprobacion de generacion (20 prompts, cap 640 tokens) | base | este modelo, temperatura 0,7 | este modelo, greedy |
|---|---|---|---|
| Respuesta dentro de bloque HTML | 0/20 | 20/20 | 20/20 |
| Bloque cerrado | 0 | 17 | 17 |
| Parsea sin errores html5lib | 0 | 0 | 0 |
| Longitud mediana de respuesta (tokens) | 640 (en el cap) | 255 | 250 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con aproximadamente 480M parámetros totales, en bf16 el peso ronda 1 GB; el repo ocupa 2,4 GB e incluye safetensors, pack binario AMX y ficheros auxiliares.
- GPU recomendadas: no disponible. El entrenamiento se realizó en 1 GPU con un minuto de cómputo, lo que sugiere que el modelo cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, por tamaño (480M parámetros totales, 20M activos por token), aunque no se especifican modelos concretos.
- Opciones de despliegue: exportación ScalarXLM (safetensors + config.yaml + tokenizer.json) y pack binario para el motor AMX (`packB.bin`, `packB.idx`) usado por el servidor de estudiantes de AMX. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de información sobre modelos comparables en la documentación proporcionada. La única comparación disponible es con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Perdida HTML val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `karipulli/amx-moe256-200b-sft-v1` (base) | ~480M totales, ~20M activos | No disponible | 3,970 | No disponible | Hugging Face |
| `amx-moe256-200b-sft-v1-html-s1` (este) | ~480M totales, ~20M activos | No disponible | 1,890 | other (hereda del base) | Hugging Face |

## Limitaciones y advertencias

- El HTML generado es sintácticamente incorrecto: 0 de 20 respuestas parsean sin errores con html5lib. El autor lo describe explícitamente como un checkpoint de investigación y no como un generador de HTML utilizable.
- Se observan tokens duplicados en la salida, por ejemplo `margin: margin: 0;` o `</li></li></li>`, lo que refleja una limitación conocida de la difusión por bloques a este tamaño frente a la decodificación token a token.
- El bloque HTML no siempre se cierra: 17 de 20 respuestas cierran el bloque, tanto a temperatura 0,7 como en modo greedy.
- La pérdida de validación del dominio original (sft-v1) empeora ligeramente respecto al base (2,050 → 2,126), lo que indica cierto olvido pese a la mezcla del 20% de datos originales.
- El modelo está entrenado únicamente con datos HTML/CSS en inglés derivados de WebSight; no hay información sobre soporte multilingüe ni sobre otros dominios.
- La licencia es "other" y hereda la del modelo base, sin que se detallen las condiciones de uso comercial; los datos HTML derivan de WebSight, con licencia CC-BY-4.0 (HuggingFaceM4), lo que implica obligaciones de atribución.
- El pack binario AMX debe generarse con `export_b0file.py` (que conserva la estadística de enrutamiento del bloque 0 de `block0.safetensors`) y no con el `m2r_export.py` estándar; reconstruirlo con la herramienta por defecto puede producir un pack incorrecto.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación indicada es 2026-12-15; se trata de un artefacto de investigación sin validación comunitaria.
- No se han publicado datos sobre sesgos, alucinación, latencia ni comportamiento fuera del dominio HTML.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saigokhale-masint/amx-moe256-200b-sft-v1-html-s1
- Modelo base: https://huggingface.co/karipulli/amx-moe256-200b-sft-v1
- Dataset WebSight v0.1: https://huggingface.co/datasets/HuggingFaceM4/WebSight
