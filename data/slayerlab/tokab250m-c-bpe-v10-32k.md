# SlayerLab/TokAB250M-C-bpe-v10-32k

## Resumen

TokAB250M-C-bpe-v10-32k es un checkpoint de investigación de SlayerLab, concretamente el brazo C del experimento TOK-AB-250M. Se trata de un modelo de lenguaje decoder-only de 252.028.048 parámetros entrenado desde cero con el objetivo de medir el impacto del tokenizador en el rendimiento final del modelo. Los tres brazos del experimento comparten arquitectura, semilla (1337) y orden de documentos, y solo difieren en el tokenizador empleado, todos con un vocabulario de 32 768 tokens.

El modelo no está pensado para uso downstream: es una ablación controlada de un solo seed, con 2 000 millones de tokens de entrenamiento y una ventana de contexto de 2048 tokens. Su relevancia es metodológica: permite aislar el efecto del tokenizador sobre la bits per byte (BPB) en texto held-out, un problema poco estudiado con controles estrictos a esta escala.

En este brazo concreto, el tokenizador es un BPE v10 con 32K de vocabulario, que produce 4,65 bytes por token. Según la model card, el brazo A (tokenizador Slayer1B) obtiene menor BPB que el brazo C en inglés y polaco tanto a igualdad de bytes como a igualdad de FLOP en inglés; en polaco a igualdad de FLOP la diferencia es del +1,12%, por debajo del umbral de decisión del 1,13%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (17 capas, d_model 1024, 16 cabezas, SwiGLU, RMSNorm, RoPE theta 1e5, qk-norm, value residual, embeddings de entrada/salida atados) |
| Parametros totales | 252.028.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (checkpoint en fp32; no se documentan versiones cuantizadas) |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (state dict en fp32), tokenizer.json, config.json, train_gpt_ref_r7.py, SHA256SUMS |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 17 capas con d_model 1024, 16 cabezas de atención, contexto de 2048 tokens, activación SwiGLU, normalización RMSNorm, RoPE con theta 1e5, qk-norm, value residual y embeddings de entrada/salida atados. El vocabulario es de 32 768 tokens y el token de fin de documento tiene el id 32512. El checkpoint se distribuye como state dict en fp32 junto con el script de entrenamiento `train_gpt_ref_r7.py` (sha256 6741124f).

El entrenamiento usó Muon con learning rate 0,02 combinado con AdamW de 6e-4 a 6e-5, schedule WSD (warmup 500 pasos, decay del 20% de los 7051 pasos), weight decay 0,1, batch de 128 x 2048 tokens, precisión bf16 y semilla 1337. Los datos proceden de la selección Slayer 1.09 (deduplicada y filtrada de PII): fineweb-edu, gollem-web, finepdfs-edu-pol y FineWeb2-pol, con una proporción del 79% inglés y 21% polaco medida en tokens del brazo A. Este brazo C vio 1 848 639 670 tokens de entrenamiento (4,65 bytes/token) en 7051 pasos, dentro del presupuesto eqbytes (los tres brazos vieron los mismos 8,60 GB de texto, una época).

La innovación metodológica no está en la arquitectura sino en el diseño experimental: tres tokenizadores distintos (Slayer1B, SuperBPE v11.1-32k y BPE v10 A-all 32K) aplicados al mismo corpus, mismo orden de documentos y misma semilla, evaluados en BPB sobre texto held-out filtrado por solapamiento de 13-gramas (4019 documentos: 520 en inglés, 718 en polaco, 1417 de código y 1364 de agente).

## Capacidades

