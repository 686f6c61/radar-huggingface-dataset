# Valerois/Refraction-26B-A4B-16G-GGUF

## Resumen

Refraction 26B-A4B 16G es un ajuste fino (fine-tune) del modelo abierto Gemma 4 26B-A4B de Google, desarrollado por Valerois y distribuido en formato GGUF cuantizado. Su proposito es actuar como asistente local para tareas creativas y de programacion: construccion de escenas en Blender, generacion de escenas Three.js, diseno de paginas web, automatizacion con FFmpeg y scripting para aplicaciones Adobe. El modelo conserva la arquitectura Mixture-of-Experts del original (25.233 millones de parametros totales, unos 3.800 millones activos por token, 128 expertos) y una ventana de contexto de 128K tokens.

La propuesta diferencial es el empaquetado: mediante una cuantizacion mixta con matriz de importancia (imatrix) construida sobre datos propios del dominio, el modelo completo junto con un contexto de 128K cabe en una unica GPU de 16 GB, con un archivo de aproximadamente 12,3 GB. El autor publica mediciones propias que situan al modelo ligeramente por encima de la version QAT Q4_0 oficial de Google en MMLU-Pro (80,7 % frente a 78,4 %) y GPQA Diamond (70,2 % frente a 68,2 %), aunque el propio autor advierte que la ventaja no es estadisticamente concluyente.

Es relevante ahora porque demuestra que un MoE de 26B puede desplegarse en hardware de consumo con contexto largo, manteniendo capacidad de agente con herramientas reales. No obstante, es una primera version: el modo thinking no se ha evaluado, no incluye vision y algunas areas (FFmpeg, Blender, Adobe) son puntos debiles reconocidos por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), basado en Gemma 4 26B-A4B |
| Parametros totales | 25.233.142.046 (25,2B) |
| Parametros activos | 3,8B por token, 128 expertos |
| Longitud de contexto | 128K tokens (131.072) |
| Tipos de cuantizacion | Cuantizacion mixta: IQ3_XXS en gate/up de expertos, Q4_0 en down de expertos, Q6_K en atencion, Q8_0 en MLP compartida; KV cache q8_0 |
| Idiomas soportados | Ingles (en), turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico de ~12,3 GB; repo de 27,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer MoE con 25,2B parametros totales y 3,8B activos por token distribuidos entre 128 expertos. El ajuste se realizo mediante LoRA de rango 16 y alpha 32 aplicado a la atencion, la MLP compartida y los expertos enrutados. El entrenamiento se dividio en dos rondas: la primera con contexto de 6K, 994 pasos y learning rate 1e-4 (perdida de evaluacion de 0,985 a 0,575); la segunda con contexto largo de 24K, 388 pasos y learning rate 5e-5 continuando desde la primera (perdida de 1,230 a 1,076).

El dataset total suma 47,6 millones de tokens. La primera ronda uso 18.348 ejemplos (32,6M tokens), de los cuales el 62 % son respuestas propias del modelo base verificadas (autodestilacion). La segunda ronda uso 3.457 ejemplos (15,0M tokens) con un 43 % de autodestilacion. El resto del material son trazas de agente y codigo, escenas Three.js, diseno de UI, FFmpeg, tool calling y chat con system prompt. Todo el computo se ejecuto en una unica NVIDIA RTX PRO 6000 Blackwell en AWS. La cuantizacion emplea una matriz de importancia construida con datos propios del dominio, lo que explica la mezcla de tipos por capa.

## Capacidades

