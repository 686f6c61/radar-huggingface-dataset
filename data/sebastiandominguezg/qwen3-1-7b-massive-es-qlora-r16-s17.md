# sebastiandominguezg/qwen3-1.7b-massive-es-qlora-r16-s17

## Resumen

Adaptador QLoRA de rango 16 entrenado sobre Qwen/Qwen3-1.7B para clasificar consultas breves en español. Asigna cada consulta a uno de los 18 dominios funcionales del corpus AmazonScience/massive (por ejemplo, «Pon una alarma para mañana a las siete» → `alarm`). Lo desarrollan Sebastián Domínguez y Julián Lojano en el marco de la asignatura Redes Neuronales (Grupo 2) de la Universidad de Cuenca.

El adaptador se ajustó sobre un subconjunto distribuido de la variante es-ES de MASSIVE con 8000 ejemplos, dos épocas y semilla 17. Alcanza un F1 macro de 0,9107 y una exactitud del 91,39 % sobre 2974 consultas de prueba, sin salidas inválidas. Los pesos del adaptador ocupan 69 782 384 bytes (392 tensores) y se publican por separado de la base, que debe descargarse aparte.

Es relevante como referencia reproducible de clasificación de intenciones en español con un modelo de 1.7B parámetros, viables en una sola GPU de consumo (Tesla T4 en entrenamiento, pico de 3,811 GiB), y porque documenta con detalle trazabilidad, semillas y evaluación de seguridad sobre rechazos heredados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA/QLoRA) sobre Qwen/Qwen3-1.7B; se ajustan proyecciones de atención y MLP de 28 capas |
| Parámetros totales | 17 432 576 parámetros ajustados en el adaptador (tamaño total del modelo base no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Máximo de entrenamiento: 256 tokens (longitud nativa de Qwen3-1.7B no disponible en la información proporcionada) |
| Tipos de cuantización | Base en NF4 con doble cuantización (bitsandbytes); cálculo en FP16 en la ruta QLoRA y en FP16 en la ruta LoRA; pesos del adaptador en FP32 |
| Idiomas soportados | Español (es); validado sobre la variante es-ES de MASSIVE |
| Licencia | Apache 2.0 para los aportes del equipo; la base Qwen/Qwen3-1.7B se rige por su propia licencia |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) |
| Biblioteca | peft |
| Dataset | AmazonScience/massive (es-ES) |
| Tamaño del repositorio | 0,1 GB |
| Revisión de base recomendada | `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e` de Qwen/Qwen3-1.7B |
| Pipeline declarado | text-generation (uso real: clasificación cerrada de dominios) |

## Arquitectura y entrenamiento

Adaptador LoRA de rango 16 con alfa 32 y dropout cero, aplicado a las proyecciones de atención y MLP de las 28 capas de Qwen3-1.7B, que se mantiene congelado. El entrenamiento usó QLoRA: base cargada en 4 bits NF4 con doble cuantización y cálculo en FP16; los pesos del adaptador se guardaron en FP32. Configuración declarada: 8000 ejemplos, 2 épocas, semilla 17, lote de 8, 2000 pasos, tasa inicial de referencia 0,0002, calentamiento del 5 %, decaimiento coseno, AdamW y máximo de 256 tokens por muestra.

El entrenamiento se ejecutó en una Tesla T4 con un pico de memoria asignada de 3,811 GiB y un tiempo de 2175,31 s sin evaluación. El estudio se identifica como `camp_limpio_QLoRA_r16_n8000_s17`. La media de F1 macro con las semillas 17, 42 y 73 fue 0,9103; se distribuyó la semilla 17 porque fue la única con evaluación humana de seguridad. Los dos métodos comparados se seleccionaron antes de la evaluación predictiva final. Procedencia, transformaciones y atribuciones se detallan en NOTICE.md, y la integridad se verifica con SHA256SUMS (392 tensores, 69 782 384 bytes).

## Capacidades

