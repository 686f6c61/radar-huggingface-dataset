# SolsticeAI/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización NVFP4 del modelo Qwen4-35B-A3B desarrollado por el equipo Qwen, publicada por SolsticeAI. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades multimodales (image-text-to-text), cuantizado en formato FP4 E2M1 para los expertos enrutados mediante la librería llm-compressor y el formato compressed-tensors, pensado para su despliegue en vLLM sobre hardware Blackwell. El checkpoint resultante ocupa 46,91 GB y mantiene en BF16 todos los componentes sensibles a la precisión (atención, expertos compartidos, routers, embeddings, vision encoder y capa MTP).

La relevancia de esta ficha radica en que documenta una cuantización agresiva a 4 bits con métricas de degradación medidas de forma reproducible (perplejidad, KLD y acuerdo top-1 frente al modelo BF16), algo poco habitual en cuantizaciones publicadas. El modelo base emplea una arquitectura híbrida con Gated DeltaNet y QSA en la atención, además de una tabla n-gram/PLE que en esta versión se sustituye por la versión FP8 oficial de Qwen para reducir el tamaño del repositorio.

El modelo conserva la licencia Apache-2.0 del original y está orientado a entornos de inferencia con GPU Blackwell de 96 GB, donde el esquema NVFP4 permite aprovechar los kernels MarlinExperts de vLLM. No se han publicado descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Gated DeltaNet + QSA en atención, expertos enrutados y expertos compartidos, hyper-connections y capa MTP/NextN |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | No disponible (el nombre indica 3B activos, sin confirmación en la información proporcionada) |
| Longitud de contexto | No disponible (el ejemplo de uso configura max_model_len=4096) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1) en pesos de expertos enrutados con escala FP8 E4M3 por grupo de 16 y escala global FP32; tabla n-gram/PLE en FP8 E4M3; resto en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, esquema nvfp4-pack-quantized), 28 archivos safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos por capa en las proyecciones gate, up y down. La atención combina Gated DeltaNet y QSA, e incorpora mecanismos como hyper-connections y una capa MTP (NextN) para decodificación especulativa. Dispone además de una tabla n-gram/PLE de gran tamaño (unos 20,5 GB en FP8) que en esta cuantización se copia byte a byte desde la versión FP8 oficial de Qwen.

Esta versión concreta no ha sido reentrenada: es una cuantización post-entrenamiento sin datos (data-free PTQ) realizada con llm-compressor 0.15.0 mediante el método model_free_ptq y el esquema NVFP4 de pesos, con compressed-tensors 0.20.1. Solo se cuantizan los expertos enrutados; el resto de tensores (1258 tensores no-expertos) se mantienen idénticos en BF16 al modelo original. No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens ni procesos de RLHF/DPO en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con modo thinking activable o desactivable mediante parámetros del chat template.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con vision encoder incluido en BF16 en el checkpoint.
- Generación de código: los ejemplos de verificación incluyen una función de Fibonacci iterativa funcional.
- Razonamiento científico y factual: se cita una respuesta correcta sobre dispersión de Rayleigh y sobre la capital de Francia.
- Soporte multilingüe limitado a inglés y chino según los metadatos del modelo.
- Capacidad de decodificación especulativa mediante la capa MTP/NextN conservada en el checkpoint.
- No se documenta soporte explícito de tool calling ni de flujos de agentes en la información disponible.

## Casos de uso

- Despliegue de inferencia multimodal en producción sobre GPU Blackwell: el esquema NVFP4 con kernels MarlinExperts de vLLM permite servir el modelo en una única RTX PRO 6000 de 96 GB, reduciendo el coste de memoria frente a BF16.
- Asistentes conversacionales en inglés y chino: el modelo gestiona diálogos multi-turno con modo thinking configurable, adecuado para atención al cliente o asistentes internos en estas dos lenguas.
- Generación de código asistida: los ejemplos de verificación muestran salidas correctas en tareas de programación, por lo que puede integrarse en herramientas de autocompletado o revisión de código.
- Procesamiento de documentos con imagen: al incluir vision encoder, puede emplearse en tareas de extracción de información de capturas, formularios o figuras.
- Experimentación e investigación en cuantización: el repositorio incluye recetas, scripts y logs de reproducción, lo que lo hace útil para estudiar la degradación de modelos MoE a 4 bits.
- Evaluación comparativa de formatos: junto con las variantes GGUF, MLX y MXFP4 del mismo autor, permite contrastar calidad y rendimiento entre esquemas de cuantización sobre el mismo modelo base.
- Inferencia con contexto moderado en entornos con memoria limitada: la tabla n-gram puede descargarse a RAM del host (unos 20,5 GB en FP8) para liberar VRAM.

