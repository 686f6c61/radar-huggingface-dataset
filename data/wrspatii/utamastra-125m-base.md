# wrspatii/utamastra-125m-base

## Resumen

Utamastra-125M-Base es un modelo de lenguaje causal de 125,86 millones de parámetros entrenado desde cero sobre texto en inglés por el desarrollador independiente wrspatii. Su particularidad es la arquitectura MH-GQDA (Multi-Head Grouped-Query Differential Attention), que combina Differential Attention con Grouped-Query Attention (GQA): calcula las puntuaciones de atención como la diferencia entre dos mapas de atención softmax independientes, con el objetivo de suprimir el ruido de atención manteniendo la eficiencia de memoria de GQA.

El modelo se presenta como base (sin ajuste por instrucciones ni alineación) y está pensado como banco de pruebas arquitectónico más que como modelo de producción. Se entrenó con aproximadamente 1.260 millones de tokens (un ratio de unos 10 tokens por parámetro) sobre una mezcla del 75% de fineweb-edu (configuración sample-10BT) y 25% de smollm-corpus (cosmopedia-v2), en una única NVIDIA RTX 4090 de 24 GB.

Es relevante ahora por su enfoque experimental: aplica Differential Attention a escala reducida con GQA y publica la curva completa de pérdida de validación durante el preentrenamiento, lo que lo hace útil para estudiar dinámicas de entrenamiento y la viabilidad de esta variante de atención en modelos pequeños. Su ventana de contexto es de solo 1.024 tokens y está entrenado únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MH-GQDA (Multi-Head Grouped-Query Differential Attention), clase `UtamastraForCausalLM`; FFN SwiGLU, RMSNorm (eps=1e-6), RoPE (theta=10000.0), weight tying |
| Parametros totales | 125.857.536 (~125,86 M); el tensor safetensors reporta 151.023.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el autor no documenta cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`.safetensors`), precisión bfloat16, requiere `custom_code` |
| Vocabulario | 32.768 tokens (tokenizer BPE propio) |
| Tokens de entrenamiento | ~1.260 millones |
| Descargas en Hugging Face | 1.007 |

## Arquitectura y entrenamiento

La arquitectura MH-GQDA parte de un transformer causal estándar pero sustituye el mecanismo de atención por Differential Attention combinada con GQA. Differential Attention divide las cabezas en dos grupos y calcula la salida como la diferencia entre dos mapas de atención softmax independientes, lo que resta señales de atención redundantes y busca reducir el ruido de atención. GQA aporta el ahorro de memoria en la caché KV al compartir cabezas clave/valor entre varias cabezas de consulta. El resto del bloque es convencional: SwiGLU en la FFN, RMSNorm con eps de 1e-6, embeddings posicionales RoPE con theta de 10000 y weight tying entre `embed_tokens` y `lm_head`. La implementación es de código personalizado (`custom_code`) y no está integrada en la librería `transformers` de forma nativa.

El preentrenamiento usó aproximadamente 1.260 millones de tokens en shards binarios `uint16` empaquetados, con un 75% de fineweb-edu (sample-10BT) y un 25% de smollm-corpus (cosmopedia-v2). La optimización empleó Fused AdamW con betas (0,9; 0,95), weight decay de 0,1, clipping de gradiente de 1,0, batch de 456 secuencias por paso (466.944 tokens por paso) y 2.700 pasos totales. El learning rate tuvo un pico de 6e-4, un mínimo de 6e-5, 150 pasos de warmup, 2.100 pasos estables y 450 pasos de decaimiento coseno. Todo el entrenamiento se ejecutó en una sola NVIDIA RTX 4090 de 24 GB con PyTorch, `torch.compile` y FlashAttention. No se documenta RLHF, DPO ni ajuste por instrucciones: es un modelo exclusivamente base.

## Capacidades

- Generación de texto causal en inglés: continuación de prompts y texto libre.
- Modelo base sin alineación: no sigue instrucciones ni mantiene formato conversacional de forma fiable.
- Razonamiento y conocimiento factual limitados por su tamaño y por los ~1,26B tokens vistos.
- Generación de código y matemáticas: no documentada ni evaluada; no se espera un rendimiento útil a esta escala.
- Tool calling / function calling: no soportado.
- Capacidades de agente y razonamiento multi-paso: no soportadas.
- Multilingüismo: no soportado; solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ventana de contexto de 1.024 tokens, adecuada solo para fragmentos cortos.

## Casos de uso

