# superbolt-labs/Muse-Glimmer-1.5-30B-NVFP4-Flare

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-Flare es un núcleo de ejecución precompilado de Hyperflare (`flare`) para el modelo multimodal Muse-Glimmer-1.5-30B en precisión NVFP4, publicado por SuperBolt Labs a partir de los pesos de `meta-models/Muse-Glimmer-1.5-30B-NVFP4` (Meta, Apache 2.0). Incorpora el drafter QAT NVFP4 DFlash-2 (`k=7`) para decodificación especulativa, la torre de visión nativa con `image_concurrency=1` y una caché KV en FP8 con capacidad de 1.253.376 tokens.

El artefacto está compilado específicamente para NVIDIA RTX 5090 y arquitecturas Blackwell SM120 (`gb202`, `gb202-tp1`), con el objetivo de reducir la fricción de despliegue: no requiere exportación local ni recompilación, sino ejecutar directamente el core firmado con `flare >= 0.7.8`. El repositorio ocupa 21,3 GB y los pesos residentes cargan en 3,8 s.

Su relevancia actual es práctica: permite servir un modelo multimodal de 30B en una única GPU de consumo (RTX 5090) con throughput agregado de hasta 1.817,7 tok/s a `C=16` y contexto de 8K, y prefill en frío de 4.593 tok/s a 128K, unas cifras que hasta hace poco exigían hardware de centro de datos o configuraciones multi-GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión nativa y drafter especulativo DFlash-2; no se detalla si es denso o MoE |
| Parámetros totales | 30B (según el nombre del modelo; el desglose por componentes no está disponible) |
| Parámetros activos | No disponible |
| Longitud de contexto | 128K verificados en benchmarks de prefill (hasta 126.776 tokens de ISL); caché KV con capacidad de 1.253.376 tokens en FP8 |
| Tipos de cuantización | NVFP4 (pesos nativos y drafter QAT NVFP4); caché KV en FP8. Otras cuantizaciones no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Nucleo precompilado de Hyperflare (`flare 0.7.8`, 3 firmas, `gb202-tp1`); no se indica formato safetensors o GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 30B parámetros del catálogo de Meta en cuantización NVFP4 (4 bits de punto flotante con escalado por bloque, orientado a la ruta Tensor Core de Blackwell). Sobre esa base, SuperBolt Labs compila un core Hyperflare que integra tres piezas: los pesos NVFP4 del modelo, un drafter QAT NVFP4 de tipo DFlash-2 con tamaño de ventana `k=7` que genera borradores de decodificación especulativa, y la torre de visión que permite entrada de imágenes junto con texto.

La ejecución está optimizada para una sola GPU con `gb202-tp1`: `prefill_chunk=1024`, `image_concurrency=1` y presets de concurrencia compilados de `C=4` (baja latencia) y `C=16` (alto rendimiento). La caché KV se almacena en FP8 con 132 slots de snapshot, lo que da 8,7 GiB de ocupación y una ventana nominal de 1,25M tokens. Los pesos del modelo base proceden de un proceso QAT de Meta (el nombre del repositorio incluye NVFP4, y la model card cita "Meta QAT NVFP4 DFlash-2 assistant"), pero no se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO: esos datos no están disponibles en la documentación publicada.

## Capacidades

- Generación de texto multimodal: entrada de imágenes y texto, salida de texto (pipeline `image-text-to-text`).
- Decodificación especulativa: drafter DFlash-2 con `k=7` incluido en el core, activado por el runtime.
- Razonamiento y conversación multi-turno con ventanas que llegan a 128K tokens (verificado).
- Atención sobre contexto largo: prefill estable hasta 126.776 tokens sin degradación observada en las mediciones de prefill publicadas.
- Concurrencia de sesiones: presets de hasta 16 conexiones por GPU (`C=16`).
- Cuantización en runtime: pesos NVFP4 y caché KV en FP8, sin reconversión.
- Tool calling / function calling: no disponible en la información publicada.
- Capacidades de agente o multi-step reasoning: no disponible en la información publicada.
- Idiomas concretos: no disponible.

## Casos de uso

- Servicio de chat multimodal en una RTX 5090: el modelo procesa imágenes y texto con un TTFT de 1,06 s para 8K tokens de entrada y sostiene hasta 16 sesiones concurrentes a razón de 113,6 tok/s por usuario. Es adecuado porque no requiere exportación local ni compilación adicional.
- Asistencia sobre documentos extensos: la caché KV en FP8 con 1,25M tokens permite mantener ventanas de 128K dentro de 8,7 GiB de VRAM. Se usaría para resumir informes, contratos o logs extensos sin particionado manual.
- Análisis de imágenes en producción: la torre de visión nativa con `image_concurrency=1` sirve para clasificación, descripción y extracción de información de capturas o documentos escaneados.
- Prototipado de agentes con contexto largo: los TTFT de 4,59 tok/s a 128K y de 7,75 tok/s a 8K permiten iterar sobre prompts con mucho contexto pre-rellenado sin esperar minutos.
- Despliegue en estación de trabajo de desarrollador: el core firmado y precompilado evita configurar el stack de compilación; basta `flare run ... --gpus 0 --max-concurrency 4` para un preset de baja latencia (814,8 tok/s agregados a 8K, `C=4`).
- Canal de orientación técnica con imágenes: casos como diagnóstico visual de errores de software (capturas de pantalla de trazas) o interpretación de diagramas de arquitectura, aprovechando la ventana de contexto para incluir código y documentación junto a la imagen.

