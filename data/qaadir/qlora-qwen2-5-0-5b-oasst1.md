# Qaadir/QLoRA-Qwen2.5-0.5B-OASST1

## Resumen

QLoRA-Qwen2.5-0.5B-OASST1 es un conjunto de adaptadores LoRA entrenados sobre el modelo base Qwen/Qwen2.5-0.5B mediante una implementación desde cero del método QLoRA (Dettmers et al., 2023) en PyTorch y Apple Silicon (MPS/MLX), sin recurrir a bibliotecas externas de cuantización como `bitsandbytes`. El autor, Qaadir, publica tanto los adaptadores resultantes como el código de entrenamiento en el repositorio `qlora-lab`, orientado a replicar fielmente los mecanismos del paper original: cuantización 4-bit NormalFloat (NF4), doble cuantización (DQ), autograd personalizado con desquantización al vuelo y la receta de entrenamiento Guanaco sobre OpenAssistant/oasst1.

El modelo no es un modelo completo, sino un adaptador LoRA (r=64, alpha=16, dropout=0.1) entrenado sobre las 168 proyecciones lineales del transformer de Qwen2.5-0.5B (excluyendo `lm_head`), con 35,19 millones de parámetros entrenables (7,12 % del total). El interés principal es metodológico y educativo: demuestra que es posible implementar QLoRA de forma reproducible en hardware de consumo (Apple M5 Pro, 24 GB de memoria unificada) y documenta de forma exhaustiva el impacto de cada decisión técnica (NF4 frente a FP4 e Int4, doble cuantización, máscara de pérdida solo en objetivo, barrido de rango y de capas objetivo).