- Investigación de arquitecturas de atención: sirve para reproducir y analizar el comportamiento de Differential Attention con GQA a pequeña escala, comparando curvas de pérdida frente a atención estándar.
- Experimentos educativos de preentrenamiento: el modelo y su receta completa (datos, hiperparámetros, hardware) permiten replicar un pipeline de entrenamiento desde cero en una sola GPU de consumo.
- Generación de texto de relleno y prototipos: útil para validar pipelines de inferencia, tokenización y despliegue antes de pasar a modelos mayores.
- Fine-tuning ligero de dominio: al ser Apache 2.0 y de 125M parámetros, admite ajuste fino en una GPU de consumo para tareas acotadas como clasificación de texto o generación de titulares en inglés.
- Estudio de eficiencia de memoria: su combinación de GQA y Differential Attention permite medir el coste de caché KV y compararlo con atención multi-cabeza convencional en el mismo rango de parámetros.
- Benchmarking de toolchains: sirve como modelo de referencia pequeño para probar vLLM, llama.cpp u Ollama con código personalizado y medir latencia y throughput base.
- Docencia sobre tokenizadores BPE: su tokenizer propio de 32.768 tokens permite ilustrar el diseño y entrenamiento de vocabularios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta pérdida de validación y perplejidad durante el preentrenamiento:

| Checkpoint | Tokens vistos | Validation loss | Perplejidad |
|---|---:|---:|---:|
| Step 100 | 46,7 M | 6,6650 | 784,48 |
| Step 500 | 233,5 M | 4,2536 | 70,36 |
| Step 1.000 | 467,0 M | 3,8297 | 46,05 |
| Step 1.500 | 700,4 M | 3,4875 | 32,71 |
| Step 2.000 | 933,9 M | 3,3585 | 28,75 |
| Step 2.500 | 1,17 B | 3,2398 | 25,53 |
| Final (Step 2.700) | 1,26 B | 3,2200 | 25,03 |

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 0,3 GB de pesos (125,86M parámetros × 2 bytes), más caché KV y activaciones; cabe holgadamente en cualquier GPU con 4 GB o más.
- En cuantización de 8 bits: ~0,13 GB de pesos; en 4 bits: ~0,07 GB (estimación teórica, no documentada por el autor).
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU para inferencia puntual; para entrenamiento, una RTX 4090 de 24 GB fue suficiente.
- Cabe en GPU de consumo: sí, en todas las gamas actuales.
- Opciones de despliegue: al requerir `custom_code`, la integración directa en vLLM, TGI o llama.cpp no está garantizada; el camino documentado es PyTorch con `trust_remote_code=True`. La conversión a GGUF para llama.cpp u Ollama requeriría implementar la atención MH-GQDA en el runtime.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---:|---:|---|---|---|
| Utamastra-125M-Base | 125,86 M | 1.024 | Apache 2.0 | en | MH-GQDA, base, código personalizado |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | en (principalmente) | Transformer estándar, ampliamente soportado en toolchains |
| GPT-2 small | 124 M | 1.024 | MIT | en | Referencia clásica, atención multi-cabeza |
| Pythia-160M | 160 M | 2.048 | Apache 2.0 | en | Suite de investigación con checkpoints intermedios |

La comparación de rendimiento frente a estas alternativas no está disponible: el autor no publica evaluaciones en benchmarks comunes, por lo que no es posible situar a Utamastra-125M-Base frente a SmolLM-135M o Pythia-160M más allá de la perplejidad de validación propia (25,03), que no es directamente comparable por diferencias de dataset y tokenizer.

## Limitaciones y advertencias

- Modelo base sin alineación: no sigue instrucciones, puede generar contenido incoherente u ofensivo y no es apto para uso directo en producción orientada a usuario.
- Riesgo alto de alucinación: con 125M parámetros y 1,26B tokens vistos, el conocimiento factual es muy limitado.
- Contexto de solo 1.024 tokens: insuficiente para documentos largos, conversaciones multi-turno o RAG con muchos fragmentos.
- Solo inglés: no soporta castellano ni otros idiomas de forma fiable.
- Sesgos: los datasets de origen (fineweb-edu, cosmopedia-v2) pueden introducir sesgos de género, culturales y geográficos; el autor no documenta evaluaciones de sesgo.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un modelo base sin garantías, cualquier despliegue comercial requeriría ajuste fino y evaluación propios.
- Dependencia de `custom_code`: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar la implementación antes de usarla en entornos sensibles.
- Discrepancia de parámetros: la model card indica 125,86M pero el tensor safetensors reporta 151.023.360; conviene verificar el conteo real antes de planificar memoria.
- Repositorio de 21,8 GB para un modelo de ~0,3 GB en bfloat16: probablemente incluye checkpoints intermedios u otros artefactos; revisar antes de descargar.
- Sin datos de benchmarks estándar ni evaluación de calidad: no hay evidencia publicada de su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrspatii/utamastra-125m-base
- Dataset de entrenamiento: https://huggingface.co/datasets/wrspatii/utamastra-125M-dataset
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
