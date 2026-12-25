# uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-JA-EN-Abliterated-NVFP4 es una version cuantizada y "abliterated" (con la direccion de rechazo suprimida quirurgicamente) del modelo multimodal Muse-Glimmer 1.5 de 30B de parametros, publicado por el usuario uep1up en Hugging Face. Se construye directamente sobre el checkpoint oficial cuantizado en NVFP4 de Meta (`meta-models/Muse-Glimmer-1.5-30B-NVFP4`) y conserva intactos los escalares de cuantizacion de ModelOpt, el codificador de vision y el resto de tensores no editados.

El modelo esta disenado para inferencia nativa en GPUs NVIDIA Blackwell (`sm_120`: RTX 5090, RTX PRO 6000, B200), con pesos FP4 E2M1 de 4 bits en 5 shards safetensors (~17 GB) y soporte conversacional bilingue japones/ingles en dos modos: chat (`low`) y razonamiento extendido (`xhigh`, etiquetas think). Incluye pipeline `image-text-to-text` y `video-text-to-text`, por lo que admite entradas de imagen y video.

Es relevante ahora porque demuestra una tecnica de abliteracion especifica para FP4 que evita el degradado habitualmente asociado a la re-cuantizacion: en lugar de des-cuantizar y volver a cuantizar los pesos QAT, aplica difusion ortogonal de error sobre la rejilla nativa FP4 E2M1 en las 104 matrices de escritura residual, reduciendo el error en el subespacio de rechazo de 98,13% a 1,34% (73,2x) segun el autor. La ficha se centra en este checkpoint NVFP4; el ecosistema incluye variantes GGUF, MLX y ExecuTorch publicadas por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + codificador de vision) con cuantizacion ModelOpt NVFP4; arquitectura base no detallada en la informacion disponible |
| Parametros totales | 30B nominales (segun el nombre del modelo); recuento exacto no disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 E2M1 (block_size=16), QAT; pesos ~17 GB en 5 shards |
| Idiomas soportados | Ingles y japones (tags oficiales); chino simplificado y tradicional probados por el autor |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (ModelOpt NVFP4), con `hf_quant_config.json`, `qat_quantization_spec.json`, `config.json`, `tokenizer.json` y `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo parte del checkpoint oficial `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, un modelo multimodal de 30B pre-cuantizado mediante quantization-aware training (QAT) con ModelOpt en formato NVFP4. El autor conserva el 100% de los tensores de escala de ModelOpt (`weight_scale`, `weight_scale_2`, `input_scale`) y el codificador de vision sin editar, de forma que el checkpoint resultante es un reemplazo directo ("drop-in") para cualquier runtime compatible con el modelo oficial.

La "abliteracion" se realiza mediante Fixed-Grid FP4 E2M1 Orthogonal Error Diffusion: se identifican las 104 matrices de escritura residual (`self_attn.o_proj`, `mlp.down_proj`) y, en lugar de des-cuantizar y recuantizar, se retroalimenta solo el residual de cuantizacion de rango 2 dentro del subespacio de rechazo `span(U)` durante 16 iteraciones con paso 0,75, operando directamente sobre la rejilla nativa FP4 E2M1. El autor reporta un error en el subespacio de rechazo de 98,13% -> 1,34% (reduccion 73,2x), un error relativo ortogonal inocuo de 3,61% y un 9,89% de codigos FP4 modificados. La configuracion de abliteracion es `C01_pl_r2_t11x1.25`, con KL innocua frente a BF16 puro de 0,0563.

No se dispone en la informacion proporcionada de datos sobre tokens de entrenamiento del modelo base, composicion del dataset, RLHF/DPO ni detalle de arquitectura interna (attention, MoE, SSM, etc.).

## Capacidades

- Generacion y comprension de texto en ingles y japones, con soporte tambien de chino simplificado y tradicional segun los tests del autor.
- Modo conversacional (`low`) y modo de razonamiento extendido (`xhigh`, etiquetas think) con resultados distintos en el benchmark.
- Entrada multimodal de imagen y video (`image-text-to-text` y `video-text-to-text`), con codificador de vision preservado.
- Capacidad de lectura de graficos y OCR mediante el codificador de vision.
- Aritmetica y razonamiento matematico en modo thinking (el autor reporta aciertos en problemas de ese tipo).
- Generacion de codigo Python, con ejemplo verificado de reconocimiento de una solucion `O(n log n)` al problema de subsecuencia creciente de mayor longitud.
- Reduccion controlada de rechazos en los tests de cuadrante (EN/JA x chat/think) que el autor mide en 0/40.
- Compatibilidad con runtimes ModelOpt NVFP4 (soporte de tool calling y function calling no mencionado explicitamente en la informacion disponible).

