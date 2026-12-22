# yunjae-won/CRISP-Qwen3-4B-More-Error-Recognition

## Resumen

CRISP-Qwen3-4B-More-Error-Recognition es un ajuste fino (finetune) de Qwen/Qwen3-4B publicado por el usuario yunjae-won, orientado a matemáticas mediante destilación de conocimiento con retroalimentación contrastiva. El modelo forma parte de la colección CRISP (Contrastive Rewards from Instruction-Steered Policies) y se asocia al artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027).

La variante "More error recognition" entrena al estudiante Qwen3-4B usando como profesores dos políticas Qwen3-14B: una con prompt estándar de matemáticas y otra con un prompt de referencia que pide al profesor identificar explícitamente sus errores. El resultado es un modelo de 4.022.468.096 parámetros (4B densos) con ventana de contexto heredada de Qwen3-4B, pensado para tareas de razonamiento matemático y evaluación de soluciones.

Es relevante porque ilustra una técnica de destilación que aprovecha profesores "peores" de forma controlada para mejorar la capacidad del estudiante de reconocer errores, con un checkpoint publicado (step-50) y una métrica reportada de Accuracy@12 del 32,99 % en un conjunto de benchmarks matemáticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), derivado de Qwen/Qwen3-4B mediante finetune |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4.022.468.096 parámetros, y se somete a un proceso de destilación de conocimiento contrastiva. El profesor es Qwen3-14B en dos configuraciones: una política con prompt matemático estándar y una política de referencia con prompt negativo que pide al profesor identificar explícitamente sus errores. La recompensa compara ambas salidas del profesor para guiar al estudiante hacia un reconocimiento de errores más fiable.

Datos de entrenamiento: split de OpenThoughts math (dataset yunjae-won/openthoughts_math_30k_opsd_split). Hiperparámetros reportados: coeficiente KL (β) de 0,05 y 50 pasos de entrenamiento. El checkpoint principal (`main`) apunta a `step-50`, con etiquetas disponibles cada 10 pasos desde `step-10` hasta `step-50`. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, librería transformers).
- Razonamiento matemático y resolución de problemas, objetivo principal del ajuste fino.
- Reconocimiento y evaluación de errores en soluciones matemáticas, gracias a la variante "More error recognition".
- Compatible con text-generation-inference y endpoints de Hugging Face.
- Capacidad de modo thinking heredada de Qwen3-4B; en la evaluación reportada el thinking se desactiva.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada (depende de las capacidades del modelo base Qwen3-4B, no verificadas aquí).

## Casos de uso

- Evaluación automática de soluciones matemáticas: el modelo puede revisar razonamientos paso a paso y señalar errores concretos, aprovechando el entrenamiento específico en reconocimiento de errores.
- Generación de problemas resueltos con verificación: útil en plataformas educativas que necesitan explicaciones matemáticas y detección de fallos en las respuestas de estudiantes.
- Destilación de conocimiento en investigación: sirve como referencia reproducible para estudiar técnicas de destilación contrastiva con profesores negativamente guiados.
- Filtrado de datasets matemáticos sintéticos: puede usarse para puntuar y descartar soluciones incorrectas antes de incluirlas en un corpus de entrenamiento.
- Asistente de tutoría matemática: con decodificación por muestreo (12 completions por problema, temperatura 1.0, top-p 1.0) se obtiene una métrica de Accuracy@12, útil para sistemas que agregan múltiples candidatos.
- Benchmarking de técnicas de destilación: el checkpoint step-50 y los checkpoints intermedios (step-10 a step-50) permiten analizar la evolución del rendimiento durante el entrenamiento.
- Integración en pipelines de Hugging Face Endpoints: al ser compatible con text-generation-inference y endpoints, puede desplegarse como servicio de generación de texto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy@12 media (step 50) | 32,99 % |
| Conjunto de evaluacion | AMC23, AIME24, AIME25, HMMT25 February, HMMT25 November (promedio) |
| Configuracion de evaluacion | Thinking desactivado; 12 completions por problema; temperatura 1.0; top-p 1.0; sin corte top-k; limite de 16.384 tokens nuevos |

No se han publicado en la información disponible resultados desglosados por benchmark ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4.022.468.096 parámetros en safetensors, una estimación orientativa en fp16 rondaría los 8 GB de pesos, pero no se confirma en la ficha del modelo.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; depende de la cuantización, que no está documentada.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints de Hugging Face (tags del repositorio). Otras opciones como vLLM, llama.cpp u Ollama no están confirmadas en la información disponible.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-More-Error-Recognition | 4.022.468.096 | No disponible | Accuracy@12 medio 32,99 % (step 50) | No disponible | Hugging Face (yunjae-won) |
| Qwen/Qwen3-4B (modelo base) | 4B (familia Qwen3-4B) | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (Qwen) |
| Qwen3-14B (profesor) | 14B (familia Qwen3) | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (Qwen) |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el modelo está especializado en matemáticas y su evaluación se limita a cinco benchmarks de competición.
- Limitaciones de contexto e idioma: no disponible en la información proporcionada; los idiomas soportados no están documentados.
- Restricciones de licencia: la licencia no está disponible, lo que impide confirmar si se permite uso comercial.
- El rendimiento reportado (32,99 % de Accuracy@12) corresponde a una configuración específica de evaluación (thinking desactivado, 12 muestras, temperatura 1.0, top-p 1.0, 16.384 tokens nuevos); cambios en estos parámetros pueden alterar los resultados.
- El modelo es un finetune de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación en producción.
- El repositorio ocupa 40,2 GB, lo que incluye múltiples checkpoints (step-10 a step-50); conviene seleccionar el checkpoint adecuado antes de descargar.
- La referencia al artículo (arXiv:2612.15491, ICLR 2027) y las fechas de creación (2026) deben verificarse antes de citarlas en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-More-Error-Recognition
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-More-Error-Recognition/tree/step-50
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Articulo: https://arxiv.org/abs/2612.15491
