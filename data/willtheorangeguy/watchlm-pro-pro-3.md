# willtheorangeguy/WatchLM-Pro-Pro-3

## Resumen

WatchLM Pro Pro 3 es un modelo de generacion de texto en ingles de 154.176 parametros desarrollado por willtheorangeguy, disenado para inferencia offline en entornos con recursos muy limitados. Se trata de una red recurrente basada en una unica GRU de 96 unidades ocultas que comparte los pesos de embedding y de salida, con un vocabulario de 1024 piezas que incluye caracteres ASCII imprimibles y palabras frecuentes con espacio inicial.

El modelo resuelve el problema de generar completaciones cortas de texto en ingles sin depender de GPU ni de servicios en la nube, con un peso total inferior a un megabyte. Su relevancia actual es limitada fuera de contextos de investigacion sobre modelos ultrapequenos y cuantizacion: no es un modelo de proposito general, sino una prueba de concepto de entrenamiento con pesos INT8 simulados y despliegue en dispositivos tipo reloj.

La model card lo describe explicitamente como un modelo para investigacion, no como una aplicacion instalable de Garmin, y advierte de que su rendimiento fisico en ese tipo de dispositivo no esta verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (red neuronal recurrente) de una sola capa |
| Parametros totales | 154.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo recurrente; la model card no especifica ventana) |
| Tipos de cuantizacion | FP32 (checkpoint de entrenamiento), INT8 (watch.int8), INT4 (redondeo directo, segun la evaluacion) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32), watch.int8 (binario INT8 con escalas FP32), quick.bin (candidatos de decodificacion) |

## Arquitectura y entrenamiento

La arquitectura es una GRU de 96 unidades ocultas con pesos de embedding compartidos con la proyeccion de salida. El vocabulario tiene 1024 piezas, con los IDs 0, 1 y 2 reservados para padding, inicio y fin; la tokenizacion usa coincidencia mas larga (longest-match) y los espacios al inicio de las piezas son significativos. El repositorio incluye tambien quick.bin, una tabla de 256 IDs candidatos por fila de vocabulario indexada por el token anterior, que restringe la busqueda y puede alterar la salida.

El entrenamiento consistio en dos etapas de 10.000 pasos con AdamW sobre una RTX 3090 Ti, usando pesos INT8 simulados por filas con parametros maestros en punto flotante. Los datos mezclaron mensajes sinteticos, dialogo, notas y frases de ejercicio, los libros de Project Gutenberg 20203 y 1342, una muestra truncada de 2 MiB de TinyStories y 411 ejemplos filtrados generados localmente con Qwen 2.5 7B. No se usaron registros personales de reloj. La evaluacion reporta una media no ponderada de 1,010 bits por caracter ASCII para INT8, incluyendo el coste del token de fin, sobre hasta 100 ejemplos retenidos por grupo (mensajes, dialogo, libros, TinyStories, notas y frases de ejercicio).

## Capacidades

- Generacion de texto corto en ingles mediante completacion autoregresiva token a token.
- Completacion de mensajes y frases cotidianas, segun los ejemplos de la model card ("I'll be home in five minutes.").
- Decodificacion greedy con pesos INT8 y FP32.
- Soporte de decodificacion restringida mediante la tabla de candidatos quick.bin.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Completacion de mensajes cortos en ingles: el modelo puede generar continuaciones de frases habituales ("I'll be home...") con decodificacion greedy, adecuado para prototipos de interfaces de texto en dispositivos sin GPU.
- Pruebas de cuantizacion en investigacion: sirve como banco de pruebas para comparar FP32, INT8 e INT4 con un modelo de 154.176 parametros que cabe integramente en cache y permite iterar rapido.
- Inferencia offline en microcontroladores o dispositivos embebidos: el peso INT8 ocupa menos de un megabyte, lo que permite desplegarlo en plataformas con memoria muy restringida, siempre que se acepte la calidad limitada.
- Generacion de texto sintetico para experimentos de destilacion o aumento de datos en dominios acotados (notas, dialogos simples), dado que se entreno con mezclas sinteticas y TinyStories.
- Validacion de pipelines de tokenizacion longest-match: el vocabulario de 1024 piezas con espacios significativos permite verificar implementaciones de tokenizadores personalizados.
- Demostraciones educativas de redes recurrentes: la simplicidad de la GRU de 96 unidades y el codigo de inferencia incluido en la model card lo hacen util para explicar el funcionamiento de una RNN en clase o en tutoriales.
- Evaluacion de decodificacion restringida: quick.bin permite estudiar el impacto de limitar el espacio de busqueda a 256 candidatos por token en la calidad y la velocidad de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la perplejidad en bits por caracter ASCII sobre conjuntos retenidos:

| Metrica | Valor |
|---|---|
| Bits por caracter ASCII, INT8 (media no ponderada) | 1,010 |
| Grupos evaluados | mensajes, dialogo, libro 20203, libro 1342, TinyStories, notas, frases de ejercicio |
| Ejemplos por grupo | hasta 100 retenidos |
| INT4 | redondeo directo (sin valor numerico publicado) |
| Pruning | experimento que pone a cero entradas por debajo de la mediana absoluta tras reconstruir INT8 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en FP32 (154.176 parametros) y aun menor en INT8; cabe en cualquier GPU, CPU o dispositivo embebido.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizo en una RTX 3090 Ti, pero la inferencia funciona en CPU.
- Cabe en cualquier GPU consumer, incluida cualquier RTX o iGPU, y en microcontroladores con memoria suficiente para el vocabulario y la tabla quick.bin.
- Opciones de despliegue: PyTorch (ejemplo FP32 en la model card), carga directa de watch.int8 con escalas FP32 en little-endian, y decodificacion restringida con quick.bin. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser una GRU de 96 unidades, la latencia por token es del orden de microsegundos en CPU, pero no se publican mediciones.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. El modelo pertenece a la familia WatchLM Pro del mismo autor, enlazada en la model card, pero no se dispone de especificaciones de sus otras variantes para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WatchLM Pro Pro 3 | 154.176 | no disponible | no disponible | Hugging Face |
| Otras variantes de WatchLM Pro | no disponible | no disponible | no disponible | Coleccion en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo puede inventar numeros y repetir texto, segun advierte la propia model card.
- No puede leer sensores ni ejecutar comandos.
- Los pesos son para investigacion y no constituyen una aplicacion instalable de Garmin; el rendimiento fisico en ese tipo de dispositivo no esta verificado.
- La licencia no esta disponible, por lo que el uso comercial queda sin autorizacion explicita y debe consultarse con el autor.
- El contexto es limitado por su naturaleza recurrente y por el vocabulario de 1024 piezas; no se documenta una ventana de contexto.
- Solo soporta ingles.
- Las plantillas de entrenamiento se solapan entre splits y las muestras de evaluacion informaron el desarrollo, por lo que las metricas pueden estar optimistas.
- La decodificacion restringida con quick.bin puede cambiar la salida respecto a la busqueda completa.
- La cuantizacion INT4 usa redondeo directo, sin calibracion documentada.

## Enlaces

- Hugging Face: https://huggingface.co/willtheorangeguy/WatchLM-Pro-Pro-3
- Coleccion WatchLM Pro: https://huggingface.co/collections/willtheorangeguy/watchlm-pro-6b2758663473c3782c1c7865
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Project Gutenberg ebook 20203: https://www.gutenberg.org/ebooks/20203
- Project Gutenberg ebook 1342: https://www.gutenberg.org/ebooks/1342
