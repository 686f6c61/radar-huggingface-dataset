# zoria-lm/Zoria

## Resumen

Zoria es un modelo de lenguaje de 31 000 millones de parámetros desarrollado por zoria-lm, un ajuste fino (finetune) del modelo base google/gemma-4-31B-it especializado en ucraniano y con capacidades de razonamiento. Su objetivo es ofrecer un rendimiento de referencia en tareas en lengua ucraniana, superando a los modelos específicos anteriores como MamayLM y Lapa en la práctica totalidad de las columnas del Ukrainian LLM Leaderboard. Se distribuye con pesos en FP8 y una ventana de contexto declarada de 256K tokens.

El modelo parte de la arquitectura Gemma 4 de Google y se publica con licencia Apache 2.0, lo que facilita su uso comercial. El repositorio ocupa 33,3 GB y está pensado para servirse con vLLM, con cuantización FP8 mediante compressed-tensors. Los idiomas soportados declarados son ucraniano (uk) e inglés (en).

Su relevancia actual radica en que cubre un hueco poco atendido: modelos abiertos de gran tamaño con calidad competitiva en ucraniano, un idioma con escasa representación en los modelos generalistas. El autor declara el mejor resultado en 14 de las 17 columnas del leaderboard ucraniano, con un rango medio de 1,41.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-31B-it); detalles internos no disponibles |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 256K tokens (declarado en la model card) |
| Tipos de cuantizacion | FP8 (compressed-tensors); otras cuantizaciones no disponibles |
| Idiomas soportados | ucraniano (uk), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

Zoria es un ajuste fino del modelo google/gemma-4-31B-it, por lo que hereda la arquitectura transformer de la familia Gemma 4 de Google. El modelo se distribuye con pesos en FP8 y cuantización gestionada mediante la librería compressed-tensors, orientada a su despliegue con vLLM. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO.

La model card destaca el carácter de razonamiento (tag "reasoning") y la especialización en ucraniano como ejes del ajuste. No se han publicado detalles técnicos adicionales sobre innovaciones de arquitectura, mecanismos de atención o estrategias de decodificación en la información proporcionada.

## Capacidades

- Generación de texto conversacional en ucraniano e inglés.
- Razonamiento de múltiples pasos (etiqueta "reasoning" declarada por el autor).
- Resolución de problemas matemáticos (evaluado en GSM8K en ucraniano con 94,39 de exact match).
- Comprensión lectora y question answering (SQuAD uk, TriviaQA uk).
- Conocimiento factual y académico en ucraniano (ZNO de historia, geografía, lengua y matemáticas; Global MMLU uk).
- Razonamiento lógico y sentido común (ARC-Challenge, ARC-Easy, Winogrande, Belebele en ucraniano).
- Seguimiento de instrucciones (IFEval uk, 82,26 de prompt-level strict accuracy).
- Traducción en-uk y uk-en (WMT24++, FLORES-200, Long FLORES).
- Resumen de textos (XLSum ucraniano).
- Ventana de contexto larga de hasta 256K tokens declarada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en ucraniano: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana declarada de 256K tokens, manteniendo el hilo de la conversación y el historial de la cuenta sin truncamientos frecuentes.
- Generación de contenido editorial en ucraniano: redacción de artículos, resúmenes y adaptaciones a partir de fuentes en inglés, apoyándose en su capacidad de traducción en-uk (BLEU 30,63 en WMT24++) y de resumen (XLSum uk).
- Traducción automática en producción: integración como motor de traducción en-uk y uk-en en pipelines de localización, con BLEU de 37,09 en FLORES-200 y 37,70 en Long FLORES, adecuado para documentos de longitud media y larga.
- Asistencia educativa y preparación de exámenes: el modelo demuestra un rendimiento alto en pruebas tipo ZNO (matemáticas 97,83, geografía 97,02, historia 88,45), por lo que puede emplearse en tutores automáticos y generación de preguntas de práctica para el sistema educativo ucraniano.
- Resolución de problemas matemáticos y razonamiento: con 94,39 de exact match en GSM8K uk, es apto para asistentes de cálculo, verificación de ejercicios y explicación paso a paso de problemas.
- Extracción de respuestas sobre documentación: su rendimiento en SQuAD uk (F1 71,71) y TriviaQA uk (EM 67,59) lo hace útil para sistemas de question answering sobre bases documentales internas en ucraniano.
- Clasificación y enrutado de consultas: el rendimiento en tareas de opción múltiple (ARC, Winogrande, Belebele) permite emplearlo en clasificación de intenciones y desambiguación semántica dentro de asistentes conversacionales.
- Despliegue en infraestructura propia: al publicarse en FP8 y con soporte para vLLM, puede servirse en clústeres con GPU de centro de datos para cargas de inferencia concurrentes.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la model card:

