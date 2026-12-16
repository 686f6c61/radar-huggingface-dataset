# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-11.2GB es una cuantización de 3,42 bits por parámetro del modelo base `thinkingmachines/Inkling-2-Mini`, un modelo de arquitectura MoE con 26,4B parámetros totales y 5,4B activos, publicado por el usuario shinmegamiboson mediante el método LookAtMyQuant v4. El resultado compila los 18,89 GB de pesos de texto originales en BF16 a 11,159 GB (10,39 GiB), manteniendo intacta la torre de visión de 636,6 MB en BF16, para un total de 11,796 GB en disco.

El modelo resuelve el problema de desplegar un MoE de 26,4B con capacidades de visión y razonamiento en hardware con VRAM limitada, tanto en Apple Silicon (vía MLX) como en NVIDIA CUDA (vía Triton). La cuantización emplea Rate-Constrained Optimization de una sola pasada con passthrough nativo de NVFP4 en los buckets de expertos más sensibles, y reduce la divergencia KL en 13 idiomas un 23% respecto a la build v5 anterior al mismo límite de bytes (de 0,0315 a 0,0243 nats/token).

Es relevante porque demuestra que un MoE grande con torre de visión puede caber en GPUs de consumo de gama alta con pérdida de calidad acotada y medible, y porque incluye decodificación especulativa sin pérdida mediante un drafter DSpark de 179 MB en 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con bucle recurrente de 24 capas físicas y 48 visitas lógicas) |
| Parametros totales | 26,4B |
| Parametros activos | 5,4B (a lo largo de 48 visitas lógicas de capa) |
| Longitud de contexto | no disponible (la evaluación menciona 16K multi-needle recall) |
| Tipos de cuantizacion | 3,42 bits/parámetro en pesos de texto (RCO v4 + NVFP4); torre de visión en BF16 sin cuantizar; drafter DSpark en 4 bits |
| Idiomas soportados | inglés y multilingüe (evaluado en 13 idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `trellis`; runtime LookAtMyQuant 0.8.7+) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 26,4B parámetros con 5,4B activos distribuidos en 48 visitas lógicas de capa. La arquitectura incluye un bucle recurrente de tres pasadas en las capas 6 a 17, donde cada capa física acumula curvatura de Hessian a lo largo de las tres visitas en lugar de aproximarla solo desde la pasada cero. El modelo base dispone además de una torre de visión en BF16 de 636,6 MB, que esta cuantización conserva sin modificar.

La cuantización LookAtMyQuant v4 compila el modelo desde una biblioteca candidata compartida de 24 capas y 48 visitas, calibrada sobre secuencias verificadas de prosa en inglés, código, 13 idiomas y trazas de razonamiento on-policy. El método aplica Rate-Constrained Optimization multi-visita para asignar anchos de bits de forma conjunta entre embeddings, proyecciones de atención, cabeza de salida y buckets de expertos bajo un límite exacto de bytes de texto, con passthrough nativo de NVFP4 en los buckets más sensibles. No se dispone de datos sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento de cadena larga, con modo de pensamiento de alto esfuerzo (límite de 8.192 tokens en la evaluación).
- Capacidad de visión: la torre BF16 intacta obtiene 4/4 en preguntas visuales de la suite de evaluación.
- Generación de código y matemáticas (evaluado con MATH-500, AIME, GPQA, MMLU-Pro).
- Soporte multilingüe (evaluado en 13 idiomas).
- Tool calling y comportamiento agéntico (clases de evaluación `tools` y `agentic`).
- Decodificación especulativa sin pérdida mediante el drafter DSpark de 179 MB en 4 bits (opcional, en Apple Silicon).
- Ejecución en Apple Silicon (MLX) y NVIDIA CUDA (Triton).

## Casos de uso

- Razonamiento matemático y científico en local: el modelo resuelve problemas de MATH-500 (77,5%) y AIME (48,3%) con modo de pensamiento activado, adecuado para entornos sin conexión a APIs externas.
- Asistente de código en estación de trabajo: la clase `code` presenta la menor divergencia KL (0,0410 nats/token), lo que indica que la cuantización preserva bien la generación de código; puede integrarse en editores o pipelines locales.
- Atención al cliente multilingüe: soporta 13 idiomas con divergencia KL de 0,0243 nats/token, suficiente para conversaciones multi-turno en producción.
- Agentes con tool calling: la clase `tools` tiene la mayor divergencia (0,1284 nats/token), por lo que es utilizable pero requiere validación adicional en flujos críticos de invocación de herramientas.
- Análisis de documentos con imágenes: la torre de visión intacta permite responder preguntas sobre capturas o diagramas sin cuantizar la parte visual.
- Recuperación de contexto largo: 16/16 en multi-needle recall a 16K, adecuado para resumen o QA sobre documentos extensos.
- Despliegue en Apple Silicon: con MLX y el drafter DSpark, puede ejecutarse en Macs con memoria unificada de 16 GB o más.

