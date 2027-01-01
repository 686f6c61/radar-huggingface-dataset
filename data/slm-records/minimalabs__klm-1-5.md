# SLM-Records/MinimaLabs__KLM-1.5

## Resumen

KLM 1.5 es un modelo de lenguaje base de 98.975.308 parámetros desarrollado por MinimaLabs y distribuido a través del repositorio SLM-Records en Hugging Face. Se entrenó desde cero sobre 100.000 millones de tokens, a diferencia de su predecesor KLM 1.1, que continuaba el entrenamiento de KeyLM-75M, y se publica bajo licencia Apache 2.0 en formato safetensors con código de confianza personalizado.

Su arquitectura es híbrida: combina capas Gated DeltaNet-2 con atención completa en proporción 3:1, incorpora Block Attention Residuals para leer una mezcla aprendida de las salidas de todas las capas anteriores y añade una memoria exacta de n-gramas (125.000 bigramas y 38.000 trigramas frecuentes, 5,4M de parámetros). Usa un tokenizador de solo 4.100 tokens que separa cada dígito, lo que libera presupuesto paramétrico para las capas.

Es relevante porque ocupa el primer puesto entre modelos de menos de 100M de parámetros y el segundo entre los de menos de 150M en el índice de inteligencia del Open SLM Leaderboard, con 30,26, y porque demuestra una estrategia de entrenamiento intermedia con Token-Superposition Training que amortiza el coste de la etapa de warm-up. Su contexto máximo es de 2.048 tokens y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet-2 y atención completa en ratio 3:1, con Block Attention Residuals y memoria exacta de n-gramas |
| Parametros totales | 98.975.308 (5.411.832 en la memoria de n-gramas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos arquitectónicos adicionales:

| Campo | Valor |
|---|---|
| Capas | 24 |
| Hidden size | 512 |
| Gated DeltaNet-2 | 4 cabezas × 128 |
| Atención | 8 query heads, 4 KV heads, head size 64, RoPE, QK-norm, output gate |
| Feed-forward | SwiGLU, hidden size 1.408 |
| Vocabulario | 4.100 tokens, con embeddings atados (2,1M de parámetros) |
| Memoria de n-gramas | 125.000 bigramas y 38.000 trigramas más frecuentes |

## Arquitectura y entrenamiento

El modelo mezcla capas Gated DeltaNet-2, que mantienen una memoria recurrente de tamaño fijo en lugar de atender a todos los tokens anteriores, con capas de atención completa en una proporción 3:1. Cada capa lee una mezcla aprendida de los embeddings y de las salidas de todas las capas previas (Block Attention Residuals), en lugar de acumular todo en un único sumatorio residual. Además, los 125.000 bigramas y 38.000 trigramas más frecuentes del corpus tienen un vector aprendido propio, consultado de forma exacta y suministrado junto a los embeddings de tokens. Este diseño reduce el coste de contexto largo manteniendo capacidad expressiva dentro de un presupuesto de 99M de parámetros.

El entrenamiento se realizó en tres etapas sobre secuencias de 2.048 tokens y 128 secuencias por paso. Primero, 70.000 pasos de superposición (Token-Superposition Training): cada posición de entrada es la media de 7 tokens consecutivos y el modelo aprende a predecir los siguientes 7 como grupo desordenado, lo que permite recorrer 128B tokens de ClimbMix con el cómputo de unos 18B. Después, 80B tokens de predicción de siguiente token con tasa de aprendizaje constante y, por último, 20B tokens de una mezcla más cargada de matemáticas y preguntas-respuestas con decaimiento de la tasa de aprendizaje siguiendo una curva 1−√t. Las matrices de pesos se entrenaron con MuonEq-R (learning rate 0,01) y los embeddings, normas y compuertas con AdamW (3e-3), todo en bf16. Los documentos se empaquetan en cada secuencia sin cruzarse: la atención está enmascarada y el estado recurrente y el historial de n-gramas se reinician en cada frontera de documento.

La mezcla de datos cambia entre la etapa estable y la de decaimiento: texto web pasa del 56% al 26%; preguntas y respuestas del 13% al 23%; libros de texto del 12% al 14%; matemáticas del 11% al 20%; web científica del 3% al 8%; sentido común del 3% al 8%; y reescrituras de razonamiento del 2% al 1%. Las fuentes incluyen ClimbMix, TxT360-v2, UltraX, SmolLM corpus/Cosmopedia, DCLM-baseline, OpenMathInstruct-2, UltraData-Math, Math-Reasoning, Dolmino y Pretrain-Behaviors.

## Capacidades

- Generación de texto en inglés con modelado autoregresivo de siguiente token.
- Razonamiento básico de sentido común (ARC, HellaSwag, PIQA) y aritmética (ArithMark-3).
- Manipulación numérica posición a posición gracias al tokenizador que separa cada dígito.
- Memoria exacta de bigramas y trigramas para tareas sensibles a la frecuencia de pares y tripletas de tokens.
- Capacidad de contexto moderada: 2.048 tokens por secuencia, gestionados con capas recurrentes de memoria fija para reducir coste.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso explícito ni capacidades multimodales (no documentadas).
- No es un modelo instructivo: se distribuye como base preentrenado, sin ajuste de instrucciones ni alineación RLHF/DPO documentada.

## Casos de uso

- Clasificación y etiquetado ligero en edge: con 99M de parámetros, se puede desplegar en dispositivos con CPU o GPUs de bajo perfil para tareas de scoring de textos cortos en inglés, aprovechando su huella de memoria reducida.
- Generación de autocompletado en entornos de teclado o IDE para inglés: el modelo predice continuaciones de hasta 2.048 tokens, y la memoria exacta de bigramas y trigramas ayuda en frases muy frecuentes.
- Investigación en arquitecturas híbridas: es una base experimental de tamaño reducido para validar ideas como Gated DeltaNet-2, Block Attention Residuals o Token-Superposition Training sin coste elevado de reproducción.
- Evaluación de cuantización y despliegue: su tamaño permite estudiar latencias y consumo en cuantizaciones de 4 y 8 bits sobre hardware consumer, comparando frente a transformers de tamaño similar.
- Aritmética y tareas numéricas de una sola pasada: su tokenizador dígito a dígito y su entrenamiento en ArithMark lo hacen adecuado para estudiar tareas de cálculo simple y comparar con modelos de 100-150M.
- Filtrado y puntuación en pipelines de datos: la memoria de n-gramas y el modelado de lenguaje determinan probabilidades exactas sobre secuencias cortas, útiles para deduplicación, filtrado por perplejidad o scored de corpus en inglés.
- Prototipado rápido de demos: los pesos ocupan 0,4 GB en el repositorio, lo que permite cargar el modelo en una GPU consumer para validar prototipos de generación de texto en inglés.

## Benchmarks y rendimiento

Todos los resultados son zero-shot con exactitud normalizada por longitud. ARC, HellaSwag y PIQA se evaluaron con lm-eval 0.4.12; ArithMark-3 con el script oficial de ArithMark-3.0. Las puntuaciones de comparación provienen del Open SLM Leaderboard (fecha 2026-10-22).

| Modelo | Parámetros | ARC-Easy | ARC-Challenge | HellaSwag | PIQA | ArithMark-3 |
|---|---:|---:|---:|---:|---:|---:|
| KLM 1.5 | 99,0M | 59,68% | 32,68% | 43,74% | 68,55% | 48,20% |
| KLM 1.1 | 88,1M | 44,36% | 25,17% | 33,65% | 64,80% | 35,80% |
| GPT-X3-150M | 149M | 59,64% | 31,31% | 46,16% | 71,33% | 50,90% |
| SmolLM2-135M | 135M | 58,63% | 29,69% | 43,22% | 68,44% | 39,20% |
| LFM-2.5-230M-Base | 230M | 59,72% | 34,98% | 39,29% | 63,38% | 36,60% |
| void.1 | 90,1M | 47,31% | 28,16% | 38,68% | 67,46% | 44,80% |

En el Open SLM Leaderboard, el índice de inteligencia de KLM 1.5 es 30,26, lo que lo sitúa primero entre modelos de menos de 100M y segundo entre los de menos de 150M.

## Requisitos de hardware

- VRAM estimada: en bf16 los pesos ocupan aproximadamente 0,2 GB y el repositorio completo mide 0,4 GB, por lo que la inferencia cabe con holgura en cualquier GPU con 2 GB o más; con cuantizaciones de 8 o 4 bits el uso baja de forma proporcional (el modelo no publica cuantizaciones oficiales).
- GPU recomendadas: al tratarse de un modelo de 99M, cualquier RTX 3060, RTX 4090 o GPU integrada moderna puede ejecutarlo; no requiere A100 ni H100 para inferencia.
- Cabe en GPU consumer: sí, en toda la gama actual, incluso en equipos con poca VRAM.
- Opciones de despliegue: transformers con `trust_remote_code=True` (la model card indica código personalizado `custom_code`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, pero al ser safetensors estándar puede convertirse.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- El contexto máximo de 2.048 tokens limita el tamaño de lote en servidumbre, pero favorece el despliegue en memoria reducida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Nota |
|---|---:|---|---|---|---|
| KLM 1.5 | 99,0M | 2.048 | Apache 2.0 | Hugging Face (SLM-Records) | Base, híbrido Gated DeltaNet-2 + atención |
| KLM 1.1 | 88,1M | no disponible | no disponible | Hugging Face (MinimaLabs) | Antecesor; menor puntuación en todos los benchmarks |
| GPT-X3-150M | 149M | no disponible | no disponible | Hugging Face (AxiomicLabs) | Mayor tamaño, resultados ligeramente superiores en HellaSwag, PIQA y ArithMark-3 |
| SmolLM2-135M | 135M | no disponible | no disponible | Hugging Face (HuggingFaceTB) | Base, resultados comparables salvo en ArithMark-3 |
| LFM-2.5-230M-Base | 230M | no disponible | no disponible | Hugging Face (LiquidAI) | Más parámetros, mejor ARC-Challenge, peor PIQA |
| void.1 | 90,1M | no disponible | no disponible | Hugging Face (dotlabs) | Tamaño similar, menor rendimiento general |

KLM 1.5 destaca por ofrecer resultados de un modelo de 135-150M con solo 99M de parámetros y contexto reducido a 2.048 tokens. Los modelos comparados no publican contexto o licencia en la información disponible; conviene verificar sus repositorios para uso comercial.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado con otros idiomas y su vocabulario de 4.100 tokens está optimizado para inglés.
- Contexto máximo de 2.048 tokens, insuficiente para tareas que necesiten documentos o conversaciones largas.
- Es un modelo base, no instruido: no sigue instrucciones ni tiene alineación RLHF/DPO documentada; requiere fine-tuning para aplicaciones conversacionales.
- Riesgo de alucinación propio de un modelo preentrenado de 99M de parámetros: la precisión factual es limitada.
- Sesgos: al entrenarse sobre corpus web y libros, puede reproducir sesgos de género, raza o cultura presentes en esas fuentes; no se han publicado análisis de sesgos.
- Licencia Apache 2.0 permite uso comercial y modificación, pero la carga requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; auditar antes de usar en producción.
- No hay cuantizaciones oficiales ni integración documentada en vLLM, llama.cpp, Ollama o TGI; el soporte de despliegue debe validarse.
- Los benchmarks comparativos provienen de una clasificación comunitaria (Open SLM Leaderboard) y de un script de terceros (ArithMark-3.0); los resultados no son evaluaciones independientes exhaustivas.
- El tamaño del modelo (0,4 GB de repositorio) y la ausencia de datos de latencia/throughput impiden estimar rendimiento en producción sin medición propia.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/MinimaLabs__KLM-1.5
- Modelo predecesor KLM 1.1: https://huggingface.co/MinimaLabs/KLM-1.1
- Flash Linear Attention (Gated DeltaNet-2): https://github.com/fla-org/flash-linear-attention
- Paper Block Attention Residuals (arXiv 2603.15031): https://arxiv.org/abs/2603.15031
- Paper Token-Superposition Training (arXiv 2605.06546): https://arxiv.org/abs/2605.06546
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset ArithMark-3.0: https://huggingface.co/datasets/AxiomicLabs/ArithMark-3.0
- Comparativa GPT-X3-150M: https://huggingface.co/AxiomicLabs/GPT-X3-150M
- Comparativa SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Comparativa LFM-2.5-230M-Base: https://huggingface.co/LiquidAI/LFM2.5-230M-Base
- Comparativa void.1: https://huggingface.co/dotlabs/void.1
