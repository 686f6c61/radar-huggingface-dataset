# telchineslabs/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es una cuantización GGUF del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por telchineslabs bajo el método propietario Attention-Pinned (AP-IQ4_XS). El objetivo es ofrecer una versión de aproximadamente 14,61 GiB (15,69 GB) que quepa en GPUs de 16 GB de VRAM o en sistemas con memoria unificada, manteniendo la precisión en las proyecciones de atención para no degradar el tool calling multi-turno, la generación de código, el seguimiento de instrucciones y el contexto largo.

El modelo base es un transformer denso de 52 capas con un esquema de atención repetido `[Local, Local, Local, Global]` (39 capas con ventana deslizante SWA-2048 y RoPE θ=500.000, y 13 capas globales NoPE con GQA). La cuantización emplea 208 pines explícitos en tensores de atención a precisión mínima Q4_K o Q5_K, desplazando la reducción de bits restante hacia los pesos feed-forward, y calibra su imatrix sobre una mezcla con un 72,2% de tool calls nativos en formato Jinja, código y chat multi-turno.

La relevancia actual reside en que demuestra que una asignación selectiva de precisión por tipo de tensor permite comprimir un modelo de 30B a 4,50 bpw sin las pérdidas típicas de las cuantizaciones automáticas por tamaño objetivo, con una puntuación agrupada de 2037/2518 (80,90%) en cinco suites de evaluación, superando a Q4_K_M de bartowski (80,46%) y a la versión INT4 QAD de Meta (79,67%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas, atención híbrida `[Local, Local, Local, Global]` con GQA |
| Parametros totales | 27.854.794.240 (metadatos del Hub; el nombre comercial indica 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens (configuración de ejemplo con `-c 65536`); ventana deslizante SWA-2048 en 39 capas |
| Tipos de cuantizacion | GGUF AP-IQ4_XS (4,5012 bpw), con 208 tensores de atención fijados a Q4_K/Q5_K; el repositorio base ofrece otras variantes (UD-IQ4_XS, Q4_K_M, INT4 QAD) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); requiere mmproj-Muse-Glimmer-1.5-30B-BF16.gguf para entrada de imagen o vídeo |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con un patrón de atención que alterna tres capas locales por cada capa global: 39 capas de ventana deslizante SWA-2048 con RoPE θ=500.000 y 13 capas globales sin codificación posicional rotatoria (NoPE), con atención multi-cabeza agrupada (GQA). El checkpoint cuantizado se convirtió desde el BF16 de ggml-org/Muse-Glimmer-1.5-30B-GGUF, sobre la revisión base `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`.

La innovación técnica de esta ficha es el método Attention-Pinned: en lugar de dejar que la asignación automática `--target-size` aplique IQ2/IQ3 a los tensores `attn_gate` (que escalan la salida de atención antes de fusionarla con el flujo residual), se fijan 208 tensores de atención a Q4_K o Q5_K y se concentra la compresión en `ffn_gate`, `ffn_up` y `ffn_down`. La imatrix se calibró sobre una mezcla descontaminada de ctx=8192 con un 72,2% de tool calls nativos Jinja, código y chat multi-turno. El modelo soporta niveles de esfuerzo de razonamiento `low`, `medium`, `high` y `xhigh`, y dispone de borradores opcionales `dflash` para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`).
- Generación de código, evaluada en LiveCodeBench con 287 puntos (1,025× respecto a Q4_K_M de bartowski).
- Tool calling y function calling nativo en formato Jinja, con énfasis específico en fiabilidad multi-turno.
- Seguimiento de instrucciones evaluado en IFBench (453/456 puntos, 0,969× respecto a BF16).
- Contexto largo con 65.536 tokens y evaluación RULER-XL 180 (169 puntos, 0,980× respecto a BF16).
- Capacidades multimodales (image-text-to-text) si se empareja con el proyector mmproj-Muse-Glimmer-1.5-30B-BF16.gguf; este archivo GGUF contiene solo los pesos del modelo de lenguaje.
- Razonamiento multi-paso y comportamiento agéntico, con el nivel `xhigh` como opción por defecto de Meta para tareas complejas de código y agentes.
- Compatibilidad con endpoints y con Ollama y llama.cpp (b13665 o superior).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con 65.536 tokens de contexto y tool calling nativo, lo que permite integrar consultas a sistemas externos (pedidos, tickets, CRM) sin perder el estado de la conversación entre turnos.
- Generación de código en producción: con 287 puntos en LiveCodeBench y soporte de tool calling, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o corrección automática de errores.
- Agentes autónomos de múltiples pasos: el nivel de esfuerzo `xhigh` y la preservación de `attn_gate` a Q4_K/Q5_K mantienen el seguimiento del estado de turno y el comportamiento de parada, críticos en bucles agénticos.
- Asistente de análisis de documentos largos: con 65.536 tokens de contexto y 169 puntos en RULER-XL 180, es adecuado para resumir, extraer y razonar sobre contratos, informes técnicos o expedientes extensos.
- Despliegue en estaciones de trabajo con 16 GB de VRAM: al ocupar 14,61 GiB, cabe en GPUs consumer de gama alta (RTX 4080/4090 de 16-24 GB) o en equipos con memoria unificada (Apple Silicon de 16 GB o más), habilitando inferencia local de un modelo de 30B.
- Evaluación de modelos multimodales en local: emparejado con el proyector mmproj BF16, permite entrada de imagen y vídeo en entornos sin conexión para tareas de descripción, extracción de información visual o VQA.
- Investigación en cuantización: el repositorio incluye metodología detallada (208 pines, imatrix con 72,2% de tool calls, comparativa con cinco builds) que sirve como referencia reproducible para estudiar el impacto de la precisión selectiva por tipo de tensor.

## Benchmarks y rendimiento

Evaluaciones con 2.518 intentos por build, llama.cpp b13665, caché KV f16 sin cuantizar, plantilla Jinja nativa, muestreo temp=1.0, top_p=0.95, top_k=64 y 0 errores en tiempo de ejecución.

| Build | Tamaño (GiB / GB) | Prose KLD ↓ | mmlu-pro-1000 | mt400 (k=1) | ifbench (k=2) | livecodebench (k=2) | RULER-XL 180 (low) | Pooled 2.518 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| AP-IQ4_XS (este repo) | 14,61 / 15,69 | 0,012409 | 892 (0,943×) | 236 (0,950×) | 453 (0,969×) | 287 (1,025×) | 169 (0,980×) | 2037 (80,90%) |
| unsloth UD-IQ4_XS | 14,60 / 15,68 | 0,009547 | 891 (0,996×) | 230 (1,072×) | — | — | — | — |
| bartowski Q4_K_M | 16,12 / 17,31 | 0,009551 | 893 (0,995×) | 220 (1,043×) | 456 (1,000×) | 284 (1,000×) | 173 (0,879×) | 2026 (80,46%) |
| meta-int4 (QAD Q4_K) | 14,61 / 15,69 | 0,034768 | 876 (0,995×) | 238 (1,014×) | 451 (1,029×) | 278 (1,020×) | 163 (1,237×) | 2006 (79,67%) |
| BF16 ref | 51,90 / 55,73 | 0,000000 | 899 (1,000×) | 223 (1,000×) | — | — | 170 (1,000×) | — |

Los ratios de tokens (×) miden tokens de salida relativos a BF16 en mmlu-pro-1000, mt400 y RULER-XL 180, y relativos a bartowski Q4_K_M (3,46M / 3,15M) en ifbench y livecodebench. El subtotal de 1.400 intentos de unsloth UD-IQ4_XS es 1121/1400 = 80,07%, frente a 1128/1400 = 80,57% de AP-IQ4_XS; sus evaluaciones de ifbench, livecodebench y RULER-XL 180 están en curso. meta-int4 obtuvo 238/400 (1,014×) en mt400 con el mismo backend y 245/400 (1,009×) en un backend alternativo (2013/2518 = 79,94% pooled).

## Requisitos de hardware

- VRAM estimada: 14,61 GiB (15,69 GB) para los pesos en AP-IQ4_XS; con caché KV f16 y contexto de 65.536 tokens, el consumo real supera los 16 GB, por lo que en GPUs de 16 GB conviene reducir el contexto o cuantizar la caché KV.
- GPU recomendadas: RTX 4080/4090 (16-24 GB), RTX 3090 (24 GB), A100 40/80 GB, H100; el objetivo declarado por el autor es 16 GB de VRAM o memoria unificada.
- Cabe en GPU consumer de gama alta con 16 GB o más; en Apple Silicon con memoria unificada de 16 GB o superior.
- Opciones de despliegue: llama.cpp (b13665 o superior), llama-server, Ollama (`ollama run hf.co/telchineslabs/Muse-Glimmer-1.5-30B-GGUF:IQ4_XS`) y endpoints compatibles.
- Latencia y throughput: no disponibles; el repositorio publica ratios de tokens de salida relativos a BF16 y a Q4_K_M, pero no valores absolutos de tokens por segundo.
- Para entrada multimodal se requiere el proyector mmproj-Muse-Glimmer-1.5-30B-BF16.gguf de ggml-org/Muse-Glimmer-1.5-30B-GGUF, que añade VRAM adicional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Pooled 2.518) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Muse-Glimmer-1.5-30B AP-IQ4_XS (este repo) | 27,85B | 65.536 | 2037 (80,90%) | Apache 2.0 | GGUF en Hugging Face |
| Muse-Glimmer-1.5-30B UD-IQ4_XS (unsloth) | 27,85B | No disponible | 1121/1400 (80,07%) en subtotal | Apache 2.0 | GGUF en Hugging Face |
| Muse-Glimmer-1.5-30B Q4_K_M (bartowski) | 27,85B | No disponible | 2026 (80,46%) | Apache 2.0 | GGUF en Hugging Face |
| Muse-Glimmer-1.5-30B INT4 QAD (Meta) | 27,85B | No disponible | 2006 (79,67%) | Apache 2.0 | GGUF en Hugging Face |
| Muse-Glimmer-1.5-30B BF16 (referencia) | 27,85B | No disponible | No aplica (referencia) | Apache 2.0 | GGUF en ggml-org |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; el modelo es un transformer denso de 30B y debe tratarse con las precauciones habituales en producción.
- Limitaciones de contexto o idioma: los idiomas soportados no están declarados; el contexto máximo de 65.536 tokens puede no caber en 16 GB de VRAM con caché KV f16.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los pesos originales de meta-models.
- Este GGUF contiene solo los pesos del modelo de lenguaje; sin el proyector mmproj no ofrece capacidades de imagen ni vídeo.
- La cuantización AP-IQ4_XS tiene un Prose KLD de 0,012409, superior al de UD-IQ4_XS (0,009547) y Q4_K_M (0,009551), aunque compensa con mejor rendimiento en tareas de código y contexto largo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria amplia.
- El tamaño del repositorio (15,7 GB) y la fecha de creación (2026-12-31) deben verificarse antes de su uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/telchineslabs/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF BF16 de referencia: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
