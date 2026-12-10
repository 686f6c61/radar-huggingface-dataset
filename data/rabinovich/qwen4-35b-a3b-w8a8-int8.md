# Rabinovich/Qwen4-35B-A3B-W8A8-INT8

## Resumen

Qwen4-35B-A3B-W8A8-INT8 es una version cuantizada a INT8 (W8A8) del modelo multimodal Qwen4-35B-A3B desarrollado por Qwen (Alibaba). La cuantizacion la firma el usuario Rabinovich y se distribuye en formato compressed-tensors, lista para servirse con vLLM. El modelo base es un transformer MoE hibrido con atencion lineal Gated DeltaNet combinada con Qwen Sparse Attention, disenado para entrada de texto, imagen y video con salida de texto.

El checkpoint conserva la ventana de contexto nativa de 1.048.576 tokens del modelo original y activa aproximadamente 3B parametros por token sobre un total de 35B, lo que lo hace atractivo para despliegues de alta concurrencia con requisitos de memoria contenidos. La cuantizacion reduce el peso en disco de 113,6 GB a 80,8 GB (33 shards) manteniendo en BF16 las partes sensibles: encoder de vision, atencion, hiperconexiones, routers, embeddings y la tabla PLE.

Su relevancia practica radica en que la perdida de calidad frente al BF16 de referencia es marginal segun la evaluacion del autor (media de 80,41% frente a 80,10% en 11 benchmarks), lo que permite servir un modelo de 35B con contexto de un millon de tokens en infraestructura mas modesta sin renunciar a capacidades multimodales ni a razonamiento en modo thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE hibrido: Gated DeltaNet + Qwen Sparse Attention) |
| Parametros totales | 35B (segun model card); 56.823.261.843 tensores en safetensors incluyendo embeddings n-gram y MTP |
| Parametros activos | ~3B por token (top-8 de 256 expertos enrutados + 1 compartido); 20B en embedding n-gram PLE y 2B en MTP |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | W8A8 INT8 (pesos INT8 simetricos por canal estaticos con escalas FP32, activaciones INT8 simetricas por token dinamicas); resto en BF16 |
| Idiomas soportados | Ingles y chino (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato compressed-tensors (int-quantized), 33 shards, 80,8 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE hibrida de 40 capas de lenguaje organizadas en 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguidos de 1 x (Qwen Sparse Attention -> MoE). Cada capa MoE contiene 256 expertos enrutados con activacion top-8 mas un experto compartido. Incorpora ademas hiperconexiones residuales con 4 flujos, un embedding n-gram PLE de 128 shards en la capa 2, un encoder de vision de 27 bloques y una capa MTP nativa para decodificacion especulativa.

La cuantizacion post-entrenamiento aplica W8A8 INT8 exclusivamente a las proyecciones gate_proj, up_proj y down_proj de los expertos enrutados en las 40 capas y en la capa MTP, sin omitir capas y sin calibracion basada en texto. Mantiene en BF16 la atencion (Gated DeltaNet y Qwen Sparse Attention con su indexer), hiperconexiones, expertos compartidos, routers, normas, embeddings de tokens, lm_head, tensores MTP no expertos, el encoder de vision completo y la tabla PLE. La KV cache no esta cuantizada. Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto con modo thinking (etiquetas think) para razonamiento multi-paso.
- Razonamiento matematico avanzado: AIME, MATH-500 y GSM8K con resultados de referencia.
- Generacion y comprension de codigo: LiveCodeBench v6 con Pass@1 del 63,33%.
- Entrada multimodal: imagen y video, con salida de texto.
- Comprension de documentos y OCR: evaluado en OCRBench v2 y MMMU-Pro.
- Razonamiento visual y espacial: MathVista, MMStar, RealWorldQA.
- Contexto ultralargo de hasta 1.048.576 tokens para documentos extensos o conversaciones prolongadas.
- Capacidad multilingue limitada a ingles y chino segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible de forma explicita, aunque el modo thinking y la capa MTP facilitan flujos iterativos.

## Casos de uso

- Analisis de documentos extensos: gracias al contexto de 1.048.576 tokens, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sin troceado, manteniendo coherencia entre secciones.
- Atencion al cliente multimodal: gestion de conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto, tickets) aprovechando el encoder de vision de 27 bloques y el contexto largo para historiales completos.
- Generacion de codigo en produccion: con un Pass@1 de 63,33% en LiveCodeBench v6, es adecuado para autocompletado, revision de PRs y generacion de tests en pipelines de CI/CD servido mediante vLLM.
- Razonamiento matematico y cientifico asistido: los resultados en AIME (87,92% Avg@8) y GPQA Diamond (78,79%) lo hacen util para tutoria tecnica, verificacion de derivaciones y resolucion de problemas de nivel universitario.
- Procesamiento de video para analisis de contenido: al aceptar video como entrada, sirve para resumir reuniones grabadas, extraer acciones de tutoriales o auditar material audiovisual.
- Extraccion de informacion de documentos escaneados: OCRBench v2 (71,79%) y MMMU-Pro (74,00%) permiten construir pipelines de digitalizacion de facturas, formularios e informes con componentes visuales.
- Despliegue de alto throughput con vLLM: la cuantizacion W8A8 reduce el peso a 80,8 GB y permite mayor concurrencia por GPU, adecuado para servicios con muchos usuarios simultaneos y requisitos de latencia ajustados.

