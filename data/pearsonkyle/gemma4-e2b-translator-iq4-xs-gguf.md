# pearsonkyle/gemma4-e2b-translator-iq4-xs-gguf

## Resumen

Gemma 4 E2B Translator IQ4_XS (preview v2) es una cuantizacion GGUF del modelo google/gemma-4-E2B-it, publicada por el usuario pearsonkyle el 17 de diciembre de 2026 y actualizada el 24 de diciembre del mismo ano. El paquete incluye un decodificador de texto y un proyector multimodal (imagen y audio) cuantizados con la tecnica IQ4_XS de llama.cpp, calibrados con una matriz de importancia bilingue (128 x 1024 tokens). El objetivo es habilitar un asistente conversacional ("Mo") orientado al aprendizaje de chino mandarin y cantonés, con soporte de tool calling y MCP.

La cuantizacion reduce el peso total descargable a 3.000 MB aproximadamente (2.642 MB decodificador + 357 MB proyector), lo que permite ejecutar un modelo multimodal de 4.647.450.147 parametros en navegador o en GPUs de consumo. Es relevante ahora porque demuestra un caso real de adaptacion supervisada y de preferencias sobre un modelo base instruct, combinada con cuantizacion agresiva y despliegue offline en web.

El modelo se distribuye bajo licencia Apache 2.0, admite ingles y chino (mandarin y cantonés), y esta etiquetado como base para aplicaciones de traduccion y tool use. El propio autor lo califica como preview: la calibracion completa de 32K sobre aproximadamente 20,4 millones de tokens revisados queda pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador Gemma 4 E2B IT) con proyector multimodal para imagen y audio |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configurado con `-c 32768`; la app soporta selecciones de 4K, 8K y 32K) |
| Tipos de cuantizacion | IQ4_XS en el decodificador, con tensores tardios de atencion en Q6_K; proyector en IQ4_XS (vision) y Q5_K (audio); formato unico publicado |
| Idiomas soportados | Ingles (en) y chino (zh), incluyendo mandarin y cantonés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con carpeta de proyecto y metadatos de quantizacion |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it y ha sido adaptado mediante aprendizaje supervisado y ajuste por preferencias para el asistente "Mo". El checkpoint fusionado conserva 16 actualizaciones de preferencias en la fase final y utiliza la matriz de importancia del piloto bilingüe original (128 x 1024 tokens) para la calibracion IQ4_XS. El decodificador mantiene ciertos tensores de atencion en Q6_K para preservar calidad en las capas mas profundas, mientras que el proyector (sin cambios respecto al original) usa IQ4_XS para vision y Q5_K para audio. La calibracion completa con ventana de 32K, sobre aproximadamente 20,4 millones de tokens revisados, esta pendiente.

El despliegue recomendado es mediante `llama-server` con `--mmproj` para cargar el proyector y `--jinja` para aplicar plantillas de conversacion. La aplicacion asociada implementa un harness de conversacion que retiene hasta 24K tokens de historial, limitado por el contexto seleccionado y el espacio reservado para respuesta, ademas de mecanismos de compactacion y de control de dispatch de herramientas. Otros clientes de inferencia deben implementar su propia gestion de historial y permisos de escritura.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, mandarin y cantonés.
- Traduccion en ambas direcciones con especial atencion a frases cotidianas.
- Tool calling y function calling mediante MCP, incluida la solicitud de confirmacion antes de guardar material de estudio.
- Razonamiento de varios pasos dentro de flujos de aplicacion (dicionario, guardado de lecciones y tareas de estudio).
- Entrada multimodal de imagen (via proyector IQ4_XS) y de audio (via proyector Q5_K), aunque la reproduccion de voz se delega a un sistema separado.
- Manejo de contexto largo con recuperacion de hechos solicitados en tamanos de historial de 16K, 20K y 24K.
- Capacidad declarada de ejecucion offline en navegador Chromium con el mismo decodificador y proyector, con red deshabilitada durante la inferencia.

## Casos de uso

- Practica conversacional de mandarin y cantonés: el modelo gestiona dialogos multi-turno con seleccion de contexto de 4K a 32K y cambio de idioma, adecuado para sesiones de estudio guiadas en aplicaciones web o de escritorio.
- Traduccion cotidiana asistida: traducciones cortas en ambas direcciones, utiles en interfaces de estudio que requieren baja latencia y ejecucion local, aunque el autor advierte de que necesitan verificacion por un hablante o docente.
- Asistente con herramientas MCP en aplicacion de estudio: el modelo invoca utilidades del diccionario, crea lecciones interactivas y pide confirmacion antes de guardar material, aprovechando sus 16K a 24K tokens de historial practico.
- Aplicacion offline en navegador: con el decodificador y el proyector descargados (3.000 MB en total), la app funciona en Chromium sin red para texto, traduccion corta y reconocimiento de imagen, lo que resulta util en entornos con conectividad limitada.
- Generacion de ejercicios interactivos y cuestionarios de vocabulario: el modelo produce paginas de leccion y juegos sencillos cuyos botones funcionan offline, segun las evaluaciones del autor.
- Reconocimiento de imagenes de apoyo didactico: el proyector de vision permite describir o interpretar imagenes dentro de lecciones ilustradas y clips con subtitulos interactivos.
- Prototipado de agentes con permisos controlados: el harness de la aplicacion incorpora guardas de dispatch y control de escritura que sirven de referencia para construir flujos de agente con llamadas a herramientas.

