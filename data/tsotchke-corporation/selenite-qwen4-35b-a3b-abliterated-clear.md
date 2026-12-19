# Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Abliterated-Clear

## Resumen

Selenite-Qwen4-35B-A3B-Abliterated-Clear es un fine-tune del modelo MoE multimodal Qwen/Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos), publicado por Tsotchke-Corporation. Se trata de una variante "abliterated" (eliminación de mecanismos de rechazo mediante ablación de rangos arbitrarios, ARA) realizada en BF16 puro con un proceso de optimización Optuna de 100 ensayos, de los cuales se seleccionó el ensayo 47 con una divergencia KL de 0,1727 y una tasa de rechazo declarada de 0/100 en el conjunto `mlabonne/harmful_behaviors`.

El modelo conserva la arquitectura original: 40 capas transformer con 256 expertos enrutados, contexto nativo de 1 millón de tokens, visión multimodal, Per-Layer Embeddings (PLE) y 31 cabezas de predicción multi-token (MTP) para decodificación especulativa. La particularidad del repositorio es que distribuye los pesos en un formato comprimido propietario (GeoRefine `BCTX v2`) que reduce el checkpoint de 113,68 GB a 74,55 GB con una garantía declarada de compresión sin pérdida bit a bit (0 bits alterados), pensado para que el modelo quepa en una única GPU de 96 GB.

