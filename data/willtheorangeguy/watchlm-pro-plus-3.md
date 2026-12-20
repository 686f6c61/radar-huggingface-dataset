# willtheorangeguy/WatchLM-Pro-Plus-3

## Resumen

WatchLM-Pro-Plus-3 es un modelo de generacion de texto en ingles de 68.400 parametros desarrollado por el usuario willtheorangeguy, disenado para inferencia offline en entornos con recursos extremadamente limitados. Se trata de una red recurrente de tipo GRU con 72 unidades ocultas que comparte los pesos de embedding y de salida, entrenada sobre un conjunto de datos mixto que incluye TinyStories, libros de Project Gutenberg y ejemplos sinteticos generados con Qwen 2.5 7B.

El modelo emplea un vocabulario de 512 piezas que cubre caracteres ASCII imprimibles y palabras frecuentes con espacios iniciales, y se distribuye en formato safetensors (FP32) junto con una version cuantizada a INT8 (watch.int8) y una tabla de candidatos precalculados (quick.bin) para acelerar la decodificacion. Su relevancia radica en servir como banco de pruebas para tecnicas de cuantizacion, poda y entrenamiento con pesos simulados en INT8 sobre hardware de consumo.

Es un modelo de investigacion, no un producto listo para produccion: su tamano minimo implica capacidades muy limitadas, y la propia model card advierte que los pesos no constituyen una aplicacion instalable para relojes Garmin ni se ha verificado su rendimiento fisico en ese tipo de dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (red neuronal recurrente) con 72 unidades ocultas y pesos de embedding y salida compartidos |
| Parametros totales | 68.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (checkpoint de entrenamiento), INT8 (watch.int8), INT4 (redondeo directo, mencionado en evaluacion) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32), watch.int8 (binario INT8), quick.bin (tabla de candidatos uint16) |

## Arquitectura y entrenamiento

El modelo es una unica GRU con 72 unidades ocultas que comparte la matriz de embedding con la proyeccion de salida, lo que reduce drasticamente el numero de parametros (68.400 en total). El vocabulario consta de 512 piezas: caracteres ASCII imprimibles y palabras frecuentes con espacios iniciales significativos. Los IDs 0, 1 y 2 representan padding, inicio y fin, y la tokenizacion se realiza por coincidencia mas larga en cada posicion.

El entrenamiento se llevo a cabo en dos etapas de 10.000 pasos con AdamW sobre una RTX 3090 Ti, utilizando pesos INT8 simulados por filas con parametros maestros en punto flotante. Los datos mezclaron mensajes sinteticos, dialogos, notas, frases de ejercicio, los libros 20203 y 1342 de Project Gutenberg, una muestra truncada de 2 MiB de TinyStories y 411 ejemplos filtrados generados localmente con Qwen 2.5 7B. No se usaron registros personales de reloj. La model card menciona tambien un experimento de poda que pone a cero las entradas por debajo de la mediana del valor absoluto en cada matriz de la GRU tras la reconstruccion INT8.

## Capacidades

