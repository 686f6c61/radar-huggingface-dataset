# rickybrent/Gemma-4-31B-IT-NVFP4-HYPERFLARE-TP1-gb10

## Resumen

Este repositorio no es un modelo entrenado desde cero, sino un paquete de despliegue firmado para el runtime Hyperflare v0.7.5 que sirve Gemma 4 31B IT en cuantización NVFP4 sobre una NVIDIA DGX Spark (GB10, SM121, 128 GB de memoria unificada, arm64) con paralelismo tensorial TP1. El checkpoint base es `nvidia/Gemma-4-31B-IT-NVFP4` (cuantización ModelOpt NVFP4 de `google/gemma-4-31B-it`), acompañado del draft especulativo `google/gemma-4-31B-it-assistant`.

El paquete resuelve un problema muy concreto: ejecutar un modelo multimodal de 31B con ventana de 262.144 tokens y caché KV en BF16 sin cuantizar dentro de los 128 GB de memoria unificada de un DGX Spark, manteniendo concurrencia para peticiones de texto e imagen. La innovación principal es la gestión de memoria: 964.096 tokens de pool KV en BF16 (93 slots de snapshot compartidos, 76,75 GiB de presupuesto de caché con 4 GiB reservados para el host), suficiente para tres conversaciones completas de 262K con concurrencia 4.