El contexto de 32 768 tokens proviene del modelo base Qwen2.5-0.5B, aunque el entrenamiento del adaptador se realizó con `max_length=384` sobre un subconjunto pequeño de OASST1 en inglés (499 ejemplos de entrenamiento, 99 de validación). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B) + adaptadores LoRA sobre todas las proyecciones lineales |
| Parametros totales | 35.192.832 parametros entrenables en los adaptadores (7,12 % del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-0.5B); entrenamiento con max_length=384 |
| Tipos de cuantizacion | NF4 (blocksize 64) + doble cuantizacion (blocksize2 256), 4,127 bits/parametro; tambien evaluado con FP4 (E2M1) e Int4 |
| Idiomas soportados | Ingles (dataset OASST1 en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA: `adapters.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B, un transformer decoder-only con atención de tipo GQA y RoPE, cuantizado en 4 bits con NF4 (tabla de cuantiles normales asimétricos del Apéndice E del paper, blocksize=64, empaquetado de 2 valores por byte en `uint8`) y doble cuantización sobre las constantes de bloque FP32 (blocksize2=256, cuantización simétrica int8 centrada en la media), lo que reduce el coste de constantes de 0,500 a 0,127 bits/parámetro y deja un total de 4,127 bits/parámetro (compresión lineal de 3,88x frente a FP16). La desquantización se realiza al vuelo en forward y backward mediante una función de autograd personalizada (`_DequantLinearFn`), sin cachear pesos base en 16 bits en el grafo.

El entrenamiento sigue la receta Guanaco sobre OpenAssistant/oasst1: se extraen únicamente rutas de respuesta con `rank == 0`, se aplica máscara de pérdida solo en el objetivo (`-100` en el prompt, `train_on_source=False`) y agrupación por longitud (`group_by_length`). Se usan LoRA con r=64, alpha=16, dropout=0,1 sobre `all_linear` (168 proyecciones, `lm_head` excluido), AdamW con LR constante 2e-4 (warmup lineal del 3 %), `max_grad_norm=0,3`, batch efectivo 16 (4x4 de acumulación) y 100 pasos de optimizador con bfloat16 en cómputo y float32 en los pesos maestros LoRA. El subconjunto de datos es pequeño: 499 ejemplos de entrenamiento y 99 de validación, con `max_length=384`.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, heredadas del modelo base Qwen2.5-0.5B.
- Ajuste de estilo de respuesta alineado con OASST1 (respuestas de asistente útiles y concisas).
- Razonamiento básico y matemáticas elementales a escala 0,5B (limitado por el tamaño del modelo base).
- Generación de código sencilla, heredada del modelo base.
- Soporte de tool calling y function calling: no documentado específicamente para este adaptador; el modelo base Qwen2.5-0.5B lo soporta parcialmente.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingües: limitadas al inglés en el ajuste; el modelo base Qwen2.5 tiene cobertura multilingüe más amplia.
- Capacidades especiales: no dispone de modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Experimentación educativa con QLoRA: el adaptador y el repositorio `qlora-lab` permiten reproducir paso a paso los mecanismos del paper (NF4, doble cuantización, autograd al vuelo) en un portátil Apple Silicon sin GPU dedicada, con picos de memoria de 1,5 GB en MPS.
- Prototipado de asistentes conversacionales ligeros en inglés: el adaptador ajusta el estilo de respuesta a OASST1 y puede desplegarse con el modelo base en entornos con menos de 2 GB de VRAM en cuantización 4-bit, adecuado para demos y pruebas de concepto.
- Investigación sobre cuantización y fine-tuning eficiente: los datos publicados (SQNR de 20,49 dB, perplejidad de validación de 6,173 frente a 5,601 en BF16) sirven como referencia reproducible para comparar técnicas de cuantización en modelos pequeños.
- Evaluación de la brecha de fidelidad a escala 0,5B: útil para estudiar cuánta degradación introduce la cuantización 4-bit en modelos pequeños (el autor documenta una recuperación del ~55 % del suelo de cuantización zero-shot) antes de escalar a modelos de 7B o más.
- Base para fine-tuning posterior con datos propios: al ser un adaptador LoRA sobre Qwen2.5-0.5B, se puede continuar el entrenamiento con nuevos datasets en inglés o combinarlo con otros adaptadores mediante técnicas de merging.
- Benchmarking de frameworks de inferencia: el adaptador permite comparar el rendimiento de vLLM, llama.cpp u Ollama con modelos de 0,5B cuantizados en 4 bits en hardware de consumo, midiendo latencia y throughput en un caso controlado.

## Benchmarks y rendimiento

Los datos publicados corresponden a evaluaciones de cuantización y entrenamiento controlado sobre OASST1 (149 conversaciones de validación, 34.144 tokens objetivo), no a benchmarks estándar como MMLU o HumanEval.

| Modo de precisión | Bits/param lineal | SQNR (dB) | Val Loss zero-shot | Val PPL zero-shot | Delta PPL vs. BF16 |
|---|---|---|---|---|---|
| BF16 (referencia) | 16,000 | infinito | 1,7229 | 5,601 | 0,000 |
| NF4 + DQ (B1=64, B2=256) | 4,127 (3,88x) | 20,49 | 1,8202 | 6,173 | +0,572 |
| NF4 (B1=64) | 4,500 (3,56x) | 20,50 | 1,8205 | 6,175 | +0,574 |
| FP4 (E2M1) (B1=64) | 4,500 (3,56x) | 19,42 | 1,8411 | 6,304 | +0,703 |
| Int4 (B1=64) | 4,500 (3,56x) | 18,72 | 1,8980 | 6,673 | +1,072 |

Entrenamiento controlado de 40 pasos sobre OASST1 (499 train / 99 val, batch efectivo 16):

| Régimen | LR | PPL inicial | PPL final | Val Loss | Pico memoria MPS |
|---|---|---|---|---|---|
| Full FT 16-bit | 2e-5 | 5,846 | 5,359 | 1,6788 | 4.322,2 MB |
| LoRA 16-bit (r=64) | 2e-4 | 5,846 | 5,335 | 1,6743 | 1.986,8 MB |
| QLoRA 4-bit (NF4+DQ) | 2e-4 | 6,435 | 5,722 | 1,7443 | 1.494,8 MB (-65 %) |
| QLoRA 4-bit (FP4) | 2e-4 | 6,525 | 5,777 | 1,7539 | 1.499,3 MB |

Otros resultados destacados: varianza con 3 semillas (42, 123, 777) de NF4+DQ: Val Loss 1,7479 ± 0,0031, Val PPL 5,743 ± 0,018. Memoria en régimen estable (B=2, L=256): 4.922,7 MB Full FT, 2.665,6 MB LoRA 16-bit (-46 %), 2.161,8 MB QLoRA 4-bit (-56 %). Ablación de capas objetivo (r=64): `all_linear` 5,722 PPL < `ffn_only` 5,763 < `attention_only (q,v)` 5,924; a presupuesto ~4,4M parámetros, `all_linear (r=8)` (5,729) supera a `attention_only (r=64)` (5,924). Barrido de rango (alpha=16 fijo): r=8 (5,729), r=16 (5,717), r=32 (5,724), r=64 (5,722), con dispersión total de 0,012 PPL. Máscara de pérdida solo objetivo (5,722) frente a source+target (5,757). Run principal de 100 pasos (`adapters.safetensors`): train loss ~1,95 a ~1,34; val loss 1,9373 (PPL 6,94) a 1,8043 (PPL 6,08) en el paso 60, final 1,9149 en el paso 100.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-0.5B en BF16 ocupa ~1 GB; en 4-bit NF4+DQ ~0,3 GB para los pesos, más overhead de activaciones y KV cache. El adaptador LoRA añade ~70 MB en float32 (35,2M parámetros).
- GPU recomendadas: cualquier GPU con más de 2 GB de VRAM es suficiente para inferencia; para entrenamiento con QLoRA, el autor usó Apple M5 Pro con 24 GB de memoria unificada (pico MPS de 1,5 GB en el régimen de 40 pasos).
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas de Apple Silicon (M1/M2/M3/M4/M5) con al menos 8 GB de memoria unificada para entrenamiento cómodo.
- Opciones de despliegue: el adaptador se carga sobre el modelo base con PyTorch (transformers + PEFT), o se fusiona y convierte a GGUF para llama.cpp u Ollama; también es compatible con vLLM y TGI tras fusionar los adaptadores.
- Latencia y throughput estimados: no disponibles en la información proporcionada; a 0,5B de parámetros se espera una generación de decenas de tokens por segundo en GPUs de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QLoRA-Qwen2.5-0.5B-OASST1 | 0,5B base + 35,2M adaptador | 32.768 | Adaptador LoRA 4-bit NF4+DQ sobre OASST1 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-0.5B | 0,5B | 32.768 | Modelo base preentrenado | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | Ajuste de instrucciones oficial | Apache 2.0 | Hugging Face |
| Adaptadores LoRA similares sobre Qwen2.5-0.5B (varios autores) | ~0,5B + adaptador | 32.768 | Fine-tuning ligero con datasets como OASST1 o Alpaca | Apache 2.0 (mayoría) | Hugging Face |

La comparación directa con Qwen2.5-0.5B-Instruct es la más relevante: el modelo oficial ofrece un ajuste de instrucciones más completo y multilingüe, mientras que este adaptador se centra en la reproducibilidad del método QLoRA y en un subconjunto muy pequeño (499 ejemplos) de OASST1, por lo que su rendimiento conversacional general será inferior. Frente a otros adaptadores LoRA de la comunidad, la diferencia principal es la documentación exhaustiva de ablaciones y la implementación sin `bitsandbytes`.

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador se entrenó con 499 ejemplos de OASST1 en inglés, un dataset anotado por voluntarios con posibles sesgos culturales y de estilo; el modelo base Qwen2.5-0.5B también arrastra sesgos de su corpus de preentrenamiento.
- Riesgo de alucinación: alto, inherente a un modelo de 0,5B de parámetros y agravado por el ajuste con un dataset pequeño; no debe usarse en aplicaciones donde la exactitud factual sea crítica.
- Limitaciones de contexto e idioma: aunque el modelo base soporta 32.768 tokens, el adaptador solo vio secuencias de hasta 384 tokens durante el entrenamiento, por lo que su comportamiento más allá de esa longitud no está validado. El ajuste es solo en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; el modelo base Qwen2.5-0.5B también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveat de producción: el autor advierte explícitamente de que a escala 0,5B la cuantización 4-bit introduce una brecha de fidelidad frente a 16-bit (recupera ~55 % del suelo de cuantización zero-shot, +0,387 PPL frente a LoRA 16-bit); la paridad completa con 16-bit solo se alcanza a partir de ~7B. El adaptador es más adecuado para investigación y demostración que para producción.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado, lo que indica que no ha sido validado por la comunidad.
- No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no es posible comparar su calidad general con otros modelos de forma objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/Qaadir/QLoRA-Qwen2.5-0.5B-OASST1
- Repositorio de entrenamiento: https://github.com/AbQaadir/qlora-lab
- Paper QLoRA: https://arxiv.org/abs/2305.14314
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Modelo base Qwen/Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