## Benchmarks y rendimiento

Divergencia KL retenida frente al profesor BF16 sin modificar (nats/token):

| Build | Tamano texto (GB) | Bits/param | KL ingles general | KL 13 idiomas | KL 6 clases | KL thinking |
|---|---:|---:|---:|---:|---:|---:|
| BF16 original | 18,89 | 5,80 | 0,0000 | 0,0000 | 0,0000 | 0,0000 |
| LookAtMyQuant 12,8 GB | 12,739 | 3,91 | 0,0106 | 0,0159 | 0,0597 | 0,0101 |
| **Este archivo (11,2 GB)** | **11,159** | **3,42** | **0,0166** | **0,0243** | **0,0741** | **0,0151** |
| LookAtMyQuant 8,9 GB | 8,849 | 2,72 | 0,0348 | 0,0497 | 0,0930 | 0,0296 |
| LookAtMyQuant 5,4 GB | 5,378 | 1,65 | 0,1169 | 0,1657 | 0,1591 | 0,1107 |

KL por clase de la build de 11,2 GB:

| Clase | KL (nats/token) |
|---|---:|
| Media 6 clases | 0,0741 |
| Razonamiento | 0,0465 |
| Multilingüe | 0,0754 |
| Prosa | 0,0646 |
| Agéntico | 0,0888 |
| Código | 0,0410 |
| Tool calling | 0,1284 |

Resultados de la suite de 1.206 ítems (build de 5,4 GB v4 frente a v5, con pensamiento de alto esfuerzo):

| Benchmark | v5 | v4 |
|---|---:|---:|
| Ítems resueltos | 766/1.206 (63,5%) | 938/1.206 (77,8%) |
| AIME | 10,0% | 48,3% |
| GPQA | 18,7% | 46,0% |
| MATH-500 | 62,0% | 77,5% |
| MMLU-Pro | 58,0% | 74,5% |
| Multi-needle 16K | 14/16 | 16/16 |

No se han publicado resultados de benchmarks específicos para esta build de 11,2 GB; los datos anteriores corresponden a la build de 5,4 GB y a las métricas de KL.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,8 GB en disco (11,159 GB de texto + 636,6 MB de visión); con caché KV y overhead del runtime, se recomienda al menos 14-16 GB de memoria.
- GPU recomendadas: NVIDIA A100, H100, RTX 4090 (24 GB) y RTX 3090 (24 GB) para CUDA con Triton; Apple Silicon con memoria unificada de 16 GB o más para MLX.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 16 GB o más.
- Opciones de despliegue: runtime `lookatmyquant` (0.8.7+) con backend MLX (Apple Silicon) o CUDA/Triton (NVIDIA); comandos `lamq generate` y `lamq chat`; drafter DSpark opcional para decodificación especulativa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (11,2 GB) | 26,4B totales / 5,4B activos | no disponible | no disponible | safetensors (trellis) | Hugging Face, 503 descargas |
| Inkling-2-Mini-LookAtMyQuant-12,8 GB | 26,4B / 5,4B | no disponible | no disponible | safetensors | Hugging Face |
| Inkling-2-Mini-LookAtMyQuant-8,9 GB | 26,4B / 5,4B | no disponible | no disponible | safetensors | Hugging Face |
| Inkling-2-Mini (BF16) | 26,4B / 5,4B | no disponible | no disponible | safetensors | Hugging Face |

La comparativa se limita a las builds del mismo método; no se dispone de datos de modelos alternativos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está disponible, por lo que no se puede confirmar el uso comercial; debe verificarse en el modelo base `thinkingmachines/Inkling-2-Mini`.
- La cuantización introduce pérdida medible: KL de 0,0166 nats/token en inglés general y 0,1284 en tool calling, la clase más degradada.
- El rendimiento en tool calling y flujos agénticos es el más afectado por la cuantización; conviene validar en producción.
- La longitud de contexto no está documentada; la evaluación solo menciona 16K multi-needle recall.
- Riesgo de alucinación no cuantificado en la información disponible.
- La build de 11,2 GB no tiene benchmarks de tareas publicados; los resultados de AIME, GPQA, MATH-500 y MMLU-Pro corresponden a la build de 5,4 GB.
- Requiere el runtime `lookatmyquant` 0.8.7 o superior; no es compatible con llama.cpp, vLLM u Ollama según la información disponible.
- El drafter DSpark solo se menciona para Apple Silicon; el soporte en CUDA no está confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build de 12,8 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Build de 8,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Build de 5,4 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Build de 4,7 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Build de 3,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
- Drafter DSpark: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Repositorio del runtime: https://github.com/ShinMegamiBoson/lookatmyquant
