# shima-ai/Tamaki-3B-Preview-FP8

## Resumen

Tamaki-3B-Preview-FP8 es una version cuantizada en FP8 del checkpoint Tamaki-3B-Preview de shima-ai, un modelo de generacion de texto de aproximadamente 3.000 millones de parametros derivado de Nanbeige4.3-3B. Su rasgo diferencial es una variante de atencion hibrida con compresion de la cache KV de en torno al 77%, combinada con sliding window attention, una optimizacion que reduce de forma notable la huella de memoria en contextos largos (el propio autor evalua a 131K tokens).

La cuantizacion es weight-only en float8_e4m3fn con escalas por fila, aplicada con torchao (Float8WeightOnlyConfig v2). Las embeddings y la lm_head se mantienen en BF16, lo que deja el repositorio en 4,85 GiB frente a los 7,78 GiB del modelo base en BF16. Se trata de una version de investigacion (v0.1) con solo unos 300 millones de tokens de destilacion off-policy, lo que se traduce en resultados de razonamiento matematico y cientifico muy por detrás del modelo original de Nanbeige.

Es relevante para desarrolladores e investigadores que quieran experimentar con arquitecturas de atencion hibrida que reducen memoria de cache KV, y evaluar la degradacion real de una cuantizacion FP8 en un modelo pequeño con soporte de modo de razonamiento. La licencia Apache 2.0 y el tamaño contenido lo hacen accesible en una GPU de gama consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion KV comprimida (hybrid-KV) y sliding window attention, basado en Nanbeige4.3-3B |
| Parametros totales | 4.170.589.184 (metadatos del Hub; la denominacion comercial es 3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Evaluado a 131K tokens en el modelo base; la model card no publica un limite nominal explicito |
| Tipos de cuantizacion | FP8 weight-only (float8_e4m3fn, escalas por fila, torchao); existen variantes BF16, INT4 y NVFP4 del mismo modelo |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | model.safetensors (4,85 GiB), con codigo personalizado (trust_remote_code); GGUF anunciado como proximo |

## Arquitectura y entrenamiento

El modelo es una variante derivada de Nanbeige/Nanbeige4.3-3B en la que se sustituye el mecanismo de atencion por uno hibrido: una combinacion de sliding window attention y compresion de la cache KV de aproximadamente el 77%. La arquitectura requiere codigo personalizado (custom_code) para cargar los pesos, y el autor mantiene un fork de llama.cpp (shima-ai-labs/llama.cpp, rama feat/tamaki-hybrid-kv) que implementa la inferencia hibrida nativa con KV.

El checkpoint BF16 original se entreno con solo unos 300 millones de tokens de destilacion off-policy, lo que el autor declara de forma explicita como una limitacion importante de esta version de investigacion. No se detallan en la informacion disponible la composicion del dataset ni si hubo fases de RLHF o DPO. La cuantizacion FP8 se aplico como formato weight-only con torchao (Float8WeightOnlyConfig v2), excluyendo embeddings y lm_head. La verificacion publicada frente a BF16 muestra una similitud coseno de logits de 0,999748, coincidencia top-1 y top-5 completo en un prompt de prueba, y salida greedy identica en 16 tokens.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo de pensamiento, activable mediante el parametro enable_thinking en la plantilla de chat.
- Resolucion de problemas matematicos con salida en formato \boxed{} (el ejemplo de la model card usa una operacion aritmetica encadenada).
- Razonamiento cientifico y de nivel avanzado, evaluado en GPQA-Diamond.
- Contexto largo: evaluaciones realizadas a 131K tokens en el modelo base.
- Memoria reducida en contexto largo gracias a la compresion de cache KV (segun el autor, en torno al 77% de reduccion).
- Plantilla de chat integrada en el tokenizer (apply_chat_template).
- No se ha documentado soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre arquitecturas hibridas de atencion: el modelo permite medir en la practica el impacto de la compresion KV (~77%) en calidad de salida y en consumo de memoria frente a una atencion estandar, usando el fork de llama.cpp o transformers con codigo personalizado.
- Evaluacion de cuantizacion FP8 en modelos pequeños: con logits casi identicos a BF16 (coseno 0,999748), sirve como banco de pruebas para pipelines de cuantizacion con torchao antes de aplicarlos a modelos mayores.
- Experimentos de destilacion con presupuestos reducidos: al estar entrenado con solo ~300M tokens de destilacion, es un caso de estudio util para calibrar cuanta capacidad de razonamiento se pierde frente al modelo origen (61,62% frente a 89,40% en GPQA-Diamond).
- Generacion de texto y chat en ingles y chino en prototipos: su tamaño cabe en GPU consumer, lo que permite desplegarlo en un portatil o un equipo de sobremesa para demos internas.
- Procesamiento de documentos largos en un entorno controlado: el contexto de hasta 131K tokens con cache KV comprimida facilita tareas de resumen o extraccion sobre textos extensos en memoria limitada.
- Generacion de datos sinteticos bilingues (ingles y chino) para experimentos de investigacion, asumiendo la licencia Apache 2.0 y revisando la calidad de las salidas.
- Estudio de la latencia y el rendimiento del kernel de atencion hibrida en llama.cpp, comparando su fork frente a la inferencia estandar.

## Benchmarks y rendimiento

| Benchmark | Tamaki-3B-Preview (BF16, v0.1) | Nanbeige4.3-3B (stock) |
|---|---|---|
| GPQA-Diamond | 61,62% | 89,40% |
| AIME 2026 (pass@1 @ 131K) | 40,00% | 95,08% |

La version FP8 no ha sido reevaluada en los benchmarks completos de razonamiento, segun la model card. La unica verificacion publicada es frente a BF16, con similitud coseno de logits de 0,999748, coincidencia top-1 y top-5 completo y salida greedy identica en 16 tokens. No se han publicado datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan 4,85 GiB en disco; con embeddings y lm_head en BF16 el peso cargado ronda los 4,85 GiB, por lo que en una GPU de 8 GB deberia caber con contexto moderado.
- GPU recomendadas: el autor verifico el modelo en una RTX 5060 Ti. Cualquier GPU con al menos 8 GB de VRAM es candidata; para contexto de 131K la cache KV comprimida reduce el requisito.
- Cabe en GPU consumer: si, en tarjetas tipo RTX 4060 Ti 8 GB, RTX 4070, RTX 5060 Ti o superiores, siempre que se ajuste el contexto.
- Opciones de despliegue: transformers + torchao (formato weight-only float8_e4m3fn, requiere torchao >= 0.18.0 y transformers >= 5.18.0); no es compatible con compressed-tensors ni con el formato FP8 de vLLM. Para llama.cpp se necesita el fork shima-ai-labs/llama.cpp (rama feat/tamaki-hybrid-kv); los GGUFs estan anunciados como proximos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamaki-3B-Preview-FP8 | 4.170.589.184 | hasta 131K (evaluado) | GPQA-Diamond 61,62%; AIME 2026 40,00% | Apache 2.0 | Hugging Face, transformers + torchao; requiere codigo personalizado |
| Tamaki-3B-Preview (BF16) | mismo | hasta 131K (evaluado) | GPQA-Diamond 61,62%; AIME 2026 40,00% | Apache 2.0 | Hugging Face; 7,78 GiB en BF16 |
| Nanbeige4.3-3B | ~3B | no disponible | GPQA-Diamond 89,40%; AIME 2026 95,08% | Apache 2.0 (segun el Hub) | Hugging Face |
| Tamaki-3B-Preview-INT4 / NVFP4 | mismo | hasta 131K (evaluado) | no disponible | Apache 2.0 | Hugging Face, formatos siblings del mismo autor |

El modelo base de Nanbeige supera ampliamente a Tamaki en los benchmarks de razonamiento publicados, pero no ofrece la compresion de cache KV hibrida. Entre las variantes de Tamaki, la eleccion depende de la GPU: FP8 y NVFP4 reducen el tamaño del repositorio, INT4 es la alternativa mas agresiva en cuanto a compresion.

## Limitaciones y advertencias

- Version de investigacion (v0.1) con solo ~300M tokens de destilacion off-policy: la calidad de razonamiento cae de forma severa respecto al modelo origen (61,62% frente a 89,40% en GPQA-Diamond; 40,00% frente a 95,08% en AIME 2026).
- La cuantizacion FP8 no se ha reevaluado en los benchmarks completos de razonamiento; la verificacion se limita a una salida de 16 tokens y la similitud de logits.
- Idiomas limitados a ingles y chino; no hay garantias de calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion no cuantificado en la informacion disponible, pero esperable en un modelo de investigacion de 3B con distilacion escasa.
- En la salida de prueba publicada el modelo entra en un bucle de repeticion ("The capital of France is Paris." tres veces), lo que sugiere que puede repetir patrones en decodificacion greedy.
- Requiere codigo personalizado (trust_remote_code) y versiones concretas de librerias (torchao >= 0.18.0, transformers >= 5.18.0); no funciona con el formato FP8 estandar de vLLM o compressed-tensors.
- Para llama.cpp se necesita un fork no oficial; los GGUFs no estan publicados aun.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene revisar las licencias del modelo base (Nanbeige4.3-3B) antes de un uso en produccion.
- Sesgos conocidos del modelo base: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/shima-ai/Tamaki-3B-Preview-FP8
- Modelo base BF16: https://huggingface.co/shima-ai/Tamaki-3B-Preview
- Variante INT4: https://huggingface.co/shima-ai/Tamaki-3B-Preview-INT4
- Variante NVFP4: https://huggingface.co/shima-ai/Tamaki-3B-Preview-NVFP4
- Modelo origen Nanbeige: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Fork de llama.cpp con soporte hibrido: https://github.com/shima-ai-labs/llama.cpp/tree/feat/tamaki-hybrid-kv
- Soporte de investigacion (Lium): https://lium.io
