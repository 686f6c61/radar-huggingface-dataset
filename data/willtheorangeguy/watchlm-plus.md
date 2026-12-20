# willtheorangeguy/WatchLM-Plus

## Resumen

WatchLM Plus es un modelo de generacion de texto experimental de 65.280 parametros, desarrollado por willtheorangeguy dentro del proyecto WatchLM, que explora la inferencia local en relojes Garmin. Se trata de un modelo a nivel de caracter (character-level) para ingles, disenado para completar frases cortas de forma totalmente offline en dispositivos con memoria muy limitada. Su arquitectura es una unica capa GRU con 96 unidades ocultas y una matriz de embedding que actua simultaneamente como proyeccion de salida.

El modelo se entrena desde cero sobre una mezcla de plantillas sinteticas de mensajes y dialogos, notas breves, un extracto de TinyStories, la autobiografia de Benjamin Franklin y Pride and Prejudice. El checkpoint FP32 ocupa 261.592 bytes, lo que lo hace viable en microcontroladores y relojes deportivos. Existe una conversion INT8 separada que supero una prueba de prompt fijo en el simulador Connect IQ para el Forerunner 170, aunque la velocidad en reloj fisico no se ha medido.

Su relevancia radica en demostrar que la generacion de texto extremadamente compacta es posible en hardware vestible sin conexion, con un coste computacional minimo y sin tokenizador externo: la codificacion se hace directamente sobre ASCII imprimible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU de una sola capa (96 unidades ocultas), character-level |
| Parametros totales | 65.280 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrenamiento de 64 pasos; sin limite explicito documentado) |
| Tipos de cuantizacion | FP32 (checkpoint publicado); simulacion de INT8, 4 bits y 2 bits en evaluacion; conversion INT8 separada para Connect IQ |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32); sin integracion en Transformers AutoModel |

## Arquitectura y entrenamiento

WatchLM Plus emplea una unica capa GRU con 96 unidades ocultas y un embedding de entrada que se reutiliza como proyeccion de salida (weight tying). El vocabulario cubre ASCII imprimible (espacio a tilde), con IDs 3-97 obtenidos restando 29 al valor ASCII; los IDs 0, 1 y 2 estan reservados para padding, inicio y fin de documento. No requiere archivos de tokenizador.

El entrenamiento se realizo desde cero en una RTX 3090 Ti con PyTorch y AdamW. La primera etapa duro 10.000 actualizaciones con lotes de 32 ventanas de 64 pasos; una segunda etapa anadio notas cotidianas durante 4.000 actualizaciones, seleccionandose el checkpoint en el paso 4.000 de esta segunda fase segun la perdida de validacion. Las fuentes incluyen plantillas sinteticas de mensajes y dialogos, notas cortas, un extracto de aproximadamente 2 MiB de TinyStories, la autobiografia de Benjamin Franklin y Pride and Prejudice, normalizados, deduplicados y divididos por grupo en 90% entrenamiento, 5% validacion y 5% test.

## Capacidades

- Generacion de texto a nivel de caracter en ingles para completar frases cortas.
- Decodificacion greedy con bloqueo de secuencias repetidas de ocho caracteres.
- Inferencia completamente offline en dispositivos con memoria muy limitada (relojes Garmin via Connect IQ).
- Sin tokenizador: codificacion directa sobre ASCII imprimible.
- No dispone de tool calling, function calling, modo de razonamiento, vision, audio ni capacidades de agente.
- Capacidad multilingue limitada al ingles.
- Soporte de cuantizacion INT8 verificada en simulador Connect IQ.

## Casos de uso

- Completado de mensajes cortos en relojes Garmin: el modelo puede sugerir continuaciones de frases breves en el propio dispositivo sin conexion, aprovechando su tamano de 65.280 parametros y su checkpoint FP32 de 261.592 bytes.
- Pruebas de investigacion sobre generacion compacta: sirve como banco de pruebas para estudiar arquitecturas GRU character-level y cuantizacion agresiva en entornos embebidos.
- Prototipos de asistencia textual offline en microcontroladores: su bajo coste permite integrarlo en dispositivos con pocos kilobytes de RAM para autocompletar notas o etiquetas.
- Educacion y divulgacion: ejemplo didactico de entrenamiento desde cero, codificacion character-level y evaluacion en bits por simbolo.
- Evaluacion de cuantizacion: los datos publicados de bits por simbolo para FP32, INT8, 4 y 2 bits permiten comparar esquemas de cuantizacion en modelos diminutos.
- Generacion de texto sintetico de dominio acotado: util para producir plantillas de mensajes y dialogos en escenarios controlados donde no se requiere precision factual.

