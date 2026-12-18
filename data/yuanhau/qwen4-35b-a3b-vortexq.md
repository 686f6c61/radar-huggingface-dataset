# yuanhau/Qwen4-35B-A3B-VortexQ

## Resumen

Qwen4-35B-A3B-VortexQ es una compresión multimodal de ultra-bajo bit del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario yuanhau. Se trata de un backbone MoE de 35B parámetros totales y 3B activos, empaquetado en un formato propietario denominado VortexQ v2 Turbo que combina cuantización vectorial (VQ) con transformadas de Hadamard para reducir el peso del modelo a unos 7,50 GiB para el backbone de texto, 430 MiB para el codificador visual ViT de 27 capas en INT8 y 10,13 GiB para una tabla N-gram PLE de 160 millones de filas que se mapea en memoria del host sin consumir VRAM.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de 35B con dos contextos simultáneos de 64K tokens en una GPU consumer de 12 GB (RTX 3060, sm_86), con un pico de 9,00 GiB de VRAM y velocidades de decodificación de 64,38 tok/s en modo multimodal y 69,02 tok/s en modo solo texto. Para ello requiere un motor C++17/CUDA independiente (vortexq) que no depende de PyTorch, vLLM, llama.cpp ni cuBLAS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con backbone de texto y codificador visual ViT de 27 capas (INT8) + merger |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | Hasta 65.536 tokens por slot; soporta 2 slots simultaneos con KV en INT4 |
| Tipos de cuantizacion | VortexQ v2 Turbo: 1.625 bpw en expertos (H8-VQ15), 2.125 bpw en edge/embed, 4.25 bpw en attention/HC/head; vision en INT8; tabla N-gram en INT4 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Propietario VortexQ: `.vxq` (backbone de texto), `.vxv` (vision), `.int4` (tabla N-gram) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35B parámetros totales con 3B activos. La compresión VortexQ v2 Turbo aplica cuantización vectorial con transformadas de Hadamard a distintas partes de la red con presupuestos de bits diferenciados: 1.625 bits por peso (bpw) para los expertos MoE, 2.125 bpw para capas de embedding y edge, y 4.25 bpw para atención, HC y cabeza de salida. El codificador visual es un ViT de 27 capas cuantizado a INT8 con merger, y se acompaña de una tabla N-gram PLE de capa 1 con 160 millones de filas en INT4 que reside en memoria del host (mmap) y no ocupa VRAM.

No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre innovaciones de entrenamiento específicas. La model card indica que el motor y compresor VortexQ fue construido con ayuda de Gemini 4 Neon, pero no detalla el pipeline de cuantización ni los datos de calibración.

## Capacidades

- Generación de texto y razonamiento en ingles y chino.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante el codificador ViT de 27 capas.
- Procesamiento multimodal con dos contextos simultáneos de hasta 65.536 tokens cada uno (KV en INT4).
- Ejecución en GPU consumer de 12 GB mediante el motor CUDA propietario vortexq.
- No se especifica soporte de tool calling, function calling, agentes o modo de razonamiento extendido en la información disponible.
- Capacidades multilingües limitadas a ingles y chino según los tags de la model card.

## Casos de uso

