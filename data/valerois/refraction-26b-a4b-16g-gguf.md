# Valerois/Refraction-26B-A4B-16G-GGUF

## Resumen

Refraction 26B-A4B 16G es un ajuste fino (fine-tune) del modelo abierto de Google Gemma 4 26B-A4B, desarrollado por el usuario Valerois y distribuido en formato GGUF bajo licencia Apache 2.0. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 25.233 millones de parámetros totales, 3.800 millones activos por token y 128 expertos, y Refraction lo reorienta hacia tareas creativas y de automatizacion con herramientas reales: construccion de escenas en Blender, generacion de escenas Three.js, diseno web, edicion de video con FFmpeg, animacion HTML y scripting para aplicaciones Adobe.

La propuesta central del autor es la eficiencia de despliegue: la publicacion incluye cuantizaciones que permiten ejecutar el modelo completo, junto con una ventana de contexto de 128K tokens, en una unica GPU de 16 GB de VRAM. El archivo principal de la release (IQ3_XXS) ocupa 12,3 GB, frente a los aproximadamente 52 GB del modelo en BF16 y los 14,4 GB de la cuantizacion QAT Q4_0 oficial de Google. El modelo esta pensado para inferencia local con llama.cpp, con atencion flash activada y cache KV en q5.

El modelo se publico el 10 de diciembre de 2026 y acumula 1.828 descargas y 3 likes en Hugging Face. Declara soporte para ingles y turco, e incluye un modo de razonamiento (thinking mode) heredado del modelo base. Es relevante ahora porque demuestra que un MoE de 25B con 3,8B activos puede caber en GPU de consumo con contexto largo, a costa de perdidas medibles en generacion de codigo y recuperacion en contextos extensos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 128 expertos, basado en Gemma 4 26B-A4B |
| Parametros totales | 25.233.142.046 (25,2B) |
| Parametros activos | 3,8B por token |
| Longitud de contexto | 128K tokens (segun model card; con atencion flash y cache KV q5 en 16 GB) |
| Tipos de cuantizacion | GGUF; release principal IQ3_XXS (12,3 GB); repo de 41,0 GB con varias cuantizaciones; imatrix |
| Idiomas soportados | Ingles (en), turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf) |
| Modelo base | google/gemma-4-26B-A4B-it |
| Modo de razonamiento | Si (thinking mode, con etiquetas think) |
| Compatibilidad de endpoints | endpoints_compatible (segun tags del Hub) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 26B-A4B: un transformer de mezcla de expertos con 128 expertos, 25,2B parametros totales y 3,8B activos por token, lo que le permite mantener velocidades de decodificacion propias de un modelo de ~4B pese a su tamano total. El autor no detalla en la model card el volumen de tokens de entrenamiento, la composicion del dataset de ajuste fino ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible.

El ajuste fino se orienta a comportamiento agentico y creativo: el modelo "sabe quien es" (se identifica como Refraction, hecho por Valerois, entrenado a partir de Gemma 4) y esta entrenado para operar con herramientas reales en dominios como Blender, Three.js, FFmpeg y scripting de Adobe. La publicacion se distribuye como cuantizacion GGUF con imatrix; el autor indica que las mediciones de la model card se realizaron sobre el archivo IQ3_XXS de 12,3 GB con llama.cpp, atencion flash y cache KV q5, y no sobre BF16. No se documentan innovaciones arquitectonicas propias mas alla de la cuantizacion y el ajuste.

## Capacidades

- Generacion de texto conversacional multi-turno, con modo de razonamiento (thinking mode) activable mediante etiquetas think.
- Razonamiento general y conocimiento enciclopedico: MMLU-Pro del 80,7 % en modo no-thinking y 83,6 % en thinking mode (mediciones del autor).
- Razonamiento cientifico de nivel avanzado: GPQA Diamond del 70,2 % en no-thinking y 78,8 % en thinking mode.
- Matematicas competitivas: AIME 2026 sin herramientas, 85,0 % en thinking mode (medicion del autor con 30 problemas x 2 muestras).
- Generacion de codigo: soporta LiveCodeBench con un rendimiento degradado en la cuantizacion de 16 GB (51,9 % frente al 77,1 % del BF16 de Google).
- Capacidades creativas y de diseno: construccion de escenas Blender, escenas Three.js, diseno de paginas web, edicion de video con FFmpeg, animacion de video HTML y scripting para aplicaciones Adobe.
- Comportamiento agentico con herramientas reales (tool calling / function calling), aunque las pruebas Tau2 estan pendientes de publicacion segun el autor.
- Capacidades multilingues limitadas a ingles y turco, con MMMLU del 84,0 % en thinking mode (700 preguntas, 14 idiomas).
- Identidad de modelo propia: responde como Refraction, hecho por Valerois, en lugar de atribuirse a Google.

## Casos de uso

