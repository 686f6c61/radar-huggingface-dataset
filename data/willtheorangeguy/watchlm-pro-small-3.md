# willtheorangeguy/WatchLM-Pro-Small-3

## Resumen

WatchLM-Pro-Small-3 es un modelo de generacion de texto en ingles de 26.400 parametros desarrollado por el usuario willtheorangeguy, disenado para inferencia offline en dispositivos con recursos muy limitados. Se trata de una red recurrente de tipo GRU con 48 unidades ocultas que comparte los pesos de embedding y de salida, con un vocabulario de 256 piezas que incluye caracteres ASCII imprimibles y palabras frecuentes con espacios iniciales.

El modelo se entrena sobre una mezcla de mensajes sinteticos, dialogos, notas, frases de ejercicio, dos libros de Project Gutenberg, una muestra truncada de 2 MiB de TinyStories y 411 ejemplos filtrados generados localmente con Qwen 2.5 7B. Su relevancia radica en ser un ejemplo extremo de modelo cuantizado a INT8/INT4 con un peso total de apenas decenas de kilobytes, pensado para escenarios de investigacion sobre modelos ultraligeros y no como sustituto de LLM convencionales.

La model card advierte explicitamente de que los pesos son para investigacion, no constituyen una aplicacion instalable de Garmin y que el rendimiento fisico de esta generacion no esta verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (red recurrente) con pesos compartidos de embedding y salida |
| Parametros totales | 26.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, INT8 (por fila), INT4 (redondeo directo) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32), watch.int8 (binario INT8), quick.bin (candidatos uint16) |

## Arquitectura y entrenamiento

La arquitectura es una unica GRU con 48 unidades ocultas y pesos de embedding compartidos con la capa de salida. El vocabulario tiene 256 piezas codificadas mediante coincidencia mas larga (longest-match), con los IDs 0, 1 y 2 reservados para padding, inicio y fin. Los espacios al principio de las piezas son significativos. El checkpoint principal se distribuye en FP32 en `model.safetensors`, acompanado de `watchlm.json` con la configuracion.

El entrenamiento consistio en dos etapas de 10.000 pasos con AdamW sobre una RTX 3090 Ti, usando pesos INT8 simulados por fila con parametros maestros en punto flotante. Los datos mezclan mensajes sinteticos, dialogos, notas, frases de ejercicio, los libros 20203 y 1342 de Project Gutenberg, una muestra truncada de 2 MiB de TinyStories y 411 ejemplos filtrados generados con Qwen 2.5 7B. No se usaron registros personales de reloj. El archivo `quick.bin` contiene 96 IDs candidatos uint16 por fila de vocabulario indexados por el token anterior, lo que permite restringir la busqueda aunque puede alterar la salida.

## Capacidades

- Generacion de texto en ingles orientada a completar mensajes cortos y dialogos.
- Inferencia offline en dispositivos con recursos minimos gracias al tamano reducido del modelo.
- Cuantizacion a INT8 e INT4 con escalas por fila para reducir el espacio de almacenamiento.
- Decodificacion greedy con restriccion opcional de candidatos mediante `quick.bin`.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (vision, audio) ni modo de pensamiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion sobre modelos ultraligeros: el modelo sirve como banco de pruebas para estudiar cuantizacion INT8/INT4, poda y compresion en redes recurrentes de muy pocos parametros.
- Prototipado de autocompletado en ingles: puede integrarse en demos locales que completen frases cortas como "I'll be home in ten minutes" sin dependencias de red.
- Educacion sobre arquitecturas GRU: su codigo de inferencia en PyTorch es lo suficientemente compacto para ilustrar pesos compartidos, tokenizacion longest-match y decodificacion autoregresiva.
- Evaluacion de metricas de bits por caracter ASCII: el archivo `metrics.json` permite comparar configuraciones FP32, INT8, INT4 y poda sobre grupos de datos concretos.
- Experimentos de despliegue en microcontroladores o dispositivos embebidos: el peso INT8 y el archivo de candidatos caben en memoria muy reducida, util para validar pipelines de inferencia offline.
- Generacion de notas y mensajes sinteticos en ingles: puede emplearse para producir textos breves de entrenamiento o pruebas en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta la metrica de bits por caracter ASCII sobre hasta 100 ejemplos retenidos por grupo (mensajes, dialogo, libro 20203, libro 1342, TinyStories, notas y frases de ejercicio), con una media no ponderada de 1,316 para INT8. No se proporcionan cifras comparativas para FP32, INT4 ni la variante podada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en FP32 dado el tamano de 26.400 parametros; aun menor en INT8 e INT4.
- GPU recomendadas: cualquier GPU consumer es suficiente; el entrenamiento se realizo en una RTX 3090 Ti, pero la inferencia funciona en CPU.
- Cabe en cualquier GPU consumer e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: PyTorch con `safetensors` y `huggingface_hub` segun el ejemplo de la model card; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WatchLM-Pro-Small-3 | 26.400 | no disponible | 1,316 bits/caracter ASCII (INT8, media no ponderada) | no disponible | Hugging Face |
| Modelos TinyStories tipicos | orden de millones | no disponible | no disponible | variable | Hugging Face |
| GPT-2 small | 124 M | 1.024 tokens | no disponible en esta ficha | MIT | Hugging Face |

No se dispone de comparativas directas publicadas para este modelo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puede inventar numeros y repetir texto, segun la propia model card.
- No puede leer sensores ni ejecutar comandos.
- Los pesos son para investigacion y no constituyen una aplicacion instalable de Garmin.
- El rendimiento fisico de esta generacion no esta verificado.
- La licencia no esta disponible, por lo que el uso comercial queda sin garantias claras.
- El vocabulario esta limitado a 256 piezas en ingles, lo que restringe la cobertura linguistica y la expresividad.
- Las plantillas se solapan entre splits y las muestras influyeron en el desarrollo, lo que puede sesgar la evaluacion.
- El uso de `quick.bin` para restringir candidatos puede modificar la salida respecto a la decodificacion completa.
- La cuantizacion INT4 usa redondeo directo y la poda experimental elimina entradas por debajo de la mediana absoluta, lo que puede degradar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willtheorangeguy/WatchLM-Pro-Small-3
- Coleccion WatchLM Pro: https://huggingface.co/collections/willtheorangeguy/watchlm-pro-6b2758663473c3782c1c7865
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Project Gutenberg ebook 20203: https://www.gutenberg.org/ebooks/20203
- Project Gutenberg ebook 1342: https://www.gutenberg.org/ebooks/1342
