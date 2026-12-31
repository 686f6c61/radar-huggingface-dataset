# TaoTern/Taollite-T1-GGUF

## Resumen

Taollite-T1-GGUF es la distribución en un único archivo GGUF (cuantización Q4_K_M) de Taollite-T1, un modelo de lenguaje de tipo Mixture-of-Experts con 55.520.711.572 parámetros totales (etiquetado por el autor como 35B-A3B) desarrollado por TaoTern. Su rasgo diferencial es la incorporación de Taotern Engram Attention (TEA), un mecanismo de atención con caché KV de memoria estrictamente O(1) que permite ventanas de contexto lógicas de hasta 1.048.576 tokens sin que el consumo de VRAM crezca con la longitud del contexto. El modelo está pensado para cargas de trabajo de contexto masivo: razonamiento de largo alcance, análisis de repositorios de código completos y conversaciones multi-turno extensas.

La arquitectura combina un backbone híbrido de 40 capas (30 capas de Gated DeltaNet y 10 capas de atención completa con GQA 16Q/2KV y dimensión de cabeza 256), 256 expertos en configuración MoE, un flujo mHC de 4 vías y PLE (probablemente embeddings posicionales aprendidos), más 50 tensores de saliencia TEA-Natural entrenados exclusivamente con datos reales de código y web, sin datos sintéticos. El modelo se publica bajo licencia Apache 2.0 y soporta inglés, chino y capacidades multilingües.

Su relevancia actual radica en que resuelve un cuello de botella clásico de la inferencia de contexto largo: la explosión de memoria de la caché KV. Según el autor, en una única GPU RTX 5090 de 32 GiB se pueden servir hasta 112 sesiones concurrentes con contexto de 1M de tokens, con un throughput declarado de 2.491,3 tok/s por HTTP a B=112.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 40 capas (30× Gated DeltaNet + 10× Full-Attention en capas 3, 7, 11, 15, 19, 23, 27, 31, 35, 39), GQA 16Q/2KV, D=256, MoE de 256 expertos, 4-stream mHC, PLE, más Taotern Engram Attention (TEA) |
| Parametros totales | 55.520.711.572 (etiquetado como 35B-A3B por el autor) |
| Parametros activos | No disponible (el autor indica "35B-A3B" pero no desglosa el número exacto de parámetros activos) |
| Longitud de contexto | Hasta 1.048.576 tokens (contexto lógico con caché KV O(1)) |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada en este repo) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo de 30,65 GiB / 32,91 GB, 932 tensores, sin shards) |

## Arquitectura y entrenamiento

Taollite-T1 parte de un backbone híbrido de 40 capas que alterna 30 capas de Gated DeltaNet (un mecanismo de estado recurrente lineal) con 10 capas de atención completa situadas en las capas 3, 7, 11, 15, 19, 23, 27, 31, 35 y 39. La atención completa usa GQA con 16 cabezas de consulta y 2 de clave/valor, con dimensión de cabeza 256. Sobre ese backbone se añade un MoE de 256 expertos, un flujo mHC de 4 vías y PLE. El autor cita como base arquitectónica el backbone de "Qwen4-35B-A3B", aunque no se detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

La innovación principal es Taotern Engram Attention (TEA), implementada de forma nativa en un fork de llama.cpp (`src/llama-tea-memory.{h,cpp}`) y en un fork de vLLM (`--attention-backend TAOTERN_ENGRAM`). TEA organiza la memoria en tres niveles: (1) sinks de atención exactos para los primeros N_sink = 8 tokens; (2) un anillo local deduplicado con los W_local tokens recientes (128 en modo de alta concurrencia, 2.048 en modo agente de código por defecto); y (3) un banco asociativo elástico de B micro-buckets × W = 16 slots con estadísticas elipsoidales por bucket. La admisión de tokens en el nivel 3 es desacoplada, con una "diversity floor" semántica y relleno por Top-K global de saliencia. Además, se incorpora una cabeza de saliencia TEA-Natural de 2,65M parámetros (0,007% del total) entrenada exclusivamente con streams reales de código y web, sin needles sintéticos. El fork de llama.cpp también introduce un estado recurrente Gated DeltaNet en FP16 que reduce la VRAM del estado de 5.047,5 MiB a 2.647,5 MiB a B=80. No se detalla si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generación de texto y razonamiento de nivel avanzado, con resultados declarados de 80,30% en GPQA Diamond y 97,67% en GSM8K.
- Generación de código con 73,17% pass@1 en HumanEval y 61,67% en Terminal-Bench-Lite (dato citado en la model card).
- Contexto de hasta 1.048.576 tokens con caché KV de memoria constante, orientado a recuperación dispersa de largo alcance y análisis de repositorios completos.
- Soporte multilingüe con foco en inglés y chino.
- Capacidad de conversación multi-turno y modo agente de código (W_local = 2.048 por defecto).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp.
- No se menciona soporte explícito de tool calling, function calling, visión, audio ni modo de razonamiento con etiquetas think en la información disponible.
- El autor advierte que, con capacidad de slots acotada por encima de 1M de tokens, TEA está diseñada para recuperación dispersa de largo alcance y no para recuerdo literal de hechos densos arbitrarios.

## Casos de uso

