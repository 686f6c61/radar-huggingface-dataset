# Sunny8804/slm-125m-bio-base

## Resumen

`slm-125m-bio-base` es un modelo de lenguaje pequeno (SLM) de 125,8 millones de parametros, de arquitectura Llama y entrenado desde cero por el usuario Sunny8804, especializado en texto biomedico y medico en ingles. Resuelve un caso concreto de investigacion en IA open source: demostrar que un modelo base de registro biomedico competitivo puede entrenarse con un presupuesto de computo minimo (19,05 dolares en 8xH100) y vocabulario BPE propio de 16K tokens.

El modelo emplea la geometria `LlamaForCausalLM` de Hugging Face (12 capas, 768 dimensiones ocultas, 12 cabezas de atencion, SwiGLU con `intermediate_size=3072`, RoPE con theta 10.000 y Pre-RMSNorm). Se entreno sobre 1,63 mil millones de tokens unicos (PubMed Central, PubMed, libros de texto medicos y FineWeb-Edu) durante 2 epocas, con 3,26 mil millones de tokens vistos en total.

Es relevante porque su tokenizer BPE a medida logra 4,89 caracteres por token en benchmarks clinicos frente a los 4,06 de GPT-2, con un vocabulario 3 veces menor, y porque libera el pipeline completo de datos, deduplicacion y decontaminacion de forma reproducible bajo licencia Apache 2.0. No es un asistente conversacional ni una herramienta clinica: es un modelo base para investigacion y para tareas de SFT posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (`LlamaForCausalLM`) |
| Parametros totales | 125.847.552 (125,8M; embeddings entrada/salida compartidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en `bfloat16`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (repo de 0,3 GB) |

## Arquitectura y entrenamiento

La arquitectura reproduce 1:1 la geometria de `transformers.LlamaForCausalLM`: 12 capas, ancho 768, 12 cabezas de atencion multi-cabeza (head dim 64), MLP SwiGLU (`intermediate_size = 3.072`), Pre-RMSNorm con epsilon 1e-5, RoPE con theta 10.000 y embeddings de entrada/salida atados. El tokenizer es un BPE byte-level propio de 16.384 tokens con tokens especiales `<|bos|>`, `<|eos|>`, `<|pad|>`, `<|unk|>`, `<|user|>`, `<|assistant|>` y `<|system|>`.

El corpus de preentrenamiento suma 1.630.032.896 tokens de entrenamiento y 16.474.112 de validacion, con una mezcla del 76,9 % biomedico y 23,1 % educativo general: `common-pile/pubmed_filtered` (723,1M tokens, 44,36 %), `MedRAG/pubmed` (508,7M, 31,21 %), `MedRAG/textbooks` (22,4M, 1,37 %) y `HuggingFaceFW/fineweb-edu` (376,0M, 23,07 %). Se aplicaron limpieza determinista de XML de PMC, filtrado de repeticion (top-10 4-grams > 50 %), deduplicacion exacta con `blake2b` y deduplicacion cercana con LSH 4x8 por bandas sobre 2.298.005 documentos, y decontaminacion frente a 13-grams de PubMedQA y MedMCQA eliminando 173 documentos contaminados.

El entrenamiento se ejecuto en 8xH100 con DDP (Modal), a ~1,80M tokens/segundo y 26,6 GB de VRAM maxima por GPU. Se uso AdamW (0,9, 0,95), weight decay 0,1, grad clip 1,0, LR coseno de 6e-4 a 6e-5 con warmup de 100M tokens y batch global de 524.288 tokens durante 6.218 pasos (2 epocas, ~26 tokens/parametro). No se aplicaron RLHF ni DPO en esta fase: es un checkpoint base. La perdida de validacion final fue 2,6727 con perplejidad 14,48.

## Capacidades

- Generacion autoregresiva de texto en registro biomedico y cientifico en ingles.
- Continuacion y finalizacion de frases y parrafos tecnicos (completado de abstracts, descripciones de ensayos clinicos, texto histopatologico).
- Modelado de lenguaje de dominio: perplejidad baja sobre vocabulario clinico gracias al BPE de 16K.
- Capacidad multilingue: solo ingles.
- Capacidad de instrucciones: no entrenado para chat; aunque el tokenizer incluye tokens de rol, no se ha aplicado SFT, por lo que no se espera seguimiento fiable de instrucciones, tool calling ni razonamiento multi-paso.
- Capacidades especiales: no dispone de modo thinking, vision, audio ni function calling.

## Casos de uso

- Busqueda y recuperacion biomedica: usar las representaciones o la perplejidad del modelo como puntuacion de relevancia para reordenar abstracts y fragmentos de PubMed en un pipeline RAG, aprovechando su familiaridad con el registro clinico.
- Generacion de abstracts sinteticos para aumento de datos: completar titulos de PubMed con continuaciones plausibles para preentrenar otros modelos en escenarios de pocos datos.
- Etiquetado de calidad de datos medicos: calcular perplejidad sobre fragmentos de PubMed Central para detectar ruido, duplicados o texto mal extraido antes de entrenamientos mayores.
- Linea base academica de SLM: servir como referencia reproducible para experimentos de scaling laws o tokenizer design, dado que el coste total de entrenamiento fue de 19,05 dolares.
- Preentrenamiento de modelos especializados por dominio: punto de partida para SFT con PubMedQA y MedMCQA (asi lo plantea la hoja de ruta del autor) y posterior alineamiento con DPO/GRPO.
- Analisis de texto histopatologico: el tokenizer logra 7,15 caracteres por token en prosa de histopatologia frente a 4,89 de GPT-2, lo que reduce el coste de procesar informes largos en tareas de clasificacion o extraccion posteriores.
- Educacion y demostraciones: ejemplo didactico de pipeline completo (limpieza, deduplicacion, decontaminacion, tokenizer propio, entrenamiento DDP) replicable en docencia o tutoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica reportada en la model card es la perdida y perplejidad de validacion a lo largo del entrenamiento:

| Paso | Tokens vistos | Val loss | Perplejidad |
|---:|---:|---:|---:|
| 500 | 0,26B | 3,5783 | 35,81 |
| 1.000 | 0,52B | 3,1376 | 23,05 |
| 2.000 | 1,05B | 2,8876 | 17,95 |
| 3.109 (epoca 1) | 1,63B | 2,7705 | 15,97 |
| 4.500 | 2,36B | 2,6978 | 14,85 |
| 5.500 | 2,88B | 2,6772 | 14,54 |
| 6.218 (epoca 2) | 3,26B | 2,6727 | 14,48 |

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 0,3-0,5 GB de pesos mas la cache KV (12 capas, 12 cabezas, contexto 1.024, muy reducida). En `float32` seria del orden de 0,5 GB.
- GPU recomendadas: cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) y tambien en A100 o H100 si se escala a lotes grandes.
- Cabe en CPU y en GPUs integradas con llama.cpp o Ollama, aunque no se han publicado binarios GGUF; el formato publicado es `safetensors`.
- Opciones de despliegue: `transformers` (uso directo, como en el ejemplo de la model card), Text Generation Inference (la tarjeta lista `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp si se convierte a GGUF.
- Latencia y throughput: no publicados. Como referencia de entrenamiento el autor reporta ~1,80M tokens/segundo en 8xH100, pero no hay mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| `slm-125m-bio-base` | 125,8M | 1.024 | Biomedico en ingles, from-scratch | Apache 2.0 | Publicado (base) |
| BioGPT (Microsoft) | 347M | 1.024 | Biomedico en ingles | MIT | Publicado |
| GPT-2 small | 124M | 1.024 | General en ingles | MIT | Publicado |
| BioMedLM (Stanford CRFM) | 2,7B | 1.024 | Biomedico en ingles | Apache 2.0 | Publicado |

No se dispone de datos comparativos de benchmarks en la informacion proporcionada; la comparativa se limita a parametros, contexto, enfoque y licencia.

## Limitaciones y advertencias

- Es un modelo base (sentence completer), no un asistente conversacional: no sigue instrucciones de forma fiable y no debe usarse como chatbot clinico.
- Riesgo alto de alucinacion de dosis, mecanismos de accion y hechos clinicos; el autor lo advierte explicitamente ("Not Medical Advice").
- Contexto limitado a 1.024 tokens, insuficiente para articulos completos o historiales largos.
- Solo ingles; no tiene capacidades multilingues.
- Con 125,8M de parametros no alcanza el rendimiento de modelos biomedicos mas grandes en tareas de razonamiento clinico, y no se han publicado evaluaciones estandar (PubMedQA, MedMCQA) para verificar su calidad.
- Licencia Apache 2.0: permite uso comercial redistribucion y modificacion con atribucion; no obstante, la advertencia medica conviene respetarla en produccion.
- El tokenizer incluye tokens de rol (`<|user|>`, `<|assistant|>`) pero no hay SFT, por lo que su efecto queda sin valorar.
- Repositorio muy reciente (diciembre de 2026) con 0 descargas y 0 likes: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Sunny8804/slm-125m-bio-base
- Dataset PubMed filtrado: https://huggingface.co/datasets/common-pile/pubmed_filtered
- Dataset MedRAG PubMed: https://huggingface.co/datasets/MedRAG/pubmed
- Dataset MedRAG textbooks: https://huggingface.co/datasets/MedRAG/textbooks
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset PubMedQA (decontaminacion): https://huggingface.co/datasets/qiaojin/PubMedQA
- Dataset MedMCQA (decontaminacion): https://huggingface.co/datasets/openlifescienceai/medmcqa