- Descripción y análisis de imágenes en local: el modelo puede procesar una imagen junto con una instrucción de texto y generar una descripción detallada, aprovechando el codificador ViT INT8 y el contexto de hasta 64K tokens para incluir documentos extensos junto a la imagen.
- Atención al cliente multimodal en ingles o chino: con dos slots de 64K tokens es posible mantener dos conversaciones simultáneas con historial largo, aunque la licencia Apache 2.0 permite uso comercial.
- Procesamiento de documentos con imágenes: extracción de información de capturas, diagramas o páginas escaneadas combinando el ViT con el backbone MoE, con la tabla N-gram en host mmap para no consumir VRAM adicional.
- Investigación en cuantización extrema: el formato VortexQ v2 Turbo con 1.625 bpw en expertos sirve como referencia reproducible para estudiar el impacto de la cuantización vectorial con Hadamard en modelos MoE.
- Despliegue en estaciones de trabajo con GPU de 12 GB: ejecución de un modelo de 35B en una RTX 3060 con 9,00 GiB de VRAM en modo multimodal y dos contextos de 64K, útil cuando no hay acceso a GPUs de datacenter.
- Generación de texto en ingles y chino con contexto largo: el modo solo texto alcanza 69,02 tok/s de decodificación con 7,88 GiB de VRAM, adecuado para tareas de resumen o generación sobre documentos extensos.
- Evaluación comparativa de motores de inferencia: el motor vortexq (C++17/CUDA sin PyTorch, vLLM ni llama.cpp) permite medir latencia y throughput frente a otras pilas de inferencia en hardware consumer.

## Benchmarks y rendimiento

La model card incluye datos de rendimiento medidos en una NVIDIA RTX 3060 de 12 GB (sm_86):

| Modo | VRAM GPU | Prefill | Decode |
|---|---|---|---|
| Multimodal Vision + dos contextos de 64K (`--slots 2 -c 65536`, KV INT4) | 9,00 / 11,63 GiB (2,63 GiB libres) | 106,6 tok/s | 64,38 tok/s |
| Solo texto (`-c 4096`) | 7,88 / 11,63 GiB (3,75 GiB libres) | 104,3 tok/s | 69,02 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 7,88 GiB en modo solo texto con contexto de 4.096 tokens; 9,00 GiB en modo multimodal con dos contextos de 64K y KV en INT4. La tabla N-gram INT4 (10,13 GiB) se mapea en memoria del host y no consume VRAM.
- GPU recomendadas: la model card solo documenta pruebas en NVIDIA RTX 3060 de 12 GB (sm_86); no se especifican otras GPUs compatibles.
- Cabe en GPU consumer de 12 GB (RTX 3060) con 2,63 GiB libres en el modo más exigente documentado.
- Opciones de despliegue: motor propietario vortexq (C++17/CUDA, binario nativo de 1,6 MB, sin PyTorch, vLLM, llama.cpp ni cuBLAS), compilado con `make qwen4 ARCH=sm_86`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 106,6 tok/s y decode de 64,38 tok/s en modo multimodal; prefill de 104,3 tok/s y decode de 69,02 tok/s en modo solo texto, medidos en RTX 3060.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Rendimiento documentado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VortexQ | 35B totales / 3B activos (MoE) | Hasta 2 x 65.536 tokens (KV INT4) | Apache 2.0 | VortexQ (.vxq/.vxv/.int4), motor vortexq | 64,38 tok/s decode multimodal en RTX 3060 12 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | No disponible | No disponible | No disponible | No disponible |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada; la única referencia es el modelo base Qwen/Qwen4-35B-A3B, del que no se detallan especificaciones propias.

## Limitaciones y advertencias

- La cuantización extrema (1.625 bpw en expertos MoE) puede degradar la calidad de generación respecto al modelo base; no se han publicado evaluaciones de calidad que lo cuantifiquen.
- El formato VortexQ es propietario y solo es compatible con el motor vortexq; no se indica soporte en vLLM, llama.cpp, Ollama o TGI, lo que limita la integración en pilas estándar.
- Idiomas soportados limitados a ingles y chino según los tags; no se documenta rendimiento en castellano.
- No se especifican sesgos conocidos, tasas de alucinación ni datos de entrenamiento del modelo base.
- La model card indica que el motor fue construido con Gemini 4 Neon; no se detalla el proceso de calibración ni la reproducibilidad de la cuantización.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay evidencia de validación por terceros.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones del modelo base Qwen4-35B-A3B no se detallan en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/yuanhau/Qwen4-35B-A3B-VortexQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor y compresor VortexQ: https://github.com/hpware/vortexq