## Benchmarks y rendimiento

Evaluacion del autor sobre revision fijada de la aplicacion (b1bb8f7), con datos sinteticos de estudio y comparacion frente al modelo base (Stock) y Preview v2 (esta cuantizacion):

| Comprobacion | Stock | Preview v2 |
|---|---:|---:|
| Traduccion corta reservada, aceptadas | 67/120 | 73/120 |
| Turnos de conversacion con cambio de idioma | 18/24 | 20/24 |
| Flujos de guardado web, diccionario y estudio | 12/12 | 12/12 |
| Casos adicionales de finalizacion de herramientas | 7/8 | 7/8 |
| Hechos de contexto y conteo de escrituras | 11/11 | 11/11 |
| Respuestas de contexto estrictamente fundamentadas | 7/11 | 8/11 |
| Sondas en bruto de 32K sin cache | 3/6 | 4/6 |
| Texto, traduccion, imagen y audio offline en navegador | 3/4 | 3/4 |

Resultados adicionales de Loop Bench: mandarin 8→9, cantonés 6→7 e ingles 7→6. No se observaron bucles infinitos clasificados; un caso de escritura rechazada en cantonés reintento la escritura y un caso de rastreador duplicado en ingles regresiono. En las pruebas offline, ambos modelos generaron "我教授学" en lugar de "我教数学" en la muestra de audio, y Preview v2 perdio la distincion entre un cajon ancho y un armario en la prueba de cambio de traduccion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,6 GB para el decodificador IQ4_XS y unos 0,36 GB para el proyector; el consumo real depende del contexto seleccionado, que en 32K anade memoria para la cache KV.
- GPU recomendadas: cualquier GPU de consumo con 6 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente para el paquete y contexto moderado; para contexto de 32K y multiples sesiones se recomiendan GPUs de 12 GB o superiores.
- Cabe en GPU de consumo: si, siempre que el backend soporte cuantizacion IQ4_XS via llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj` y `--jinja`) es el camino documentado; la aplicacion web ligada al proyecto usa ejecucion offline en Chromium. Ollama, vLLM, TGI y otros requieren soporte GGUF con IQ4_XS y proyector multimodal, no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo ni tiempos de respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B Translator IQ4_XS (preview v2) | 4.647.450.147 | 32K tokens | Evaluaciones internas del autor: 73/120 en traduccion corta, 20/24 en cambio de idioma | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-E2B-it (base) | mismo peso original | mismo contexto | Referencia "Stock" del autor: 67/120 en traduccion corta, 18/24 en cambio de idioma | Apache 2.0 | Modelo base original |
| Otras cuantizaciones GGUF del mismo modelo base | mismo peso original | mismo contexto | No disponibles | Segun el publicador | GGUF en Hugging Face |

No se dispone de comparativas frente a modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Es una version preview: la calibracion completa de 32K sobre aproximadamente 20,4 millones de tokens esta pendiente, y el autor advierte de que algunas traducciones requieren verificacion por un hablante o docente.
- Riesgo de alucinacion en contexto largo: tres respuestas de recuperacion sin alcance incluyen pinyin no respaldado por el contexto; solo la respuesta con recibo acotado devuelve los hechos sin lecturas inventadas.
- Limitaciones de idioma y traduccion: se pierde la distincion entre un cajon ancho y un armario en la prueba de cambio de traduccion; el ejercicio de taxi en cantonés falla en ambos modelos; en la muestra de audio se genera "我教授学" en lugar de "我教数学".
- Los juegos generados no cumplieron la especificacion completa: uno omitio el numeral "二" y el modelo original no genero el juego.
- En Loop Bench se detecto una regresion en un caso de rastreador duplicado en ingles (7→6) y un reintento de escritura en cantonés; las guardas de permisos y dispatch de la aplicacion son necesarias.
- El cambio de idioma y las capacidades conversacionales estan optimizados para la aplicacion del autor; otros clientes deben implementar su propia gestion de historial y control de escrituras.
- La reproduccion de voz y el reconocimiento de voz para traduccion en vivo no dependen del modelo: el audio se trata como entrada del proyector y la reproduccion corresponde a un sistema separado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el proyecto pueden tener sus propias condiciones que conviene revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pearsonkyle/gemma4-e2b-translator-iq4-xs-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Aplicacion web: https://pearsonkyle.github.io/learn-chinese-for-free/
- Hugging Face Space: https://huggingface.co/spaces/pearsonkyle/Learn-Chinese-For-Free
- Repositorio GitHub de la aplicacion: https://github.com/pearsonkyle/learn-chinese-for-free
- Quant-Tuner: https://github.com/pearsonkyle/Quant-Tuner
- Agent Loop Bench: https://github.com/pearsonkyle/agent-loop-bench
- Revision anterior del modelo (stock pilot): https://huggingface.co/pearsonkyle/gemma4-e2b-translator-iq4-xs-gguf/tree/0d669e0ad9493a3d92ac761c4ba7fa8ea14fe7b5
