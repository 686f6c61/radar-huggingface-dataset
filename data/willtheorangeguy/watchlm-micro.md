# willtheorangeguy/WatchLM-Micro

## Resumen

WatchLM Micro es un modelo de generacion de texto a nivel de caracter, experimental y de tamano minimo (9.472 parametros), desarrollado por willtheorangeguy dentro del proyecto WatchLM. Su objetivo es explorar la inferencia local de modelos de lenguaje en dispositivos con memoria muy limitada, en concreto relojes Garmin, mediante una arquitectura recurrente sencilla que quepa en el hardware de un reloj inteligente. El checkpoint en FP32 ocupa 38.344 bytes, lo que lo hace viable incluso en microcontroladores.

El modelo emplea una unica capa GRU con 32 unidades ocultas y una matriz de embedding que actua simultaneamente como proyeccion de salida. Se entrena desde cero sobre un corpus mixto de plantillas sinteticas de mensajes y dialogos, notas breves, un extracto de TinyStories y dos obras de dominio publico (la autobiografia de Benjamin Franklin y *Pride and Prejudice*). No es un transformer ni tiene integracion con `AutoModel` de Transformers: la inferencia se realiza con PyTorch puro y pesos en safetensors.

Su relevancia es fundamentalmente experimental: demuestra que es posible ejecutar generacion de texto offline en un reloj Garmin con un modelo de menos de 10.000 parametros, aunque la calidad del texto resultante es muy limitada y solo apta para prototipos y pruebas de concepto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU de una sola capa (recurrente, no transformer) |
| Parametros totales | 9.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo recurrente; el ejemplo limita la generacion a 64 caracteres) |
| Tipos de cuantizacion | FP32 (pesos publicados); INT8 verificado en simulador Connect IQ; simulaciones de 8, 4 y 2 bits en evaluacion |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PyTorch) |
| Tokenizacion | caracteres ASCII imprimibles (32-126), IDs 3-97; ID 0 reservado, 1 inicio de documento, 2 fin |
| Tamano del checkpoint FP32 | 38.344 bytes |
| Dataset de entrenamiento | roneneldan/TinyStories (extracto ~2 MiB), plantillas sinteticas, notas, obras de Gutenberg |

## Arquitectura y entrenamiento

La arquitectura es una GRU de una sola capa con 32 unidades ocultas y dimension de embedding 32. La misma matriz de embedding se reutiliza como proyeccion de salida (`embedding @ state`), lo que reduce drasticamente el numero de parametros. El modelo opera a nivel de caracter sobre ASCII imprimible, sin tokenizador BPE ni ficheros auxiliares. La generacion en el ejemplo usa seleccion greedy y bloquea secuencias repetidas de ocho caracteres para mitigar la degeneracion.

El entrenamiento se realizo desde cero en una RTX 3090 Ti con PyTorch y AdamW. La primera fase duro 10.000 actualizaciones con lotes de 32 ventanas de 64 pasos; una segunda fase anadio notas cotidianas durante 4.000 actualizaciones. El checkpoint publicado corresponde al paso 4.000 de la segunda fase, seleccionado por perdida de validacion. Las fuentes incluyen plantillas sinteticas de mensajes y dialogos, notas breves, un extracto de TinyStories de aproximadamente 2 MiB, la autobiografia de Benjamin Franklin y *Pride and Prejudice*, normalizadas, deduplicadas y divididas por grupo en ~90 % entrenamiento, 5 % validacion y 5 % test. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto a nivel de caracter en ingles, con completados cortos (el ejemplo limita a 64 caracteres).
- Completado de prompts de tipo mensaje, dialogo, nota o prosa sencilla, siempre que se usen caracteres ASCII imprimibles.
- Inferencia offline en dispositivos con memoria muy limitada (objetivo: relojes Garmin; INT8 probado en el simulador Connect IQ para el Forerunner 170).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: solo ingles.
- No dispone de modo de razonamiento, vision ni audio.
- No hay integracion con la libreria Transformers (`AutoModel`); requiere PyTorch y safetensors directamente.

## Casos de uso

- Prototipado de inferencia en relojes Garmin: el modelo cabe en 38.344 bytes en FP32 y tiene una conversion INT8 validada en el simulador Connect IQ del Forerunner 170, lo que permite experimentar con generacion local en el dispositivo sin depender de la nube.
- Investigacion sobre modelos de lenguaje ultrapequenos: sirve como banco de pruebas para estudiar el limite inferior de parametros necesarios para generar texto coherente a nivel de caracter.
- Completado de mensajes cortos en entornos sin conectividad: con prompts de tipo "I'll be " el modelo produce continuaciones breves de mensajes cotidianos, adecuadas solo para demos y pruebas de concepto.
- Educacion y divulgacion: por su tamano y su codigo de inferencia autocontenido, es util para explicar el funcionamiento de una GRU y de la generacion autoregresiva a nivel de caracter.
- Evaluacion de cuantizacion extrema: el modelo publica resultados de bits por simbolo para 32, 8, 4 y 2 bits, lo que lo convierte en un caso de estudio para medir el impacto de la cuantizacion en modelos recurrentes diminutos.
- Pruebas de integracion en pipelines embebidos: su formato safetensors y su inferencia en PyTorch puro facilitan incorporarlo a prototipos de firmware o simuladores sin dependencias de tokenizadores.