## Benchmarks y rendimiento

Evaluacion en modo thinking frente al checkpoint BF16 de referencia, segun la model card del autor:

| Benchmark | Protocolo | W8A8 INT8 | BF16 referencia |
|---|---|---:|---:|
| AIME 2025 + 2026 | 60 problemas x 8 rollouts, temp=0.6, top_p=0.95, max_tokens=38912 (Avg@8 / Maj@8) | 87,92% / 93,33% | 87,50% / 91,67% |
| GPQA Diamond | 198 problemas, temp=0.0, max_tokens=12288 | 78,79% | 79,80% |
| MATH-500 (nivel 4-5) | 120 problemas, temp=0.0, max_tokens=12288 | 80,00% | 80,00% |
| MMLU-Pro | 200 problemas (10 opciones), temp=0.0, max_tokens=6144 | 83,50% | 82,50% |
| GSM8K | Split completo de 1.319 ejemplos (5-shot), temp=0.0 | 95,45% | 95,68% |
| LiveCodeBench v6 | 120 problemas, Pass@1 con tests unitarios, temp=0.0, max_tokens=32768 | 63,33% | 63,33% |
| MMMU-Pro | 250 problemas (150 Standard-10 + 100 Vision), temp=0.0, max_tokens=8192 | 74,00% | 69,20% |
| MathVista | 180 problemas, temp=0.0, max_tokens=8192 | 87,22% | 86,67% |
| OCRBench v2 | 180 problemas, temp=0.0, max_tokens=4096 | 71,79% | 73,97% |
| MMStar | 200 problemas, temp=0.0, max_tokens=4096 | 78,50% | 79,50% |
| RealWorldQA | 100 problemas, temp=0.0, max_tokens=4096 | 84,00% | 83,00% |
| Media (11 benchmarks, AIME Avg@8) | - | 80,41% | 80,10% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 81 GB solo para pesos en INT8; con KV cache y overhead de vLLM, prever al menos 96-100 GB para contexto moderado y bastante mas para contexto de 1M tokens.
- GPU recomendadas: H100 80GB (una unidad justa, dos para margen), H200 141GB, A100 80GB (una unidad al limite o dos en tensor parallel), B200.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en RTX 5090; requeriria offloading a CPU/RAM con penalizacion severa de latencia.
- Opciones de despliegue: vLLM es la via principal (libreria declarada y formato compressed-tensors); llama.cpp, Ollama o TGI no estan confirmados para este checkpoint INT8.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la arquitectura activa ~3B parametros por token y la capa MTP permite decodificacion especulativa, lo que deberia mejorar el throughput frente a un denso de 35B.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-W8A8-INT8 (este) | 35B | ~3B | 1.048.576 | Apache 2.0 | safetensors INT8 compressed-tensors | Multimodal, modo thinking, MTP |
| Qwen4-35B-A3B (BF16) | 35B | ~3B | 1.048.576 | Apache 2.0 | safetensors BF16 | Referencia de calidad; 113,6 GB |
| Otros MoE de ~30-40B con ~3B activos | no disponible | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para establecer comparaciones adicionales con modelos de la misma categoria.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino declarados; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- Alucinacion: no se han publicado tasas de alucinacion; como todo modelo generativo, requiere verificacion en contextos factuales.
- Sesgos: no se documentan evaluaciones de sesgo o toxicidad en la model card.
- Cuantizacion: aunque la perdida media es minima, hay degradaciones puntuales (OCRBench v2 baja 2,18 puntos, MMStar 1 punto, GPQA Diamond 1,01 puntos) que pueden importar en tareas de OCR o razonamiento cientifico.
- Contexto: aunque soporta 1M tokens nativamente, el coste de KV cache en BF16 a esa longitud es muy elevado y puede hacer inviable el despliegue en una sola GPU.
- Tool calling y comportamiento agentico: no documentados explicitamente; conviene validarlos antes de usarlos en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el checkpoint derivado; verificar la model card del modelo base para condiciones adicionales.
- Madurez: el repositorio tiene 42 descargas y 2 likes, creado en diciembre de 2026; es un artefacto reciente con poca validacion comunitaria.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Rabinovich/Qwen4-35B-A3B-W8A8-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Formato compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada.
