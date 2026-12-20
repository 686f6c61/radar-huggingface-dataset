# willtheorangeguy/WatchLM-Pro-Swift-3

## Resumen

WatchLM-Pro-Swift-3 es un modelo de generacion de texto en ingles extremadamente pequeno (12.480 parametros) desarrollado por willtheorangeguy, disenado para inferencia offline en dispositivos con recursos muy limitados. Se trata de una unica GRU de 32 unidades ocultas que comparte los pesos de embedding y de salida, con un vocabulario de 192 piezas que incluye caracteres ASCII imprimibles y palabras frecuentes con espacios iniciales. El modelo se entrena sobre el dataset TinyStories junto con textos de Project Gutenberg y datos sinteticos, y se distribuye en formato safetensors (FP32) e INT8.

Su relevancia radica en su caracter experimental y educativo: demuestra que es posible entrenar y cuantizar un modelo de lenguaje funcional con un coste computacional minimo, sirviendo como banco de pruebas para tecnicas de cuantizacion (INT8, INT4), poda de pesos y decodificacion restringida. No obstante, sus capacidades son muy limitadas y no esta pensado para aplicaciones de produccion ni para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (recurrente) de una sola capa |
| Parametros totales | 12.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, INT8, INT4 (redondeo directo), poda experimental |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32), watch.int8 (INT8), quick.bin (candidatos) |

## Arquitectura y entrenamiento

El modelo es una GRU de 32 unidades ocultas con pesos de embedding y de salida compartidos (tied embeddings). El vocabulario consta de 192 piezas: caracteres ASCII imprimibles y palabras frecuentes con espacios iniciales, codificadas mediante longest-match. Los IDs 0, 1 y 2 corresponden a padding, start y end respectivamente. La decodificacion es autoregresiva y greedy.

El entrenamiento se realizo en dos etapas de 10.000 pasos con AdamW sobre una RTX 3090 Ti, utilizando pesos INT8 simulados por fila con parametros maestros en punto flotante. Los datos de entrenamiento mezclan mensajes sinteticos, dialogos, notas, frases de ejercicio, los libros 20203 y 1342 de Project Gutenberg, una muestra truncada de 2 MiB de TinyStories y 411 ejemplos filtrados generados localmente con Qwen 2.5 7B. No se usaron registros personales de reloj. El archivo quick.bin contiene 80 candidatos por fila de vocabulario indexados por el token anterior, lo que permite restringir la busqueda a coste de alterar la salida.

## Capacidades

- Generacion de texto en ingles con completado autoregresivo greedy.
- Vocabulario limitado a ASCII imprimible y palabras frecuentes con espacios iniciales.
- Inferencia offline en dispositivos con recursos minimos (disenado para relojes inteligentes).
- Cuantizacion INT8 e INT4 con redondeo directo.
- Poda experimental de pesos por mediana absoluta.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de vision, audio o modo de pensamiento.

## Casos de uso

- Experimentacion educativa con modelos de lenguaje minimos: sirve para ilustrar el ciclo completo de entrenamiento, cuantizacion y despliegue en un entorno controlado y reproducible.
- Banco de pruebas para tecnicas de cuantizacion: permite comparar FP32, INT8, INT4 y poda midiendo bits por caracter ASCII en conjuntos de validacion.
- Investigacion sobre decodificacion restringida: el archivo quick.bin permite estudiar el impacto de limitar candidatos por token previo en la calidad de la salida.
- Generacion de mensajes cortos en ingles: puede producir frases breves del estilo "I'll be home in five minutes" en escenarios de comunicacion predefinida.
- Estudio de modelos recurrentes frente a transformers: util para comparar el comportamiento de una GRU frente a arquitecturas de atencion en tareas de completado simple.
- Prototipado de inferencia en dispositivos embebidos: con 12.480 parametros y cuantizacion INT8, cabe en microcontroladores y relojes inteligentes, aunque el autor advierte que no es una aplicacion instalable para Garmin.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona una metrica propia: bits por caracter ASCII (incluyendo coste de token de fin) sobre hasta 100 ejemplos retenidos por grupo (mensajes, dialogo, libros 20203 y 1342, TinyStories, notas y frases de ejercicio). La media no ponderada para INT8 es de 1,596 bits por caracter. No se aportan valores para FP32, INT4 ni poda en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB en FP32 (12.480 parametros x 4 bytes); aun menor en INT8.
- GPU recomendadas: no requiere GPU; funciona en CPU y en dispositivos embebidos.
- Cabe en cualquier GPU consumer, incluida una RTX 4090, y en microcontroladores.
- Opciones de despliegue: PyTorch con safetensors, carga manual de watch.int8, e inferencia en Python segun el ejemplo de la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento se realizo en una RTX 3090 Ti, pero no se reportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WatchLM-Pro-Swift-3 | 12.480 | no disponible | no disponible | Hugging Face |
| Modelos TinyStories tipicos (p. ej. GPT-Neo pequenos) | millones | cientos de tokens | variable | Hugging Face |
| Modelos de lenguaje en microcontroladores (p. ej. char-RNN) | miles a decenas de miles | no disponible | variable | repositorios academicos |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; los modelos comparables de la misma categoria (modelos minimos para dispositivos embebidos) no estan identificados en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puede inventar numeros y repetir texto.
- No puede leer sensores ni ejecutar comandos.
- Los pesos son para investigacion y no constituyen una aplicacion instalable para Garmin.
- El rendimiento fisico en dispositivos reales no esta verificado.
- La licencia no esta disponible, por lo que el uso comercial es incierto.
- Solo soporta ingles y un vocabulario muy reducido (192 piezas).
- Las plantillas se solapan entre splits y las muestras informaron el desarrollo, lo que puede inflar las metricas de evaluacion.
- La decodificacion restringida con quick.bin puede alterar la salida respecto a la busqueda completa.
- La longitud de contexto no esta especificada.

## Enlaces

- Hugging Face: https://huggingface.co/willtheorangeguy/WatchLM-Pro-Swift-3
- Coleccion WatchLM Pro: https://huggingface.co/collections/willtheorangeguy/watchlm-pro-6b2758663473c3782c1c7865
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Project Gutenberg ebook 20203: https://www.gutenberg.org/ebooks/20203
- Project Gutenberg ebook 1342: https://www.gutenberg.org/ebooks/1342