## Benchmarks y rendimiento

El autor publica bits por simbolo siguiente (menor es mejor) sobre 128 ventanas de test equidistantes por grupo, promediadas por igual entre seis grupos. La primera fila corresponde a los pesos publicados en FP32; el resto simula cuantizacion simetrica por fila con activaciones en coma flotante (el esquema de 2 bits usa tres niveles).

| Bits | Messages | Dialogue | Memoir | Fiction | Stories | Notes | Mean |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 32 | 0.9267 | 0.8822 | 3.0344 | 2.9142 | 2.6717 | 1.4864 | 1.9859 |
| 8 | 0.9330 | 0.8873 | 3.0342 | 2.9151 | 2.6681 | 1.4871 | 1.9875 |
| 4 | 1.5410 | 1.5633 | 3.5592 | 3.4514 | 3.2580 | 2.2348 | 2.6013 |
| 2 | 12.1934 | 12.2379 | 12.2570 | 12.1946 | 12.2097 | 12.2327 | 12.2209 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en FP32 (checkpoint de 38.344 bytes); las simulaciones de cuantizacion a 8, 4 y 2 bits reducen aun mas el espacio de pesos.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizo en una RTX 3090 Ti, pero la inferencia es trivial en CPU.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores; la conversion INT8 se probo en el simulador Connect IQ del Garmin Forerunner 170.
- Opciones de despliegue: PyTorch con safetensors y huggingface_hub (sin integracion con Transformers, vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura es personalizada).
- Latencia y throughput: no disponible; la velocidad en reloj fisico aun no se ha medido para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| WatchLM Micro | 9.472 | no disponible (recurrente) | GRU a nivel de caracter, embebido | no disponible | Hugging Face (willtheorangeguy) |
| WatchLM Nano | no disponible | no disponible | misma familia WatchLM | no disponible | Hugging Face (willtheorangeguy) |
| WatchLM Mini | no disponible | no disponible | misma familia WatchLM | no disponible | Hugging Face (willtheorangeguy) |
| WatchLM Small | no disponible | no disponible | misma familia WatchLM | no disponible | Hugging Face (willtheorangeguy) |
| WatchLM Plus | no disponible | no disponible | misma familia WatchLM | no disponible | Hugging Face (willtheorangeguy) |

Los modelos de la misma familia WatchLM (Nano, Mini, Small y Plus) se enlazan desde la model card, pero no se proporcionan sus parametros ni sus resultados en la informacion disponible. No se dispone de comparativas con modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- Los documentos de entrenamiento y test comparten plantillas sinteticas, por lo que los resultados en mensajes y dialogos son optimistas frente a prosa no vista.
- El modelo puede repetir frases, inventar detalles, mezclar ideas no relacionadas y producir texto agramatical.
- No tiene conocimiento del calendario ni del entorno del usuario; no debe usarse para respuestas factuales, consejos ni acciones.
- Solo admite caracteres ASCII imprimibles (32-126); cualquier otro caracter provoca un error en la inferencia de ejemplo.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- Solo esta disponible el checkpoint en FP32; la conversion INT8 no se publica como pesos, solo se verifico en el simulador.
- La velocidad real en un reloj Garmin fisico no se ha medido.
- No hay integracion con Transformers, lo que limita su uso con herramientas estandar de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/willtheorangeguy/WatchLM-Micro
- WatchLM Nano: https://huggingface.co/willtheorangeguy/WatchLM-Nano
- WatchLM Mini: https://huggingface.co/willtheorangeguy/WatchLM-Mini
- WatchLM Small: https://huggingface.co/willtheorangeguy/WatchLM-Small
- WatchLM Plus: https://huggingface.co/willtheorangeguy/WatchLM-Plus
- Configuracion y digest del checkpoint: https://huggingface.co/willtheorangeguy/WatchLM-Micro/blob/main/watchlm.json
- Datos de evaluacion y muestras INT8: https://huggingface.co/willtheorangeguy/WatchLM-Micro/blob/main/evaluation.json
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Autobiografia de Benjamin Franklin (Gutenberg): https://www.gutenberg.org/ebooks/20203
- Pride and Prejudice (Gutenberg): https://www.gutenberg.org/ebooks/1342
