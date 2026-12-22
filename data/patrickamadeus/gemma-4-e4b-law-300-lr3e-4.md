# patrickamadeus/gemma-4-E4B-law-300-lr3e-4

## Resumen

`gemma-4-E4B-law-300-lr3e-4` es un conjunto de adaptadores LoRA publicados por el usuario patrickamadeus sobre el modelo base `google/gemma-4-E4B-it` de Google. No es un modelo completo, sino 20 checkpoints de un experimento piloto de ajuste fino con tasa de aprendizaje 3e-4 orientado a edicion de texto legal en ingles e indonesio. El autor lo describe explicitamente como un "research-trial" sobre un conjunto de datos ficticio de 328 filas y 24 patrones de tarea, sin datos de clientes reales.

El interes de esta publicacion es metodologico: documenta un protocolo de validacion cruzada por grupos de patrones (4 grupos, cada ejecucion deja fuera uno de ellos) con metricas de perdida en holdout, exact match, porcentaje de respuestas con todas las cifras correctas y similitud chrF. Sirve como referencia reproducible para quienes disenan experimentos de LoRA sobre tareas estructuradas, no como un modelo utilizable en produccion.

El autor advierte de forma explicita que no debe usarse para fines legales reales y que no existe un checkpoint final entrenado con todos los datos, solo los 20 intermedios de seleccion de hiperparametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (clase `AutoModelForImageTextToText`); arquitectura interna del base no disponible en la informacion proporcionada |
| Parametros totales | No disponible (solo se indica rango LoRA 16, alpha 32, dropout 0.05 sobre capas de atencion y MLP del modelo de lenguaje) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repo; el entrenamiento se hizo con el base en bfloat16 sin cuantizar y pesos LoRA en float32 |
| Idiomas soportados | Ingles (en) e indonesio (id) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA montado sobre `google/gemma-4-E4B-it`. La configuracion de LoRA es rango 16, alpha 32 y dropout 0.05, aplicada a las capas de atencion y MLP del modelo de lenguaje. El modelo base se mantiene en bfloat16 sin cuantizacion y los pesos del adaptador en float32. El entrenamiento usa AdamW sin weight decay, gradiente recortado a norma 1.0, tasa de aprendizaje 3e-4 con decaimiento coseno hasta 0 tras un 5 por ciento de warmup, 5 epocas y batch size 8, con semilla 0. La perdida se calcula unicamente sobre la respuesta. El formato de prompt es la plantilla de chat de Gemma 4, sin system prompt y con el modo de razonamiento desactivado (etiquetas think desactivadas).

Los datos son 328 filas ficticias con 24 patrones de tarea, divididos en 4 grupos por patron. Se ejecutaron 4 entrenamientos, cada uno dejando fuera un grupo para evaluar generalizacion a patrones no vistos. Se guardaron 20 checkpoints (4 ejecuciones x 5 epocas) en subcarpetas `group<N>/epoch<N>`, cada uno con un `training_config.json` que incluye ajustes y puntuaciones. No hay un modelo final entrenado con todos los datos.

## Capacidades

- Generacion de texto y edicion estructurada de contenido legal ficticio en ingles e indonesio.
- Ajuste sobre tareas de transformacion con respuesta corta y verificable (patrones con cifras y campos concretos).
- Capacidad multimodal heredada del base (`AutoModelForImageTextToText`), aunque el ajuste se centra en texto.
- No hay evidencia en la informacion proporcionada de soporte de tool calling, function calling, agentes, modo de razonamiento activado ni capacidades de audio.
- El modo de razonamiento del base se uso desactivado durante el entrenamiento.
- Multilingue limitado a los dos idiomas del dataset (en, id).

## Casos de uso

- Reproduccion de experimentos de LoRA: el repositorio permite replicar el protocolo de validacion cruzada por grupos de patrones con 4 ejecuciones y 5 epocas, util para comparar tasas de aprendizaje o rangos de LoRA en tareas estructuradas.
- Estudio de generalizacion a patrones no vistos: las metricas por grupo left-out (perdida, exact match, todas las cifras correctas, chrF) sirven para analizar cuanto generaliza un adaptador cuando cambia el tipo de tarea y no solo la instancia.
- Diseno de pipelines de evaluacion para tareas legales sinteticas: las metricas de "todas las cifras correctas" y chrF son un ejemplo de evaluacion automatica para respuestas con campos numericos, aplicable a otros dominios regulados.
- Investigacion sobre sobreajuste en datasets pequenos: la curva de perdida en holdout muestra el minimo en la epoca 2 (0.911) y el deterioro posterior hasta 0.979 en la epoca 5, un caso de estudio de early stopping con 328 filas.
- Punto de partida para ajuste en indonesio juridico: al cubrir en e id con plantilla de chat de Gemma 4, los adaptadores pueden servir como inicializacion para experimentos posteriores con datos reales anonimizados.
- Docencia y formacion en PEFT: el codigo de carga con `PeftModel.from_pretrained` y subcarpeta por grupo y epoca es un ejemplo minimo de gestion de multiples checkpoints de un mismo experimento.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el grupo left-out de cada ejecucion. No son benchmarks estandar (MMLU, HumanEval, GSM8K), sino metricas internas del experimento.

Perdida en holdout (menor es mejor):

