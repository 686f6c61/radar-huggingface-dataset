# willtheorangeguy/WatchLM-Small

## Resumen

WatchLM-Small es un modelo de generacion de texto a nivel de caracter, experimental y de codigo abierto, desarrollado por el usuario willtheorangeguy. Se trata de una red recurrente muy compacta: una unica capa GRU con 56 unidades ocultas y un total de 24.640 parametros, disenada para completar texto en ingles de forma local y offline en dispositivos con memoria muy limitada, concretamente relojes Garmin.

El proyecto explora la inferencia local en relojes Garmin mediante el entorno Connect IQ. Esta publicacion contiene los pesos de escritorio en FP32 (99.024 bytes); una conversion INT8 independiente supero una prueba de prompt fijo en el simulador de Connect IQ para el Forerunner 170, aunque la velocidad en reloj fisico aun no se ha medido. El modelo emplea codificacion a nivel de caracter sobre ASCII imprimible, sin tokenizador, y fue entrenado desde cero con PyTorch sobre un corpus mixto que incluye plantillas sinteticas, TinyStories y dos obras de dominio publico.

Su relevancia es acotada pero clara: sirve como referencia minima para estudiar generacion de texto en hardware extremadamente restringido y para comparar tecnicas de cuantizacion (FP32, INT8, 4 bits y 2 bits) en modelos de bolsillo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (una unica capa recurrente, 56 unidades ocultas) |
| Parametros totales | 24.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrenamiento de 64 pasos) |
| Tipos de cuantizacion | FP32 (pesos publicados); INT8, 4 bits y 2 bits evaluados en simulacion |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint FP32 de 99.024 bytes) |

## Arquitectura y entrenamiento

El modelo es una red recurrente sencilla: una capa GRU de 56 unidades ocultas cuyo embedding de entrada se reutiliza como proyeccion de salida (weight tying). La codificacion es a nivel de caracter sobre ASCII imprimible (del espacio a la tilde), con IDs 3-97 obtenidos restando 29 al valor ASCII; el ID 0 esta reservado, el 1 marca inicio de documento y el 2 fin de documento. No requiere tokenizador ni archivos adicionales, y no tiene integracion con AutoModel de Transformers: la inferencia se hace con operaciones estandar de PyTorch.

El entrenamiento se realizo desde cero en una RTX 3090 Ti con PyTorch y AdamW. La primera etapa duro 10.000 actualizaciones con lotes de 32 ventanas de 64 pasos; la segunda anadio notas cotidianas durante 4.000 actualizaciones. El checkpoint publicado se selecciono en el paso 4.000 de la segunda etapa segun la perdida de validacion. Las fuentes incluyen plantillas sinteticas de mensajes y dialogos, notas cortas, un extracto de entrenamiento de TinyStories de aproximadamente 2 MiB, la autobiografia de Benjamin Franklin y Pride and Prejudice, normalizados, deduplicados y divididos por grupo en aproximadamente 90% entrenamiento, 5% validacion y 5% prueba.

## Capacidades

- Generacion de texto en ingles a nivel de caracter mediante decodificacion greedy con bloqueo de secuencias repetidas de ocho caracteres.
- Completado de prompts cortos de ASCII imprimible (mensajes, dialogos, notas y prosa sencilla).
- Inferencia offline en dispositivos con memoria muy limitada; existe una conversion INT8 probada en el simulador de Connect IQ.
- No dispone de soporte de tool calling ni de function calling.
- No dispone de modo de razonamiento multi-paso ni de capacidades de agente.
- No dispone de vision, audio ni modo think.
- Capacidad multilingue limitada al ingles y al conjunto de caracteres ASCII imprimible.

## Casos de uso

- Pruebas de concepto de generacion local en relojes Garmin: el modelo cabe en 99.024 bytes en FP32 y tiene una version INT8 validada en el simulador de Connect IQ, lo que permite experimentar con completados de texto sin conexion en el dispositivo.
- Estudio de cuantizacion en modelos diminutos: la model card publica bits por simbolo para FP32, 8, 4 y 2 bits, lo que lo convierte en un banco de pruebas controlado para medir el impacto de la cuantizacion en redes recurrentes.
- Educacion e investigacion sobre redes recurrentes: su tamano (24.640 parametros) y su arquitectura GRU simple permiten analizar el entrenamiento y la inferencia de principio a fin en una sola GPU de consumo.
- Generacion de completados de mensajes y notas sinteticas: entrenado con plantillas de mensajes y dialogos, puede usarse para prototipos de autocompletado de notas breves en ingles.
- Benchmark de referencia para modelos de bolsillo: sirve como linea base minima frente a modelos mas grandes a la hora de evaluar bits por simbolo en corpus cortos.
- Experimentos de despliegue embebido: la ausencia de tokenizador y el uso de ASCII imprimible simplifican la integracion en firmware con recursos muy escasos.

