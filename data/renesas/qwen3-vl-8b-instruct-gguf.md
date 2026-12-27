# Renesas/Qwen3-VL-8B-Instruct-GGUF

## Resumen
Renesas/Qwen3-VL-8B-Instruct-GGUF es una cuantización y empaquetado para GGUF del modelo multimodal Qwen/Qwen3-VL-8B-Instruct, orientada a su ejecución en la NPU NPX6 del SoC Renesas R-Car X5H mediante el SDK NPX_Toolkit (llama.cpp con backend NPU). El modelo resuelve tareas de image-text-to-text: descripción de imágenes, respuesta a preguntas visuales y conversación multimodal, con un total de 8.190.735.360 parámetros y pesos completos en precisión FP16/W8A8.

Es relevante porque demuestra la ejecución de un VLM de 8B parámetros en hardware de automoción embebido (R-Car X5H) sin GPU dedicada, ofreciendo una API compatible con OpenAI a través de llama-server y mediciones reproducibles de rendimiento y fidelidad numérica (KL divergence frente a CPU en F32). El repositorio hospeda el archivo W8A8 (row-scale Q8_0) generado con el propio SDK, mientras que los GGUF FP16 y el mmproj (codificador visual) se enlazan desde el repositorio oficial de Qwen en un commit concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal Qwen3-VL; se ejecuta con llama.cpp/NPX_Toolkit) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en los comandos de ejemplo del SDK; máximo del modelo base no disponible |
| Tipos de cuantización | FP16 (F16), W8A8 con row-scale Q8_0 (`--q8-0-row-scale --tensor-type ffn_down=f16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (incluye mmproj F16 para el codificador visual) |

## Arquitectura y entrenamiento
El modelo base es Qwen/Qwen3-VL-8B-Instruct, un VLM de tipo image-text-to-text con codificador visual (mmproj) y modelo de lenguaje acoplados. La información disponible no detalla la arquitectura interna (número de capas, atención, composición del dataset ni fases de entrenamiento, RLHF o DPO) del modelo original, por lo que esos datos figuran como no disponibles.

La innovación técnica del repositorio es el pipeline de cuantización y despliegue en NPU: los ficheros GGUF se ejecutan sobre la NPU NPX6 (12 cores, 1066 MHz) con el backend de llama.cpp incluido en NPX_Toolkit 1.0-rc5, con soporte de KV cache en memoria NPU (`NPX_MEMORY_MB=18432`), `-at f16`, `-fa on` (flash attention) y `-t 4`. El fichero W8A8 se construye a partir del FP16 mediante `llama-quantize` con escalado por filas, y se verifican los SHA-256 de todos los artefactos para reproducibilidad.

## Capacidades
- Generación de texto multimodal: descripción de imágenes y respuesta a instrucciones con una o varias imágenes (image-text-to-text).
- Conversación multi-turno en modo instruct/chat (pipeline `conversational`).
- Razonamiento y generación de código heredados del modelo Qwen3-VL-8B-Instruct (no se documentan detalles concretos en la model card del repositorio).
- Ejecución local en hardware embebido con API compatible con OpenAI mediante llama-server.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible (no documentado en la información proporcionada).
- Capacidades multilingües: no disponible.
- Capacidad especial: ejecución en la NPU NPX6 del Renesas R-Car X5H; codificador visual separado en mmproj F16.

## Casos de uso
- Asistencia visual en vehículo (automoción): usando el R-Car X5H con NPX_Toolkit, el modelo puede describir frames de cámara (por ejemplo, "Describe the image in one sentence") y alimentar sistemas de alerta o interacción del conductor. Es adecuado porque el despliegue está medido y soportado oficialmente en la NPU del propio SoC.
- Q&A visual embebido: integrar `llama-mtmd-cli` o `llama-server` con mmproj para responder preguntas sobre documentos o fotografías en un dispositivo con presupuesto de memoria NPU de 18 GB (`NPX_MEMORY_MB=18432`).
- Evaluación y benchmarking de plataformas NPU: usar `llama-bench` con pp512/tg64 y con 2048 tokens en caché para comparar configuraciones FP16 frente a W8A8 mediante métricas reproducibles (tok/s, KL divergence, porcentaje de mismo token top).
- Despliegue de un servidor multimodal con API OpenAI-compatible: ejecutar `llama-server` dentro de NPX_Toolkit para ofrecer descripción de imágenes y chat a aplicaciones cliente sin reescribir integraciones.
- Prototipado y verificación de cuantizaciones: reproducir el W8A8 desde el FP16 con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16` y validar con los SHA-256 publicados antes de comparar fidelidad (KL 6.5e-05 en FP16 frente a 0.031 en W8A8).
- Control de calidad de inferencia en producción: la métrica "same top token" (99.6% en FP16, 94.9% en W8A8) permite decidir si la cuantización W8A8 es aceptable para una aplicación sensible a la precisión a cambio de mayor throughput (6.13 tok/s frente a 4.22 tok/s).
- Generación de descripciones automáticas de imágenes en entornos de borde sin GPU: el modelo cabe en la memoria NPU configurada y evita depender de servicios en la nube.

## Benchmarks y rendimiento
Rendimiento medido en una instancia NPX6 NPU (12 cores, 1066 MHz), batch 1, con `llama-bench` pp512 (prefill) y tg64 (decode):

| SDK | Precisión | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL divergence vs CPU F32 | Mismo token top |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 4.22 | 250 | 6.5e-05 | 99.6% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 6.13 | 269 | 0.031 | 94.9% |

Con 2048 tokens ya en caché:

| SDK | Precisión | Decode (tok/s) | Prefill (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 3.24 | 188 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 4.29 | 204 |

La métrica de precisión es `llama-perplexity --kl-divergence` frente a CPU en F32 (6 x 256 tokens). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Hardware objetivo: Renesas R-Car X5H con NPU NPX6 (12 cores, 1066 MHz); el SDK se probó en xOS v4.32 con el driver de la NPU cargado.
- Memoria NPU: los comandos de referencia usan `NPX_MEMORY_MB=18432` (18 GB de presupuesto de memoria NPU).
- Tamaño de repositorio: 10.4 GB; el GGUF FP16 upstream y el mmproj F16 se descargan del repositorio de Qwen en el commit `f982a07`.
- GPU recomendadas: no disponible (el despliegue documentado no usa GPU; no se publican requisitos para GPU de escritorio o servidor).
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz` en el portal seguro de Renesas), con `llama-cli`, `llama-mtmd-cli`, `llama-server` (API compatible con OpenAI) y `llama-bench`. Formatos GGUF compatibles con llama.cpp en general, aunque solo se documenta y mide el backend NPU.
- Latencia y throughput: 4.22 tok/s (decode) y 250 tok/s (prefill 512) en FP16; 6.13 tok/s y 269 tok/s en W8A8; con 2048 tokens en caché, 3.24/188 tok/s (FP16) y 4.29/204 tok/s (W8A8).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión/rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/Qwen3-VL-8B-Instruct-GGUF | 8.190.735.360 | 4096 en ejemplos del SDK (máximo no disponible) | 4.22 tok/s decode FP16, 6.13 tok/s W8A8 en NPX6 | Apache-2.0 | Hugging Face (repo Renesas) |
| Qwen/Qwen3-VL-8B-Instruct | no disponible | no disponible | no disponible | Apache-2.0 (según base_model del repo) | Hugging Face (modelo original) |
| Qwen/Qwen3-VL-8B-Instruct-GGUF | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (proveedor de FP16 y mmproj medidos) |
| Otros VLM de 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con otros VLM de 8B fuera de la familia Qwen3-VL no está disponible en la información proporcionada.

## Limitaciones y advertencias
- El despliegue documentado está ligado a hardware y software concretos: Renesas R-Car X5H, xOS v4.32, NPX_Toolkit 1.0-rc5 y el driver de la NPU; no se garantiza funcionamiento ni rendimiento fuera de esa combinación.
- El SDK `npx-llm-b001-1.0-rc5.tgz` se distribuye a través del portal seguro de Renesas (requiere login myRenesas), por lo que no es de descarga pública directa.
- La cuantización W8A8 reduce la fidelidad: KL divergence 0.031 frente a 6.5e-05 en FP16 y porcentaje de mismo token top 94.9% frente a 99.6%; puede degradar tareas sensibles a la precisión.
- El modelo de 8B parámetros hereda el riesgo de alucinación típico de los VLM; se recomienda validación en tareas críticas.
- Idioma y sesgos conocidos: no disponible en la información proporcionada.
- La ventana de contexto máxima del modelo base no se especifica; los ejemplos usan `-c 4096`.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse la atribución y cumplirse las condiciones de la licencia del modelo base Qwen3-VL-8B-Instruct.
- El repositorio no aloja los pesos FP16 ni el mmproj: se enlazan al repositorio de Qwen en un commit específico (`f982a07`); cualquier cambio de ese upstream afecta a la reproducibilidad si no se fija la revisión.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/Renesas/Qwen3-VL-8B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- GGUF upstream (FP16 y mmproj, commit `f982a07`): https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF
- NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Getting started de NPX_Toolkit: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal de descarga del SDK (requiere login): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
