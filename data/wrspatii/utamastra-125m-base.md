# wrspatii/utamastra-125m-base

## Resumen

Utamastra-125M-Base es un modelo de lenguaje causal de 125,86 millones de parámetros entrenado desde cero sobre texto en inglés por el desarrollador independiente wrspatii. Se construye sobre la arquitectura MH-GQDA (Multi-Head Grouped-Query Differential Attention), que combina Differential Attention con Grouped-Query Attention (GQA): las puntuaciones de atención se calculan como la diferencia entre dos mapas softmax independientes, con el objetivo de suprimir el ruido de atención manteniendo la eficiencia de memoria propia de GQA.

El modelo es un experimento de preentrenamiento a pequeña escala: se entrenó con aproximadamente 1.260 millones de tokens (75% de `fineweb-edu` sample-10BT y 25% de `smollm-corpus` cosmopedia-v2) en una única NVIDIA RTX 4090 de 24 GB, usando PyTorch con `torch.compile` y FlashAttention. La ventana de contexto es de solo 1.024 tokens, el vocabulario de 32.768 entradas con un tokenizer BPE propio y los pesos se distribuyen en `bfloat16` con weight tying entre `embed_tokens` y `lm_head`.

Es relevante como referencia técnica para quienes investigan variantes de atención diferencial en modelos pequeños y reproducibles, no como modelo de producción: la perplexity final de validación es 25,03 y las generaciones de muestra del autor siguen mostrando incoherencia semántica. La licencia Apache 2.0 y el código de modelado personalizado (`UtamastraForCausalLM`) facilitan su inspección y reutilización experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MH-GQDA (Multi-Head Grouped-Query Differential Attention), transformer causal con SwiGLU, RMSNorm y RoPE |
| Parametros totales | 125.857.536 (~125,86M); el dato de safetensors indica 151.023.360, posiblemente por contar buffers o pesos duplicados |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos en bfloat16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`.safetensors`), precisión bfloat16 |

## Arquitectura y entrenamiento

La arquitectura MH-GQDA aplica Differential Attention sobre cabezas agrupadas: cada puntuación de atención resulta de restar dos mapas softmax independientes, lo que busca cancelar componentes de ruido en la atención sin renunciar a la reducción de KV cache de GQA. El bloque usa SwiGLU como feed-forward, RMSNorm con `eps = 1e-6`, embeddings posicionales rotatorios RoPE con `theta = 10000.0`, vocabulario de 32.768 tokens con tokenizer BPE propio y weight tying entre la matriz de embeddings y la cabeza de salida. La implementación es de código personalizado (`UtamastraForCausalLM`), por lo que requiere `trust_remote_code`.

El preentrenamiento consumió unos 1.260 millones de tokens en shards binarios `uint16` empaquetados, con 2.700 pasos, batch de 456 secuencias (466.944 tokens por paso), AdamW fusionado con betas (0,9, 0,95), weight decay 0,1, clipping de gradiente 1,0, learning rate máximo de 6e-4 con 150 pasos de warmup, 2.100 pasos estables y 450 de decaimiento coseno hasta 6e-5. No se documenta RLHF, DPO ni ajuste por instrucciones: es un modelo estrictamente base. El entrenamiento se ejecutó en una sola RTX 4090 con FlashAttention y `torch.compile`.

## Capacidades

- Generación de texto causal en inglés: continuación de texto y modelado de lenguaje puro.
- Razonamiento básico emergente limitado: las muestras del autor muestran coherencia gramatical local pero derivas semánticas.
- Código y matemáticas: sin datos específicos de entrenamiento ni evaluación; capacidad no demostrada.
- Tool calling / function calling: no soportado (modelo base sin ajuste de instrucciones).
- Agentes y razonamiento multi-paso: no soportado de forma fiable.
- Capacidades multilingües: limitadas al inglés; no se declaran otros idiomas.
- Capacidades especiales: ninguna (sin visión, audio ni modo de razonamiento explícito).

## Casos de uso

