# SerjTv/CodeMage-4B-v1.1

## Resumen

CodeMage-4B-v1.1 es un modelo de generacion de codigo en formato chat, desarrollado por el usuario independiente SerjTv como fine-tune de Qwen/Qwen3.5-4B (licencia Apache-2.0). La version 1.1 es la sucesora multilingue de CodeMage-4B v1.0, que estaba centrada en Python, y anade entrenamiento para Java, Go, Rust, JavaScript, TypeScript, React/TSX, Dart/Flutter y C/C++, ademas de datos verificados de correccion de codigo y ejemplos de reparacion procedentes de UltraTerminal. El modelo se distribuye como checkpoint completo fusionado (no requiere adaptador PEFT) y se orienta a tareas de asistente de programacion con modo de razonamiento breve.

El modelo hereda la ventana de contexto y la arquitectura de Qwen/Qwen3.5-4B, aunque la informacion publicada no detalla parametros activos ni longitud de contexto explicitamente. Con un tamano de repositorio de 9,3 GB y pesos en safetensors, esta pensado para ejecutarse en GPUs de consumo: el propio autor lo entreno con QLoRA de 4 bits en una RTX 2060 SUPER de 8 GB. Su relevancia actual radica en ofrecer un fine-tune especializado en codigo multilenguaje con datos abiertamente licenciados y sin datos generados por OpenAI.