- Generacion de texto en ingles mediante completado autoregresivo token a token.
- Decodificacion greedy con soporte para cuantizacion INT8 e INT4.
- Uso de una tabla de candidatos precalculados (quick.bin) que restringe la busqueda a 160 IDs por fila de vocabulario, acelerando la inferencia a costa de posible perdida de calidad.
- Capacidad de producir mensajes cortos y dialogos simples, segun los ejemplos de la model card ("I'll be home in five minutes.").
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (vision, audio) ni de modo de pensamiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion sobre cuantizacion extrema: el modelo sirve para validar pipelines de cuantizacion INT8 e INT4 y tecnicas de poda en redes recurrentes pequenas, comparando bits por caracter entre variantes.
- Prototipado de inferencia offline en microcontroladores: con 68.400 parametros y pesos INT8, es viable ejecutar decodificacion en dispositivos con memoria muy reducida, como ejercicio de viabilidad tecnica.
- Generacion de mensajes cortos predefinidos: puede utilizarse para completar frases breves de tipo aviso o recordatorio en entornos simulados, siempre con revision humana.
- Banco de pruebas de tokenizacion: su esquema de coincidencia mas larga con 512 piezas y espacios significativos permite evaluar implementaciones de tokenizadores ligeros.
- Educacion en modelos de lenguaje: por su tamano minimo y codigo de ejemplo incluido, resulta adecuado para explicar el funcionamiento interno de una GRU, el sharing de embeddings y la decodificacion greedy.
- Evaluacion de tecnicas de entrenamiento con pesos simulados: el enfoque de dos etapas con pesos INT8 simulados y parametros maestros en FP32 puede reproducirse como referencia metodologica.
- Comparacion de metricas de compresion: la metrica de bits por caracter ASCII permite medir el impacto de distintas cuantizaciones sobre la calidad de generacion.

## Benchmarks y rendimiento

La model card reporta una metrica propia de bits por caracter ASCII (incluyendo el coste del token de fin) sobre hasta 100 ejemplos retenidos por grupo, en el orden: mensajes, dialogo, libro 20203, libro 1342, TinyStories, notas y frases de ejercicio. El valor medio no ponderado para INT8 fue de 1.104. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Bits por caracter ASCII (media no ponderada, INT8) | 1.104 |
| INT4 | redondeo directo (sin valor numerico publicado) |
| Benchmarks estandar (MMLU, HumanEval, GSM8K) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en FP32 (68.400 parametros x 4 bytes) y aun menor en INT8, por lo que cabe en cualquier dispositivo con memoria minima.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizo en una RTX 3090 Ti, pero la inferencia puede ejecutarse en CPU.
- Cabe en cualquier GPU de consumo, incluida la gama mas baja, y en microcontroladores con suficiente memoria para el vocabulario y la tabla de candidatos.
- Opciones de despliegue: PyTorch con safetensors y huggingface_hub (ejemplo oficial en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La tabla quick.bin de 160 candidatos por fila de vocabulario esta disenada para reducir el coste de busqueda en la decodificacion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la categoria de redes recurrentes miniatura para generacion de texto, pero no se han encontrado alternativas con datos verificables para comparar parametros, contexto, rendimiento, licencia y disponibilidad.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WatchLM-Pro-Plus-3 | 68.400 | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento con TinyStories y libros de Gutenberg puede introducir sesgos propios de esas fuentes.
- Riesgo de alucinacion: la model card advierte explicitamente que el modelo puede inventar numeros y repetir texto.
- Limitaciones de contexto e idioma: solo ingles; la longitud de contexto no esta documentada; el vocabulario de 512 piezas limita la expresividad.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede confirmarse el uso comercial. La model card indica que los pesos son para investigacion.
- La tabla quick.bin restringe la busqueda a 160 candidatos por fila, lo que puede alterar la salida respecto a la busqueda completa.
- Las plantillas se solapan entre particiones de entrenamiento y evaluacion, y las muestras informaron el desarrollo, lo que puede inflar las metricas reportadas.
- El modelo no puede leer sensores ni ejecutar comandos.
- Los pesos no constituyen una aplicacion instalable para Garmin y el rendimiento fisico en ese tipo de dispositivo no esta verificado.
- El tamano del repositorio aparece como 0.0 GB en los metadatos del Hub, lo que puede indicar que los archivos no estan correctamente contabilizados o que el repositorio esta vacio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willtheorangeguy/WatchLM-Pro-Plus-3
- Coleccion WatchLM Pro: https://huggingface.co/collections/willtheorangeguy/watchlm-pro-6b2758663473c3782c1c7865
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Project Gutenberg ebook 20203: https://www.gutenberg.org/ebooks/20203
- Project Gutenberg ebook 1342: https://www.gutenberg.org/ebooks/1342