| Benchmark | Zoria | MamayLM | Lapa |
|---|---:|---:|---:|
| ZNO: historia de Ucrania | 88,45 | 83,28 (MamayLM-27B v2) | 79,03 (Lapa-12B) |
| ZNO: lengua y literatura ucranianas | 74,78 | 54,43 (MamayLM-27B v2) | 50,30 (Lapa v0.1.2) |
| ZNO: geografía | 97,02 | 89,28 (MamayLM-27B v2) | 83,43 (Lapa-12B) |
| ZNO: matemáticas | 97,83 | 32,61 (MamayLM-12B v2) | 42,75 (Lapa-12B) |
| Global MMLU (uk) | 89,08 | 67,58 (MamayLM-27B v2) | 62,84 (Lapa-12B) |
| TriviaQA (uk) | 67,59 | 25,57 (MamayLM-27B v2) | 48,85 (Lapa-12B) |
| ARC-Challenge (uk) | 96,93 | 87,88 (MamayLM-12B v2) | 71,08 (Lapa v0.1.2) |
| ARC-Easy (uk) | 96,84 | 83,92 (MamayLM-27B v2) | 79,12 (Lapa-12B) |
| Winogrande (uk) | 88,08 | 70,64 (MamayLM-27B v2) | 70,64 (Lapa-12B) |
| Belebele (ukr_Cyrl) | 95,67 | 91,00 (MamayLM-27B v2) | 88,44 (Lapa-12B) |
| GSM8K (uk) | 94,39 | no disponible | no disponible |
| IFEval (uk) | 82,26 | no disponible | no disponible |
| SQuAD (uk) | 71,71 (F1) | no disponible | no disponible |
| XLSum (uk) | 6,82 (BLEU) | no disponible | no disponible |
| WMT24++ en-uk | 30,63 (BLEU) | no disponible | no disponible |
| FLORES-200 en-uk / uk-en | 37,09 (BLEU) | no disponible | no disponible |
| Long FLORES en-uk / uk-en | 37,70 (BLEU) | no disponible | no disponible |

El autor declara un rango medio de 1,41 en el Ukrainian LLM Leaderboard y el mejor resultado en 14 de las 17 columnas. Estos resultados están pendientes de verificación en el leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos FP8 y 31,27B parámetros, el peso del modelo ronda los 31 GB; se recomienda un mínimo de 40 GB de VRAM para dejar margen a la caché KV, y 80 GB para contextos largos.
- GPU recomendadas: A100 80GB, H100 80GB o GPUs con al menos 48 GB de VRAM para FP8 con contexto moderado.
- Cabe en GPU de consumo: no de forma holgada; una RTX 4090 (24 GB) no puede alojar los pesos FP8 completos sin cuantización adicional u offloading.
- Opciones de despliegue: vLLM es la librería declarada; la cuantización compressed-tensors está orientada a este motor. Otros motores no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Global MMLU uk) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zoria | 31,27B | 256K | 89,08 | Apache 2.0 | Hugging Face (FP8, vLLM) |
| MamayLM-27B v2 | 27B | no disponible | 67,58 | no disponible | Hugging Face |
| Lapa-12B | 12B | no disponible | 62,84 | no disponible | Hugging Face |

Zoria supera a MamayLM-27B v2 y Lapa-12B en todas las columnas comparadas del leaderboard ucraniano, con una diferencia especialmente amplia en matemáticas (97,83 frente a 32,61 y 42,75) y en TriviaQA uk (67,59 frente a 25,57 y 48,85). La comparación se limita a los modelos citados por el autor en la model card; no se dispone de datos frente a otros modelos multilingües generalistas.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados en el leaderboard en el momento de la información disponible.
- El modelo está especializado en ucraniano e inglés; su rendimiento en otros idiomas no está documentado y probablemente sea inferior.
- No se han publicado detalles sobre sesgos, datos de entrenamiento ni procesos de alineación, lo que dificulta evaluar riesgos de sesgo.
- Riesgo de alucinación inherente a los modelos de lenguaje de esta escala; no se documentan mitigaciones específicas.
- La ventana de 256K tokens está declarada en la model card, pero no se aportan resultados de evaluación en contextos largos más allá de Long FLORES.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base google/gemma-4-31B-it, ya que el finetune hereda posibles restricciones adicionales de la familia Gemma.
- El despliegue en FP8 requiere hardware compatible con esta precisión y un motor que soporte compressed-tensors (vLLM); otros entornos pueden no funcionar sin conversión previa.
- No se documentan capacidades de tool calling, agentes, visión o audio, por lo que no deben asumirse en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zoria-lm/Zoria
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Ukrainian LLM Leaderboard: https://huggingface.co/spaces/lang-uk/ukrainian-llm-leaderboard
- Canal de Telegram del proyecto: https://t.me/zoria_lm
- Dataset ZNO: https://huggingface.co/datasets/osyvokon/zno
- Global MMLU: https://huggingface.co/datasets/CohereLabs/Global-MMLU
- Belebele: https://huggingface.co/datasets/facebook/belebele
- FLORES-200: https://huggingface.co/datasets/facebook/flores
- WMT24++: https://huggingface.co/datasets/google/wmt24pp
- XLSum: https://huggingface.co/datasets/csebuetnlp/xlsum
