# Neuratal/yuki-nos1-205m-a10m-base

## Resumen
Yuki Base (`Neuratal-NOS1-205M-A10M-G`) es un modelo de lenguaje experimental publicado por Neuratal, entrenado completamente desde cero sobre datos 100 % de dominio público (CC0-1.0 / dominio público de EE. UU.) y liberado como checkpoint de investigación sin ajuste fino (base model crudo). Utiliza una arquitectura de Mixture-of-Experts dispersa con 205.166.350 parámetros totales y apenas ~10,13 M de parámetros activos por token, con 8 capas MoE, 64 expertos y top-k=2, en precisión bfloat16.

Su relevancia no reside en su rendimiento como asistente —el propio autor advierte de que no lo es—, sino en que demuestra la viabilidad de entrenar un MoE disperso completo en una única GPU de portátil RTX 4060 Laptop de 8 GB de VRAM (2,75 GiB de pico) durante 20 horas y 03 minutos, procesando 6.308.528.128 tokens en 385.000 pasos. Con 8.192 tokens de contexto nativo y un tokenizador propio de 32K, se publica además como post-mortem técnico de los errores de arquitectura a escala reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts dispersa (`NeuratalModel`, bfloat16), 8 capas MoE, 64 expertos, top-k=2, enrutado `sigmoid_topk` y `aux_free` |
| Parametros totales | 205.166.350 (1.099 tensores) |
| Parametros activos | ~10,13 M por token |
| Longitud de contexto | 8.192 tokens (`max_position_embeddings=8192`) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; se requieren 2,75 GiB de VRAM en el formato original) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC0-1.0 (dedicatoria al dominio publico) |
| Formato de pesos | safetensors (tamano del repo: 0,4 GB) |

Dimensiones internas adicionales: `hidden_size=256`, `intermediate_size=640`, `expert_hidden_dim=512`, `vocab_size=32.768`, `embedding_size=64` (atado y factorizado). Atencion con GQA (4 cabezas de consulta y 2 de clave/valor), `qk_norm=true`, `use_value_residual=true` y RoPE con theta = 500.000.

## Arquitectura y entrenamiento
El modelo combina un tronco de atencion compartido de tan solo ~3.706.126 parámetros con 8 capas de MoE de 64 expertos cada una y enrutado top-k=2 sin perdida auxiliar. Los expertos concentran la práctica totalidad de los 205 M de parámetros, mientras que solo alrededor del 5 % del modelo se activa por token. El entrenamiento se realizo desde cero en una RTX 4060 Laptop (7,625 GiB de VRAM utilizable), durante 385.000 pasos que consumieron 6,31 B de tokens sobre un corpus de entrenamiento de 2,927 B de tokens (2,952.379 documentos, ~2,15 epocas) y un conjunto de validacion de 8,23 M de tokens (8.460 documentos), con cero solapamiento entre particiones.

La composicion del corpus es exclusivamente CC0-1.0 / dominio publico de EE. UU. (HPLT3.0 English, open-arxiv, LoC-PD-Books, oral-arguments-us y us-caselaw-scotus), sin texto CC-BY, ODC-BY, Apache ni MIT. No se aplico RLHF ni DPO: es un modelo base de completado. El throughput medio fue de ~87,4k tok/s (pico ~115,5k tok/s). El autor documenta la salud del enrutador como estable: 64/64 expertos activos, cero tokens descartados y entropia de 3,5509 en 1.925 registros. El loss de validacion final fue 3,7717 y la perplejidad de la evaluacion smoke, 46,94.

## Capacidades
- Generacion de texto autoregresiva como modelo base de completado (no es un asistente conversacional).
- Capacidad de continuacion de texto en ingles con ventana nativa de 8.192 tokens.
- Enrutado MoE disperso que activa 2 de 64 expertos por token.
- Tokenizador propio NTokenizer v3 de 32K (archivo `nos1-en-32k.ntok`, incluido en el repositorio).
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso documentadas.
- No dispone de modo thinking, vision ni audio.
- El autor reporta que, tras pruebas de SFT no publicadas, el modelo base crudo muestra bucles en generacion codiciosa (9/12) y muy pocos en muestreo (1/12).

## Casos de uso
- Investigacion sobre MoE disperso a escala minima: permite reproducir y estudiar el comportamiento del enrutado top-k=2 con 64 expertos, la asignacion de tokens y las metricas del router (entropia, expertos activos) en un entorno de una unica GPU.
- Docencia y divulgacion de entrenamiento desde cero: sirve como ejemplo practico y reproducible de un entrenamiento completo (385.000 pasos) documentado con todas sus metricas.
- Estudio de cuellos de botella arquitectonicos: el autor lo usa como caso de analisis de por que un embedding factorizado de 64 dimensiones con vocabulario de 32K degrada la distincion semantica.
- Experimentos de fine-tuning controlados: el checkpoint se puede reajustar para medir como se comportan los expertos bajo cambios de distribucion (el autor reporto pruebas de SFT con evaluacion de 264 sondas).
- Pruebas de infraestructura de entrenamiento: valida motores como NTransformer (reanudacion fiable durante mas de 20 horas, sin drops) en entornos de 8 GB de VRAM.
- Generacion de texto completada en ingles con fines de comparacion de linea base: util para contrastar perplejidad con modelo densos de tamano similar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de evaluacion facilitados por el autor son:

| Metrica | Valor |
|---|---|
| Loss de validacion final | 3,7717 (step 375.000; smoke eval 3,8488, PPL 46,94) |
| Expertos activos | 64/64 (1.925 registros de router) |
| Tokens descartados | 0 |
| Entropia del router | 3,5509 |
| Bucles en generacion codiciosa | 9/12 |
| Bucles en generacion con muestreo | 1/12 |
| Evaluacion de 264 sondas tras SFT (v8.5) | 91,29 % (OOD-80: 93,75 %) |

## Requisitos de hardware
- VRAM estimada para inferencia: 2,75 GiB de pico en bfloat16 (2.815,92 MiB medidos), segun el entrenamiento en RTX 4060 Laptop; el repo ocupa 0,4 GB en disco.
- GPU recomendadas: el modelo esta disenado para GPU de consumo de 8 GB; el autor lo probo en una RTX 4060 Laptop. Por tamano, cabe tambien en cualquier GPU con mas de 8 GB (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100), aunque no hay datos de rendimiento en ellas.
- Cabe en consumer GPU: si, explicitamente en RTX 4060 Laptop de 8 GB (etiquetas `8gb-vram`, `rtx-4060`).
- Opciones de despliegue: requiere la libreria `ntransformer` (repositorio GitHub de Neuratal, `pip install -e .`) y `OptimizedNTokenizer`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el entrenamiento alcanzo ~87,4k tok/s de media (pico ~115,5k tok/s) en RTX 4060 Laptop; no se facilita latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Activos/token | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Yuki Base (Neuratal-NOS1-205M-A10M) | 205,2 M | ~10,13 M | 8.192 | CC0-1.0 | Base crudo, experimental |
| GPT-2 Small | 124 M | 124 M (denso) | 1.024 | MIT | Base crudo, produccion |
| TinyStories / modelos <300M tipicos | ~33-300 M | depende | 2.048-4.096 | variable | No disponible |

El propio autor senala que GPT-2 Small (124 M denso) maneja 12 veces mas computo activo por token que Yuki Base, lo que ilustra la desventaja de este MoE a escala tan pequena. El contexto de 8.192 tokens es superior al de GPT-2 Small (1.024), pero la licencia CC0-1.0 es mas permisiva que la MIT de GPT-2 para terceros. No se identifican otras alternativas comparables directas en la informacion proporcionada.

## Limitaciones y advertencias
- No es un asistente conversacional: es un modelo base crudo de completado; el autor lo declara explicitamente.
- Riesgo alto de alucinacion y de texto incoherente: el loss de validacion es 3,7717 y la perplejidad de la evaluacion smoke, 46,94.
- Bucles de generacion: 9 de cada 12 generaciones codiciosas entraron en bucle en la prueba del autor.
- Enrutado fragil fuera de distribucion: el autor reporta que pequenos giros en la entrada (por ejemplo, "a", "w", "wow", "gemini") derivaron a expertos y plantillas erroneos en pruebas de chat.
- Desincronizacion entre tronco y expertos documentada tras una pasada de pulimiento RFT (91,29 % a 81,82 % en la evaluacion de sondas).
- Limitacion de idioma: solo ingles.
- Embedding factorizado de 64 dimensiones para un vocabulario de 32K, que el autor identifica como causa de perdida de granularidad semantica.
- El tronco de atencion tiene solo ~3,7 M de parametros, insuficiente para modelar instrucciones y razonamiento multi-turno.
- Licencia CC0-1.0: no impone restricciones de atribucion ni de uso comercial, pero el modelo no debe confiarse para produccion sin verificacion.
- Estado experimental y archivado: 0 descargas y 0 likes en el Hub en el momento de la consulta; es un checkpoint de investigacion.
- Requiere una libreria propia (`ntransformer`) y un tokenizador propio, lo que complica la integracion con stacks estandar.

## Enlaces
- Hugging Face: https://huggingface.co/Neuratal/yuki-nos1-205m-a10m-base
- NTransformer (GitHub): https://github.com/Neuratal/NTransformer
- NTransformer (Hugging Face): https://huggingface.co/Neuratal/ntransformer
- NTokenizer (GitHub): https://github.com/Neuratal/neuratal-tokenizer
- NTokenizer (Hugging Face): https://huggingface.co/Neuratal/ntokenizer