- Asistente creativo local para Blender: el modelo puede generar scripts de Python para Blender (creacion de objetos, materiales, iluminacion y animaciones) ejecutandose en una GPU de 16 GB, lo que permite iterar sobre escenas sin depender de servicios en la nube. Es adecuado por su ajuste especifico en este dominio, aunque el autor advierte que Blender es un punto debil.
- Generacion de escenas Three.js y prototipos web: dado un brief de diseno, el modelo produce codigo Three.js y HTML/CSS para prototipos interactivos, aprovechando su entrenamiento en diseno web y su contexto de 128K para mantener coherencia en proyectos de varios archivos.
- Edicion y automatizacion de video con FFmpeg: el modelo puede redactar comandos FFmpeg para recorte, transcodificacion, superposicion y animacion HTML a video, integrable en scripts locales de postproduccion. El autor lo senala como punto debil, por lo que conviene validar las salidas.
- Automatizacion de aplicaciones Adobe: generacion de scripts (ExtendScript, UXP) para tareas repetitivas en Photoshop, Illustrator o After Effects, con el modelo ejecutandose en local para evitar enviar material de cliente a terceros.
- Agente local con tool calling en pipelines de automatizacion: al soportar function calling y razonamiento multi-paso, puede orquestar herramientas locales (sistema de archivos, FFmpeg, Blender en modo headless) en flujos de trabajo de estudio pequeno, con la ventaja de privacidad del despliegue on-premise.
- Asistente de documentacion tecnica en ingles y turco: con 128K de contexto, puede resumir y responder preguntas sobre manuales y repositorios extensos, aunque el rendimiento de recuperacion en contextos de 64K-128K es bajo (MRCR del 20,0 %), por lo que es mas fiable con documentos de longitud moderada.
- Despliegue en estaciones de trabajo con una sola GPU de 16 GB: equipos con RTX 4080, RTX 4090 o RTX A4000 pueden ejecutar el modelo completo con contexto largo mediante llama.cpp, lo que lo hace util para prototipado rapido en local sin infraestructura de servidor.

## Benchmarks y rendimiento

Modo no-thinking, mismas condiciones (llama.cpp, temperatura 0,6, limite de 4.000 tokens), archivo IQ3_XXS de 12,3 GB frente a la cuantizacion QAT Q4_0 oficial de Google (14,4 GB):

| Benchmark | Gemma 4 26B-A4B Q4_0 (Google) | Refraction 16G |
|---|---:|---:|
| MMLU-Pro (700 preguntas) | 78,4 % | 80,7 % |
| GPQA Diamond (198 preguntas) | 68,2 % | 70,2 % |
| Generacion de tokens (RTX PRO 6000, tg128) | no medido | 255 tok/s |

Modo thinking, archivo IQ3_XXS de 12,3 GB (harness del autor) frente a las cifras oficiales de Google para el modelo BF16 sin cuantizar (harness de Google; no es una comparacion directa):

| Benchmark | Gemma 4 26B-A4B BF16 (Google) | Refraction 16G (thinking) | Muestra |
|---|---:|---:|---|
| MMLU-Pro | 82,6 % | 83,6 % | 420 preguntas |
| GPQA Diamond | 82,3 % | 78,8 % | 198 preguntas |
| AIME 2026 (sin herramientas) | 88,3 % | 85,0 % | 30 problemas x 2 |
| LiveCodeBench v6 | 77,1 % | 51,9 % | 131 problemas |
| BigBench Extra Hard | 64,8 % | 61,7 % | 230 tareas |
| MMMLU (multilingue) | 86,3 % | 84,0 % | 700 preguntas, 14 idiomas |
| MRCR v2 (8 needles, 64K-128K) | 44,1 % | 20,0 % | 40 |
| Tamano de archivo | ~52 GB | 12,3 GB | - |

Cifras oficiales de Google para los modelos originales sin cuantizar (contexto comparativo de la clase de modelo):

| Benchmark | Gemma 4 31B (dense) | Gemma 4 26B-A4B (base de Refraction) |
|---|---:|---:|
| MMLU-Pro | 85,2 % | 82,6 % |
| GPQA Diamond | 84,3 % | 82,3 % |
| AIME 2026 (sin herramientas) | 89,2 % | 88,3 % |
| LiveCodeBench v6 | 80,0 % | 77,1 % |
| Codeforces ELO | 2150 | 1718 |
| Tau2 (uso agentico de herramientas) | 76,9 % | 68,2 % |
| BigBench Extra Hard | 74,4 % | 64,8 % |
| MMMLU | 88,4 % | 86,3 % |
| MRCR v2 (8 needles, 128K) | 66,4 % | 44,1 % |
| Parametros activos por token | 31B | 3,8B |

El autor advierte que la ventaja de Refraction sobre la cuantizacion Q4_0 de Google no es estadisticamente concluyente (p ≈ 0,06 en MMLU-Pro) y que las pruebas de tool use (Tau2) y Codeforces estan pendientes de publicacion.

