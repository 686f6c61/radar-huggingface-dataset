# SLM-Records/facebook__opt-125m

## Resumen
OPT-125M es el checkpoint más pequeño de la familia Open Pre-trained Transformer (OPT), una suite de modelos decoder-only publicada por Meta AI en mayo de 2022. El modelo tiene 125 millones de parámetros y se entrenó con un objetivo de modelado de lenguaje causal sobre un corpus de 180.000 millones de tokens (800 GB) mayoritariamente en inglés. Su relevancia histórica radica en haber sido uno de los pocos modelos grandes de su generación con pesos abiertos para investigación, y en que su tamaño lo hace viable para experimentación en hardware muy limitado. Este repositorio concreto (SLM-Records/facebook__opt-125m) es una réplica del checkpoint original de Hugging Face (facebook/opt-125m), con 0 descargas y 0 likes en la fecha de consulta.

El modelo se distribuye únicamente como base preentrenada, sin ajuste por instrucciones ni alignamiento (no hay RLHF ni DPO). No dispone de ventana de contexto larga moderna ni de soporte de tool calling; su utilidad principal es como banco de pruebas para generación de texto y fine-tuning de tareas concretas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención causal |
| Parámetros totales | 125 millones |
| Parámetros activos | No es MoE (no disponible) |
| Longitud de contexto | 2048 tokens (estándar de la familia OPT) |
| Tipos de cuantización | FP32, FP16, BF16; int8 e int4 vía transformers/llama.cpp (GGUF) |
| Idiomas soportados | Inglés (principal); trazas de otros idiomas vía CommonCrawl |
| Licencia | "other" (licencia Meta OPT; la model card indica comercialmente no permitida) |
| Formato de pesos | PyTorch (pytorch_model.bin / safetensors en el repo original), TensorFlow y JAX |
| Tamaño del repositorio | 0,8 GB |
| Pipeline | text-generation |
| Etiquetas | pytorch, tf, jax, opt, text-generation, en, arxiv:2205.01068, arxiv:2005.14165, license:other, region:us |

## Arquitectura y entrenamiento
OPT-125M es un transformer decoder-only con atención causal, de la misma familia que GPT-3. Se preentrenó con el objetivo de language modeling causal (CLM). El corpus de entrenamiento, según la model card, agrega BookCorpus (más de 10.000 libros sin publicar), CC-Stories, parte de The Pile (Pile-CC, OpenWebText2, USPTO, Project Gutenberg, OpenSubtitles, Wikipedia, DM Mathematics y HackerNews), Pushshift.io Reddit y CCNewsV2. El total es de 180.000 millones de tokens, equivalentes a 800 GB, con una partición de validación de 200 MB muestreada proporcionalmente.

No consta entrenamiento por instrucciones, RLHF ni DPO en la información disponible: el checkpooint es exclusivamente preentrenado. Las innovaciones técnicas detalladas de la familia (por ejemplo, reordenación de embeddings, atención de proyección distinta en cada capa, decodificación especulativa de GPT) aparecen en el paper de OPT, pero la model card no las desglosa para el tamaño 125M.

## Capacidades
- Generación de texto autoregresiva en inglés.
- Evaluación en tareas downstream en formato zero-shot y few-shot, siguiendo los prompts y el protocolo de GPT-3.
- Fine-tuning supervisado para tareas concretas (por ejemplo, con el ejemplo de CLM de Hugging Face Transformers).
- Generación determinista por defecto; soporte de top-k sampling activando `do_sample=True`.
- No dispone de modo de razonamiento, tool calling, agentes, visión, audio ni capacidades multilingües robustas según la información disponible.
- El vocabulario de la familia OPT es BPE; el contexto máximo estándar es 2048 tokens.

## Casos de uso
- Experimentación académica reproducible: útil como modelo de referencia en talleres de investigación sobre sesgo, toxicidad y alineamiento por su licencia abierta y su tamaño reducido.
- Fine-tuning de clasificación y etiquetado de texto: al caber en una GPU consumer, se puede ajustar para tareas concretas de NLP con datasets pequeños.
- Generación de texto para completar plantillas y prompts cortos en inglés, con fines de demostración o evaluación, usando la pipeline de transformers.
- Pruebas de pipelines de despliegue (vLLM, llama.cpp, Ollama, TGI): su tamaño lo convierte en un banco de pruebas rápido para validar integraciones antes de pasar a modelos mayores.
- Evaluación de técnicas de cuantización: permite comparar FP16, int8 e int4 en un mismo hardware midiendo degradación de perplejidad.
- Docencia de transformers: muestra el ciclo completo de carga, generación y fine-tuning sin requerir infraestructura de clusters.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada en FP16: aproximadamente 250-300 MB de pesos más memoria de activaciones; en FP32, alrededor de 0,5 GB.
- GPU recomendadas: cualquier GPU con 1-2 GB de VRAM libre; RTX 3060/4090 sobran. A100 y H100 no son necesarias, pero permiten paralelizar experimentos a gran escala.
- Cabe en GPU consumer, incluso en CPU ración con llama.cpp o en Apple Silicon.
- Opciones de despliegue: Hugging Face Transformers (PyTorch/TF/JAX), vLLM, llama.cpp, Ollama, Text Generation Inference (TGI); la model card indica `inference: false` en el repo original.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OPT-125M | 125M | 2048 | other (no comercial) | Pesos abiertos |
| GPT-2 (124M) | 124M | 1024 | MIT-like (OpenAI) | Pesos abiertos |
| Pythia-160M | 160M | 2048 | Apache 2.0 | Pesos abiertos |
| GPT-Neo-125M | 125M | 2048 | MIT | Pesos abiertos |

La comparación se ofrece por tamaño y categoría; no se aportan datos de rendimiento comparados porque no hay benchmarks en la información disponible.

## Limitaciones y advertencias
- Sesgo: el corpus procede en gran parte de internet sin filtrar (CommonCrawl, Reddit); la model card advierte explícitamente de sesgos fuertes y toxicidad potencial.
- Alucinaciones: al ser un modelo solo preentrenado, sin alineamiento, tiende a generar texto plausible pero factualmente incorrecto.
- Idioma: no es multilingüe robusto; está entrenado predominantemente en inglés.
- Licencia: "other", con comercial explícitamente no permitido en la model card; verificar los términos de la licencia OPT antes de cualquier uso en producción.
- Contexto limitado a 2048 tokens; sin tool calling ni capacidades de agente.
- El repositorio consultado es una réplica de terceros (SLM-Records) con 0 descargas; se recomienda emplear el repositorio oficial `facebook/opt-125m` para obtener los pesos verificados.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/SLM-Records/facebook__opt-125m
- Paper OPT: https://arxiv.org/abs/2205.01068
- Paper GPT-3 (protocolo de evaluación): https://arxiv.org/abs/2005.14165
- Repositorio MetaSeq: https://github.com/facebookresearch/metaseq
- Ejemplo de fine-tuning CLM en Transformers: https://github.com/huggingface/transformers/tree/main/examples/pytorch/language-modeling
