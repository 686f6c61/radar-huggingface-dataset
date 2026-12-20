# willtheorangeguy/WatchLM-Pro-Ultra-3

## Resumen

WatchLM-Pro-Ultra-3 es un modelo de generacion de texto en ingles de 295.680 parametros desarrollado por el usuario willtheorangeguy, disenado para inferencia offline en entornos con recursos muy limitados. Se trata de una red recurrente de tipo GRU con 128 unidades ocultas que comparte los pesos de embedding y de salida, lo que reduce drasticamente el numero de parametros. Su vocabulario consta de 1536 piezas que incluyen caracteres ASCII imprimibles y palabras frecuentes con espacio inicial, codificadas mediante coincidencia mas larga.

El modelo se entrenó sobre una mezcla de mensajes sinteticos, dialogos, notas, frases de ejercicio, dos libros de Project Gutenberg (ebooks 20203 y 1342), una muestra truncada de 2 MiB de TinyStories y 411 ejemplos filtrados generados localmente con Qwen 2.5 7B. No se usaron registros personales de relojes. Su relevancia radica en ser un ejemplo de modelo ultraligero cuantizado a INT8 (con experimentos en INT4 y poda) pensado para investigacion, no para produccion ni para instalacion en dispositivos Garmin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU recurrente (single GRU, 128 unidades ocultas) |
| Parametros totales | 295.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, INT8 (simulada en entrenamiento y archivo watch.int8), INT4 (redondeo directo), poda experimental |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32), watch.int8 (binario INT8), quick.bin (candidatos uint16) |

## Arquitectura y entrenamiento

La arquitectura es una unica GRU con 128 unidades ocultas y pesos de embedding compartidos con la capa de salida (weight tying). El vocabulario tiene 1536 piezas, con IDs 0, 1 y 2 reservados para padding, inicio y fin. La tokenizacion usa coincidencia mas larga (longest-match) sobre las piezas del vocabulario, donde los espacios iniciales son significativos. El archivo watch.int8 almacena las matrices de embedding, entrada y recurrencia en orden row-major con el orden de puertas de PyTorch GRU, y cada byte se reconstruye restando 128 y multiplicando por la escala de fila correspondiente.

El entrenamiento consistio en dos etapas de 10.000 pasos con AdamW sobre una RTX 3090 Ti, usando pesos INT8 simulados por filas con parametros maestros en punto flotante. Los datos combinaron mensajes sinteticos, dialogos, notas, frases de ejercicio, los libros 20203 y 1342 de Project Gutenberg, una muestra truncada de 2 MiB de TinyStories y 411 ejemplos filtrados generados con Qwen 2.5 7B. No se aplico RLHF ni DPO segun la informacion disponible. El archivo quick.bin contiene 256 IDs candidatos uint16 por fila de vocabulario indexados por el token anterior, lo que permite restringir la busqueda pero puede alterar la salida.

## Capacidades

- Generacion de texto en ingles mediante completion autoregresiva token a token.
- Razonamiento y matematicas: no disponible; el modelo es demasiado pequeno para tareas complejas.
- Generacion de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidad especial: inferencia offline con checkpoint FP32, version INT8 y archivo de candidatos para acelerar la decodificacion.
- No puede leer sensores ni ejecutar comandos, segun la propia model card.

## Casos de uso

- Completado de mensajes cortos en ingles: el modelo puede generar continuaciones de frases como "I'll be home" en entornos sin conexion, adecuado por su tamano minimo y su entrenamiento sobre mensajes sinteticos.
- Prototipado de pipelines de generacion de texto en recursos muy limitados: sirve para validar infraestructura de tokenizacion longest-match, carga de safetensors y decodificacion greedy antes de escalar a modelos mayores.
- Investigacion sobre cuantizacion INT8 e INT4: el repo incluye pesos INT8 por filas y resultados de poda, lo que permite reproducir experimentos de compresion en modelos recurrentes pequenos.
- Educacion sobre arquitecturas GRU y weight tying: el codigo de ejemplo en la model card muestra de forma explicita como cargar pesos, tokenizar y decodificar, util para ensenar conceptos de NLP.
- Generacion de texto sintetico de bajo coste para aumentar datasets: dado su entrenamiento sobre TinyStories y mensajes, puede producir frases simples para experimentos de data augmentation.
- Evaluacion de metricas bits-per-character: el archivo metrics.json permite comparar configuraciones INT8, INT4 y poda en grupos de validacion (mensajes, dialogos, libros, TinyStories, notas y frases de ejercicio).
- Demostraciones offline en dispositivos embebidos: aunque no es una aplicacion Garmin instalable, su huella de 295.680 parametros lo hace candidato para pruebas de concepto en hardware con memoria reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card reporta una metrica propia: bits por caracter ASCII incluyendo el coste del token de fin, con una media no ponderada de 0,970 para INT8 sobre hasta 100 ejemplos retenidos por grupo (mensajes, dialogos, libro 20203, libro 1342, TinyStories, notas y frases de ejercicio). Menor es mejor. INT4 usa redondeo directo y el experimento de poda puso a cero las entradas por debajo de la mediana del valor absoluto en cada matriz GRU tras la reconstruccion INT8.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en FP32 (295.680 parametros x 4 bytes ≈ 1,18 MB) y aproximadamente 0,3 MB en INT8; cabe en cualquier GPU, CPU o incluso microcontrolador con memoria suficiente.
- GPU recomendadas: no requiere GPU; la model card cita una RTX 3090 Ti solo para el entrenamiento. Para inferencia basta CPU.
- Cabe en consumer GPU: si, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: carga directa con PyTorch y safetensors segun el ejemplo de la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y probablemente no sean aplicables por el formato y tamano.
- Latencia y throughput estimados: no disponible. El ejemplo usa decodificacion greedy con 24 pasos maximos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, modelos de la misma familia WatchLM Pro aparecen en la coleccion enlazada por el autor, pero no se incluyen especificaciones de esos modelos en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WatchLM-Pro-Ultra-3 | 295.680 | no disponible | no disponible | Hugging Face (willtheorangeguy) |
| Otros modelos WatchLM Pro | no disponible | no disponible | no disponible | Coleccion en Hugging Face |
| Alternativas de texto ultraligeras | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el entrenamiento usa datos sinteticos, libros de dominio publico, TinyStories y ejemplos generados con Qwen 2.5 7B, lo que puede introducir sesgos de esas fuentes.
- Riesgo de alucinacion: la model card advierte explicitamente que el modelo puede inventar numeros y repetir texto.
- Limitaciones de contexto o idioma: solo ingles; no se especifica longitud de contexto; la tokenizacion longest-match con espacios significativos puede producir errores si el prompt no usa ASCII imprimible.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no se puede asumir uso comercial; la model card indica que los pesos son para investigacion.
- Caveats para produccion: no es una aplicacion Garmin instalable, no puede leer sensores ni ejecutar comandos, el rendimiento fisico de esta generacion no esta verificado, las plantillas se solapan entre splits y las muestras informaron el desarrollo (posible fuga de datos). El archivo quick.bin restringe la busqueda y puede cambiar la salida. La cuantizacion INT8 se simulo durante el entrenamiento y el experimento de poda es experimental.

## Enlaces

- Hugging Face: https://huggingface.co/willtheorangeguy/WatchLM-Pro-Ultra-3
- Coleccion WatchLM Pro: https://huggingface.co/collections/willtheorangeguy/watchlm-pro-6b2758663473c3782c1c7865
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Project Gutenberg ebook 20203: https://www.gutenberg.org/ebooks/20203
- Project Gutenberg ebook 1342: https://www.gutenberg.org/ebooks/1342