- Generacion de texto y razonamiento general, con resultados medidos en MMLU-Pro y GPQA Diamond.
- Generacion de codigo, especialmente orientada a escenas Three.js, diseno web y scripting.
- Construccion de escenas de Blender y automatizacion de aplicaciones Adobe (reconocidas como areas debiles por el autor).
- Automatizacion con FFmpeg y animacion de video HTML (tambien area debil).
- Tool calling y function calling: entrenado para operar como agente con herramientas reales.
- Razonamiento multi-paso orientado a agentes.
- Capacidades multilingues limitadas a ingles y turco.
- Identidad propia: responde como Refraction, hecho por Valerois, entrenado a partir de Gemma 4 (verificado en turco).
- Modo no-thinking evaluado; el modo thinking existe en el modelo base pero no se ha evaluado tras el ajuste.
- Sin soporte de vision: las partes visuales de Gemma 4 no se incluyeron en este GGUF.

## Casos de uso

- Asistente de prototipado web: generar paginas y componentes con HTML, CSS y JavaScript, aprovechando su entrenamiento especifico en diseno de UI y su ventana de 128K para mantener el contexto de un proyecto completo en una sola sesion.
- Generacion de escenas Three.js: producir codigo de escenas 3D interactivas para demos y prototipos, una de las areas con datos de entrenamiento dedicados.
- Agente local con herramientas: integrarlo en flujos de tool calling donde el modelo decide que funcion invocar y encadena pasos, gracias a su entrenamiento con trazas de agente y su velocidad de aproximadamente 255 tok/s en generacion.
- Automatizacion de video con FFmpeg: redactar comandos de conversion, recorte y composicion, con la advertencia de que esta area es un punto debil y requiere revision humana.
- Scripting para Blender y Adobe: generar scripts de automatizacion para estas aplicaciones, util en estudios pequenos que quieran asistencia local sin enviar datos a la nube; conviene validar la salida en un entorno aislado.
- Despliegue en estacion de trabajo con GPU de 16 GB: ejecutar el modelo completo con contexto largo en una unica GPU consumer o profesional de gama media, mediante LM Studio, llama.cpp u Ollama, para tareas de asistencia creativa sin coste de API.
- Asistencia conversacional en turco e ingles: atender consultas multi-turno en estos dos idiomas con contexto extendido, adecuado para equipos que trabajan en ambos idiomas.

## Benchmarks y rendimiento

Mediciones propias del autor, con el mismo harness (llama.cpp), mismo servidor, temperatura 0,6, limite de 4.000 tokens y modo no-thinking en ambos modelos. El comparativo es el GGUF QAT Q4_0 oficial de Google.

| Benchmark | Gemma 4 26B-A4B Q4_0 | Refraction 26B-A4B 16G |
|---|---:|---:|
| Tamano de archivo | 14,4 GB | 12,3 GB (11,4 GiB) |
| MMLU-Pro (700 preguntas) | 78,4 % | 80,7 % |
| GPQA Diamond (198 preguntas) | 68,2 % | 70,2 % |
| Generacion (RTX PRO 6000, tg128) | no medido | 255 tok/s |

El autor senala que en las preguntas emparejadas de MMLU-Pro Refraction acerto en solitario 43 frente a 27 de Google (p ≈ 0,06), y en GPQA 16 frente a 12; lo describe como una ventaja consistente pero no estadisticamente asentada. Ademas, 11 de 700 respuestas de MMLU-Pro y 11 de 198 de GPQA no tuvieron respuesta parseable.

Cifras oficiales de Google para los modelos originales sin cuantizar (no comparables directamente con las anteriores):