La documentacion del modelo reporta 131/164 (79,9 %) en HumanEval de Python y 22/24 (91,7 %) en una prueba de ejecucion multilingue de seis lenguajes (Java, Go, Rust, JavaScript, TypeScript y C++), frente a 17/24 (70,8 %) del modelo base sin ajustar en la misma prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor indica arquitectura Qwen3.5 y el pipeline image-text-to-text, pero no se detalla la estructura) |
| Parametros totales | No verificado; el nombre del modelo indica 4B (recuento no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion publicada (el entrenamiento utilizo QLoRA 4-bit NF4, pero no se listan cuantizaciones de inferencia) |
| Idiomas soportados | Ingles (etiqueta `language: en`); soporte de lenguajes de programacion: Python, Java, Go, Rust, JavaScript, TypeScript, React/TSX, Dart/Flutter, C/C++ |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint completo fusionado, sin adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B fusionado con el adaptador de CodeMage-4B v1.0 (razonamiento MBPP). Sobre esa base se aplicaron cinco etapas de QLoRA secuenciales, con adaptadores congelados y fusionados despues de cada una:

- Etapa 1 (v1.1 inicial): 2.926 ejemplos, secuencia 2048, 1 epoca, 366 pasos, lr 3e-5; incluye CodeNet (1.475), replay de razonamiento MBPP (442, 2 copias), UltraTerminal (329), React/TSX (320) y Flutter/Dart (360). Perdida final 0,440.
- Etapa 2: 1.203 ejemplos, 151 pasos, lr 2e-5, con 28 tareas verificadas para Go/Rust/JS/TS mas replay. Perdida 0,340.
- Etapa 3: 1.539 ejemplos, 193 pasos, lr 6e-5. Perdida 0,312.
- Etapa 4: 951 ejemplos, 119 pasos, lr 3e-5. Perdida 0,261.
- Etapa 5 (ajuste focalizado): 551 ejemplos, 69 pasos, lr 4e-5, con 140 tareas verificadas (5 tareas dificiles repetidas 12 veces) y 221 ejemplos de replay MBPP. Perdida 0,042.

La configuracion LoRA fue r=16, alpha=16, dropout=0,05, sobre QLoRA NF4 de 4 bits, entrenada en una unica NVIDIA GeForce RTX 2060 SUPER (8 GB) con respaldo en float32 para Qwen3.5 en Turing. Los datos de entrenamiento proceden de fuentes abiertamente licenciadas: MBPP (CC-BY-4.0 / Apache-2.0), IBM Project CodeNet (Apache-2.0), UltraTerminal (Apache-2.0 / MIT / ODC-By-1.0), `cfahlgren1/react-code-instructions` (MIT), `bbidpa/flutter-full-examples-v1` (Apache-2.0) y tareas langfix generadas y verificadas por el proyecto (168 ejemplos verificados por compilador o test). El autor declara que no se utilizan datos generados por OpenAI.

## Capacidades

- Generacion de codigo en Python, Java, Go, Rust, JavaScript, TypeScript, React/TSX, Dart/Flutter y C/C++.
- Modo de razonamiento breve antes del bloque de codigo, controlable con `enable_thinking` en la plantilla de chat.
- Generacion de programas completos y ejecutables (por ejemplo, con `package main` y `func main()` en Go).
- Reparacion y correccion de codigo, con ejemplos de UltraTerminal y tareas verificadas por compilador.
- Formato conversacional con plantilla de chat ChatML.
- Capacidad image-text-to-text segun las etiquetas y la carga mediante `AutoProcessor` y `AutoModelForImageTextToText`, aunque la model card no describe funcionalidades de vision.
- Soporte de generacion de texto en ingles; las etiquetas del repositorio mencionan `multilingual`, referido principalmente a lenguajes de programacion.

## Casos de uso

- Asistente de autocompletado y generacion de programas completos: el modelo produce archivos ejecutables completos con importaciones y funcion principal, como demuestra en tareas de `gcd`, inversion de palabras y conteo de vocales en seis lenguajes.
- Revision y reparacion de codigo en pipelines de integracion continua: los ejemplos de UltraTerminal le permiten corregir fragmentos que fallan en compilacion o tests, y puede integrarse en un flujo que ejecute el compilador y devuelva el error como contexto.
- Generacion de componentes React/TSX y widgets Flutter/Dart: se entreno con 320 ejemplos de React y 360 de Flutter, lo que permite proponer componentes y widgets en proyectos frontend.
- Migracion y traduccion entre lenguajes: el entrenamiento con Project CodeNet y las tareas multilingues permiten reescribir funciones entre Java, Go, Rust, JS y TS, aunque en Go se observan errores residuales.
- Aprendizaje y resolucion de ejercicios de programacion: su modo de razonamiento breve y su format de bloque de codigo son adecuados para explicar y resolver problemas tipo HumanEval o MBPP con `max_new_tokens` de al menos 700.
- Despliegue local en estaciones de desarrollo: con pesos fusionados safetensors y tamano de 4B, puede cargarse en GPUs de consumo de 8 GB o mas y usarse como asistente local sin depender de APIs externas.

## Benchmarks y rendimiento

Prueba de ejecucion multilingue de 24 tareas de compilacion y ejecucion (6 lenguajes x 4 tareas: gcd, reverse words, count vowels, second largest distinct), decodificacion greedy, compiladas y ejecutadas con `javac`, `go run`, `rustc`, `node` y `g++`, con comprobacion exacta de stdout:

| Modelo | Java | Go | Rust | JS | TS | C++ | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B base | 3/4 | 2/4 | 0/4 | 4/4 | 4/4 | 4/4 | 17/24 = 70,8 % |
| CodeMage-4B v1.1 (inicial) | 4/4 | 0/4 | 0/4 | 0/4 | 3/4 | 4/4 | 11/24 = 45,8 % |
| CodeMage-4B v1.1 (esta version) | 4/4 | 2/4 | 4/4 | 4/4 | 4/4 | 4/4 | 22/24 = 91,7 % |

HumanEval (Python, solo evaluacion; greedy, ChatML sin modo thinking, razonamiento breve mas bloque de codigo, `max_new_tokens=700`):

| Modelo | HumanEval pass@1 |
|---|---:|
| Qwen/Qwen3.5-4B base (mismo protocolo) | 129/164 = 78,7 % |
| CodeMage-4B v1.0 | 136/164 = 82,9 % |
| CodeMage-4B v1.1 (etapa multilingue inicial) | 131/164 = 79,9 % |
| CodeMage-4B v1.1 (esta version) | 131/164 = 79,9 % |

El autor senala que v1.0 sigue siendo el mejor checkpoint en Python puro. En la prueba de humo en Go quedan dos fallos conocidos: `reverse_words` imprime una palabra por linea en lugar de una sola linea y `second_largest` omite las importaciones de `strings` y `strconv`.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion publicada. Con un tamano de modelo 4B y pesos safetensors, la inferencia en bfloat16 rondaria los 8-9 GB de VRAM; en cuantizacion de 4 bits podria caber en GPUs de 4-6 GB, pero el autor no publica mediciones.
- GPU utilizadas por el autor para entrenar: 1 x NVIDIA GeForce RTX 2060 SUPER (8 GB) con QLoRA NF4 y respaldo float32 en Turing.
- GPU recomendadas: no especificadas; por tamano, una GPU consumer de 8-12 GB (RTX 2060 SUPER, RTX 3060, RTX 4070, RTX 4090) seria suficiente para inferencia en bfloat16 o float16.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `AutoProcessor` y `AutoModelForImageTextToText`; las etiquetas `endpoints_compatible` sugieren compatibilidad con endpoints. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeMage-4B-v1.1 | 4B (no verificado) | No disponible | 79,9 % (131/164) | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B | 4B (no verificado) | No disponible | 78,7 % (129/164) | Apache-2.0 | Hugging Face |
| CodeMage-4B v1.0 | 4B (no verificado) | No disponible | 82,9 % (136/164) | Apache-2.0 | Hugging Face |

La unica diferencia medible frente a Qwen3.5-4B base en la informacion publicada es la mejora en ejecucion multilingue (91,7 % frente a 70,8 %) y un punto porcentual en HumanEval (79,9 % frente a 78,7 %). Frente a CodeMage-4B v1.0, v1.1 gana soporte multilingue verificado a costa de 3 puntos porcentuales en HumanEval.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor advierte que los lenguajes heredados y no evaluados pueden variar en calidad.
- La evaluacion de lenguajes es una prueba de humo de 24 tareas, no un benchmark exhaustivo.
- En Go persisten fallos documentados (`reverse_words` y `second_largest`).
- La longitud de contexto, la arquitectura interna y los parametros activos no estan documentados en la informacion disponible.
- El modelo esta etiquetado solo en ingles; el soporte multilingue se refiere a lenguajes de programacion, no a idiomas naturales.
- Riesgo de alucinacion en API, importaciones y librerias no presentes en los datos de entrenamiento (por ejemplo, la omision de `strings`/`strconv` en Go).
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar `THIRD_PARTY_NOTICES.md` por las licencias de los datos de entrenamiento.
- Requiere `max_new_tokens >= 700` para prompts estilo HumanEval, ya que el modo de razonamiento breve consume tokens antes del bloque de codigo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SerjTv/CodeMage-4B-v1.1
- Version anterior: https://huggingface.co/SerjTv/CodeMage-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Avisos de terceros: https://huggingface.co/SerjTv/CodeMage-4B-v1.1/blob/main/THIRD_PARTY_NOTICES.md
- Resultados de evaluacion: `eval/multilingual_exec_codemage_v1_1.json`, `eval/multilingual_exec_base_qwen35_4b.json` y `eval/humaneval_codemage_v1_1.jsonl` (en el repositorio del modelo)
