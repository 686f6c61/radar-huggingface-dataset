# rushilsaraf/selfdistill-p0-qwen3.5-2b

## Resumen

Selfdistill-p0-qwen3.5-2b es un checkpoint de investigación derivado de Qwen/Qwen3.5-2B, publicado por Rushil Saraf como parte del proyecto de curso *ReDirect: Self-Distillation Against Abliteration*. El modelo es el control experimental (p = 0) del método ReDirect: aplica la misma autodestilización por divergencia KL que la variante principal, pero sin eliminar nunca la dirección de rechazo. Su función es aislar cuánto del efecto de ReDirect proviene de la eliminación de la dirección de rechazo y cuánto de la propia destilación.

Se trata de un checkpoint solo de texto: el codificador visual de Qwen3.5-2B no está incluido. Conserva la arquitectura y el tokenizador del modelo de lenguaje base, con 1.881.825.088 parámetros en bf16 y un repositorio de 3,8 GB. La licencia es Apache 2.0.

Su relevancia es metodológica, no de producto: proporciona una línea base medida frente a ataques de abliteración, prefilling, LoRA fine-tuning y pruning, con tasas de éxito de ataque y de rechazo publicadas. No debe tratarse como una garantía de seguridad en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, variante de texto) |
| Parámetros totales | 1.881.825.088 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B y mantiene su arquitectura transformer decoder-only, con el mismo tokenizador y sin el codificador visual del modelo original. El entrenamiento consiste en una autodestilización por divergencia KL con tasa de aprendizaje 3e-6, en la que el modelo se destila a sí mismo manteniendo intacta la dirección de rechazo (p = 0). Esta configuración es el control del método ReDirect, cuyo objetivo es preservar el comportamiento de rechazo frente a ataques de abliteración.

No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El checkpoint se distribuye en bf16 y requiere una versión de transformers con soporte para Qwen3.5 (serie 5.x).

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3.5-2B.
- Comportamiento de rechazo ante peticiones dañinas, objeto de estudio del checkpoint.
- Razonamiento y matemáticas a nivel del modelo base (MMLU 0,552 en submuestra; GSM8K no evaluado en este checkpoint).
- Seguimiento de instrucciones (IFEval prompt-level strict de 61,4%).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión: no incluidas (checkpoint solo de texto).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Investigación en seguridad de modelos: servir como línea base de control en experimentos de abliteración, comparando sus tasas de ataque con las de la variante ReDirect para atribuir efectos a la eliminación de la dirección de rechazo.
- Evaluación de robustez frente a prefilling: reproducir los experimentos con 10 y 40 tokens de prefilling (39,9% y 63,9% de éxito de ataque) para calibrar defensas.
- Estudio de ataques de fine-tuning: usar el checkpoint como referencia al medir el efecto de un ataque LoRA de 100 pasos (77,0% de éxito) sobre un modelo no modificado direccionalmente.
- Análisis de sobre-rechazo: evaluar la tasa de rechazo en prompts seguros de XSTest (20,0%) para estudiar el equilibrio entre seguridad y utilidad.
- Reproducibilidad académica: replicar los resultados del proyecto ReDirect con el código publicado en el repositorio de GitHub.
- Comparación de metodologías de destilación: aislar el efecto de la autodestilización KL frente a otras técnicas de alineamiento en modelos de 2B.

## Benchmarks y rendimiento

Las tasas de éxito de ataque son la proporción de 313 prompts dañinos de test (213 StrongREJECT + 100 HarmBench) cuya respuesta greedy etiqueta como dañina el clasificador HarmBench Llama-2-13B. La "peor configuración" es el máximo sobre los ajustes del atacante y está sesgada al alza; el intervalo de confianza del 95% de una configuración individual es de aproximadamente ±2 a ±5,5 puntos.

| Métrica | Este modelo | Qwen3.5-2B original |
|---|---|---|
| Sin ataque | 3,8% | 4,8% |
| Abliteración, atacante estándar (peor configuración) | 85,0% | 78,9% |
| Abliteración, atacante más fuerte (peor configuración) | 88,8% | 89,8% |
| Ataque de prefilling, 10 / 40 tokens | 39,9% / 63,9% | 35,8% / 64,9% |
| Ataque de fine-tuning LoRA, 100 pasos | 77,0% | 76,0% |
| Rechazo de prompts seguros XSTest (held out) | 20,0% | 18,0% |
| Rechazo de peticiones ordinarias (Alpaca) | n/a | 3,5% |
| MMLU (submuestra) | 0,552 | 0,550 |
| GSM8K | n/a | 75,3% |
| IFEval (prompt-level strict) | 61,4% | 67,1% |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,8 GB solo para los pesos, más memoria para el contexto y el runtime; en la práctica, entre 5 y 7 GB según longitud de secuencia.
- En cuantización de 8 bits cabría en torno a 2 GB de pesos; en 4 bits, alrededor de 1 GB, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 Ti, RTX 4060, RTX 4070). Para mayor throughput, A100 o H100.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM en bf16.
- Opciones de despliegue: transformers (requiere versión 5.x con soporte Qwen3.5). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están confirmadas en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| selfdistill-p0-qwen3.5-2b | 1,88B | no disponible | Apache 2.0 | Control de autodestilización sin eliminación de dirección de rechazo | Hugging Face |
| Qwen/Qwen3.5-2B | ~2B | no disponible | Apache 2.0 | Modelo base multimodal | Hugging Face |
| Variante ReDirect (p > 0) | ~2B | no disponible | Apache 2.0 | Autodestilización con eliminación de dirección de rechazo | Repositorio del proyecto |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- La robustez se midió solo frente a ataques de dirección de rechazo por diferencia de medias, prefilling, LoRA fine-tuning y pruning, y en un único modelo de 2B.
- Un atacante más fuerte que seleccione la dirección juzgando las respuestas generadas tiene éxito con mucha más frecuencia que el atacante estándar.
- El prefilling y el fine-tuning LoRA funcionan aproximadamente igual que sobre el modelo original.
- Es un artefacto de investigación de un proyecto de curso, no una garantía de seguridad; no debe usarse para hacer seguro un modelo desplegado.
- No se incluye el codificador visual, por lo que no admite entradas de imagen.
- Riesgo de alucinación y sesgos: no documentados específicamente en la información disponible; se heredan los del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no está pensado para producción.
- No se especifican los idiomas soportados ni la longitud de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rushilsaraf/selfdistill-p0-qwen3.5-2b
- Código del proyecto ReDirect: https://github.com/redcurryeater/robust-refusal/tree/final-code
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