## Benchmarks y rendimiento

La model card publica bits por simbolo siguiente (menor es mejor) sobre 128 ventanas de prueba equidistantes por grupo, promediadas por igual entre seis grupos. La primera fila corresponde a los pesos publicados; el resto simula cuantizacion simetrica por fila con activaciones en coma flotante (el esquema de 2 bits usa tres niveles).

| Bits | Messages | Dialogue | Memoir | Fiction | Stories | Notes | Mean |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 32 | 0.6487 | 0.5679 | 2.7028 | 2.5313 | 2.2879 | 0.9629 | 1.6169 |
| 8 | 0.6486 | 0.5680 | 2.7044 | 2.5322 | 2.2910 | 0.9641 | 1.6180 |
| 4 | 0.9827 | 0.9291 | 3.1747 | 3.0555 | 2.7272 | 1.5273 | 2.0661 |
| 2 | 11.4980 | 11.3029 | 11.1914 | 11.0536 | 10.7779 | 11.3764 | 11.2000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en FP32 (checkpoint de 99.024 bytes); practicamente despreciable en cualquier GPU.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizo en una RTX 3090 Ti, pero la inferencia funciona en CPU.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores; existe una conversion INT8 probada en el simulador de Connect IQ para el Forerunner 170.
- Opciones de despliegue: PyTorch con safetensors y huggingface_hub (sin integracion con AutoModel de Transformers); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la velocidad en reloj fisico aun no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WatchLM-Small | 24.640 | no disponible (ventana de entrenamiento de 64 pasos) | GRU a nivel de caracter, embebido | no disponible | Hugging Face |
| WatchLM-Nano | no disponible | no disponible | GRU a nivel de caracter, embebido | no disponible | Hugging Face |
| WatchLM-Micro | no disponible | no disponible | GRU a nivel de caracter, embebido | no disponible | Hugging Face |
| WatchLM-Mini | no disponible | no disponible | GRU a nivel de caracter, embebido | no disponible | Hugging Face |
| WatchLM-Plus | no disponible | no disponible | GRU a nivel de caracter, embebido | no disponible | Hugging Face |

Los modelos comparables mas directos son las otras variantes de la misma familia WatchLM (Nano, Micro, Mini y Plus), enlazadas desde la model card; no se dispone de sus especificaciones detalladas en la informacion proporcionada. No se conocen otros modelos comparables de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Los documentos de entrenamiento y prueba comparten plantillas sinteticas, por lo que los resultados en mensajes y dialogos son optimistas frente a prosa no vista.
- El modelo puede repetir frases, inventar detalles, combinar ideas inconexas y producir texto agramatical.
- No tiene conocimiento del horario ni del entorno del usuario.
- Uso previsto exclusivamente experimental en generacion compacta; no debe usarse para respuestas factuales, consejos ni acciones.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- Solo admite ASCII imprimible y el idioma ingles.
- La cuantizacion a 2 bits degrada gravemente el rendimiento (media de 11,2000 bits por simbolo frente a 1,6169 en FP32); solo FP32 se distribuye como pesos.
- No hay integracion con Transformers, lo que exige implementar la inferencia manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willtheorangeguy/WatchLM-Small
- Configuracion y digest del checkpoint: https://huggingface.co/willtheorangeguy/WatchLM-Small/blob/main/watchlm.json
- Datos de evaluacion y muestras INT8: https://huggingface.co/willtheorangeguy/WatchLM-Small/blob/main/evaluation.json
- Variante Nano: https://huggingface.co/willtheorangeguy/WatchLM-Nano
- Variante Micro: https://huggingface.co/willtheorangeguy/WatchLM-Micro
- Variante Mini: https://huggingface.co/willtheorangeguy/WatchLM-Mini
- Variante Plus: https://huggingface.co/willtheorangeguy/WatchLM-Plus
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Autobiografia de Benjamin Franklin: https://www.gutenberg.org/ebooks/20203
- Pride and Prejudice: https://www.gutenberg.org/ebooks/1342
