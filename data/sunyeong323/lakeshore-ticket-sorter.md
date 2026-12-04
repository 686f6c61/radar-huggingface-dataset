# sunyeong323/lakeshore-ticket-sorter

## Resumen

Lakeshore Ticket Sorter es un clasificador de texto en ingles desarrollado por el usuario sunyeong323 y publicado en Hugging Face. Se trata de un ajuste fino (fine-tuning) completo del checkpoint base distilbert-base-uncased, orientado a sugerir una cola de atencion (queue) para los mensajes de soporte de un servicio ficticio de bicicletas compartidas llamado Lakeshore Bike Share. El modelo clasifica cada mensaje en una de cuatro categorias: `billing`, `bike_fault`, `station` y `account`.

El modelo es de proposito educativo: la model card lo describe explicitamente como una herramienta de asistencia para personal de soporte que revisa la sugerencia, y desaconseja el enrutado automatico en un servicio en produccion hasta que se valide con mensajes reales de clientes. El entrenamiento se realizo sobre datos sinteticos generados por un instructor, con un subconjunto de solo 300 mensajes de entrenamiento.

Con 66.956.548 parametros y un repositorio de 0,3 GB, es un modelo compacto que puede ejecutarse en CPU. Su relevancia actual es limitada fuera del ambito docente, pero sirve como ejemplo reproducible de comparacion entre ajuste fino completo, entrenamiento solo de la cabeza de clasificacion y una linea base TF-IDF con regresion logistica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | 66.956.548 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (maximo usado en entrenamiento con padding dinamico) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repositorio) |
| Idiomas soportados | ingles (unico idioma documentado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased (revision `12040accade4e8a0f71eabdb258fecc2e7e948be`), un transformer encoder de 6 capas destilado de BERT, y anade una cabeza de clasificacion para cuatro etiquetas. Se ajustaron todas las capas de DistilBERT y la cabeza durante 3 epocas con AdamW, weight decay de 0,01, learning rate inicial de 5e-05 y un scheduler lineal. El entrenamiento uso batch size 2, un maximo de 64 tokens con padding dinamico y 2 hilos de CPU.

Los datos de entrenamiento son sinteticos: un generador proporcionado por el instructor produjo 1.200 mensajes, de los cuales un split estratificado dejo 720 de entrenamiento, 240 de validacion y 240 de test. Este modelo concreto se entreno con una muestra estratificada de solo 300 mensajes de entrenamiento (split seed 42, experiment seed 42). La evaluacion final se realizo ademas sobre un conjunto separado de 40 mensajes ficticios de soporte, con diez mensajes por cola y errores ortograficos intencionados, que no participo en entrenamiento, validacion ni seleccion de hiperparametros.

## Capacidades

- Clasificacion de texto en ingles en cuatro categorias: `billing`, `bike_fault`, `station` y `account`.
- Asistencia al enrutado de tickets de soporte al cliente (sugerencia de cola, no decision automatica).
- Tolerancia parcial a errores ortograficos, segun la evaluacion con el conjunto de 40 mensajes con faltas intencionadas.
- Ejecucion en CPU: el entrenamiento se realizo con 2 hilos de CPU y el modelo es lo bastante pequeno para inferencia sin GPU.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue no documentada; la model card solo describe texto en ingles.

## Casos de uso

- Triaje asistido de tickets de soporte: el modelo sugiere una cola entre las cuatro disponibles y el agente humano confirma o corrige. Es adecuado por su bajo coste de inferencia y porque la model card lo disena explicitamente para revision humana.
- Prototipado de pipelines de clasificacion: sirve como punto de partida para montar un flujo de preprocesado, tokenizacion y clasificacion antes de sustituir el modelo por uno entrenado con datos reales.
- Docencia y comparacion de metodos: permite reproducir la comparacion entre ajuste fino completo, entrenamiento solo de la cabeza y TF-IDF con regresion logistica sobre el mismo conjunto de 300 ejemplos.
- Filtrado por categoria en herramientas internas: para separar mensajes de facturacion de los de averia de bicicleta en un panel de soporte, con la precaucion de que la categoria `station` mostro un recall del 50% en la muestra separada.
- Clasificacion en entornos sin GPU: al ser un DistilBERT de 67 millones de parametros, puede desplegarse en servidores modestos o incluso en local para pruebas de integracion.
- Generacion de etiquetas de arranque (weak labeling): usar sus predicciones como etiquetas iniciales para anotar un corpus mayor que despues se revise manualmente, dado el bajo coste por inferencia.

## Benchmarks y rendimiento

Resultados de validacion (300 mensajes de entrenamiento, semillas 42, 1 y 2 sobre el mismo conjunto de validacion):

| Metodo | Media | Minimo | Maximo |
|---|---:|---:|---:|
| Etiqueta mas comun | 28,75% | 28,75% | 28,75% |
| TF-IDF + regresion logistica | 85,56% | 81,67% | 88,33% |
| Solo cabeza (head-only) | 78,33% | 76,67% | 80,42% |
| Ajuste fino completo | 91,53% | 90,42% | 92,50% |

El modelo final (experiment seed 42, ajuste fino completo) obtuvo 91,67% de accuracy en validacion. Resultados en test (240 mensajes, puntuado una sola vez tras la seleccion de modelo):

| Metodo | Accuracy en test | Macro F1 en test |
|---|---:|---:|
| Etiqueta mas comun | 29,17% | 0,112903 |
| TF-IDF + regresion logistica | 85,83% | 0,858096 |
| Ajuste fino completo | 88,75% | 0,889869 |

En el conjunto separado de 40 mensajes, el modelo final alcanzo 87,50% de accuracy y 0,861331 de macro F1. El recall por cola fue: `billing` 100%, `bike_fault` 100%, `station` 50%, `account` 100%. Respecto al test sintetico, la accuracy cayo 1,25 puntos porcentuales y el macro F1 aproximadamente 0,0285.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (67 millones de parametros en fp32 ocupan aproximadamente 268 MB); no se han publicado cifras oficiales de cuantizacion.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente si se desea acelerar el lote.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU dedicada.
- Opciones de despliegue: transformers (PyTorch) como via directa; al ser un modelo de clasificacion con pesos safetensors, tambien puede servirse con Text Embeddings Inference o envolverse en un endpoint propio. No se documenta soporte especifico para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lakeshore Ticket Sorter | 66,9 M | 64 tokens | Clasificacion de tickets en 4 clases | Apache 2.0 | Hugging Face (21 descargas) |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base de lenguaje (encoder) | Apache 2.0 | Hugging Face |
| TF-IDF + regresion logistica (linea base del autor) | no aplica | no aplica | Clasificacion de tickets en 4 clases | no disponible | Reproducible con scikit-learn |

Frente a la linea base TF-IDF, el ajuste fino completo mejora la accuracy en test 2,92 puntos porcentuales (88,75% frente a 85,83%) y el macro F1 en aproximadamente 0,032. Frente a distilbert-base-uncased, la diferencia principal es que este checkpoint esta especializado en la tarea y limita la longitud de entrada a 64 tokens. No se dispone de comparaciones con otros clasificadores de tickets publicados.

## Limitaciones y advertencias

- Los datos de entrenamiento son inventados; las frases repetidas pueden facilitar artificialmente la clasificacion y hacer menos fiables las estimaciones de rendimiento.
- En el conjunto generado, 205 filas repetian un texto tras su primera aparicion y 28 textos distintos tenian etiquetas asignadas diferentes, lo que introduce ambiguedad en las etiquetas.
- Algunos mensajes carecen de tema claro o combinan varios temas, lo que puede hacer ambigua su etiqueta.
- El estudio uso pocos datos (300 ejemplos de entrenamiento) y solo tres semillas; los rangos de semillas son minimos y maximos observados, no intervalos de confianza.
- El mismo conjunto de validacion se uso para ajuste de hiperparametros y para la comparacion formal, lo que puede inflar ligeramente las cifras de validacion.
- El recall de la cola `station` fue del 50% en la muestra separada de 40 mensajes; esta categoria es la mas debil.
- El conjunto separado de 40 mensajes es una muestra pequena de aula, sin tickets reales de clientes; la generalizacion a trafico real de soporte no esta demostrada.
- La model card desaconseja el enrutado automatico en un servicio en vivo hasta validar el modelo con mensajes representativos de clientes.
- Solo se documenta el ingles; no hay evaluacion multilingue.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias de la model card sobre validacion previa siguen siendo relevantes para produccion.
- Riesgo de alucinacion no aplicable en el sentido generativo (es un clasificador), pero si existe riesgo de clasificacion erronea silenciosa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sunyeong323/lakeshore-ticket-sorter
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia del checkpoint base: https://huggingface.co/distilbert/distilbert-base-uncased/blob/12040accade4e8a0f71eabdb258fecc2e7e948be/LICENSE
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web.
