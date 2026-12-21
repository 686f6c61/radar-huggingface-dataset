# pujiimr/Qwen4-35B-A3B-WiSP-4bit

## Resumen

Qwen4-35B-A3B-WiSP-4bit es un ExpertStore pre-cuantizado en 4 bits (group=128) del modelo Qwen/Qwen4-35B-A3B-FP8, publicado por el usuario pujiimr bajo licencia Apache 2.0. Se trata de un artefacto de cuantizacion especializado para el runtime WiSP, no de un modelo entrenado desde cero: empaqueta los 10.240 expertos MoE del modelo base en un pool GPU de 4 bits de 15,9 GiB, mientras que los embeddings N-gram por capa (PLE, ~20B parametros) permanecen en RAM de CPU.

El modelo base es un hibrido MoE de 57B parametros totales (32B de expertos MoE + 20B de PLE + 5B de atencion hibrida) con 3B parametros activos por token. La propuesta principal de este repositorio es permitir el servicio completo de 40 usuarios concurrentes con continuous batching en una unica GPU de 24 GB (22,79 GiB de VRAM medidas), algo relevante para despliegues de inferencia con presupuesto de memoria ajustado.

Su interes actual radica en las tecnicas de inferencia que integra: decodificacion especulativa nativa en 4 bits con MTP y SuffixDecoding, cacheado de prefijos hibrido disperso, atencion de prefijo compartido por lotes (Hydragen) y CUDA Graphs por bucket de batch, todo orientado a escenarios con prefijos compartidos largos como herramientas o prompts de sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 30 capas Gated DeltaNet + 10 capas Full Attention (QSA), con MoE y Per-Layer N-gram Embeddings (PLE) |
| Parametros totales | 57B (32B expertos MoE + 20B PLE + 5B atencion hibrida) |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | 81.920 tokens en SharedPagedKV INT8 (1.280 paginas); escenarios medidos con 18K-20K tokens |
| Tipos de cuantizacion | 4-bit con group=128 en el ExpertStore; FP8 en el modelo base; KV cache en INT8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ExpertStore WiSP (libreria wisp-runtime); tamano del repo 17,5 GB |

## Arquitectura y entrenamiento

El modelo base combina dos mecanismos de secuencia: 30 capas Gated DeltaNet (una variante de atencion lineal con estado recurrente) y 10 capas de Full Attention QSA. Sobre esa columna vertebral se anade una capa MoE con 10.240 expertos y un modulo PLE de embeddings N-gram por capa de aproximadamente 20B parametros. El checkpoint publicado no incluye entrenamiento nuevo: es una conversion del modelo FP8 de Qwen a un ExpertStore de 4 bits con cuantizacion por grupos de 128.

Las innovaciones tecnicas del runtime que acompana a este artefacto son varias. Por un lado, la decodificacion especulativa nativa en 4 bits con MTP (carga `mtp.layers.0.*` con +0,40 GiB de VRAM) y SuffixDecoding, con un verificador sin perdida `K=4` y rollback bit-exacto de DeltaNet/PLE, que reporta un 65,5% de aceptacion en 3 pasos. Por otro, el cacheado de prefijos hibrido disperso (arXiv:2605.05219), que guarda snapshots de los estados de las 30 capas DeltaNet y del PLE (~70 MB en RAM de CPU) junto a las paginas INT8 de SharedPagedKV en fronteras de LCP y de la etiqueta de fin de turno. Ademas, la atencion de prefijo compartido por lotes tipo Hydragen (arXiv:2402.05099) lee las paginas KV compartidas de 20K-40K una sola vez para todos los usuarios concurrentes, y el padding con gate cero en Triton Gated DeltaNet permite prefill por lotes de longitud variable en una sola pasada con diferencia de salida `0.00e+00`.

## Capacidades

- Generacion de texto autoregresiva con decodificacion especulativa (MTP + SuffixDecoding) y verificacion sin perdida.
- Razonamiento y generacion de codigo en contextos largos: el escenario medido de 18K tokens es explicitamente de coding.
- Tool calling compatible con la API de OpenAI (`tools`/`tool_calls`).
- Continuous batching de hasta 40 usuarios concurrentes con router prefix-aware.
- Cacheado de prefijos compartidos con reutilizacion del 97,2% en escenarios de herramientas compartidas.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un prompt de sistema y herramientas compartidas entre usuarios; el cacheado de prefijos reutiliza el 97,2% de las paginas KV, reduciendo el TTFT a 1,92-4,14 s con 10-40 usuarios concurrentes.
- Asistentes de programacion con contexto largo: con 18K tokens de codigo en contexto, el modelo sostiene 80,5-105,1 tok/s en un solo usuario gracias a la decodificacion especulativa nativa en 4 bits.
- Despliegue en una unica GPU de 24 GB: el ExpertStore cabe en 22,79 GiB de VRAM con 40 usuarios en lote, lo que permite servir el modelo en tarjetas consumer de gama alta o en instancias A100 compartidas.
- Agentes con tool calling en pipelines internos: la API compatible con OpenAI y la autenticacion por Bearer (`WISP_API_KEY`) facilitan la integracion con frameworks de agentes existentes sin adaptadores propios.
- Servicio multi-tenant con prefijos compartidos: el router prefix-aware y la atencion Hydragen estan disenados para escenarios donde muchos usuarios comparten el mismo bloque de herramientas o instrucciones de sistema de 20K-40K tokens.
- Monitorizacion y operacion en produccion: expone `/metrics` en formato Prometheus y se despliega con `Dockerfile` y `deploy/docker-compose.qwen4.yml`, lo que encaja en entornos con observabilidad ya montada.
- Evaluacion de tecnicas de inferencia: el repositorio sirve como banco de pruebas reproducible para decodificacion especulativa en 4 bits, cacheado hibrido de estados recurrentes y atencion de prefijo compartido.

