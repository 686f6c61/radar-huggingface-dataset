# willtheorangeguy/WatchLM-Pro-Plus-2

## Resumen

WatchLM-Pro-Plus-2 es un modelo de generacion de texto en ingles de caracter experimental desarrollado por willtheorangeguy, disenado para ejecutarse en un reloj Garmin en modo offline. Se trata de una unica GRU con 72 unidades ocultas que comparte la matriz de embedding con la de salida, con un total de 68.400 parametros y un vocabulario de 512 entradas. No requiere el auto-loader de Transformers y se distribuye en safetensors junto con un formato binario especifico para Connect IQ.

El modelo esta pensado para completar mensajes cortos, dialogos, notas y frases de ejercicio en un dispositivo con recursos muy limitados. Fue entrenado desde cero durante 16.000 pasos de AdamW sobre una mezcla de mensajes sinteticos, libros de Project Gutenberg y TinyStories, sin registros personales de actividad. Su relevancia radica en demostrar que es posible desplegar un modelo de lenguaje funcional en hardware wearable con presupuesto de memoria extremadamente reducido.

La ficha se basa unicamente en la informacion publicada en la model card del repositorio de Hugging Face. Muchos datos habituales (contexto, licencia, benchmarks estandar) no estan disponibles y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (recurrente) con embedding y matriz de salida compartida |
| Parametros totales | 68.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrenamiento de 64 tokens) |
| Tipos de cuantizacion | FP32, INT8 (por fila), INT4 empaquetado (QAT experimental) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors, binario propietario watch.int8 |

## Arquitectura y entrenamiento

La arquitectura es una unica GRU con 72 unidades ocultas que comparte la matriz de embedding (512 x 72) con la matriz de salida. El vocabulario consta de 512 entradas, con los IDs 0, 1 y 2 reservados para padding, inicio y fin. No hay capa de atencion ni Transformer: la inferencia se realiza paso a paso con la recurrencia de la GRU, lo que reduce drasticamente el coste computacional y de memoria.

El entrenamiento se realizo desde cero durante 16.000 pasos de AdamW, con 32 ventanas de 64 objetivos de prediccion del siguiente token por paso, sobre una RTX 3090 Ti. El dataset combina mensajes sinteticos, dialogos, notas y frases de ejercicio con los libros 20203 y 1342 de Project Gutenberg y los primeros 2 MiB de TinyStories truncados en un limite de historia. No se usaron registros personales de actividad. Ademas, se realizo un ajuste QAT INT4 experimental con 600 actualizaciones adicionales de AdamW con pesos simulados de 4 bits, que redujo la entropia cruzada de validacion de 1,5044 a 1,4146 nats por token frente a la cuantizacion INT4 directa (mediciones emparejadas sobre 20 lotes de validacion de 28 ventanas con 48 objetivos por ventana).

## Capacidades

- Generacion de texto en ingles para completar mensajes y frases cortas.
- Generacion de dialogos y notas breves.
- Generacion de frases relacionadas con ejercicio fisico.
- Inferencia offline en dispositivo wearable (Garmin) mediante Connect IQ.
- Decodificacion greedy con cuantizacion INT8 o INT4.
- No se menciona soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Autocompletado de mensajes en reloj: el modelo completa frases cortas como "I'll be home in five minutes" directamente en el dispositivo, sin conexion, gracias a sus 68.400 parametros y a la cuantizacion INT8.
- Respuestas rapidas predefinidas en wearables: puede generar variantes de mensajes breves para contestar notificaciones desde el reloj con un coste de memoria minimo.
- Notas rapidas en el reloj: genera texto corto para notas de voz o texto en escenarios donde no hay conectividad.
- Registro de frases de ejercicio: completa o sugiere frases relacionadas con actividad fisica, entrenado especificamente con ese tipo de datos.
- Demostracion educativa de modelos de lenguaje en hardware embebido: sirve como ejemplo de entrenamiento desde cero y despliegue en un dispositivo con recursos restringidos.
- Prototipado de asistentes conversacionales ultraligeros: util como base para experimentar con modelos recurrentes pequenos en entornos con presupuesto de memoria muy bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas internas de bits por caracter ASCII tras el entrenamiento (INT8 e INT4) sobre hasta 100 filas retenidas por grupo (mensajes, dialogo, libro 20203, libro 1342, TinyStories, notas y frases de ejercicio), sin valores numericos concretos en la informacion proporcionada. Para el ajuste QAT INT4 se reporta una entropia cruzada de validacion de 1,4146 nats por token frente a 1,5044 de la cuantizacion INT4 directa.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en FP32 (68.400 parametros), y aun menor en INT8 o INT4.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. El entrenamiento se realizo en una RTX 3090 Ti.
- Cabe en cualquier GPU consumer, e incluso en microcontroladores y relojes Garmin.
- Opciones de despliegue: inferencia manual con PyTorch y safetensors (no usa el auto-loader de Transformers); binario watch.int8 para Connect IQ en relojes Garmin.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (GRU ultraligera para wearables) con datos suficientes para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- El modelo puede repetir frases, inventar detalles y generar numeros plausibles pero incorrectos.
- Nunca deben usarse sus salidas para disparar comandos ni para reportar estadisticas reales de actividad.
- Capacidad limitada al ingles y a frases cortas; no es apto para tareas complejas de razonamiento.
- La licencia no esta disponible, por lo que el uso comercial no puede asumirse sin consultar al autor.
- Las plantillas de entrenamiento se solapan entre splits, lo que puede inflar las metricas de evaluacion.
- Los artefactos QAT INT4 solo se han probado en escritorio, no en el reloj.
- El binario watch.int8 por si solo no es una aplicacion instalable en el reloj.
- El modelo es experimental y no esta pensado para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/willtheorangeguy/WatchLM-Pro-Plus-2
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Project Gutenberg ebook 20203: https://www.gutenberg.org/ebooks/20203
- Project Gutenberg ebook 1342: https://www.gutenberg.org/ebooks/1342