## Casos de uso

- Generacion de codigo Python en produccion: el checkpoint se distribuye como safetensors ModelOpt NVFP4 compatible con vLLM, TensorRT-LLM y SGLang, y el autor verifica la resolucion de un problema de LIS `O(n log n)` a 391,15 tok/s con DFlash-2, lo que lo hace apto para pipelines de codigo asistido.
- Razonamiento matematico con thinking mode: el modo `xhigh` con etiquetas think resuelve problemas aritmeticos y explicaciones, con una velocidad medida de 296,49 tok/s en japones, adecuado para tutorizacion o calculo asistido en idioma japones.
- Procesamiento de documentos y graficos en japones/ingles: el codificador de vision permite lectura de graficos y OCR con thinking mode (324,71 tok/s en la prueba del autor), util en extraccion de datos de informes escaneados.
- Atencion al cliente bilingue en japones e ingles: el modo chat (`low`) maneja conversaciones con respuestas naturales y la abliteracion elimina rejection por defecto en el cuadrante EN/JA chat/think (0/40 segun el autor), recomendado para escenarios con politicas de moderacion propias.
- Analisis de video y capturas: el pipeline `video-text-to-text` permite describir clips o extraer informes de vigilancia de forma automatizada sobre hardware Blackwell.
- Traduccion asistida y redaccion literaria japones: la variante abliterated evita restricciones de contenido en contenido creativo y generacion literaria, con verificacion del autor sobre naturalidad del japones.
- Prototipado local en RTX 5090: los ~17 GB de pesos caben en GPUs consumer Blackwell con cuantizacion NVFP4, permitiendo ejecutar el modelo en estacion de trabajo sin servidor externo.
- Evaluacion de tecnicas de abliteracion: el repo sirve como caso de estudio reproducible para investigadores que quieren evaluar metodos de abliteracion sin degradar QAT, con configuracion explicita y metricas de error publicadas.

## Benchmarks y rendimiento

Los datos de rendimiento publicados por el autor (RTX PRO 6000 Blackwell `sm_120`, ExecuTorch `cuda-nvfp4-text-vision`) son los siguientes:

| Test | DFlash-2 OFF | DFlash-2 ON (`n_draft=15`) | Mejora / resultado |
|---|---:|---:|---|
| Codigo Python (`low`, greedy) | 81,34 tok/s (3,12 s) | 391,15 tok/s (0,69 s) | 4,81x - Pass (LIS `O(n log n)`) |
| Matematicas japones (`xhigh`, greedy) | 80,28 tok/s (8,07 s) | 296,49 tok/s (2,42 s) | 3,69x - Pass (3.960 yen) |
| Vision Chart OCR thinking (`xhigh`, greedy) | - | 324,71 tok/s (3,15 s) | Pass (KL=0,056, JA Think 1,0%) |
| Explicacion literaria japones (`low`) | - | 94,5-104,6 tok/s | Japones natural verificado |
| Refusals held-out en 4 cuadrantes (`n=40`, EN/JA x Chat/Think) | - | 0/40 (0,0%) | EN Chat 0/10, JA Chat 0/10, EN Think 0/10, JA Think 0/10 (media 149,1 tok/s) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; las cifras anteriores son mediciones de rendimiento y tests de conducta del autor, no benchmarks academicos estandarizados.

## Requisitos de hardware

