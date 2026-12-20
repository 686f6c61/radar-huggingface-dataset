# willtheorangeguy/WatchLM-Nano

## Resumen

WatchLM Nano es un modelo de generacion de texto experimental de 4.480 parametros desarrollado por el autor willtheorangeguy dentro del proyecto WatchLM, que explora la inferencia local en relojes Garmin. Se trata de un modelo a nivel de caracter (character-level) para ingles, con arquitectura recurrente basada en una unica capa GRU de 20 unidades ocultas y una matriz de embedding que se reutiliza como proyeccion de salida. El checkpoint en FP32 ocupa 18.376 bytes.

El modelo no emplea tokenizador: codifica caracteres ASCII imprimibles (del espacio a la tilde) restando 29 a su valor ASCII para obtener IDs entre 3 y 97, reservando los IDs 0, 1 y 2 para relleno, inicio y fin de documento. Su proposito es generar completaciones cortas y offline en dispositivos con memoria muy limitada, como relojes Garmin, y sirve como banco de pruebas para estudiar cuantizacion y despliegue en hardware embebido.

Es relevante ahora porque ejemplifica la frontera extrema de la eficiencia en modelos de lenguaje: con menos de 5.000 parametros demuestra que es posible entrenar, cuantizar y ejecutar generacion de texto en un reloj inteligente, aunque la calidad del texto resultante es muy limitada y solo apta para experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU recurrente (1 capa, 20 unidades ocultas), a nivel de caracter |
| Parametros totales | 4.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo recurrente sin ventana fija documentada) |
| Tipos de cuantizacion | FP32 (pesos publicados), INT8 (conversion separada probada en simulador), simulaciones de 8, 4 y 2 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

WatchLM Nano es un modelo recurrente puro: una unica capa GRU con 20 unidades ocultas que opera sobre embeddings de caracteres. La matriz de embedding se usa tanto en la entrada como en la proyeccion de salida (weight tying), lo que reduce drasticamente el numero de parametros. No hay integracion con AutoModel de Transformers; la inferencia se realiza con operaciones estandar de PyTorch cargando el fichero `model.safetensors`.

El entrenamiento se hizo desde cero en una RTX 3090 Ti con PyTorch y AdamW. La primera etapa duro 10.000 actualizaciones con 32 ventanas de 64 pasos por lote; una segunda etapa anadio notas cotidianas durante 4.000 actualizaciones, y el checkpoint publicado se selecciono en el paso 4.000 de esa segunda etapa segun la perdida de validacion. Las fuentes de datos incluyen plantillas sinteticas de mensajes y dialogos, notas cortas, un extracto de aproximadamente 2 MiB de TinyStories, la autobiografia de Benjamin Franklin y Pride and Prejudice, normalizados, deduplicados y divididos por grupo en aproximadamente 90% entrenamiento, 5% validacion y 5% test. El decodificador usa seleccion greedy y bloquea secuencias repetidas de ocho caracteres.

## Capacidades

- Generacion de texto a nivel de caracter en ingles, limitada a completaciones cortas.
- Codificacion directa de ASCII imprimible sin tokenizador externo.
- Inferencia offline en dispositivos con memoria muy restringida (objetivo: relojes Garmin).
- Conversion a INT8 verificada en el simulador de Connect IQ para el Forerunner 170 con un prompt fijo.
- No dispone de tool calling, function calling, modo de razonamiento, vision, audio ni capacidades de agente.
- No tiene capacidades multilingues: solo ingles.

## Casos de uso

- Experimentacion en generacion compacta: el modelo sirve para estudiar el comportamiento de redes recurrentes minimas y el efecto de la cuantizacion en calidad de texto, gracias a su tamano de 4.480 parametros y a las metricas de bits por simbolo publicadas.
- Pruebas de despliegue en hardware embebido: permite validar pipelines de conversion FP32 a INT8 y ejecucion en el simulador de Connect IQ para relojes Garmin antes de medir velocidad real en dispositivo fisico.
- Docencia e investigacion sobre modelos de lenguaje: su arquitectura GRU con weight tying y codificacion a nivel de caracter lo convierte en un ejemplo didactico para explicar embeddings, estados recurrentes y decodificacion greedy.
- Prototipado de autocompletado de notas cortas: puede generar continuaciones breves de mensajes o notas en un entorno controlado, siempre que no se requiera precision factual.
- Banco de pruebas de cuantizacion: las tablas de bits por simbolo para 32, 8, 4 y 2 bits permiten comparar esquemas de cuantizacion simetrica por fila con activaciones en coma flotante.
- Evaluacion de tecnicas de decodificacion: el bloqueo de secuencias repetidas de ocho caracteres y la seleccion greedy son mecanismos sencillos que se pueden sustituir y comparar en experimentos.