## Benchmarks y rendimiento

Datos publicados por el autor en RTX 5090 (`gb202-tp1`), throughput de decodificación agregado y por usuario:

| Contexto de prompt | `C=1` | `C=4` (agregado / usuario) | `C=8` (agregado / usuario) | `C=16` (agregado / usuario) |
|---|---:|---:|---:|---:|
| 0 | 245,7 tok/s | 672,9 / 168,2 | 1193,8 / 149,2 | 1701,5 / 106,3 |
| 8K | 246,6 tok/s | 814,8 / 203,7 | 1399,2 / 174,9 | 1817,7 / 113,6 |
| 32K | 330,8 tok/s | 810,7 / 202,7 | 1333,4 / 166,7 | 1712,5 / 107,0 |

Prefill en frío (`C=1`):

| Contexto | ISL (tokens) | Prefill | TTFT |
|---|---:|---:|---:|
| 8K | 8.201 | 7.749 tok/s | 1,06 s |
| 32K | 31.915 | 6.368 tok/s | 5,01 s |
| 64K | 63.545 | 5.914 tok/s | 10,74 s |
| 128K | 126.776 | 4.593 tok/s | 27,60 s |

No hay datos publicados de MMLU, HumanEval, GSM8K ni de calidad por tarea en la información disponible.

## Requisitos de hardware

- GPU: NVIDIA RTX 5090 (Blackwell SM120, `gb202`), una sola tarjeta; la compilación está dirigida a `gb202-tp1`. No se garantiza funcionamiento en otras arquitecturas.
- VRAM: los pesos residentes ocupan 19,8 GiB y la caché KV en FP8 otros 8,7 GiB, lo que suma unos 28,5 GiB; cabe en los 32 GiB de la RTX 5090 según el gráfico de asignación del autor.
- Carga en memoria: 3,8 s para los pesos.
- Consumo de pesos en disco: 21,3 GB de repositorio.
- Despliegue: runtime Hyperflare `flare 0.7.8` (sin modificar). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; NVFP4 con este formato de core precompilado depende de `flare` y de SM120.
- Latencia: TTFT de 1,06 s a 8K y 27,60 s a 128K; decodificación de 245,7 tok/s a `C=1` en contexto 0 y hasta 1.817,7 tok/s agregados a `C=16` en 8K.
- Concurrencia: presets compilados de `C=4` (normal) y `C=16` (alta), con `image_concurrency=1` y `prefill_chunk=1024`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-Flare | 30B | 128K verificados (KV de 1,25M) | NVFP4 + KV FP8 | Apache 2.0 | RTX 5090 / SM120 |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | No disponible | NVFP4 | Apache 2.0 | Genérico (peso base sin compilar) |
| Alternativas de 30B cuantizadas para GPU de consumo | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación rigurosa disponible es frente al modelo base del que deriva, `meta-models/Muse-Glimmer-1.5-30B-NVFP4`: el core de SuperBolt añade el drafter especulativo, la torre de visión y la caché KV en FP8 junto con los binarios firmados, mientras que el repositorio base solo contiene los pesos NVFP4. No hay datos suficientes en la información proporcionada para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Dependencia de hardware exclusivo: el core está compilado para `gb202-tp1` (RTX 5090, SM120). No se documenta ejecución en H100, A100 ni GPUs anteriores.
- Compatibilidad de runtime: requiere `flare >= 0.7.8`. Otros servidores de inferencia (vLLM, llama.cpp, TGI) no están soportados según la documentación.
- Concurrencia de imagen fijada en 1 (`image_concurrency=1`): las cargas con múltiples imágenes simultáneas pueden serializarse.
- La caché KV en FP8 puede introducir pérdida de precisión frente a FP16 en contextos muy largos; el autor no publica evaluación de degradación de calidad.
- Licencia Apache 2.0 permite uso comercial, pero al ser una obra derivada se recomienda heredar el aviso de atribución a Meta y revisar los términos del modelo base.
- Repositorio sin métricas de comunidad (0 descargas, 0 me gusta) en el momento de la consulta; la verificación independiente de rendimiento y calidad es mínima.
- No hay información sobre sesgos, idiomas soportados ni evaluación de alucinación; el modelo puede alucinar como cualquier LLM de esta escala.
- Las cifras de rendimiento provienen únicamente del autor (SuperBolt Labs) y no están replicadas por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-NVFP4-Flare
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Colección `Muse Glimmer 1.5 30B`: https://huggingface.co/collections/superbolt-labs/muse-glimmer-15-30b-6b26c85c95e8b631cc36c6eb
- Recetas de servicio: https://github.com/superbolt-labs/recipes/tree/main/models/meta/muse-glimmer-1.5-30b
- Runtime Hyperflare: https://github.com/local-inference-lab/hyperflare
- Pull request de compilación: https://github.com/local-inference-lab/hyperflare-recipes/pull/588
- Perfil del autor: https://huggingface.co/superbolt-labs
- Gráfica de throughput: https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-NVFP4-Flare/resolve/main/assets/throughput_light.png
- Gráfica de prefill y VRAM: https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-NVFP4-Flare/resolve/main/assets/prefill_kv_light.png
