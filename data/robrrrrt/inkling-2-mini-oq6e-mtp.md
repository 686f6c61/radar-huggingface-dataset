# robrrrrt/Inkling-2-Mini-oQ6e-mtp

## Resumen

Inkling-2-Mini-oQ6e-mtp es una cuantización mixta de precisión del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario robrrrrt. Se ha generado con la herramienta oQ (oMLX v0.8.6rc1) mediante su cuantizador afín oQe, ejecutado en Linux con CUDA sobre una NVIDIA H200 (140 GiB), partiendo de los pesos en bfloat16 del modelo base en la revisión `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c`. El resultado es un checkpoint de 16,047 GiB (17,230 GB en disco) con una media efectiva de 5,224 bits por peso y 26,388B de parámetros lógicos repartidos en formatos NVFP4, afín 6-bit, afín 8-bit, BF16 y FP32.

El modelo conserva la arquitectura del original (etiquetada como `inkling2_loop`, con expertos enrutados y una cabeza MTP/DSpark para decodificación especulativa) y está pensado para ejecutarse con la librería MLX en Apple silicon, aunque se construyó en CUDA. Según el autor, en un Apple M5 Max de 48 GB carga en 16,94 GB y decodifica a 110–115 tokens/s con una tasa de aceptación del borrador del 76 %. Es relevante porque demuestra que es posible cuantizar checkpoints MLX desde Linux/CUDA y porque conserva el contexto nativo de 1024K tokens del modelo base, algo poco habitual en cuantizaciones de este tamaño.