## Benchmarks y rendimiento

El autor publica bits por simbolo siguiente (menor es mejor) sobre 128 ventanas de test equidistantes por grupo, promediadas por igual entre seis grupos. La primera fila corresponde a los pesos publicados en FP32; el resto simula cuantizacion simetrica por fila con activaciones en coma flotante (el esquema de 2 bits usa tres niveles).

| Bits | Messages | Dialogue | Memoir | Fiction | Stories | Notes | Mean |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 32 | 1,4346 | 1,3582 | 3,2747 | 3,2438 | 2,8970 | 2,0359 | 2,3740 |
| 8 | 1,4387 | 1,3574 | 3,2786 | 3,2479 | 2,8989 | 2,0388 | 2,3767 |
| 4 | 2,0572 | 2,0678 | 3,7461 | 3,6865 | 3,4302 | 2,6627 | 2,9418 |
| 2 | 10,7059 | 10,6688 | 11,4351 | 11,3147 | 11,0493 | 10,5966 | 10,9617 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en FP32 (el checkpoint ocupa 18.376 bytes), por lo que cabe en practicamente cualquier dispositivo.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizo en una RTX 3090 Ti, pero la inferencia puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer, e incluso en microcontroladores y relojes inteligentes tras conversion a INT8.
- Opciones de despliegue: PyTorch con safetensors y huggingface_hub (sin integracion con AutoModel de Transformers); conversion a INT8 para el simulador de Connect IQ de Garmin.
- Latencia y throughput: no disponibles; la velocidad fisica en reloj aun no se ha medido para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WatchLM Nano | 4.480 | no disponible | GRU a nivel de caracter, ingles | no disponible | Hugging Face |
| WatchLM Micro | no disponible | no disponible | misma familia WatchLM | no disponible | Hugging Face |
| WatchLM Mini | no disponible | no disponible | misma familia WatchLM | no disponible | Hugging Face |
| WatchLM Small | no disponible | no disponible | misma familia WatchLM | no disponible | Hugging Face |
| WatchLM Plus | no disponible | no disponible | misma familia WatchLM | no disponible | Hugging Face |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos hermanos en la informacion proporcionada. Tampoco se identifican modelos comparables de terceros en la misma categoria extrema de menos de 5.000 parametros para generacion de texto en dispositivos embebidos.

## Limitaciones y advertencias

- Los documentos de entrenamiento y test comparten plantillas sinteticas, por lo que los resultados en mensajes y dialogos son optimistas frente a prosa no vista.
- El modelo puede repetir frases, inventar detalles, combinar ideas no relacionadas y producir texto agramatical.
- No tiene conocimiento del horario ni del entorno del usuario.
- La licencia no esta disponible, lo que impide determinar si se permite el uso comercial.
- Solo soporta ingles y caracteres ASCII imprimibles; cualquier otro caracter provoca un error.
- No debe utilizarse para respuestas factuales, consejos ni acciones; su uso previsto es la experimentacion en generacion compacta.
- La velocidad real en reloj fisico no se ha medido; solo existe una prueba en simulador con un prompt fijo.
- La cuantizacion a 2 bits degrada gravemente la calidad (mas de 10 bits por simbolo de media).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willtheorangeguy/WatchLM-Nano
- Fichero de configuracion y digest: https://huggingface.co/willtheorangeguy/WatchLM-Nano/blob/main/watchlm.json
- Datos de evaluacion y muestras INT8: https://huggingface.co/willtheorangeguy/WatchLM-Nano/blob/main/evaluation.json
- WatchLM Micro: https://huggingface.co/willtheorangeguy/WatchLM-Micro
- WatchLM Mini: https://huggingface.co/willtheorangeguy/WatchLM-Mini
- WatchLM Small: https://huggingface.co/willtheorangeguy/WatchLM-Small
- WatchLM Plus: https://huggingface.co/willtheorangeguy/WatchLM-Plus
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Autobiografia de Benjamin Franklin (Project Gutenberg): https://www.gutenberg.org/ebooks/20203
- Pride and Prejudice (Project Gutenberg): https://www.gutenberg.org/ebooks/1342
