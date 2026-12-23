# pb09204048/CRISP-Qwen3.6-35B-A3B-LoRA

## Resumen

CRISP-Qwen3.6-35B-A3B-LoRA es un adaptador LoRA publicado por el usuario pb09204048 sobre el modelo base Qwen/Qwen3.6-35B-A3B, un transformer híbrido de tipo Gated-DeltaNet con mezcla de expertos (MoE). El adaptador implementa el método CRISP (Compressed Reasoning via Iterative Self-Policy Distillation), descrito en el paper arXiv:2603.05433, cuyo objetivo es comprimir el razonamiento de modelos de matemáticas sin degradar la precisión.

La propuesta es relevante porque demuestra que es posible reducir entre un 26% y un 41% la longitud de las cadenas de razonamiento en tareas matemáticas manteniendo una precisión cercana al modelo base, y sin necesidad de introducir un prompt de concisión en tiempo de inferencia. El adaptador se entrenó con destilación on-policy por reverse-KL sin etiquetas de respuesta correcta, usando únicamente los enunciados del dataset DAPO-Math-17k.

El adaptador tiene rango r=16 y alpha=32, y se publica bajo licencia Apache 2.0 con formato PEFT/safetensors. No aporta pesos completos: requiere cargar el modelo base Qwen/Qwen3.6-35B-A3B y aplicar el adaptador encima.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.6-35B-A3B (transformer híbrido Gated-DeltaNet MoE) |
| Parámetros totales | No disponible (adaptador LoRA con r=16, alpha=32; el modelo base no detalla cifra exacta en la información proporcionada) |
| Parámetros activos | No disponible (el modelo base es MoE, pero no se especifica el número de parámetros activos) |
| Longitud de contexto | No disponible (se evalúa con presupuesto de 64K tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (adapter_model.safetensors, adapter_config.json, adapter_parametrization.json, training_state.json) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.6-35B-A3B, descrito en la model card como un modelo híbrido Gated-DeltaNet con mezcla de expertos. El adaptador en sí es un LoRA de rango 16 y alpha 32, entrenado en modo colocado (colocated LoRA) mediante destilación on-policy por reverse-KL implementada con las herramientas miles y SGLang. No se usaron etiquetas de respuesta correcta: el dataset de entrenamiento son únicamente los enunciados de problemas de DAPO-Math-17k.

El procedimiento CRISP refresca el profesor periódicamente tomando una instantánea del adaptador cada M=50 pasos, de forma que el modelo aprende a imitar versiones cada vez más concisas de sí mismo. La instrucción de profesor utilizada es la variante r3_pct70_keep, que pide resolver el problema con un 70% menos de tokens manteniendo todos los cálculos necesarios. El checkpoint publicado corresponde al paso 49, con learning rate 2e-6. La evaluación se realizó con temperatura 0.6, top_p 0.95 y top_k 20, usando un evaluador dual de matemáticas basado en las etiquetas Answer: y \boxed{}.

## Capacidades

- Generación de texto orientada a razonamiento matemático y resolución de problemas.
- Compresión de cadenas de razonamiento: reduce la longitud de las respuestas entre un 26% y un 41% según el benchmark, sin prompt adicional en inferencia.
- Razonamiento multi-paso en problemas de competición (AIME 2024 y 2025) y problemas de nivel universitario (GPQA-Diamond).
- Soporte de etiquetas think heredado del modelo base (la model card no detalla el modo de razonamiento explícito, pero el modelo base Qwen3.6 lo incorpora).
- Capacidad multilingüe limitada: la model card declara únicamente inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Resolución de problemas matemáticos de competición: el adaptador mantiene un 85,42% en AIME 2025 y un 86,67% en AIME 2024 con cadenas de razonamiento entre un 26% y un 41% más cortas, lo que reduce coste de inferencia en pipelines de evaluación matemática.
- Generación de soluciones paso a paso en tutores educativos: la compresión de razonamiento permite mostrar explicaciones más concisas sin perder los cálculos clave, útil en interfaces con límite de longitud.
- Evaluación de modelos de razonamiento: sirve como referencia para estudiar el compromiso entre precisión y longitud de cadena en benchmarks como MATH-500 o GPQA-Diamond.
- Investigación en destilación on-policy: el adaptador y su receta (miles + SGLang, reverse-KL, refresco cada 50 pasos) son reproducibles para experimentar con compresión de razonamiento en otros dominios.
- Despliegue con presupuesto de tokens ajustado: al no requerir prompt de concisión en tiempo de inferencia, simplifica la integración en servicios que ya usan el modelo base.
- Fine-tuning posterior sobre tareas matemáticas específicas: al ser un adaptador PEFT de rango 16, se puede combinar o sustituir por otros adaptadores sin recargar los pesos completos del modelo base.

## Benchmarks y rendimiento

| Benchmark | Base (Acc / Len) | Prompt conciso (r3_pct70_keep) | CRISP LoRA s49 | ΔAcc vs base | Reducción vs base |
|---|---:|---:|---:|---:|---:|
| MATH-500 (k=4) | 98,90% / 8.149 | 97,95% / 4.888 (40,0%) | 98,45% / 6.026 | −0,45 pp | 26,1% |
| AIME 2024 (k=8) | 90,00% / 26.476 | 85,42% / 16.430 (37,9%) | 86,67% / 15.661 | −3,33 pp | 40,8% |
| AIME 2025 (k=8) | 87,50% / 31.508 | 79,58% / 22.733 (27,8%) | 85,42% / 23.207 | −2,08 pp | 26,3% |
| GPQA-Diamond (k=4) | 82,70% / 7.047 | 81,31% / 4.730 (32,9%) | 82,70% / 4.923 | 0,00 pp | 30,1% |
| Media 4 conjuntos | — | −3,7 pp / 34,7% red. | −1,5 pp / 30,8% red. | −1,5 pp | 30,8% |

Según la model card, el adaptador supera al prompt de profesor equivalente (r3_pct70_keep) en los cuatro benchmarks, con +5,84 pp en AIME 2025 y +2,2 pp en la media de los cuatro conjuntos, manteniendo un 82,70% en GPQA-Diamond sin caída de precisión y con un 30,1% menos de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador LoRA añade una sobrecarga mínima sobre el modelo base Qwen/Qwen3.6-35B-A3B, pero no se detalla el consumo del modelo base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT y se carga con la librería peft; la receta de entrenamiento usa SGLang. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponible. La reducción de tokens de razonamiento (26%–41%) implica un ahorro proporcional en tiempo de generación, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3.6-35B-A3B-LoRA | LoRA r=16 sobre MoE 35B | No disponible (eval. 64K) | MATH-500 98,45%; AIME 2025 85,42%; GPQA-D 82,70% | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3.6-35B-A3B (base) | MoE 35B | No disponible | MATH-500 98,90%; AIME 2025 87,50%; GPQA-D 82,70% | No disponible en la información | Hugging Face |
| Prompt conciso r3_pct70_keep sobre base | MoE 35B | No disponible | MATH-500 97,95%; AIME 2025 79,58%; GPQA-D 81,31% | No aplica (prompt) | Uso directo |

No se dispone de datos de otros adaptadores comparables de compresión de razonamiento en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente con enunciados de DAPO-Math-17k y orientado a matemáticas; su comportamiento fuera de ese dominio no está documentado.
- La model card declara solo inglés como idioma soportado; el rendimiento en castellano u otros idiomas no está evaluado.
- Se observa una caída de precisión de entre 0,45 pp y 3,33 pp respecto al modelo base según el benchmark, con la mayor pérdida en AIME 2024.
- El checkpoint publicado corresponde al paso 49 de entrenamiento; no se documenta si existen checkpoints posteriores ni su rendimiento.
- No se detallan sesgos conocidos ni tasas de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.6-35B-A3B tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB; conviene verificar la integridad y completitud de los archivos antes de usarlo en producción.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/pb09204048/CRISP-Qwen3.6-35B-A3B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Paper CRISP: https://arxiv.org/abs/2603.05433
