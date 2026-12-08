# Osam-2025/quantosimo-maths-marking-v1

## Resumen

QuantOsimo Maths Marking Model v1 es un adaptador LoRA de tipo research prototype desarrollado por el usuario Osam-2025 sobre la copia de Unsloth de Phi-3.5-mini-instruct. Fue entrenado con preguntas de matematicas de los curriculos britanicos GCSE, AS-Level y A-Level junto con sus esquemas oficiales de correccion (mark schemes) de las juntas AQA, Pearson Edexcel y OCR. El objetivo declarado es la investigacion en evaluacion automatizada y modelado de criterios de correccion, no el despliegue en produccion.

El adaptador entrena el formato y la redaccion de preguntas y esquemas de correccion, pero no contiene ninguna respuesta de estudiante ni nota asignada en sus ejemplos de entrenamiento. Esto significa que no ha sido entrenado para comparar una respuesta de alumno con un mark scheme, y cualquier capacidad de correccion aparente no ha sido medida. El propio autor advierte que el modelo no se usa en la aplicacion QuantOsimo, que recurre a modelos alojados en Groq y Claude.

Con 4.878 ejemplos de entrenamiento procedentes de 587 examenes pasados entre 2018 y 2025, el adaptador es un artefacto de investigacion de bajo coste (entrenado en una sola Tesla T4 en 134 minutos) que ilustra el uso de LoRA sobre modelos pequenos para tareas educativas especializadas, pero cuyas limitaciones metodologicas estan documentadas de forma notablemente honesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Phi-3.5-mini-instruct) |
| Parametros totales | no disponible (adaptador LoRA: r=16, alpha=16; modelo base Phi-3.5-mini ~3.8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima de secuencia en entrenamiento); contexto nativo del base: 128K tokens |
| Tipos de cuantizacion | 4-bit (base de entrenamiento); adaptador cargado en fp16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `unsloth/Phi-3.5-mini-instruct-bnb-4bit`, la copia de Unsloth de Phi-3.5-mini-instruct en 4 bits, que mantiene las proyecciones de atencion y MLP como capas separadas (q/k/v/o y gate/up/down). Se usa LoRA con rango 16 y alpha 16, entrenado mediante Unsloth y el `SFTTrainer` de TRL durante 3 epocas con una longitud maxima de secuencia de 512 tokens. El entrenamiento se realizo en Kaggle con una sola GPU Tesla T4 y duro 134 minutos.

Los datos de entrenamiento consisten en 5.421 ejemplos (4.878 para entrenamiento y 543 para validacion) extraidos de 587 examenes pasados de 2018 a 2025 de AQA, Edexcel y OCR, cubriendo GCSE (Foundation y Higher), AS-Level y A-Level de matematicas. Cada ejemplo contiene una instruccion de examinador, la pregunta con su puntuacion total y el texto oficial del mark scheme. No hay respuestas de estudiantes ni notas otorgadas. Los 543 ejemplos de validacion provienen de los mismos anos que los de entrenamiento, por lo que no constituyen un conjunto de test independiente. Los datos completos no se publican por derechos de autor de las juntas examinadoras, aunque existe una muestra de 98 ejemplos en el dataset `Osam-2025/uk-gcse-alevel-maths-markschemes-2018-2025`.

## Capacidades

- Generacion de texto en ingles orientada a preguntas y esquemas de correccion de matematicas del curriculo britanico.
- Reproduccion del formato y la redaccion de mark schemes oficiales de AQA, Edexcel y OCR.
- Modelado de criterios de puntuacion (asignacion de marcas por pasos segun el esquema).
- Razonamiento matematico basico heredado del modelo base Phi-3.5-mini.
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes ni razonamiento multi-paso de forma documentada.
- Capacidades multilingues limitadas al ingles (tag `en`).
- No dispone de modo thinking, vision ni audio.
- No ha sido evaluado en correccion real de respuestas de estudiantes.

## Casos de uso