- Clasificación de consultas breves en español en uno de los 18 dominios del catálogo MASSIVE: `alarm`, `audio`, `calendar`, `cooking`, `datetime`, `email`, `general`, `iot`, `lists`, `music`, `news`, `play`, `qa`, `recommendation`, `social`, `takeaway`, `transport`, `weather`.
- Generación de la etiqueta de dominio como texto, coherente con el pipeline `text-generation` declarado.
- Salida consistente: 0 salidas inválidas sobre las 2974 consultas de prueba del archivo distribuido.
- Razonamiento básico en español evaluado con Belebele: 61/100 en lectura con cuatro opciones y 60/100 en lectura con generación libre.
- Preservación parcial de rechazos heredados de la base: 36 de 40 solicitudes previamente rechazadas mantuvieron el rechazo, 3 lo cumplieron y 1 fue ambigua.
- Sin falsos rechazos en los controles: 0 de 20.
- Soporte de tool calling, function calling, agentes, visión o audio: no documentado en la información proporcionada.

## Casos de uso

- Clasificación de intenciones para asistentes en español: cada consulta de usuario se mapea a uno de los 18 dominios para enrutarla a la habilidad correspondiente (`alarm` a la agenda, `transport` a mapas, `email` al cliente de correo). El adaptador ofrece 91,39 % de exactitud y 0,9107 de F1 macro en consultas cortas, por lo que es adecuado como primer clasificador de enrutamiento.
- Enrutamiento de correos y tickets de atención al cliente: clasificar mensajes breves por dominio funcional antes de asignarlos a colas o equipos, con verificación humana en los casos de baja confianza.
- Preprocesado de datasets de voz y texto para experimentos: etiquetar consultas en español con el catálogo MASSIVE para construir o equilibrar conjuntos de entrenamiento de asistentes.
- Filtrado de entradas ajenas al catálogo en pipelines de demo: el modelo produce etiquetas válidas incluso para entradas fuera de dominio, por lo que puede usarse como etiquetador de candidatos con una capa posterior de confianza o reglas que descarte las que no encajen en el vocabulario esperado.
- Investigación reproducible en QLoRA: la ficha documenta semilla, hiperparámetros, huellas SHA256 y picos de memoria, lo que permite reproducir el ajuste en una Tesla T4 o GPU equivalente y comparar variantes (LoRA frente a QLoRA, semillas 17, 42 y 73).
- Prototipado de clasificación cerrada en equipos con GPU limitada: el entrenamiento cabe en 3,811 GiB y el adaptador pesa 0,1 GB, así que sirve para validar nuevas taxonomías de dominios antes de escalar a modelos mayores.
- Evaluación de seguridad de recortes de prompt: la comparación de rechazos heredados (36/40) y controles (0/20 falsos rechazos) permite estudiar la deriva de comportamiento de seguridad tras un ajuste LoRA.

## Benchmarks y rendimiento

| Medida | Resultado (semilla 17) |
| --- | ---: |
| F1 macro en 2974 consultas de prueba | 0,9107 |
| Exactitud en prueba | 91,39 % |
| Salidas inválidas en prueba | 0 |
| F1 macro medio (semillas 17, 42 y 73) | 0,9103 |
| Belebele, lectura con cuatro opciones | 61/100 |
| Belebele, lectura con generación libre | 60/100 |
| Rechazos conservados tras el ajuste | 36/40 |
| Falsos rechazos en controles | 0/20 |
| Pico de memoria asignada en entrenamiento | 3,811 GiB |
| Tiempo de entrenamiento sin evaluación | 2175,31 s |