## Requisitos de hardware

- VRAM estimada: 12,3 GB para el archivo IQ3_XXS con contexto completo de 128K usando atencion flash y cache KV q5; el autor indica que el modelo completo mas el contexto de 128K cabe en 16 GB de VRAM.
- GPU recomendadas: RTX PRO 6000 (medicion del autor, 255 tok/s en tg128); para 16 GB encajan RTX 4080, RTX 4090, RTX A4000 y similares. Para mayor comodidad o contexto completo con otras cuantizaciones, A100 o H100.
- GPU de consumo: si, cabe en GPUs de consumo de 16 GB o mas con la cuantizacion IQ3_XXS. Con 24 GB (RTX 3090, RTX 4090) hay margen para cache KV de mayor precision.
- Opciones de despliegue: llama.cpp (herramienta usada por el autor, con llama-bench); al ser GGUF es compatible con Ollama y otros runners GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia, aunque el autor no detalla configuraciones para vLLM o TGI.
- Latencia y throughput: 255 tok/s de generacion en una RTX PRO 6000 con llama-bench tg128. No se publican cifras de latencia para GPUs de consumo.
- El repo pesa 41,0 GB e incluye varias cuantizaciones ademas de la principal de 12,3 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | MMLU-Pro | GPQA | Licencia | Disponibilidad |
|---|---|---:|---|---:|---:|---|---|
| Refraction 26B-A4B 16G | 25,2B | 3,8B | 128K | 80,7 % (no-thinking) / 83,6 % (thinking) | 70,2 % / 78,8 % | Apache 2.0 | GGUF en Hugging Face |
| Gemma 4 26B-A4B-it (QAT Q4_0) | 25,2B | 3,8B | 128K | 78,4 % | 68,2 % | Gemma (terminos de Google) | GGUF oficial |
| Gemma 4 31B (dense) | 31B | 31B | 128K | 85,2 % | 84,3 % | Gemma (terminos de Google) | Pesos oficiales |

Frente a la cuantizacion Q4_0 oficial, Refraction ocupa un 20 % menos (12,3 GB frente a 14,4 GB) y obtiene 2 puntos mas en MMLU-Pro y GPQA en las mediciones del autor, aunque con significacion estadistica no concluyente. Frente al Gemma 4 31B dense, este ultimo es superior en todos los benchmarks oficiales (MMLU-Pro 85,2 %, GPQA 84,3 %, Tau2 76,9 %) pero requiere mucha mas memoria y es varias veces mas lento al activar 31B parametros por token frente a 3,8B. No se dispone de datos de otros fine-tunes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El codigo es la principal perdida de la cuantizacion de 16 GB: LiveCodeBench v6 cae al 51,9 % frente al 77,1 % del BF16 de Google. De las 131 respuestas, 22 agotaron el presupuesto de 32K tokens y 23 no contenian bloque de codigo; los fallos se concentran en problemas dificiles (facil 96,8 %, medio 59,0 %, dificil 24,6 %). El autor no ha separado cuanto se debe al limite de tokens, a la cuantizacion o al ajuste fino.
- La recuperacion en contexto largo es debil: MRCR v2 con 8 needles en 64K-128K baja al 20,0 % frente al 44,1 % del BF16. Conviene usar el modelo con documentos largos con precaucion.
- Puntos debiles declarados por el autor: video con FFmpeg, scripting de Blender y scripting de Adobe. Las salidas en estos dominios requieren validacion humana.
- Riesgo de alucinacion: no se documentan tasas especificas, pero un MMLU-Pro del 80,7 % implica un porcentaje no trivial de respuestas incorrectas en conocimiento factual; en produccion conviene verificar afirmaciones.
- Sesgos: la model card no documenta evaluaciones de sesgo ni de seguridad. El modelo solo declara ingles y turco, por lo que el rendimiento en castellano no esta evaluado y puede degradarse.
- Licencia Apache 2.0 en la publicacion, pero el modelo base es Gemma 4, sujeto a los terminos de uso de Google; conviene revisar la compatibilidad de ambos marcos antes de un uso comercial.
- El autor advierte que la ventaja sobre la cuantizacion oficial no es estadisticamente concluyente y que faltan pruebas de tool use (Tau2) y Codeforces, por lo que el comportamiento agentico en produccion no esta validado.
- El modelo se identifica como Refraction y no como Gemma; en aplicaciones donde la atribucion correcta del modelo base sea relevante, esto debe tenerse en cuenta.

## Enlaces

- Hugging Face: https://huggingface.co/Valerois/Refraction-26B-A4B-16G-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio fuente con resultados de benchmarks (bench_thinking/), mencionado por el autor: no disponible como enlace publico en la informacion proporcionada
- Resultados de tool use (Tau2) y Codeforces: pendientes de publicacion segun el autor
- Resultados de benchmarks creativos: pendientes de publicacion en el changelog de la model card