## Benchmarks y rendimiento

Evaluacion en bits por simbolo siguiente sobre 128 ventanas de test equidistantes por grupo, promediadas por igual entre seis grupos (menor es mejor). La primera fila usa los pesos publicados; el resto simula cuantizacion simetrica por fila con activaciones en coma flotante. El esquema de 2 bits usa tres niveles.

| Bits | Messages | Dialogue | Memoir | Fiction | Stories | Notes | Mean |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 32 | 0.5558 | 0.4655 | 2.3619 | 2.2146 | 2.0272 | 0.6540 | 1.3798 |
| 8 | 0.5554 | 0.4653 | 2.3638 | 2.2156 | 2.0282 | 0.6543 | 1.3804 |
| 4 | 0.7399 | 0.6460 | 2.6662 | 2.5194 | 2.2987 | 0.9582 | 1.6381 |
| 2 | 9.4496 | 9.3628 | 9.9956 | 9.9312 | 9.7080 | 9.2979 | 9.6242 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en FP32 (checkpoint de 261.592 bytes); aun menor en INT8.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizo en una RTX 3090 Ti, pero la inferencia cabe en CPU y microcontroladores.
- Cabe en cualquier GPU consumer y en hardware embebido; se ha probado en el simulador Connect IQ para Garmin Forerunner 170.
- Opciones de despliegue: PyTorch con safetensors y huggingface_hub; sin integracion en vLLM, llama.cpp, Ollama ni TGI; conversion INT8 para Connect IQ.
- Latencia y throughput: no disponibles; la velocidad en reloj fisico no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WatchLM Plus | 65.280 | no disponible | GRU character-level, embebido | no disponible | Hugging Face |
| WatchLM Nano | no disponible | no disponible | variante del proyecto WatchLM | no disponible | Hugging Face |
| WatchLM Micro | no disponible | no disponible | variante del proyecto WatchLM | no disponible | Hugging Face |
| WatchLM Mini | no disponible | no disponible | variante del proyecto WatchLM | no disponible | Hugging Face |
| WatchLM Small | no disponible | no disponible | variante del proyecto WatchLM | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los documentos de entrenamiento y test comparten plantillas sinteticas, por lo que los mensajes y dialogos resultan mas faciles que la prosa no vista.
- El modelo puede repetir frases, inventar detalles, combinar ideas inconexas y producir texto agramatical.
- No tiene conocimiento del horario ni del entorno del usuario.
- Uso recomendado solo para experimentos de generacion compacta; evitar respaldarse en el para respuestas factuales, consejos o acciones.
- La licencia no esta disponible, por lo que el uso comercial queda sin aclarar.
- Capacidad limitada al ingles y a ASCII imprimible.
- La cuantizacion a 2 bits degrada gravemente el rendimiento (media de 9,6242 bits por simbolo).
- La velocidad en reloj fisico no se ha medido; solo existe verificacion en simulador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willtheorangeguy/WatchLM-Plus
- WatchLM Nano: https://huggingface.co/willtheorangeguy/WatchLM-Nano
- WatchLM Micro: https://huggingface.co/willtheorangeguy/WatchLM-Micro
- WatchLM Mini: https://huggingface.co/willtheorangeguy/WatchLM-Mini
- WatchLM Small: https://huggingface.co/willtheorangeguy/WatchLM-Small
- Configuracion watchlm.json: https://huggingface.co/willtheorangeguy/WatchLM-Plus/blob/main/watchlm.json
- Datos de evaluacion y muestras INT8: https://huggingface.co/willtheorangeguy/WatchLM-Plus/blob/main/evaluation.json
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Autobiografia de Benjamin Franklin: https://www.gutenberg.org/ebooks/20203
- Pride and Prejudice: https://www.gutenberg.org/ebooks/1342