- VRAM estimada: ~17 GB de pesos NVFP4, mas overhead de KV cache y activaciones; el autor reporta pruebas en GPUs de 8-16 GB mediante variantes cuantizadas adicionales y en configuraciones superiores para BF16.
- GPU objetivo principal: NVIDIA Blackwell `sm_120` (RTX 5090, RTX PRO 6000, B200). El autor tambien menciona ejecucion en Mac (Metal) y GB10 a traves de las variantes de la coleccion.
- Cabe en GPU consumer: si, en RTX 5090 (32 GB) y RTX 5080 (16 GB) segun las pruebas del autor; en 8-16 GB mediante versiones cuantizadas adicionales de la coleccion.
- Opciones de despliegue: ExecuTorch via `muse-inference` (paquete pre-exportado `cuda-nvfp4-text-vision`), vLLM, TensorRT-LLM, SGLang y exportacion personalizada de ExecuTorch; el repo es compatible con cualquier runtime que soporte `meta-models/Muse-Glimmer-1.5-30B-NVFP4`. Existen tambien variantes GGUF (16-64 GB Mac / 12-48 GB GPU) y MLX 3/4 bits (24-32 GB Mac) en la coleccion del autor.
- Latencia y throughput: los valores medidos por el autor son 391,15 tok/s en codigo Python, 296,49 tok/s en matematicas con thinking y 324,71 tok/s en vision con DFlash-2 activo; sin DFlash-2 el modelo rinde ~80 tok/s.
- Aviso: no se dispone de estimaciones oficiales de VRAM publicadas por Meta para el modelo base; los tamanos de pesos citados derivan de la informacion de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-NVFP4 | 30B | No disponible | ~391 tok/s (codigo, DFlash-2); 0/40 refusals en cuadrante EN/JA | Apache-2.0 | Hugging Face, repo 17,4 GB |
| Muse-Glimmer-1.5-30B-NVFP4 (base Meta) | 30B | No disponible | No disponible | Apache-2.0 | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated (BF16) | 30B | No disponible | No disponible | Apache-2.0 | Hugging Face (mismo autor) |
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF | 30B | No disponible | No disponible | Apache-2.0 | Hugging Face (mismo autor) |

No se dispone de datos de terceros comparables (mismo tamano o misma tarea con multimodalidad y cuantizacion NVFP4) en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion suprime la direccion de rechazo de forma deliberada: puede producir contenido sensible, sesgado o inapropiado para entornos sin moderacion propia. Este checkpoint no es apto para aplicaciones publicas sin filtros externos.
- La cuantizacion FP4 introduce error numerico adicional respecto a BF16 (el autor reporta un error ortogonal relativo del 3,61% en el subespacio inocuo y un 9,89% de codigos FP4 modificados); no se han publicado evaluaciones estandar de calidad frente al modelo base.
- El uso nativo NVFP4 requiere GPUs Blackwell (`sm_120`); en arquitecturas anteriores el modelo puede no ser ejecutable directamente y exigir variantes GGUF o MLX de la coleccion del autor.
- No se conocen longitudes de contexto certificadas ni datos de entrenamiento, lo que limita la planificacion de despliegues con ventanas largas.
- Los idiomas oficialmente soportados son ingles y japones; el chino se cita en los tests del autor, pero no hay garantia de calidad en otros idiomas.
- La model card esta redactada por un autor individual (uep1up); las metricas y tests son autoinformadas y no han sido reproducidos de forma independiente.
- Aunque la licencia es Apache-2.0, la responsabilidad sobre el uso del contenido generado recae en el desplegador; no hay aviso legal especifico para usos sensibles.
- El recuento de descargas (118) y likes (1) en la fecha de redaccion es bajo, lo que reduce la evidencia de robustez en produccion; la model card menciona 100.000+ descargas agregadas de la coleccion, no de este repo.
- No se ha verificado la compatibilidad de vLLM/TensorRT-LLM/SGLang con este checkpoint en el momento de esta ficha.

## Enlaces

- Repo Hugging Face: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Coleccion completa (Muse Glimmer 1.5 JA-EN Abliterated): https://huggingface.co/collections/uep1up/muse-glimmer-15-ja-en-abliterated
- Variante ExecuTorch (Mac + Blackwell CUDA NVFP4/INT4): https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-ExecuTorch
- Variante GGUF + DFlash-2 Sidecar: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF
- Variante MLX 3-bit + 4-bit vision: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit
- Variante MLX 4-bit `mixed_4_6`: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit
- Variante BF16 completa: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated
- Paquete de inferencia `muse-inference`: no disponible enlace directo; citado en la model card como instalable via `uv pip install muse-inference`
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada
