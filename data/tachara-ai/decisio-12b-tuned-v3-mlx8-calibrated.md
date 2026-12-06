# tachara-ai/Decisio-12b-tuned-v3-mlx8-calibrated

## Resumen

Decisio-12b-tuned-v3-mlx8-calibrated es un modelo de decisión derivado de google/gemma-4-12B-it, desarrollado por tachara-ai para el servidor open source decisio. Su funcion no es generar texto, sino responder preguntas cerradas sobre un texto de entrada (si/no, eleccion unica entre hasta 255 opciones, o una puntuacion en una escala definida por el usuario) devolviendo una distribucion de probabilidad sobre cada opcion en un unico forward pass, sin decodificacion autoregresiva.

El modelo se ha afinado mediante un adaptador LoRA fusionado en los pesos sobre el Gemma 4 12B base, con 11.907.350.272 parametros totales (unos 12 GB en el repositorio). Esta variante concreta es la version "calibrated" en formato MLX de 8 bits, pensada para ejecutarse en Macs con Apple silicon, y esta calibrada para que las probabilidades declaradas sean fiables (cuando indica 80%, acierta aproximadamente el 80% de las veces).

Su relevancia actual radica en que ofrece una mejora medible sobre el modelo base en una tarea concreta: +11,1 puntos de exactitud sobre 5.000 preguntas retenidas (78,8% frente a 67,7% del Gemma 4 12B base), con ganancias en todos los tipos de pregunta y manteniendo el rendimiento fuera de distribucion. La licencia es Apache 2.0 y requiere decisio 0.51.1 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), adaptador LoRA fusionado en los pesos |
| Parametros totales | 11.907.350.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit (esta variante); existen tambien bf16 22 GB, FP8 12 GB y MLX 6-bit 9 GB |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX 8-bit) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer de 12B parametros, y se ha afinado con un adaptador LoRA que posteriormente se fusiona en los pesos finales. La tarea de entrenamiento no es generacion de texto libre, sino clasificacion probabilistica de opciones: el modelo recibe un texto de estado y un conjunto de preguntas tipadas y produce, en un unico forward pass, una probabilidad para cada opcion. Esto elimina la necesidad de parsear texto generado y reduce la latencia.

Los datos de entrenamiento concretos (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Si se documenta la evaluacion: sobre 5.000 preguntas retenidas, el modelo alcanza 78,8% de exactitud (frente a 71,6% de la version tuned anterior y 67,7% del base), y mantiene 83,9% en una comprobacion de 1.178 preguntas fuera de la distribucion de entrenamiento (base 83,2%). La calibracion se ajusto con la mitad de las preguntas retenidas que no se usaron para fijar las temperaturas, y el grafico de fiabilidad muestra que las probabilidades declaradas se aproximan a la diagonal.

Una innovacion destacable es el "calculator", que calcula valores exactos de lineas de factura, nomina, fechas y horas y los antepone al modelo (disponible desde decisio 0.51.1). Ademas, el modelo soporta un add-on de vision de unos 100 MB que se descarga en el primer arranque, aunque el ajuste se hizo solo sobre texto.

## Capacidades

- Respuesta a preguntas cerradas: si/no (tipo noul), eleccion unica entre hasta 255 opciones (tipo choice) y puntuacion en una escala definida por el usuario (tipo score).
- Multiples preguntas por peticion en un unico forward pass.
- Devolucion de distribucion de probabilidad completa por opcion, con nivel de confianza.
- Calibracion de probabilidades: las confidencias declaradas son fiables a las temperaturas con las que se distribuye el repositorio.
- Calculo exacto de lineas de factura, nomina, fechas y horas mediante el calculator previo al modelo.
- Soporte de imagenes a traves del add-on de vision del modelo base (la lectura de imagen es la del base, no afinada).
- No genera texto: no hay decodificacion autoregresiva ni etiquetas think.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como tal; el modelo resuelve una unica pasada de decision.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket y devuelve en una sola pasada la probabilidad de urgencia, la categoria de equipo y la severidad en una escala, como muestra el ejemplo de la model card (acceso, 0,923 de confianza, severidad 2,803).
- Moderacion de contenido: clasificacion binaria o multietiqueta de textos con umbrales de probabilidad ajustables, aprovechando la calibracion para fijar cortes operativos.
- Enrutamiento de correo o formularios: eleccion entre un conjunto cerrado de departamentos o colas con probabilidades por opcion, integrable en un backend HTTP.
- Verificacion de facturas y nominas: el calculator calcula los valores exactos de las lineas y el modelo decide si el documento es coherente o requiere revision.
- Encuestas y formularios estructurados: conversion de respuestas de texto libre en puntuaciones sobre escalas definidas, con distribucion de probabilidad para medir incertidumbre.
- Analisis de imagenes con pregunta cerrada: con el add-on de vision activado, responder si/no o elegir categoria sobre una foto (por ejemplo, si el cielo esta despejado) usando el placeholder de imagen en el estado.
- Filtrado previo en pipelines RAG: decidir si un fragmento recuperado es relevante para una consulta antes de pasarlo a un modelo generativo, reduciendo coste y latencia.

## Benchmarks y rendimiento

| Metrica | Gemma 4 12B base | Decisio 12B tuned anterior | Decisio v3 |
|---|---|---|---|
| Exactitud en 5.000 preguntas retenidas | 67,7% | 71,6% | 78,8% |
| Comprobacion fuera de distribucion (1.178 preguntas) | 83,2% | no disponible | 83,9% |
| Ganancia sobre el base | - | +3,9 puntos | +11,1 puntos |

Latencia medida en un Mac Apple M5 Pro con 64 GB: mediana de aproximadamente 0,9 s por peticion (percentil 95 de 1,07 s) sobre 100 peticiones de longitud mixta, una a una. El servidor completo (pesos MLX 8-bit, tagger del calculator en CPU y runtime) alcanzo un pico de 14,4 GiB de memoria.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 12 GB para los pesos MLX 8-bit; el servidor completo pico en 14,4 GiB en la prueba documentada.
- GPU recomendadas: no se documentan GPU concretas para esta variante MLX; la model card indica que corre en Mac con Apple silicon (MLX), en GPU con vLLM o en Ollama.
- Cabe en consumer GPU: si, en configuraciones con al menos 12-16 GB de memoria; la variante MLX 6-bit (9 GB) reduce aun mas el requisito.
- Opciones de despliegue: decisio con backend MLX (`pip install "decisio[mlx]"`), vLLM, Ollama. Para imagenes, `decisio[mlx-images]` con `--images on`.
- Latencia y throughput: mediana de 0,9 s por peticion en Apple M5 Pro, 64 GB, con peticiones en serie; no se documenta throughput en paralelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decisio-12b-tuned-v3-mlx8-calibrated | 11,9B | no disponible | Decision probabilistica cerrada | Apache 2.0 | Hugging Face (8 variantes) |
| google/gemma-4-12B-it | 12B | no disponible | Generacion de texto | no disponible en la informacion | Hugging Face |
| Decisio 12B tuned anterior (v2) | 12B | no disponible | Decision probabilistica cerrada | no disponible | Hugging Face |
| Decisio v3 bf16 / FP8 / MLX 6-bit | 11,9B | no disponible | Decision probabilistica cerrada | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos de decision alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: solo responde preguntas cerradas con opciones predefinidas; no sirve para generacion libre, resumen ni chat.
- El ajuste se realizo solo sobre texto; la lectura de imagenes usa el modelo base y el calculator, las tareas y el modo thinking no se ejecutan en peticiones con imagenes.
- Las probabilidades estan calibradas a las temperaturas con las que se distribuye este repositorio; alterarlas puede degradar la fiabilidad.
- Requiere decisio 0.51.1 o superior; versiones anteriores no son compatibles.
- El tagger del calculator anade decenas de milisegundos a las peticiones cuyo texto lee.
- No se documentan sesgos conocidos, idiomas soportados ni riesgo de alucinacion especifico en la informacion disponible; al no generar texto, el riesgo de alucinacion se limita a la clasificacion erronea.
- La licencia Apache 2.0 permite uso comercial, pero se desconoce si el modelo base impone restricciones adicionales que deban respetarse.
- Solo 89 descargas y 0 likes en el momento de la consulta: ecosistema pequeno y poca validacion externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/tachara-ai/Decisio-12b-tuned-v3-mlx8-calibrated
- Repositorio decisio: https://github.com/aminry/decisio
- Todas las variantes Decisio v3: https://huggingface.co/tachara-ai
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