- Investigacion en evaluacion automatizada: el adaptador sirve como punto de partida para estudiar como un modelo pequeno aprende el formato de los mark schemes britanicos, permitiendo experimentar con tecnicas de correccion automatica en un entorno controlado.
- Modelado de criterios de puntuacion: util para analizar como se estructuran las rubricas de AQA, Edexcel y OCR y como un LLM reproduce su redaccion, lo que puede informar el diseno de sistemas de evaluacion.
- Generacion de preguntas de practica: a partir de un mark scheme, el modelo puede producir enunciados de ejercicios de matematicas con estructura similar a la de examenes oficiales, util para materiales de estudio.
- Prototipado de asistentes docentes: sirve para explorar interfaces de ayuda a profesores que expliquen criterios de correccion, siempre con supervision humana y sin uso para calificar alumnos reales.
- Investigacion sobre LoRA y modelos pequenos: con 134 minutos de entrenamiento en una T4, es un caso de estudio accesible para quienes quieran replicar el flujo Unsloth + TRL SFTTrainer en tareas educativas.
- Analisis de ruido en datos extraidos de PDF: el autor documenta problemas de ecuaciones rotas y simbolos perdidos en los mark schemes, lo que convierte al adaptador en un ejemplo para estudiar robustez frente a datos ruidosos.
- Benchmarking metodologico: la documentacion de sus limitaciones (validacion no independiente, sanity check in-distribution) lo hace util como caso de estudio sobre buenas practicas de evaluacion de adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor realizo un "sanity check" con 50 preguntas de examenes de 2023 y 2024, pero advierte que no es una medida de precision de correccion: no se proporcionaron respuestas de estudiantes, no se compararon notas con las de un examinador y, ademas, el adaptador se cargo sobre el modelo base incorrecto (`microsoft/Phi-3.5-mini-instruct`), aplicandose solo 64 de sus 224 modulos LoRA. Por tanto, los resultados describen un modelo mayoritariamente sin ajustar y no deben interpretarse como evidencia sobre el fine-tune.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa unos 0,1 GB; el modelo base Phi-3.5-mini en fp16 requiere aproximadamente 7,6 GB, y en 4-bit alrededor de 2,5-3 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) o 4 GB para cuantizacion 4-bit; A100 o H100 no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4-8 GB de VRAM.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador sobre `unsloth/Phi-3.5-mini-instruct`), llama.cpp u Ollama tras fusionar el adaptador con el base, vLLM y TGI para servir el modelo fusionado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantOsimo Maths Marking v1 | LoRA sobre ~3,8B | 512 tokens (entrenamiento) | Correccion de matematicas UK | apache-2.0 | Hugging Face |
| Phi-3.5-mini-instruct (base) | ~3,8B | 128K tokens | Proposito general | MIT | Hugging Face, ampliamente disponible |
| QuantOsimo Maths Marking v1.1 | LoRA sobre ~3,8B | 512 tokens | Correccion de matematicas UK, con validacion independiente | apache-2.0 | Hugging Face |

La alternativa mas directa es la version v1.1 del mismo autor, que excluye los anos 2023-2024 del entrenamiento para disponer de un conjunto de validacion independiente y cuyo sanity check se repitio con el adaptador completamente aplicado. Frente al modelo base Phi-3.5-mini-instruct, este adaptador especializa el formato de mark schemes britanicos pero restringe el ambito a matematicas y al ingles.

## Limitaciones y advertencias

- No ha sido entrenado con respuestas de estudiantes ni con notas asignadas; no se ha medido su capacidad real de correccion.
- El sanity check publicado es in-distribution (las preguntas de 2023-2024 estaban en entrenamiento) y se ejecuto con el adaptador aplicado solo parcialmente sobre el modelo base incorrecto.
- Repeticion del prompt: tras responder, el modelo tiende a repetir partes de la instruccion, la pregunta o el mark scheme; se recomienda limitar los tokens generados y truncar la salida.
- Entrada ruidosa: los mark schemes extraidos de PDF contienen ecuaciones rotas, simbolos perdidos y lineas desordenadas, especialmente en OCR y A-Level; el comportamiento frente a ruido no se ha medido.
- Carga incorrecta del base: debe cargarse sobre `unsloth/Phi-3.5-mini-instruct`, no sobre `microsoft/Phi-3.5-mini-instruct`, ya que este ultimo fusiona las proyecciones y solo se aplican 64 de los 224 modulos LoRA (advertencia "Found unexpected adapter keys").
- Discrepancia de cuantizacion: entrenado en 4-bit y cargado en fp16, las salidas pueden diferir ligeramente de las de entrenamiento.
- Ambito restringido a matematicas y a especificaciones del Reino Unido (AQA, Edexcel, OCR).
- Uso previsto exclusivamente de investigacion: no debe usarse para calificar a estudiantes reales ni para tomar decisiones sobre ellos sin una evaluacion propia frente a notas de examinadores.
- Licencia apache-2.0, que permite uso comercial del adaptador, pero el modelo base y los datos subyacentes tienen sus propias condiciones; los mark schemes originales estan sujetos a derechos de autor de las juntas examinadoras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Osam-2025/quantosimo-maths-marking-v1
- Version v1.1: https://huggingface.co/Osam-2025/quantosimo-maths-marking-v1.1
- Dataset de muestra: https://huggingface.co/datasets/Osam-2025/uk-gcse-alevel-maths-markschemes-2018-2025
- Modelo base (Unsloth): https://huggingface.co/unsloth/Phi-3.5-mini-instruct
- Modelo base (Microsoft): https://huggingface.co/microsoft/Phi-3.5-mini-instruct