Se trata de una publicación en estado beta, sin benchmarks de calidad publicados y con una única verificación de carga y generación. No incluye la torre de visión del modelo original: es un checkpoint solo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling-2 (`inkling2_loop`), transformer con expertos enrutados (MoE) y cabeza MTP/DSpark |
| Parametros totales | 26,388B lógicos (según desglose de la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024K tokens (límite del modelo); en Apple silicon depende de la RAM (ver requisitos) |
| Tipos de cuantizacion | Mixta: NVFP4 grupo 16 (77,248 %), afín 6-bit grupo 64 (15,450 %), afín 8-bit grupo 64 (5,958 %), BF16 (1,209 %), FP32 (0,135 %); media 5,224 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más `mtp.safetensors` para el borrador especulativo |
| Libreria | mlx |
| Tamano del repo | 17,3 GB |
| Tamano cargado | 16,94 GB (medido en M5 Max con oMLX) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card describe el modelo base como `inkling2_loop`, una arquitectura con expertos enrutados (routed experts) que concentran el 85,8 % del almacenamiento (14,779 GB) y una cabeza MTP/DSpark de decodificación especulativa (0,636 GB, 3,7 %). El resto se reparte entre atención, expertos compartidos y otras capas (0,831 GB) y embeddings más cabeza de salida (0,984 GB). Los expertos enrutados provienen de NVFP4 (modelopt) y se mantienen en NVFP4 tras la cuantización.

No hay datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible. Respecto al proceso de cuantización: se ejecutó el cuantizador oQe (afín) de oMLX con 128 muestras de calibración de 512 tokens, con `MLX_ENABLE_TF32=0` para que las matmuls float32 se ejecutaran a precisión completa. El autor indica que oMLX no tiene refinamiento oQe para `inkling2_loop`, por lo que no se aplicó ninguno. La cabeza MTP se copió sin cambios junto con su `mtp_config`, y la torre de visión se excluyó.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y código: en la prueba del autor, con temperatura 1,0, escribió un parser de duraciones ISO-8601 funcional cuyas cinco pruebas pasaron.
- Decodificación especulativa mediante la cabeza MTP/DSpark incluida, con aproximadamente el 76 % de tokens aceptados en la prueba en Apple silicon.
- Contexto largo: el modelo base admite hasta 1024K tokens, aunque el contexto efectivo depende de la memoria disponible.
- Solo texto: la torre de visión del modelo base no está incluida en este checkpoint.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales de contexto largo: el modelo puede mantener conversaciones con hasta cientos de miles de tokens de historial en equipos con 48 GB o más (499K en 48 GB, 852K en 64 GB, 1024K en 96 GB), lo que permite resumir o consultar documentos extensos sin truncar.
- Generación de código en local sobre Apple silicon: con 110–115 tokens/s en un M5 Max y una tasa de aceptación del 76 % del borrador especulativo, es viable un asistente de autocompletado o refactorización interactivo sin depender de la nube.
- Procesamiento de documentos técnicos: el contexto de 1024K permite ingerir manuales, normativa o repositorios completos y hacer preguntas sobre ellos en una sola pasada, siempre que la memoria del equipo lo permita.
- Prototipado de pipelines de decodificación especulativa: al incluir la cabeza MTP/DSpark y su configuración, sirve para investigar y medir tasas de aceptación de borradores en MLX.
- Evaluación de cuantizaciones mixtas: el desglose por formato (NVFP4, afín 6-bit, afín 8-bit, BF16, FP32) lo convierte en un caso de estudio para comparar precisión frente a tamaño en modelos MoE.
- Despliegue en estaciones de trabajo con memoria unificada: en Macs de 48–96 GB se puede servir como modelo local de propósito general con oMLX, con el guard de memoria equilibrado ajustando el contexto máximo según la RAM.
- Referencia para conversiones CUDA→MLX: el repositorio documenta el proceso de construcción con el conversor standalone de oMLX en Linux/CUDA, útil para reproducir la cuantización de otros checkpoints MLX desde máquinas NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no hay benchmarks de calidad; la única medición es una prueba de carga y generación en un Apple M5 Max (48 GB, macOS 27.2.1): tamaño cargado de 16,94 GB, decodificación de aproximadamente 110–115 tokens/s con batch 1 y una tasa de aceptación del borrador MTP del 76 %.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 16,94 GB de pesos cargados; la caché KV consume aproximadamente 4,0 GiB por cada 128K tokens en fp16.
- GPU recomendadas: el autor la probó en Apple M5 Max (48 GB). La cuantización se generó en una NVIDIA H200 (140 GiB), pero no se documenta ejecución en GPU NVIDIA.
- Encaje en consumer GPU: no disponible; el formato MLX está orientado a Apple silicon con memoria unificada. En Macs, según la tabla del autor con el guard de memoria equilibrado: 24 GB no cabe; 36 GB admite 146K (límite 2/3) o 234K (límite 75 %); 48 GB admite 499K; 64 GB admite 852K; 96 GB y 128 GB admiten los 1024K completos.
- Opciones de despliegue: oMLX (probado con la versión upstream `5872dbca`, mlx 0.32.5, mlx-lm 0.32.3.dev8, mlx-vlm 0.8.1). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 110–115 tokens/s en Apple M5 Max con batch 1; el resto de configuraciones no está medido.
- Nota: subir `iogpu.wired_limit_mb` en macOS amplía el contexto disponible por encima de los límites por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Inkling-2-Mini-oQ6e-mtp | 26,388B lógicos (5,224 bits/peso) | 1024K (limitado por RAM) | MLX safetensors, mixta NVFP4/afín 6/8-bit/BF16/FP32 | Apache 2.0 | Beta, sin benchmarks |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | 1024K | bfloat16 | Apache 2.0 | Modelo original |
| Otras cuantizaciones de Inkling-2-Mini | no disponible | 1024K | no disponible | Apache 2.0 | no disponible |

La única alternativa documentada en la información disponible es el modelo base en bfloat16, del que este checkpoint deriva y cuya licencia Apache 2.0 hereda. No hay datos de otros modelos comparables ni de sus rendimientos.

## Limitaciones y advertencias

- Estado beta: construido con el conversor standalone Linux/CUDA de oMLX, que no es una release oficial; solo se ha probado carga y generación en Apple silicon.
- Sin benchmarks de calidad: no hay evaluación de la pérdida de precisión frente al modelo base en bfloat16.
- Solo texto: la torre de visión del modelo original se ha excluido, por lo que no admite entradas de imagen.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- La cuantización no es byte-idéntica a una conversión en Mac: las matmuls float32 se ejecutaron sin TF32, a diferencia de las conversiones en GPU M5.
- No se aplicó refinamiento oQe a `inkling2_loop` porque oMLX no lo soporta para esa arquitectura.
- El contexto efectivo está limitado por la RAM del equipo: en Macs de 24 GB no cabe y en 36 GB el contexto máximo es de 146K–234K tokens según el límite de GPU configurado.
- La tasa de aceptación del 76 % del borrador MTP corresponde a una única prueba y puede variar según la tarea.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de las herramientas de cuantización empleadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/robrrrrt/Inkling-2-Mini-oQ6e-mtp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- oQ / oMLX: https://github.com/jundot/omlx
- Commit de oMLX usado: https://github.com/robrrrrt/omlx/commit/84f847b3d3785837fda26c4b6931ecb78d5dbcba
- Rama de trabajo CUDA standalone: rama `feat/standalone-cuda-oqh` en robrrrrt/omlx
- Fichero de construcción: `oq_build.json` en el repositorio
- Contenedor utilizado: `jundot/omlx-cuda-helper@sha256:512b97ed88b56b5e58881e329330e1184e3ec863059622b61d181bdbb4637599`