## Benchmarks y rendimiento

Los datos publicados en la model card son mediciones de throughput y latencia del runtime, no benchmarks de calidad del modelo (no hay MMLU, HumanEval ni GSM8K).

| Escenario | Throughput agregado | p50 TTFT | max TTFT | Reutilizacion de prefijo | Errores |
|---|---:|---:|---:|---:|---:|
| 1 usuario @ 18K coding (MTP nativo 4-bit + Suffix + grafo K=4) | 80,5-105,1 tok/s | 0,50 s | 0,56 s | 99%+ | 0 |
| 10 usuarios x 20K herramientas compartidas (caliente) | 147,9 tok/s | 1,92 s | 1,93 s | 97,2% (320 paginas) | 0 |
| 20 usuarios x 20K herramientas compartidas (caliente) | 202,5 tok/s | 2,71 s | 2,72 s | 97,2% (320 paginas) | 0 |
| 40 usuarios x 20K herramientas compartidas (caliente) | 250,9 tok/s | 4,14 s | 4,48 s | 97,2% (320 paginas) | 0 |

Medido en NVIDIA A100 con 22,8 GiB de VRAM, SSE compatible con OpenAI y router prefix-aware. Aceptacion de la decodificacion especulativa: 65,5% en 3 pasos. Decode con CUDA Graph: 0,038 ms por capa.

## Requisitos de hardware

- VRAM estimada: 22,79 GiB para el servicio completo con 40 usuarios en lote, incluyendo el pool de expertos de 15,9 GiB, el MTP (+0,40 GiB) y la KV cache INT8 de 1.280 paginas.
- GPU recomendadas: NVIDIA A100 (configuracion medida); cualquier GPU con al menos 24 GB de VRAM y soporte de Triton y CUDA Graphs.
- Cabe en GPU consumer: si, en tarjetas de 24 GB como la RTX 4090, siempre que el runtime y las kernels Triton funcionen en la arquitectura correspondiente (no verificado en la informacion disponible).
- RAM de CPU: necesaria para los ~20B parametros de PLE y los snapshots de prefijo (~70 MB por prefijo cacheado).
- Opciones de despliegue: runtime WiSP (`wisp-runtime`, `scripts/serve_qwen4.py`), API compatible con OpenAI, `Dockerfile` y `deploy/docker-compose.qwen4.yml`, router prefix-aware (`scripts/router.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (80,5-105,1 tok/s con 1 usuario a 18K; 250,9 tok/s agregados con 40 usuarios).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-WiSP-4bit (este) | 57B totales / 3B activos | 81.920 tokens (KV INT8) | 4-bit group=128 | Apache 2.0 | Hugging Face, runtime WiSP |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 57B totales / 3B activos | no disponible | FP8 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B en BF16/FP16 | 57B totales / 3B activos | no disponible | 16-bit | Apache 2.0 | no disponible en la informacion |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada. La comparativa relevante es frente al modelo base FP8: este artefacto reduce el almacenamiento de expertos a 4 bits y anade el runtime de servicio, a cambio de depender de la libreria `wisp-runtime` y de un formato de pesos propietario.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar por separado el modelo base Qwen/Qwen4-35B-A3B-FP8 para configuracion y pesos no-expertos.
- Dependencia fuerte del runtime: solo funciona con `wisp-runtime` (libreria `wisp-runtime`, kernels Triton, CUDA Graphs); no hay pesos GGUF ni safetensors estandar para otros motores.
- El repositorio tiene 42 descargas y 0 likes, y fue creado en diciembre de 2026: es un artefacto reciente y poco validado por la comunidad.
- Los benchmarks publicados miden rendimiento del runtime, no calidad del modelo; no hay evaluaciones de MMLU, HumanEval ni GSM8K en la informacion disponible.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue sin verificar el modelo base.
- Riesgo de alucinacion y sesgos: no hay informacion especifica; deben evaluarse sobre el modelo base Qwen4-35B-A3B.
- La cuantizacion a 4 bits con group=128 puede degradar la calidad frente al modelo FP8; no se publican mediciones de perdida de precision.
- La licencia Apache 2.0 permite uso comercial, pero el cumplimiento debe verificarse tambien en el modelo base y en las dependencias del runtime.
- La memoria disponible para KV cache (1.280 paginas = 81.920 tokens) se comparte entre todos los usuarios concurrentes; con 40 usuarios a 20K tokens el margen es ajustado.
- El soporte de la GPU objetivo depende de la disponibilidad de kernels Triton y CUDA Graphs en esa arquitectura; solo se ha medido en A100.

## Enlaces

- Hugging Face: https://huggingface.co/pujiimr/Qwen4-35B-A3B-WiSP-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio del runtime: https://github.com/imronpuji/wisp-runtime
- Paper de cacheado de prefijos hibrido disperso: https://arxiv.org/abs/2605.05219
- Paper de Hydragen (atencion de prefijo compartido): https://arxiv.org/abs/2402.05099