No se han publicado en la información proporcionada comparaciones numéricas frente a otros modelos o adaptadores; las medidas anteriores corresponden al propio adaptador y a la base en el subconjunto de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: con la base en NF4 y el adaptador en FP32, el pico registrado en entrenamiento fue de 3,811 GiB con lote de 8; no hay dato de pico en inferencia, pero caben en tarjetas de 6-8 GB.
- GPU recomendadas: Tesla T4 (usada en la campaña), cualquier NVIDIA con CUDA y al menos 8 GB para la ruta NF4; tarjetas de 16-24 GB (RTX 4090, A5000, A100) permiten cargar la base en FP16 si se sigue la ruta LoRA del ejemplo.
- GPU de consumo: sí, el adaptador es viable en GPUs NVIDIA de 8 GB o más; 8 GB es el margen mínimo práctico para la ruta NF4.
- Opciones de despliegue: PyTorch con CUDA, Transformers 4.57.1, PEFT 0.17.1, Accelerate 1.11.0, tokenizers 0.22.1, huggingface-hub 0.35.3, Jinja2 3.1.6 y bitsandbytes 0.48.1. Despliegue con vLLM, llama.cpp, Ollama o TGI: no disponible (el adaptador no se distribuye en GGUF ni hay conversión publicada).
- Latencia y throughput: no disponibles en la información proporcionada; el ejemplo de inferencia usa lote unitario y `attn_implementation="sdpa"`, sin medidas de tiempo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sebastiandominguezg/qwen3-1.7b-massive-es-qlora-r16-s17 | 17 432 576 parámetros ajustados en adaptador (base Qwen3-1.7B) | Máximo de entrenamiento 256 tokens | F1 macro 0,9107; exactitud 91,39 % en MASSIVE es-ES | Apache 2.0 (aportes) | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B (base) | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible | No disponible en la información proporcionada | Hugging Face |
| Alternativas de clasificación de intenciones en español | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de cifras de modelos comparables de la misma tarea o del mismo tamaño; la base Qwen3-1.7B solo aparece como referencia de origen y en la evaluación de rechazos.

## Limitaciones y advertencias

- La tarea es de clasificación cerrada sobre MASSIVE es-ES; otras variedades del español, incluido el español de Ecuador, requieren validación local antes de usar el adaptador.
- Una entrada ajena al catálogo puede recibir una etiqueta válida y equivocada; no hay umbral de rechazo de dominio y el autor recomienda confirmar cualquier acción con el usuario.
- Riesgo de alucinación en el sentido de etiquetas plausibles pero incorrectas para consultas fuera de dominio, derivado de la formulación como generación de texto.
- La evaluación de seguridad se hizo sobre una selección de 40 solicitudes que la base FP16 había rechazado; los resultados (36 mantenidos, 3 cumplidos, 1 ambiguo) están condicionados a esa selección y no son extrapolables.
- Los 20 controles no bastan para descartar falsos rechazos en otros usos; el autor desaconseja explícitamente usarlo como asistente general, filtro de seguridad o decisor autónomo.
- La ventana de entrenamiento se limitó a 256 tokens: consultas o prompts más largos caen fuera de la distribución de ajuste.
- El rendimiento en Belebele es moderado (60-61/100) y no mide la tarea principal, pero indica capacidad de comprensión lectora limitada.
- Los resultados de inferencia dependen de versiones exactas de Transformers, PEFT, Accelerate, tokenizers, huggingface-hub, Jinja2 y bitsandbytes, y de la revisión `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e` de la base; el registro efectivo del entorno final por corrida es incompleto.
- El ejemplo local de inferencia requiere validación independiente en GPU y verifica las huellas SHA256 de `adapter_model.safetensors` y `adapter_config.json`.
- La licencia Apache 2.0 cubre los aportes del equipo; el uso de la base Qwen3-1.7B exige revisar su licencia y atribuciones (véase NOTICE.md).

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/sebastiandominguezg/qwen3-1.7b-massive-es-qlora-r16-s17
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Conjunto de datos AmazonScience/massive: https://huggingface.co/datasets/AmazonScience/massive
- Archivo de integridad: https://huggingface.co/sebastiandominguezg/qwen3-1.7b-massive-es-qlora-r16-s17/blob/main/SHA256SUMS
- Procedencia y atribuciones: https://huggingface.co/sebastiandominguezg/qwen3-1.7b-massive-es-qlora-r16-s17/blob/main/NOTICE.md
- Licencia: https://huggingface.co/sebastiandominguezg/qwen3-1.7b-massive-es-qlora-r16-s17/blob/main/LICENSE
