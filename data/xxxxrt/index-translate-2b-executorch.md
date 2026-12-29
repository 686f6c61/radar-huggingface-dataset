# XXXXRT/Index-Translate-2B-ExecuTorch

## Resumen

Index-Translate-2B-ExecuTorch es una exportación del modelo de traducción IndexTeam/Index-Translate-2B (2.000 millones de parámetros) a programas nativos de ExecuTorch 1.7.0, publicada por el usuario XXXXRT el 26 de diciembre de 2026. El paquete no contiene pesos en formato PyTorch convencional, sino binarios `.pte`/`.ptd` listos para ejecutarse en GPUs NVIDIA mediante CUDA, en CPUs x86-64 mediante XNNPACK, en Apple silicon mediante MLX y en GPUs compatibles con Vulkan.

El objetivo es facilitar el despliegue en *edge* y en hardware heterogéneo sin necesidad de un stack de Python pesado: cada variante cuantizada ocupa entre 1,1 GB y 1,7 GB (frente a 9,6 GB de la variante fp32 en CPU), con latencias de 1,38 ms por token en una H200 con `cuda-int4`. La calidad de traducción se mantiene muy cerca del checkpoint original: chrF++ medio de 44,17–44,83 frente a 44,53 del modelo base en Transformers.

Es relevante porque demuestra que un modelo de traducción de 2B con arquitectura híbrida (incluye capas *gated delta net*) puede exportarse a múltiples backends con cuantización int4 sin calibrar, a costa de renunciar a la traducción de imágenes que sí ofrece el modelo original. El contexto conjunto de prompt más traducción es de 8192 tokens en CUDA y de 4096 en el resto de backends.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No detallada en la información disponible; el modelo base Index-Translate-2B es un transformer híbrido con capas gated delta net (según se deduce de la descripción de la exportación Vulkan) |
| Parametros totales | 2B (según el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (prompt + traducción) en CUDA; 4096 tokens en el resto de backends |
| Tipos de cuantizacion | int4 con embeddings int8 (`cuda-int4`), bfloat16 (`cuda-bf16`), int4 con activaciones int8 (`cpu-8da4w`), float32 (`cpu-fp32`), int4 (`mlx-4w`, `vulkan-4w`), int4 con aritmética fp16 (`vulkan-4w-fp16`), bfloat16 (`mlx-bf16`) |
| Idiomas soportados | no disponibles (el prompt de destino se especifica en chino; los benchmarks cubren EN-ZH, ZH-EN, EN-JA y EN-DE) |
| Licencia | Apache 2.0 |
| Formato de pesos | Programas ExecuTorch (`.pte` y `.ptd`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base IndexTeam/Index-Translate-2B es un modelo de traducción de 2B de parámetros. La información de esta exportación únicamente indica que la variante Vulkan descompone las capas denominadas *gated delta net* en operadores nativos, lo que confirma la presencia de attention lineal / SSM híbrido en la arquitectura. No se detalla el número de capas, la dimensión de hidden state, el vocabulario ni la composición del dataset de entrenamiento del modelo base.

La exportación a ExecuTorch 1.7.0 se realiza sin datos de calibración (cuantización int4 estática directamente). Cada programa incluye código nativo para RTX 30 (sm_86), RTX 40 (sm_89), RTX 50 (sm_120) y H100/H200 (sm_90), más PTX de RTX 30 como respaldo. El tokenizador debe tomarse del `tokenizer.json` de este repositorio, ya que el del checkpoint base omite las etiquetas think y otros tokens especiales, lo que provoca derivas en la traducción si se usa uno genérico.

## Capacidades

- Traducción de texto entre varios pares (EN-ZH, ZH-EN, EN-JA, EN-DE en los benchmarks), con el idioma destino indicado en chino en el prompt.
- Soporte de instrucciones adicionales mediante `Translator.chat` en `run.py`, como glosarios o restricciones de estilo.
- Ejecución en GPU NVIDIA (CUDA), CPU x86-64 (XNNPACK), Apple silicon (MLX) y GPUs Vulkan.
- Prompt conjunto con la traducción de hasta 8192 tokens en CUDA y 4096 en el resto.
- No incluye traducción de imágenes (el modelo base sí la ofrece).
- No se menciona soporte de tool calling, agentes ni visión en esta exportación.

## Casos de uso

- Traducción local en equipos con GPU NVIDIA consumer: `cuda-int4` ocupa 1,7 GB y ejecuta en RTX 30 o posterior, útil para traducir documentos confidenciales sin salir a la nube.
- Traducción en servidores sin GPU: `cpu-8da4w` con XNNPACK ejecuta en CPUs x86-64 con 1,6 GB de disco y 32 ms por token en un Xeon 8480C de 8 hilos, adecuado para entornos de producción sin aceleradores.
- Aplicaciones en macOS: `mlx-4w` (1,1 GB) permite integrar traducción en apps de escritorio para Apple silicon con 17,7 ms por token en un M4.
- Traducción de segmentos cortos en hardware embebido o de bajo consumo: las variantes Vulkan de 1,1–1,3 GB son candidatas para GPUs integradas o móviles, aunque no se han probado en AMD, Intel ni móviles.
- Postprocesado de glosarios y terminología: `Translator.chat` acepta instrucciones adicionales, lo que permite fijar terminología de dominio sin reentrenar.
- Integración en pipelines de localización: el prompt puede incluir hasta 8192 tokens en CUDA, suficiente para traducir documentos largos en una sola pasada y mantener contexto de párrafo.

## Benchmarks y rendimiento

chrF++ medio sobre 240 segmentos de WMT24++ (60 por dirección EN-ZH, ZH-EN, EN-JA, EN-DE), decodificación greedy, una petición cada vez. El checkpoint original en Transformers obtiene 44,53.

| Variante | chrF++ | Primer token | Por token adicional | Memoria GPU / hilo | Hardware medido |
|---|---:|---:|---:|---|---|
| `cuda-int4` | 44,17 | 3,6 ms | 1,38 ms | 2,4 GB | H200 |
| `cuda-bf16` | 44,53 | 3,1 ms | 2,20 ms | 4,3 GB | H200 |
| `cpu-8da4w` | 44,83 | 179 ms | 32 ms | 8 hilos | Xeon 8480C |
| `cpu-fp32` | 41,30 (cada 4.º segmento) | 507 ms | 145 ms | 6 hilos | Xeon 8480C |
| `mlx-4w` | 44,18 | 89 ms | 17,7 ms | no disponible | M4 |
| `vulkan-4w-delta` | 44,44 | 66 ms | 18,5 ms | 1,7 GB | H200 |
| `vulkan-4w` | 40,73 (cada 4.º segmento) | 1,9 s | 45 ms | 1,7 GB | H200 |
| `vulkan-4w-fp16` | 40,60 (cada 4.º segmento) | 2,2 s | 52 ms | 1,5 GB | H200 |

En los segmentos evaluados cada 4.º, el modelo original obtiene 41,46 y `cuda-int4` obtiene 40,08. El código de RTX 30 compilado desde PTX en H200 tradujo los 240 segmentos con 44,00 (int4) y 44,59 (bfloat16), pero no se ha ejecutado en una RTX real.

## Requisitos de hardware

- GPU NVIDIA RTX 30 o posterior, H100/H200: variantes `cuda-int4` (1,7 GB de pesos, 2,4 GB de VRAM en H200) y `cuda-bf16` (3,9 GB, 4,3 GB de VRAM). Requiere CUDA build de torch y ExecuTorch, driver 580+, Linux x86-64 con glibc 2.34 y CPU con AVX2. RTX 20 y anteriores no están soportadas.
- CPU x86-64: `cpu-8da4w` (1,6 GB) y `cpu-fp32` (9,6 GB) mediante XNNPACK; rendimiento medido en Xeon 8480C.
- Apple silicon: `mlx-4w` (1,1 GB) y `mlx-bf16` (3,8 GB); la variante bf16 no se ha ejecutado.
- Vulkan: variantes de 1,1–1,3 GB; requiere compilar el backend desde el código fuente con `EXECUTORCH_BUILD_VULKAN=1`. `vulkan-4w-delta` necesita además compilar una librería nativa con el operador gated delta net.
- Windows: existe `cuda-int4/windows/model.pte` con código nativo para RTX 30, 40 y 50; no se ha ejecutado, solo verificado su código de GPU y las DLL necesarias.
- Despliegue: los programas se lanzan con `run.py` incluido en el repositorio; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI. Dependencias: `executorch==1.7.0`, `torch==2.16.0`, `tokenizers==0.23.3`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ | Licencia | Formato |
|---|---|---:|---:|---|---|
| Index-Translate-2B-ExecuTorch (`cuda-int4`) | 2B | 8192 | 44,17 | Apache 2.0 | ExecuTorch |
| Index-Translate-2B-ExecuTorch (`cpu-8da4w`) | 2B | 4096 | 44,83 | Apache 2.0 | ExecuTorch |
| IndexTeam/Index-Translate-2B (Transformers) | 2B | no disponible | 44,53 | Apache 2.0 | safetensors (checkpoint base) |

No se han proporcionado otros modelos comparables de la misma categoría en la información disponible.

## Limitaciones y advertencias

- No incluye traducción de imágenes, capacidad que sí ofrece el modelo base.
- El idioma destino se indica en chino en el prompt; no se documenta la lista completa de lenguas soportadas.
- El tokenizador del checkpoint base omite las etiquetas think y otros tokens especiales; es obligatorio usar el `tokenizer.json` de este repositorio.
- Las variantes `cpu-fp32`, `vulkan-4w` y `vulkan-4w-fp16` solo se evaluaron en uno de cada cuatro segmentos (chrF++ 41,30, 40,73 y 40,60 respectivamente).
- No se ha probado en ninguna GPU RTX real: el código para sm_86, sm_89 y sm_120 se compiló desde PTX en H200.
- El programa de Windows no se ha ejecutado.
- `mlx-bf16` se exportó pero no se ejecutó.
- Las variantes Vulkan solo se han probado en H200 en Linux, no en GPUs AMD, Intel ni móviles.
- La variante `vulkan-4w` sin delta requiere compilar una librería nativa adicional y procesa el prompt token a token, por lo que el tiempo hasta el primer token crece con la longitud del prompt (1,9 s en H200).
- Riesgo de sesgos y alucinaciones no evaluado en la información disponible; se trata de un modelo de traducción, con el riesgo de deriva en segmentos ambiguos o fuera de dominio.
- La exportación solo cubre texto; cualquier uso que requiera imagen debe acudir al checkpoint original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XXXXRT/Index-Translate-2B-ExecuTorch
- Modelo base: https://huggingface.co/IndexTeam/Index-Translate-2B
- Visual C++ Redistributable para Windows: https://aka.ms/vs/17/release/vc_redist.x64.exe
- Índice de paquetes CUDA de PyTorch: https://download.pytorch.org/whl/cu132
