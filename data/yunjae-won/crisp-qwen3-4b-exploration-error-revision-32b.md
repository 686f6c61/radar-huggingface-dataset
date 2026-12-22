# yunjae-won/CRISP-Qwen3-4B-Exploration-Error-Revision-32B

## Resumen

CRISP-Qwen3-4B-Exploration-Error-Revision-32B es un ajuste fino (finetune) del modelo Qwen3-4B de Alibaba, publicado por el usuario yunjae-won como parte de la colección CRISP (Contrastive Rewards from Instruction-Steered Policies). El modelo se entrena mediante destilación contrastiva de conocimiento: un estudiante de 4.000 millones de parámetros aprende a partir de las probabilidades por token de dos profesores más grandes (Qwen3-32B como política numeradora y Qwen3-14B como denominadora), bajo un prompt matemático estándar.

La variante "Exploration + Error-Revision (32B)" pide a Qwen3-32B que explore estrategias alternativas y corrija errores intermedios durante la resolución de problemas matemáticos, de modo que el estudiante herede esos patrones de razonamiento. El modelo está orientado a tareas de matemáticas y razonamiento, con un contexto heredado de Qwen3-4B y pesos en formato safetensors listos para transformers y text-generation-inference.

Es relevante porque documenta un método de destilación que aprovecha profesores más débiles (o "worse teachers" fiables) como señal de contraste, con un checkpoint intermedio (step-50) que alcanza un 24,99 % de Accuracy@12 de media en cinco benchmarks matemáticos de competición. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia no está especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B |
| Metodo de entrenamiento | Destilacion contrastiva (CRISP), Exploration + Error-Revision |
| Pasos de entrenamiento | 50 |
| Coeficiente KL (beta) | 5 |
| Tamano del repositorio | 16,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only de 4.000 millones de parámetros con soporte de modo pensamiento (etiquetas think) en su versión original. Sobre esa base se aplica una destilación contrastiva guiada por instrucciones: Qwen3-32B actúa como política numeradora (explora estrategias alternativas y revisa errores intermedios) y Qwen3-14B como política denominadora, ambas evaluadas bajo el prompt matemático estándar. La recompensa compara las probabilidades logarítmicas por token de ambos profesores, y el estudiante se optimiza con un coeficiente KL de 5 durante 50 pasos.

Los datos de entrenamiento provienen del split de matemáticas de OpenThoughts (yunjae-won/openthoughts_math_30k_opsd_split). El artículo asociado es "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027). El checkpoint publicado como `main` corresponde a `step-50`, y existen etiquetas cada 10 pasos desde `step-10` hasta `step-50`. No se especifica en la información disponible si hubo RLHF o DPO adicionales, ni el número exacto de tokens de entrenamiento.

## Capacidades

- Generación de texto y razonamiento matemático de competición (AMC, AIME, HMMT).
- Resolución de problemas matemáticos paso a paso, con exploración de estrategias alternativas y revisión de errores intermedios heredada del profesor Qwen3-32B.
- Soporte de modo pensamiento (etiquetas think) heredado de Qwen3-4B, aunque en la evaluación del autor se desactivó.
- Generación conversacional (pipeline text-generation, tags conversational).
- Compatible con endpoints y text-generation-inference.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está específicamente ajustado para explorar estrategias y corregir errores intermedios, lo que lo hace adecuado para generar soluciones paso a paso en problemas de tipo AMC/AIME/HMMT con muestreo múltiple (Accuracy@12).
- Generación de soluciones con verificación interna: al heredar el patrón de revisión de errores del profesor, puede usarse en pipelines donde se necesita que el modelo detecte y corrija sus propios fallos intermedios antes de dar la respuesta final.
- Destilación y experimentación académica: sirve como referencia reproducible para investigar destilación contrastiva con profesores más débiles, dado que el artículo y los checkpoints intermedios están publicados.
- Evaluación comparativa de métodos de destilación: al existir checkpoints cada 10 pasos, permite analizar la evolución del rendimiento a lo largo del entrenamiento en un entorno controlado.
- Asistente de estudio de matemáticas: puede integrarse en aplicaciones educativas que requieran explicaciones paso a paso y corrección de errores, siempre que se valide el rendimiento en el dominio concreto.
- Generación de datos sintéticos matemáticos: el modelo puede producir trazas de razonamiento con exploración y revisión que sirvan como datos de entrenamiento para modelos más pequeños o para aumentar datasets de matemáticas.

## Benchmarks y rendimiento

El autor reporta un único dato agregado en la model card:

| Metrica | Valor |
|---|---|
| Mean Accuracy@12 (media de AMC23, AIME24, AIME25, HMMT25 Feb, HMMT25 Nov) | 24,99 % (step-50) |

Condiciones de evaluación: modo pensamiento desactivado, 12 completions por problema, temperatura 1.0, top-p 1.0, sin corte top-k, límite de 16.384 tokens nuevos. No se publican resultados desglosados por benchmark ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, un modelo de 4B en fp16 requiere aproximadamente 8 GB de VRAM, y en cuantización de 4 bits alrededor de 2,5-3 GB, pero estos valores no están confirmados por el autor.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: transformers y text-generation-inference (tags del Hub); no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Exploration-Error-Revision-32B | 4B | no disponible | 24,99 % Accuracy@12 medio (5 benchmarks) | no disponible | Hugging Face, 0 descargas |
| Qwen3-4B (base) | 4B | no disponible | no disponible en la informacion | no disponible | Hugging Face |
| Qwen3-14B | 14B | no disponible | no disponible en la informacion | no disponible | Hugging Face |
| Qwen3-32B | 32B | no disponible | no disponible en la informacion | no disponible | Hugging Face |

No se dispone de resultados comparativos publicados entre el modelo ajustado y su base en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; conviene consultar la licencia del modelo base Qwen3-4B antes de desplegarlo.
- Idiomas soportados no declarados: no hay garantía de rendimiento multilingüe más allá de lo heredado del base.
- Riesgo de alucinación: como todo modelo de 4B ajustado con destilación, puede generar razonamientos plausibles pero incorrectos; el método de revisión de errores reduce pero no elimina este riesgo.
- El rendimiento reportado (24,99 % Accuracy@12) es moderado y se mide con muestreo múltiple (12 completions), no con una única pasada; el rendimiento en uso real con una sola generación será menor.
- El checkpoint publicado corresponde a solo 50 pasos de entrenamiento; no hay evidencia de convergencia ni de estabilidad más allá de ese punto.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (22 de diciembre de 2026): no hay validación comunitaria ni informes independientes.
- No se especifican requisitos de hardware ni cuantizaciones probadas; el despliegue en producción requeriría validación propia.
- El modelo está orientado a matemáticas; su rendimiento en otras tareas (código, conversación general) no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Exploration-Error-Revision-32B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Exploration-Error-Revision-32B/tree/step-50
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Articulo: https://arxiv.org/abs/2612.15491
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