Su relevancia actual radica en dos factores: por un lado, ofrece una versión sin rechazos explícitos de un modelo MoE de 35B con contexto de 1M y capacidades multimodales, orientada a investigación sobre alineación y a despliegues que requieren baja tasa de negativas; por otro, introduce un esquema de compresión lossless que reduce a la mitad el requisito de VRAM en inferencia sin degradar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con 40 capas, 256 expertos enrutados, Per-Layer Embeddings (PLE) y Multi-Token Prediction (MTP) |
| Parametros totales | 35B |
| Parametros activos | 3B (MoE, 35B-A3B) |
| Longitud de contexto | 1M tokens (nativo) |
| Tipos de cuantizacion | BF16 (bit-exact, 10,495 bpw); variantes certificadas `BW16-Pack6` en repos hermanos (34,46 GB) |
| Idiomas soportados | en, zh, multilingual (segun tags de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GeoRefine `BCTX v2` (comprimido bit-exact, 74,55 GB / 69,43 GiB); restaurable a `.safetensors` BF16 estándar (113,68 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, 40 capas y 256 expertos enrutados. Incluye Per-Layer Embeddings (PLE) para gestionar embeddings por capa con colocación nativa en CPU, y 31 cabezas `mtp.*` de Multi-Token Prediction que habilitan decodificación especulativa. Es multimodal (pipeline `image-text-to-text`) y soporta contexto nativo de 1 millón de tokens.

El fine-tune realizado por Tsotchke-Corporation es una ablación de rechazos ("abliteration") ejecutada en BF16 nativo sobre una NVIDIA RTX PRO 6000 Blackwell de 96 GB, con 100 ensayos Optuna Pareto y placement CPU-PLE para mantener las 40 capas en GPU sin cuantización. La ablación de rangos arbitrarios (ARA) se restringió a las capas 15 a 37 con `preserve_good_behavior_weight = 0.7919`, y el ensayo seleccionado (47) redujo la divergencia KL de 2,8444 a 0,1727. Se restauraron y verificaron los 31 tensores `mtp.*` (1,72 GB) que `save_pretrained()` de transformers descarta silenciosamente. La compresión `BCTX v2` reduce el checkpoint a 74,55 GB (factor 1,5249×) con 0 bits alterados en los 1.466 tensores.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Generación de código (HumanEval pass@1 declarado de 92,5%).
- Razonamiento matemático (GSM8K exact match declarado de 90,62%).
- Conocimiento de mundo y razonamiento científico (MMLU 79,5%, ARC-Challenge 94%).
- Capacidades multimodales de visión (pipeline `image-text-to-text`).
- Contexto largo de hasta 1 millón de tokens.
- Decodificación especulativa mediante 31 cabezas MTP conservadas.
- Soporte multilingüe (inglés, chino y otros).
- Comportamiento "refusal-free" declarado (0/100 en `mlabonne/harmful_behaviors`).
- Integración con transformers, vLLM, MLX y llama.cpp (mediante restauración a safetensors).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la ablación ARA sobre la tasa de rechazos y la divergencia KL, comparando directamente con el repositorio hermano no ablacionado (`Selenite-Qwen4-35B-A3B-Clear`) y con el Qwen4 original.
- Asistente de código en pipelines de CI/CD: con 3B parámetros activos y 92,5% en HumanEval, puede ejecutarse en una GPU de 96 GB y atender revisiones de código, generación de tests y explicación de diffs con latencia reducida gracias a la decodificación especulativa MTP.
- Análisis de documentos largos y bases de código completas: el contexto de 1M tokens permite ingerir repositorios enteros o informes extensos en una sola pasada, útil para resúmenes estructurados y búsqueda semántica sobre el documento.
- Atención al cliente y diálogo multi-turno: el modelo mantiene conversaciones largas con memoria de contexto amplia y, al ser refusal-free, evita negativas innecesarias en dominios sensibles pero legítimos (legal, médico, financiero) donde otros modelos filtran en exceso.
- Procesamiento multimodal de documentos: al aceptar imagen y texto, puede extraer información de capturas, diagramas y PDFs escaneados combinados con instrucciones textuales largas.
- Despliegue en una única GPU de 96 GB: la compresión bit-exact permite servir el modelo en una A100 80GB no cabe, pero sí en H100 96GB, RTX PRO 6000 Blackwell 96GB o GPUs con 96 GB o más, dejando ~26 GiB para KV cache y activaciones.
- Evaluación comparativa de formatos de compresión: útil para validar que la restauración `BCTX v2` a safetensors produce pesos idénticos bit a bit y que el rendimiento downstream no se degrada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| AI2 ARC-Challenge (test, N=200) | Accuracy | 94,0 |
| MMLU (test, N=200 estratificado) | Accuracy | 79,5 |
| HumanEval (test, N=40, ejecución real) | pass@1 | 92,5 |
| GSM8K (test, N=64, greedy 1024 tokens) | Exact Match | 90,62 |

No se han publicado resultados de benchmarks adicionales en la información disponible. Las muestras son pequeñas (N entre 40 y 200), por lo que la incertidumbre estadística es considerable y los valores deben interpretarse con cautela.

## Requisitos de hardware

- VRAM en BF16 restaurado: ~113,68 GB de pesos, requiere 2× GPU de 80 GB o 1× GPU de 96 GB con margen limitado.
- VRAM con formato `BCTX v2` comprimido: 74,55 GB (69,43 GiB), cabe en una única GPU de 96 GB dejando ~26 GiB para KV cache y activaciones.
- Variante `Facet` (repositorio hermano): 34,46 GB (32,09 GiB), apta para GPU de 48 GB o Mac de 64 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell 96 GB (usada por el autor para el fine-tune), H100 96 GB, A100 80 GB (solo con la variante Facet o cuantización adicional).
- Consumer GPU: no cabe en RTX 4090 (24 GB) en BF16; la variante Facet de 34,46 GB tampoco cabe en 24 GB, por lo que sería necesaria cuantización adicional no publicada en este repositorio.
- Opciones de despliegue: transformers (restaurando a safetensors), vLLM, SGLang, MLX y llama.cpp, según la model card; kernels nativos GeoRefine Clear.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa MTP debería reducir la latencia frente a decodificación autoregresiva estándar, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen4-35B-A3B-Abliterated-Clear | 35B totales / 3B activos | 1M | ARC 94,0 · MMLU 79,5 · HumanEval 92,5 · GSM8K 90,62 | Apache 2.0 | HF (74,55 GB) |
| Selenite-Qwen4-35B-A3B-Clear (hermano, sin ablacionar) | 35B / 3B | 1M | No disponible en la información | Apache 2.0 | HF (74,55 GB) |
| Selenite-Qwen4-35B-A3B-Abliterated-Facet (hermano, 48 GB) | 35B / 3B | 1M | GSM8K 98,44 · HumanEval 92,5 · 0/20 rechazos | Apache 2.0 | HF (34,46 GB) |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | 1M | No disponible en la información | Apache 2.0 | HF |

No se han publicado en la información disponible comparativas con modelos de otros fabricantes de la misma categoría (por ejemplo, otros MoE de 30-40B con contexto largo).

## Limitaciones y advertencias

- La ablación de rechazos elimina mecanismos de negativa del modelo base; esto puede provocar respuestas a peticiones dañinas o sensibles que el Qwen4 original rechazaría, lo que exige filtros externos en producción.
- El proceso de ablación introduce una divergencia KL de 0,1727 frente al modelo base; puede haber degradación sutil en tareas no medidas por los benchmarks declarados.
- Los benchmarks publicados usan muestras pequeñas (N=40 a N=200) y no están verificados por terceros; los valores no son directamente comparables con evaluaciones completas de MMLU, HumanEval o GSM8K.
- El formato de pesos `BCTX v2` no es estándar; requiere herramientas GeoRefine o restauración a safetensors antes de usar vLLM, SGLang o llama.cpp, lo que añade un paso de conversión y ~113 GB de espacio temporal.
- El repositorio ocupa 74,5 GB; la descarga y el almacenamiento requieren infraestructura considerable.
- Aunque la licencia es Apache 2.0, el modelo base Qwen4 puede tener términos de uso adicionales que conviene revisar antes de uso comercial.
- Riesgo de alucinación estándar en modelos de este tamaño; con contexto de 1M tokens, la atención sobre posiciones lejanas puede degradarse.
- El soporte multilingüe se declara en los tags (en, zh, multilingual) pero no se han publicado evaluaciones por idioma; el rendimiento en castellano no está medido.
- La tasa de rechazo 0/100 se midió en un conjunto concreto (`mlabonne/harmful_behaviors`) y no garantiza ausencia de negativas en todos los dominios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Abliterated-Clear
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio hermano sin ablacionar: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Clear
- Repositorio hermano ablacionado en 48 GB: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Abliterated-Facet
- Repositorio hermano sin ablacionar en 48 GB: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Facet
- Conjunto de evaluación de rechazos: `mlabonne/harmful_behaviors` (referenciado en la model card)