- Análisis de repositorios de código completos: el modelo puede cargar un repositorio entero dentro de la ventana de 1M de tokens y responder preguntas sobre arquitectura, dependencias o bugs sin fragmentar el contexto, gracias a la caché KV O(1) y al modo agente de código con W_local = 2.048.
- Servicio multi-sesión de contexto masivo: en una sola RTX 5090 de 32 GiB se pueden atender hasta 80-112 sesiones concurrentes de 1M de tokens cada una, lo que lo hace adecuado para plataformas de chat o asistentes con memoria de conversación muy extensa.
- Razonamiento científico de nivel avanzado: con 80,30% en GPQA Diamond, es apto para asistencia en preguntas de posgrado en ciencias, análisis de literatura técnica y resolución de problemas complejos.
- Resolución de problemas matemáticos: con 97,67% en GSM8K, puede integrarse en pipelines de tutoría automática o verificación de cálculos paso a paso.
- Generación y revisión de código en producción: con 73,17% pass@1 en HumanEval y 61,67% en Terminal-Bench-Lite, puede usarse en pipelines de CI/CD para generación de tests, revisión de pull requests o agentes de terminal.
- Procesamiento de documentos largos: la perplejidad declarada de 8,595 a 32K (mejor que la atención completa con 8,627) indica buen comportamiento en documentos web largos, útil para resumen y extracción sobre contratos, informes o expedientes extensos.
- Despliegue en hardware de consumo: al caber en una RTX 5090 de 32 GiB con Q4_K_M y ofrecer 223,2 tok/s a B=1 por HTTP, es viable para prototipos y despliegues locales de investigación.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| GPQA Diamond | Accuracy | 80,30% | 159/198, zero truncation |
| GSM8K | Accuracy | 97,67% | 293/300 |
| HumanEval | Pass@1 | 73,17% | 120/164 |
| Held-Out Natural Web Corpus (32K, 10 docs) | Perplexity | 8,595 | TEA-Natural 8K; la atención completa obtiene 8,627 |
| Terminal-Bench-Lite | No especificado | 61,67% | Citado en la model card, sin entrada en model-index |

Rendimiento de servicio declarado en 1× RTX 5090 con todos los slots a 1.048.576 de contexto (verificado por el autor con `llama-throughput-lab`):

| Escenario | Throughput HTTP | Throughput llama-batched-bench |
|---|---|---|
| B = 1 | 223,2 tok/s (245,3 tok/s CLI, sin SpecDec) | No disponible |
| B = 80 | 2.291,9 tok/s | 3.132,2 tok/s |
| B = 112 | 2.491,3 tok/s (117,44M de contexto lógico total) | 3.245,6 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos Q4_K_M ocupan aproximadamente 20 GiB de VRAM (con el stream PLE de la capa 1 servido de forma limpia). El archivo GGUF completo pesa 30,65 GiB / 32,91 GB.
- GPU recomendadas: NVIDIA RTX 5090 de 32 GiB (configuración verificada por el autor para hasta 112 sesiones concurrentes de 1M de contexto). No se publican datos para A100, H100 u otras GPU.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GiB. No hay datos sobre RTX 4090 (24 GiB) u otras tarjetas de consumo.
- Opciones de despliegue: llama.cpp (fork nativo `Taotern/llama.cpp`, rama `feat/taotern-engram-attention`, con TEA KV O(1) y GDN en FP16 activados automáticamente) y vLLM V1 (fork `Taotern/vllm` con `--attention-backend TAOTERN_ENGRAM`). El autor menciona soporte para CUDA, Metal, Vulkan y CPU.
- Latencia y throughput estimados: 223,2 tok/s a B=1 por HTTP (245,3 tok/s por CLI, sin decodificación especulativa); 2.291,9 tok/s a B=80; 2.491,3 tok/s a B=112, todos con contexto de 1M por slot en una RTX 5090.
- Reducción de VRAM del estado recurrente: el estado Gated DeltaNet en FP16 baja de 5.047,5 MiB a 2.647,5 MiB a B=80.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoría en la información proporcionada. El autor cita como base arquitectónica el backbone de "Qwen4-35B-A3B", pero no se incluyen resultados de benchmarks de ese modelo ni de otras alternativas para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Datos comparativos |
|---|---|---|---|---|
| Taollite-T1-GGUF | 55.520.711.572 (35B-A3B) | 1.048.576 | Apache 2.0 | GPQA 80,30%, GSM8K 97,67%, HumanEval 73,17% |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); no hay evaluación independiente publicada.
- La recuperación con capacidad de slots acotada por encima de 1M de tokens está diseñada para recuperación dispersa de largo alcance, no para recuerdo literal de hechos densos arbitrarios; el autor lo advierte explícitamente.
- La cabeza TEA-Natural tiene solo 2,65M parámetros (0,007% del total), por lo que su capacidad de selección de saliencia es limitada.
- No hay información sobre sesgos conocidos, tasa de alucinación ni comportamiento fuera de inglés y chino.
- El modelo requiere forks específicos de llama.cpp o vLLM para aprovechar TEA y la caché KV O(1); en implementaciones estándar el comportamiento con contextos de 1M no está garantizado.
- No se detallan los datos de entrenamiento, el número de tokens ni si hubo fases de alineamiento (RLHF/DPO), lo que dificulta evaluar riesgos de seguridad y sesgo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el paper técnico está anunciado como "coming soon"; la madurez del ecosistema de soporte es limitada.
- La licencia Apache 2.0 permite uso comercial, pero las dependencias (forks de llama.cpp y vLLM) deben revisarse por separado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/TaoTern/Taollite-T1-GGUF
- Repositorio principal (safetensors, EAGLE-3, vLLM): https://huggingface.co/Taotern/Taollite-T1
- Fork de llama.cpp: https://github.com/Taotern/llama.cpp (rama `feat/taotern-engram-attention`)
- Fork de vLLM: https://github.com/Taotern/vllm
- Paper técnico: anunciado como "coming soon", sin enlace disponible