- Generación de texto autorregresiva en inglés y polaco, limitada a un modelo base sin ajuste por instrucciones.
- Modelado de lenguaje y estimación de probabilidad por token (útil para calcular BPB sobre corpus de evaluación).
- Razonamiento y generación de código: el modelo se entrenó con documentos de código, aunque la model card indica que los benchmarks a esta escala están mayoritariamente a nivel de azar.
- Soporte de tool calling / function calling: no disponible (no es un modelo de instrucciones ni se documenta entrenamiento para ello).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad fiable; el dominio "agent" se reporta solo como fuera de distribución.
- Capacidades multilingües: inglés y polaco; no se documentan otros idiomas.
- Capacidades especiales: no dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre tokenizadores: el modelo sirve como punto de comparación controlado para medir cómo afecta el vocabulario y la compresión (bytes/token) a la BPB final, manteniendo arquitectura, datos y semilla constantes.
- Reproducción de experimentos de ablación: con el script `train_gpt_ref_r7.py`, el config y los hashes SHA256 incluidos, un equipo puede replicar el entrenamiento y verificar los resultados del brazo C.
- Evaluación de metodologías de medición de BPB: el checkpoint permite recalcular BPB con ventana deslizante 2048 y stride 1024 sobre corpus held-out filtrados por 13-gramas, tal como describe la model card.
- Estudio de eficiencia de datos: al conocer los bytes/token (4,65) y los tokens vistos (1848 M), se puede analizar la relación entre compresión del tokenizador y calidad del modelo a igualdad de bytes.
- Docencia y formación: modelo pequeño (252 M de parámetros, ~1 GB en fp32) adecuado para explicar arquitecturas transformer modernas (RoPE, qk-norm, value residual, SwiGLU) con un checkpoint real y reproducible.
- Base para experimentos de ajuste fino controlado: al ser un modelo base con licencia Apache 2.0, se puede usar como inicialización en estudios que comparen tokenizadores bajo el mismo presupuesto de cómputo.

## Benchmarks y rendimiento

Resultados de BPB held-out en el presupuesto eqbytes (menor es mejor). Dominios de decisión: en y pl; code y agent son fuera de distribución y solo informativos.

| Brazo | en | pl | code | agent |
|---|---|---|---|---|
| A (Slayer1B tokenizer) | 0,9660 | 1,0014 | 1,2743 | 1,1623 |
| B (SuperBPE v11.1-32k) | 0,9868 | 1,0217 | 1,4703 | 1,2704 |
| C (este modelo, BPE v10) | 0,9828 | 1,0187 | 1,3333 | 1,2267 |

La model card indica que los benchmarks estándar (9 tareas) están mayoritariamente a nivel de azar a esta escala; no se proporcionan resultados numéricos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en fp32 ocupa aproximadamente 1 GB de pesos; en fp16/bf16 serían unos 0,5 GB, más activaciones y caché KV para contexto de 2048 tokens (pequeña a esta escala).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 de 12 GB o superior permite holgura. Para entrenamiento o evaluación por lotes, A100 o H100 no son necesarias dado el tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM.
- Opciones de despliegue: al no ser un modelo de instrucciones ni estar en formatos estándar de inferencia (GGUF, etc.), el uso previsto es cargar el state dict con PyTorch y el script `train_gpt_ref_r7.py`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| TokAB250M-C-bpe-v10-32k (este) | 252 M | 2048 | en, pl | Apache 2.0 | Ablación de tokenizador, modelo base de investigación |
| TokAB250M-A (mismo experimento) | 252 M | 2048 | en, pl | Apache 2.0 | Mismo setup con tokenizador Slayer1B |
| TokAB250M-B (mismo experimento) | 252 M | 2048 | en, pl | Apache 2.0 | Mismo setup con tokenizador SuperBPE v11.1-32k |
| GPT-2 small (referencia de escala) | 124 M | 1024 | en | MIT | Modelo base de propósito general |

La comparación más directa es con los brazos A y B del mismo experimento, que comparten arquitectura, datos y semilla. Frente a modelos de propósito general de tamaño similar, este checkpoint no está diseñado para uso downstream y no ofrece garantías de calidad en tareas estándar.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones ni mantiene conversaciones de forma fiable.
- Sesgos conocidos: no documentados en la model card; al entrenarse con fineweb-edu, gollem-web y corpus polacos, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: alto en generación libre, especialmente porque los benchmarks están a nivel de azar a esta escala.
- Limitaciones de contexto: ventana de 2048 tokens, insuficiente para muchas tareas de producción actuales.
- Limitaciones de idioma: solo inglés y polaco; el rendimiento en otros idiomas no está evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card advierte explícitamente que el modelo no está destinado a uso downstream.
- Caveats de producción: resultado exploratorio de un solo seed, 252 M de parámetros y 2 B de tokens; el tokenizador del brazo A se ajustó a la misma familia de datos que el texto de entrenamiento, lo que puede favorecerlo en la comparación.
- Formato de pesos no estándar para herramientas de inferencia: requiere cargar el state dict con PyTorch y el script incluido.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/TokAB250M-C-bpe-v10-32k
- Tokenizador de referencia del brazo A: https://huggingface.co/SlayerLab/Slayer1B-1.10-Instruct-08.12