Es relevante ahora porque demuestra que un modelo de esa escala y contexto puede servirse en hardware de escritorio de NVIDIA con arm64, usando decodificación especulativa MTP (22,8 tok/s en C1, 3,17× sobre la tasa base de 7,2 tok/s) y sin necesidad de un runner personalizado: el binario oficial `flare` v0.7.5 para linux-arm64 sirve el paquete directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas de atención deslizante circular y capas globales paginadas; 50 capas sliding + 10 capas globales |
| Parametros totales | 31B (según denominación del checkpoint base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens por petición |
| Tipos de cuantizacion | NVFP4 en MLP; atención y torre de visión en BF16; caché KV en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (license_name: apache-license-2.0, license_link: https://ai.google.dev/gemma/apache_2); el campo license figura como "other" en los metadatos |
| Formato de pesos | safetensors (revisión `gb10-tp1`), paquete firmado con publisher.json para el runtime Hyperflare |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 31B IT, un transformer multimodal de 31B parámetros con torre de visión y pipeline image-text-to-text. La cuantización NVFP4 de NVIDIA (ModelOpt) se aplica a las capas MLP, mientras que la atención y la torre de visión permanecen en BF16. La atención combina 50 capas de atención deslizante circular con 10 capas globales paginadas, lo que permite ventanas de 262.144 tokens con un pool KV compartido de 964.096 tokens en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La innovación técnica destacable de este paquete es la decodificación especulativa MTP con el draft `google/gemma-4-31B-it-assistant` (`--mtp-draft-tokens 5`, anchos 1/2/4/6, `consume_inputs=True`), que eleva el decode C1 de 7,2 a 22,8 tok/s, y la inclusión de grafos con y sin MTP (`--include-no-mtp`) para alternar en tiempo de ejecución.

## Capacidades

- Generación de texto y razonamiento conversacional (variante IT, instruction-tuned).
- Comprensión de imágenes y texto (pipeline image-text-to-text, torre de visión en BF16).
- Contexto largo de hasta 262.144 tokens por petición, con caché KV en BF16 sin cuantizar.
- Concurrencia de 4 peticiones de texto y 4 peticiones de imagen preparadas.
- Decodificación especulativa MTP para acelerar la generación en un solo flujo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no listados).
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistente documental de contexto largo: el modelo puede procesar conversaciones de hasta 262.144 tokens por petición, y el pool KV de 964.096 tokens permite mantener tres conversaciones completas simultáneas con concurrencia 4, adecuado para análisis de contratos, informes o bases de código extensas en una única sesión.
- Análisis de imágenes en producción: con la torre de visión en BF16 y 4 peticiones de imagen concurrentes preparadas, se puede usar para clasificación y descripción de imágenes, extracción de datos de capturas o revisión visual de documentos en un flujo por lotes.
- Despliegue en estación de trabajo con DGX Spark: el paquete está validado para GB10/SM121 con 128 GB de memoria unificada, lo que permite servir el modelo en local con `flare run` y el flag `--memory-limit=-4G` para reservar 4 GiB al sistema operativo.
- Inferencia interactiva de baja concurrencia: la decodificación especulativa MTP alcanza 22,8 tok/s en C1 (3,17× sobre la tasa base de 7,2 tok/s), adecuada para asistentes de chat individuales donde la latencia percibida importa.
- Evaluación de cuantización NVFP4: el paquete sirve como referencia reproducible para comparar NVFP4 en MLP con BF16 en atención y KV, útil para investigadores que estudian el impacto de la cuantización en calidad y memoria.
- Integración vía API HTTP local: `flare run` expone un servidor en `--host 127.0.0.1 --port 8000` con `--served-model-name Gemma-4-31B`, lo que permite conectar el modelo a aplicaciones internas mediante una API compatible con el ecosistema de inferencia.
- Pipeline multimodal con contexto largo: la combinación de visión y 262K de contexto permite tareas como resumir vídeos convertidos a secuencias de fotogramas o analizar series de documentos escaneados con preguntas sobre el conjunto completo.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son de inferencia del paquete:

| Metrica | Valor |
|---|---|
| Decode C1 con MTP (`v0.7.5`) | 22,8 tok/s |
| Decode C1 sin MTP (`--mtp-draft-tokens 0`) | 7,2 tok/s |
| Mejora MTP C1 | 3,17× (+46% frente a 15,6 tok/s de v0.4.1) |
| Pool KV BF16 (`--memory-limit=-4G`) | 964.096 tokens · 93 slots · 76,75 GiB |
| Pool KV en v0.4.1 (referencia) | 909.824 tokens · 87 slots · 73,40 GiB |
| Concurrencia | 4 texto · 4 imagen preparadas |
| Prefill chunk | 4.096 tokens |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el paquete está dimensionado para 128 GB de memoria unificada en DGX Spark (GB10, SM121, arm64); el repositorio ocupa 33,9 GB y el presupuesto de caché KV es de 76,75 GiB con 4 GiB reservados al host.
- GPU recomendadas: NVIDIA DGX Spark (GB10, SM121) con arm64 y TP1; no hay datos de despliegue en A100, H100 ni RTX 4090 en la información proporcionada.
- GPU de consumo: no disponible; el paquete está específicamente validado para GB10, no para tarjetas consumer x86.
- Opciones de despliegue: runtime oficial Hyperflare `flare` v0.7.5 para linux-arm64 (`flare-linux-arm64.tgz`), con `flare download` / `flare run` o descarga previa con Hugging Face CLI (`hf download ... --revision gb10-tp1`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 22,8 tok/s en decode C1 con MTP y 7,2 tok/s sin MTP; no se publican cifras de C2/C4 ni de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rickybrent/Gemma-4-31B-IT-NVFP4-HYPERFLARE-TP1-gb10 | 31B | 262.144 | 22,8 tok/s C1 con MTP | Apache 2.0 (campo license: other) | Hugging Face, revisión `gb10-tp1` |
| nvidia/Gemma-4-31B-IT-NVFP4 | 31B | no disponible | no disponible | no disponible | Hugging Face (checkpoint base) |
| google/gemma-4-31B-it | 31B | no disponible | no disponible | no disponible | Hugging Face (modelo original) |
| google/gemma-4-31B-it-assistant | no disponible | no disponible | no disponible | no disponible | Hugging Face (draft especulativo) |

La comparativa se limita a la familia Gemma 4 porque la información proporcionada no incluye datos de modelos alternativos de otros proveedores.

## Limitaciones y advertencias

- El paquete está validado exclusivamente para DGX Spark (GB10, SM121, arm64) con TP1; no hay evidencia de funcionamiento en otras GPU o arquitecturas.
- La licencia aparece como "other" en los metadatos de Hugging Face con `license_name: apache-license-2.0` y enlace a la licencia de Google; conviene verificar los términos aplicables antes de uso comercial.
- El autor declara explícitamente que es un proyecto personal, no un producto de Google, y no reclama autoría sobre el modelo, la cuantización, el runtime ni los kernels.
- La revisión `main` solo contiene metadatos y artefactos de benchmark; el payload real está en la revisión `gb10-tp1`, por lo que es necesario descargar esa revisión concreta.
- El paquete depende del binario oficial `flare` v0.7.5 para linux-arm64; versiones anteriores del runtime no sirven este paquete sin el ejecutable de vista previa incluido.
- No se dispone de información sobre sesgos, tasas de alucinación, idiomas soportados ni evaluaciones de calidad del modelo base en la información proporcionada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente y poco validado por la comunidad.
- La caché KV en BF16 sin cuantizar consume 76,75 GiB del presupuesto de memoria; reducir `--memory-limit` o aumentar la concurrencia más allá de 4 puede agotar la memoria unificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rickybrent/Gemma-4-31B-IT-NVFP4-HYPERFLARE-TP1-gb10
- Revisión con el payload: https://huggingface.co/rickybrent/Gemma-4-31B-IT-NVFP4-HYPERFLARE-TP1-gb10/blob/gb10-tp1/README.md
- Checkpoint base: https://huggingface.co/nvidia/Gemma-4-31B-IT-NVFP4
- Modelo original: https://huggingface.co/google/gemma-4-31B-it
- Draft especulativo: https://huggingface.co/google/gemma-4-31B-it-assistant
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Release v0.7.5: https://github.com/NVIDIA/hyperflare-inference/releases/tag/v0.7.5
- Documentación de contenedores de servicio: https://github.com/NVIDIA/hyperflare-inference/blob/main/docs/packaging-and-release.md#serving-container
- Recetas de Hyperflare: https://github.com/local-inference-lab/hyperflare-recipes
- Licencia: https://ai.google.dev/gemma/apache_2