| Benchmark | Gemma 4 31B (dense) | Gemma 4 26B-A4B (base) |
|---|---:|---:|
| MMLU Pro | 85,2 % | 82,6 % |
| GPQA Diamond | 84,3 % | 82,3 % |
| AIME 2026 (sin herramientas) | 89,2 % | 88,3 % |
| LiveCodeBench v6 | 80,0 % | 77,1 % |
| Codeforces ELO | 2150 | 1718 |
| Tau2 (uso de herramientas, media de 3) | 76,9 % | 68,2 % |
| BigBench Extra Hard | 74,4 % | 64,8 % |
| MMMLU (multilingue) | 88,4 % | 86,3 % |
| MRCR v2, 8 needle, 128K | 66,4 % | 44,1 % |

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa aproximadamente 12,3 GB; con KV cache q8_0 y contexto de 128K el conjunto cabe en 16 GB de VRAM, segun el autor.
- GPU recomendadas: RTX PRO 6000 Blackwell (medida por el autor, 255 tok/s en tg128); cualquier GPU con 16 GB o mas, como RTX 4080, RTX 4090, RTX 5080 o A100/H100 para mayor throughput.
- GPU consumer: si, cabe en tarjetas de 16 GB. En tarjetas de 12 GB habria que reducir contexto o usar cuantizaciones mas agresivas, no documentadas por el autor.
- Opciones de despliegue: LM Studio (buscar `Refraction`), llama.cpp (`llama-server` con `--jinja -c 131072 -ngl 99 -ctk q8_0 -ctv q8_0 -fa on`) y Ollama (`ollama run hf.co/Valerois/Refraction-26B-A4B-16G-GGUF`).
- Latencia y throughput: 255 tok/s de generacion en RTX PRO 6000 Blackwell segun `llama-bench` tg128. No se publican datos de latencia de prefill ni de otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | GPQA Diamond | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Refraction 26B-A4B 16G | 25,2B totales / 3,8B activos | 128K | 80,7 % (medicion propia) | 70,2 % (medicion propia) | Apache 2.0 | GGUF |
| Gemma 4 26B-A4B Q4_0 (Google) | 25,2B totales / 3,8B activos | 128K | 78,4 % (medicion del autor) | 68,2 % (medicion del autor) | Gemma (terminos de Google) | GGUF |
| Gemma 4 26B-A4B BF16 (Google) | 25,2B totales / 3,8B activos | 128K | 82,6 % (oficial) | 82,3 % (oficial) | Gemma (terminos de Google) | safetensors |
| Gemma 4 31B dense (Google) | 31B activos | 128K | 85,2 % (oficial) | 84,3 % (oficial) | Gemma (terminos de Google) | safetensors |

Las cifras de Refraction y del Q4_0 de Google provienen del mismo harness y son comparables entre si; las oficiales de Google usan otro harness y no deben compararse numero a numero. El modelo dense de 31B es superior en papel pero requiere mucha mas memoria y es varias veces mas lento.

## Limitaciones y advertencias

- El modo thinking no se ha evaluado: no se sabe cuanto de la calidad de razonamiento de Gemma 4 sobrevive al ajuste y la cuantizacion.
- Puntos debiles reconocidos: video con FFmpeg, scripting de Blender y de aplicaciones Adobe, por escasez de datos en el mix de entrenamiento.
- Solo texto: no incluye las partes de vision de Gemma 4; las imagenes no estan soportadas en este GGUF.
- La afirmacion de 16 GB con 128K depende de una KV cache q8_0; la calidad de recuperacion en contexto largo no se ha medido (el base obtiene 44,1 % en MRCR v2 a 128K).
- Riesgo de alucinacion: es un modelo de 26B cuantizado y puede equivocarse con confianza; el autor recomienda ejecutar acciones de agente en un sandbox.
- La divergencia KL se midio sobre texto plano de Wikipedia contra la exportacion BF16 propia; sirve para ordenar cuantizaciones, no como medida de calidad.
- Idiomas limitados a ingles y turco; el rendimiento en castellano no esta documentado.
- La ventaja en benchmarks sobre el Q4_0 oficial no es estadisticamente concluyente segun el propio autor.
- Licencia Apache 2.0 para este ajuste, pero conviene verificar los terminos del modelo base Gemma 4 de Google para uso comercial.
- Primera version: faltan por publicar comparativas contra el BF16 sin cuantizar, modo thinking, AIME, LiveCodeBench, recuperacion en contexto largo, uso de herramientas y el Valerois Creative Bench.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valerois/Refraction-26B-A4B-16G-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset Valerois Creative Bench: https://huggingface.co/datasets/Valerois/vcbench