## Benchmarks y rendimiento

Mediciones del autor sobre WikiText-2 raw test (40 chunks de 1024 tokens), comparando BF16 frente a NVFP4 en vLLM sobre una RTX PRO 6000 Blackwell:

| Metrica | BF16 | NVFP4 |
|---|---|---|
| Perplejidad | 7,895 | 7,957 |
| KLD medio top-20 vs BF16 (nats) | 0 | 0,1475 |
| KLD mediano top-20 | — | 0,0548 |
| KLD P99 top-20 | — | 1,185 |
| Acuerdo top-1 con BF16 | 100% | 88,78% |
| Tiempo de carga | — | 119 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El KLD reportado se calcula sobre el top-20 de BF16 y no es comparable con métricas de vocabulario completo de llama.cpp.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 46,91 GB; con la tabla n-gram descargada a RAM del host (unos 20,5 GB en FP8) el consumo en GPU se reduce, aunque no se especifica la cifra exacta.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB), única configuración probada por el autor. Otras GPU Blackwell con soporte NVFP4 podrían ser compatibles.
- No cabe en GPU de consumo convencionales (RTX 4090, 24 GB) por el tamaño del checkpoint y la necesidad de kernels NVFP4.
- Despliegue: vLLM con la imagen oficial `vllm/vllm-openai:qwen4` (versión 0.1.dev26393+gf247de72b). Se requiere trust_remote_code y configuración engram_config con cpu_offload.
- Latencia y throughput: no disponibles; el autor solo reporta un tiempo de carga de 119 s y que la ejecución de prueba usó enforce_eager=True.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolsticeAI/Qwen4-35B-A3B-NVFP4 | 56,8B totales | No disponible | NVFP4 (expertos) + BF16 | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B totales | No disponible | BF16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | No disponible | No disponible | FP8 | Apache-2.0 | Hugging Face |
| SolsticeAI/Qwen4-35B-A3B-GGUF | 56,8B totales | No disponible | GGUF (varias) | Apache-2.0 | Hugging Face, llama.cpp |
| SolsticeAI/Qwen4-35B-A3B-MXFP4 | 56,8B totales | No disponible | MXFP4 | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de la tabla de calidad frente a BF16 incluida en la model card.

## Limitaciones y advertencias

- Solo se soportan inglés y chino; no hay cobertura documentada de castellano.
- La cuantización NVFP4 introduce degradación medible: perplejidad de 7,957 frente a 7,895 en BF16 y acuerdo top-1 del 88,78%, con una cola de KLD P99 de 1,185 que indica divergencias puntuales.
- El esquema depende de kernels específicos (MarlinExperts con nvfp4) y de una versión concreta de vLLM; puede no funcionar en versiones estables ni en otras GPU sin soporte NVFP4.
- La tabla n-gram/PLE es muy grande (unos 20,5 GB en FP8) y requiere descarga a RAM del host, lo que condiciona el despliegue en entornos con memoria limitada.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo ni de robustez.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias (vLLM, compressed-tensors, llm-compressor).
- No se han publicado descargas ni validación por parte de la comunidad en el momento de la ficha; la reproducibilidad depende de los scripts incluidos en el repositorio.
- El contexto máximo no está documentado; el ejemplo de uso limita max_model_len a 4096, por lo que no debe asumirse una ventana mayor sin verificación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- Variante MLX: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX
- Variante MXFP4: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MXFP4
- llm-compressor: https://github.com/vllm-project/llm-compressor
- X del autor: https://x.com/TheSolsticeAI
- Discord del autor: https://discord.gg/rhE9zdKyE4
- GitHub del autor: https://github.com/Solstice-Labs
- Sitio web del autor: https://solsticeai.ml