| | Grupo 0 | Grupo 1 | Grupo 2 | Grupo 3 | Media |
|---|---|---|---|---|---|
| Antes de entrenar | 1.409 | 1.532 | 0.650 | 0.572 | 1.041 |
| Epoca 1 | 1.458 | 1.228 | 0.594 | 0.450 | 0.932 |
| Epoca 2 | 1.104 | 1.316 | 0.686 | 0.536 | 0.911 |
| Epoca 3 | 1.169 | 1.410 | 0.729 | 0.528 | 0.959 |
| Epoca 4 | 1.196 | 1.432 | 0.744 | 0.535 | 0.977 |
| Epoca 5 | 1.196 | 1.435 | 0.748 | 0.538 | 0.979 |

Exact match (%):

| | Grupo 0 | Grupo 1 | Grupo 2 | Grupo 3 | Media |
|---|---|---|---|---|---|
| Antes de entrenar | 20.0 | 10.0 | 45.2 | 59.5 | 33.7 |
| Epoca 1 | 20.0 | 20.0 | 52.4 | 59.5 | 38.0 |
| Epoca 2 | 20.0 | 23.8 | 53.6 | 52.4 | 37.4 |
| Epoca 3 | 20.0 | 21.2 | 51.2 | 52.4 | 36.2 |
| Epoca 4 | 20.0 | 21.2 | 51.2 | 52.4 | 36.2 |
| Epoca 5 | 20.0 | 21.2 | 51.2 | no evaluado | n/a |

Todas las cifras correctas (%):

| | Grupo 0 | Grupo 1 | Grupo 2 | Grupo 3 | Media |
|---|---|---|---|---|---|
| Antes de entrenar | 67.5 | 81.2 | 83.3 | 88.2 | 80.1 |
| Epoca 1 | 63.7 | 83.8 | 92.9 | 92.7 | 83.3 |
| Epoca 2 | 70.0 | 100.0 | 78.6 | 82.3 | 82.7 |
| Epoca 3 | 66.2 | 98.8 | 78.6 | 83.8 | 81.8 |
| Epoca 4 | 66.2 | 95.0 | 78.6 | 83.8 | 80.9 |
| Epoca 5 | 63.7 | 95.0 | 78.6 | no evaluado | n/a |

Similitud chrF (0 a 1):

| | Grupo 0 | Grupo 1 | Grupo 2 | Grupo 3 | Media |
|---|---|---|---|---|---|
| Antes de entrenar | 0.661 | 0.692 | 0.799 | 0.877 | 0.757 |
| Epoca 1 | 0.647 | 0.688 | 0.811 | 0.876 | 0.756 |
| Epoca 2 | 0.649 | 0.699 | 0.809 | 0.851 | 0.752 |
| Epoca 3 | 0.649 | 0.703 | 0.808 | 0.849 | 0.752 |
| Epoca 4 | 0.648 | 0.702 | 0.811 | 0.849 | 0.752 |
| Epoca 5 | 0.648 | 0.703 | 0.808 | no evaluado | n/a |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El adaptador pesa 2.8 GB en el repositorio y se carga sobre el modelo base en bfloat16; el requisito real depende del base `google/gemma-4-E4B-it`, cuyos parametros totales no se detallan en la ficha.
- GPU recomendadas: no disponibles en la informacion proporcionada. La carga de ejemplo usa `device_map="auto"` con `dtype="bfloat16"`, lo que requiere GPU con soporte bfloat16.
- Cabe en GPU de consumo: no disponible; el repositorio indica una clase `AutoModelForImageTextToText`, pero no se especifica el tamano efectivo del base.
- Opciones de despliegue: PEFT + Transformers (`PeftModel.from_pretrained` con `subfolder="group0/epoch1"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos comparativos con otros modelos en la informacion proporcionada. La unica referencia natural es el modelo base `google/gemma-4-E4B-it`, sobre el que este repositorio solo aporta los adaptadores LoRA; sus metricas de base (fila "Antes de entrenar") aparecen en la seccion de benchmarks.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `patrickamadeus/gemma-4-E4B-law-300-lr3e-4` | Adaptador LoRA | No disponible | No disponible | apache-2.0 | Hugging Face, 0 descargas |
| `google/gemma-4-E4B-it` | Modelo base | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- El autor indica explicitamente "Not for legal use": no debe emplearse para asesoramiento o tramitacion legal real.
- Entrenado sobre 328 filas ficticias y 24 patrones; no hay datos reales ni datos de clientes.
- No existe un checkpoint final entrenado con todos los datos; solo los 20 intermedios de seleccion de hiperparametros.
- Evaluacion automatica con una unica respuesta de referencia: puede marcar como incorrecta una respuesta correcta redactada de otra forma y no mide calidad legal.
- Una sola semilla por ejecucion (seed 0), lo que limita la fiabilidad estadistica de las diferencias entre epocas.
- El grupo 3 no se evaluo en la epoca 5, por lo que la media de epoca 5 no es comparable.
- El sobreajuste aparece a partir de la epoca 2 en perdida y exact match, con deterioro progresivo hasta la epoca 5.
- Idiomas limitados a ingles e indonesio; no hay evidencia de comportamiento en castellano.
- Repositorio con 0 descargas y 0 likes; sin validacion externa de la comunidad.
- Licencia apache-2.0 declarada en la ficha del adaptador, pero las condiciones de uso del modelo base `google/gemma-4-E4B-it` deben verificarse por separado antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickamadeus/gemma-4-E4B-law-300-lr3e-4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Libreria PEFT: https://huggingface.co/docs/peft