- Investigación sobre atención diferencial: el modelo sirve como banco de pruebas reproducible para comparar MH-GQDA frente a atención estándar y GQA en tareas de modelado de lenguaje, gracias a su licencia Apache 2.0 y a su implementación de referencia.
- Fine-tuning experimental en dominios acotados en inglés: con 125M parámetros y contexto de 1.024 tokens puede ajustarse en una sola GPU consumer para clasificación de texto, extracción de entidades o resumen de fragmentos cortos.
- Generación de texto corto en inglés para prototipos: útil para validar pipelines de inferencia y tokenización antes de escalar a modelos mayores.
- Educación y docencia: permite ilustrar el ciclo completo de preentrenamiento (dataset, optimizador, curvas de pérdida y perplexity) con hardware asequible.
- Baseline de ablación: punto de comparación para estudiar el efecto del ruido de atención en modelos de menos de 200M parámetros.
- Experimentos de destilación o inicialización: sus pesos pueden servir como punto de partida para arquitecturas híbridas o variantes de atención en investigación.
- No recomendado para atención al cliente, generación de código en producción ni agentes autónomos: la calidad de generación documentada y la ausencia de ajuste por instrucciones lo desaconsejan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta pérdida de validación y perplexity durante el preentrenamiento:

| Checkpoint | Tokens vistos | Validation loss | Perplexity |
|---|---:|---:|---:|
| Step 500 | 233,5M | 4,2536 | 70,36 |
| Step 1.000 | 467,0M | 3,8297 | 46,05 |
| Step 1.500 | 700,4M | 3,4875 | 32,71 |
| Step 2.000 | 933,9M | 3,3585 | 28,75 |
| Step 2.500 | 1,17B | 3,2398 | 25,53 |
| Final (Step 2.700) | 1,26B | 3,2200 | 25,03 |

## Requisitos de hardware

- VRAM para inferencia: los pesos en bfloat16 ocupan aproximadamente 0,3 GB (125,86M parámetros); con overhead de activaciones y KV cache para 1.024 tokens, cabe holgadamente en menos de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entrenó en una RTX 4090 de 24 GB, pero la inferencia es viable en GTX 1660, RTX 3060, RTX 4060 y superiores.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer modernas e incluso en CPU para inferencia de baja concurrencia.
- Opciones de despliegue: PyTorch nativo con `trust_remote_code` (implementación oficial); al ser código personalizado, la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está garantizada ni documentada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Utamastra-125M-Base | 125,86M | 1.024 | Apache 2.0 | Hugging Face, código custom | Atención diferencial MH-GQDA, solo inglés, base sin instrucciones |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Hugging Face, ecosistema amplio | Transformer estándar, entrenado con más tokens, soporte en llama.cpp y Transformers |
| GPT-2 small | 124M | 1.024 | MIT | Hugging Face, ampliamente soportado | Referencia histórica; calidad inferior a modelos pequeños modernos |
| Pythia-160M | 160M | 2.048 | Apache 2.0 | Hugging Face, EleutherAI | Suite de investigación con checkpoints intermedios |

Los datos de SmolLM-135M, GPT-2 small y Pythia-160M se incluyen como referencia de categoría; no se dispone de comparación directa de rendimiento con Utamastra en benchmarks comunes.

## Limitaciones y advertencias

- Calidad de generación limitada: la perplexity final de 25,03 y las muestras del autor evidencian derivas semánticas y repeticiones; no es apto para producción.
- Riesgo elevado de alucinación: al ser un modelo base sin ajuste por instrucciones ni alineación, no distingue entre hechos y continuaciones plausibles.
- Contexto muy corto: 1.024 tokens restringen conversaciones multi-turno, documentos largos y razonamiento multi-paso.
- Solo inglés: no se declara ni se ha evaluado soporte de otros idiomas.
- Sesgos: entrenado sobre `fineweb-edu` y `cosmopedia-v2`, puede heredar sesgos de esos corpus; no se documenta ninguna mitigación.
- Código personalizado: requiere `trust_remote_code=True`, lo que implica revisar la implementación antes de ejecutarla en entornos sensibles.
- Discrepancia de parámetros: la model card indica 125,86M pero los safetensors suman 151.023.360; conviene verificar el conteo real antes de planificar recursos.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de garantías y la calidad del modelo hacen desaconsejable ese uso sin fine-tuning y evaluación previa.
- Fecha de creación futura en los metadatos (2026-11-30): conviene tratar las métricas como preliminares y verificar actualizaciones del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrspatii/utamastra-125m-base
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolLM corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Paper de Differential Transformer (referencia de la atención diferencial): https://arxiv.org/abs/2410.05258
- Paper de GQA (Grouped-Query Attention): https://arxiv.org/abs/2305.13245
- Repositorio de FlashAttention: https://github.com/Dao-AILab/flash-attention
