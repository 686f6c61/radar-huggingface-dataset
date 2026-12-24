# wemoh/Qwen4-35B-A3B-strixw

## Resumen

Qwen4-35B-A3B-strixw es una conversion de los pesos oficiales de Qwen/Qwen4-35B-A3B al formato propietario strixw, disenado especificamente para strixite, un motor de inferencia escrito desde cero en HIP para el chip AMD Strix Halo (gfx1151). El modelo conserva la arquitectura MoE original con 35B parametros totales y 3B parametros activos, pero reorganiza los tensores en el layout exacto de los kernels de strixite, eliminando la necesidad de conversion en tiempo de carga. El autor, wemoh, solo ha modificado el formato numerico de los pesos, sin fine-tuning, merging ni edicion alguna.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35B parametros con capacidad multimodal (image-text-to-text) en un unico equipo con Strix Halo y 128 GB de memoria unificada, alcanzando aproximadamente 70 tokens/s en decodificacion y 3.190 tokens/s en prefill sobre prompts de 32k. El checkpoint original de 106 GiB se reduce a unos 47 GiB gracias a la cuantizacion int8 de las matrices grandes y a una tabla n-gram en 4 bits. Es el modelo por defecto de strixite desde la version v0.8.0.

Esta es una ficha de nicho: solo funciona con strixite v0.8.0 o superior sobre Linux con AMD Strix Halo de 128 GB. Para cualquier otro entorno, hay que partir del checkpoint original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atencion, atencion lineal, hiper-conexiones y cabeza MTP; torre de vision para imagen |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | Dos conversaciones de 512k tokens cada una por defecto, o una de 1M |
| Tipos de cuantizacion | int8 en grupos de 128 para matrices grandes (8,37 bits/peso de media); tabla n-gram en 4 bits por filas en grupos de 32; token embedding y router en BF16; torre de vision en BF16; normas, convoluciones y vectores pequenos en FP32 o BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | strixw (formato propietario de strixite; no es GGUF ni safetensors) |

Ficheros que componen el repositorio (50,0 GB en total, descarga de unos 47 GiB):

| Fichero | Tamano | Contenido |
|---|---|---|
| `converted/Qwen4-35B-A3B.q8/weights.strixw` | 35,0 GiB | Modelo en 8 bits, con cabeza MTP incluida |
| `converted/Qwen4-35B-A3B.q8/vision.strixw` | 0,83 GiB | Torre de vision sin cuantizar (BF16) |
| `converted/Qwen4-35B-A3B.ngram-s4/ngram.table` | 10,7 GiB | Tabla de embeddings n-gram por capa, filas en 4 bits |
| `Qwen4-35B-A3B/` | 13 MB | Tokenizer, configuraciones y licencia, sin cambios respecto al original |
| `sha256-qwen4.txt` | pequeno | Checksums de todos los ficheros |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen4-35B-A3B, un transformer MoE con 35B parametros totales y 3B activos. La model card de esta conversion menciona explicitamente atencion estandar, atencion lineal, hiper-conexiones (hyper-connection mixes) y una cabeza MTP (multi-token prediction), ademas de una torre de vision para entrada de imagen. La cuantizacion afecta a las matrices grandes de expertos enrutados y compartidos, atencion, atencion lineal, mezclas de hiper-conexion, LM head y MTP head, todas en int8 con grupos de 128 y escalas/minimos en BF16 mediante redondeo al mas cercano sin datos de calibracion. El token embedding y el router permanecen en BF16.

No se han publicado detalles sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) en la informacion disponible. La conversion se hizo desde la revision `c93e56b88723044caa5fb44d752795e41f7a0cc8` de Qwen/Qwen4-35B-A3B, que incluye la actualizacion MTP de Qwen del 7 de diciembre de 2026; el autor verifico cada fichero de pesos contra el SHA-256 del repositorio original antes de convertir. La fidelidad frente al modelo sin cuantizar se midio sobre 22 pasajes de codigo fuente, cabeceras C++ y documentacion de 512 tokens: coincidencia del token mas probable en el 95,6 % de las posiciones, divergencia KL media de 0,029 y aumento de la loss media de 1,119 a 1,131 (aproximadamente un 1 %).

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B (las capacidades concretas del base no se detallan en la informacion disponible).
- Entrada multimodal image-text-to-text mediante la torre de vision, con soporte de imagenes en PNG, JPEG, WebP, GIF, BMP y TGA. Video no soportado.
- Cabeza MTP incluida en los pesos, lo que habilita decodificacion especulativa en strixite.
- Tabla de embeddings n-gram por capa en 4 bits, utilizada por el motor para acelerar la decodificacion.
- Capacidades de tool calling, agentes y multi-step reasoning: no confirmadas de forma explicita en la informacion disponible; el autor menciona que el modelo se evaluo "reproduciendo peticiones reales de agentes de codigo" a unos 60 tokens/s.
- Soporte multilingue: no disponible.
- Ventana de contexto de 512k tokens por conversacion (dos en paralelo) o 1M en una sola.

## Casos de uso

- Agente de codigo sobre repositorios grandes: con 512k tokens de contexto por conversacion, el modelo puede mantener en memoria varios ficheros completos y baterias de pruebas, y el autor reporta unos 60 tokens/s reproduciendo peticiones reales de agentes de codigo. Es adecuado para flujos de trabajo locales de edicion de codigo en un unico equipo.
- Asistente multimodal local en escritorio: la torre de vision en BF16 permite procesar capturas, diagramas y documentacion escaneada directamente en la maquina, sin enviar datos a servicios externos.
- Analisis de documentacion tecnica extensa: 1M tokens de contexto permiten cargar manuales, cabeceras C++ y documentacion de referencia completos en una sola pasada, con un prefill de unos 3.050 tokens/s sobre un prompt de 120k.
- Servidor de inferencia self-hosted en un solo nodo: el modelo ocupa unos 54 GiB tras la carga con la configuracion por defecto y hasta 7 GiB adicionales por conversacion que crece a 512k tokens, lo que encaja en los 128 GB de memoria unificada del Strix Halo.
- Prototipado de aplicaciones de agentes en local: la cabeza MTP y la tabla n-gram integradas en strixite aceleran la decodificacion hasta unos 70 tokens/s a 32k y 120k de contexto, permitiendo iterar sin depender de la nube.
- Evaluacion de cuantizacion y motores de inferencia: al ser una conversion reproducible mediante las herramientas `convert_qwen4exp`, `convert_ngram_table` y `transcode_ngram_table` de strixite, sirve como referencia para medir el impacto del int8 en calidad frente al checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento facilitados son del motor strixite v0.8.0 sobre un AMD Strix Halo de 128 GB:

| Metrica | Valor |
|---|---|
| Decodificacion a 32k y 120k de contexto | ~70 tokens/s |
| Decodificacion reproduciendo peticiones reales de agentes de codigo | ~60 tokens/s |
| Prefill sobre prompt de 32k | ~3.190 tokens/s |
| Prefill sobre prompt de 120k | ~3.050 tokens/s |
| Memoria tras la carga (ajustes por defecto) | ~54 GiB |
| Memoria adicional por conversacion hasta 512k tokens | hasta 7 GiB |
| Coincidencia del token mas probable frente a BF16 (22 pasajes) | 95,6 % |
| Divergencia KL media frente a BF16 | 0,029 |
| Loss media (BF16 a cuantizado) | 1,119 a 1,131 |

## Requisitos de hardware

- VRAM/memoria: ~54 GiB tras la carga con ajustes por defecto en strixite, mas hasta 7 GiB por conversacion que crece a 512k tokens. El repositorio completo ocupa 50,0 GB (~47 GiB de descarga).
- GPU recomendada: exclusivamente AMD Strix Halo (gfx1151) con 128 GB de memoria unificada. No hay soporte para A100, H100, RTX 4090 ni otras GPU.
- Cabe en GPU consumer: no en el sentido habitual; requiere un equipo Strix Halo de 128 GB, plataforma APU con memoria unificada.
- Entorno: Linux, probado en Fedora 43 por un unico desarrollador en una unica maquina.
- Opciones de despliegue: strixite v0.8.0 o superior, unico motor capaz de cargar el formato strixw. No es compatible con vLLM, llama.cpp, Ollama, TGI, SGLang ni Transformers; para esos motores hay que usar el checkpoint original Qwen/Qwen4-35B-A3B.
- Latencia y throughput: ~70 tokens/s de decodificacion y ~3.190 tokens/s de prefill a 32k; ~70 tokens/s de decodificacion y ~3.050 tokens/s de prefill a 120k; ~60 tokens/s en peticiones de agente de codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-strixw | 35B totales / 3B activos | 512k por conversacion (2 en paralelo) o 1M | strixw (int8 + n-gram 4 bits) | Apache 2.0 | Solo strixite v0.8.0+ sobre AMD Strix Halo |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible en esta ficha | safetensors (106 GiB) | Apache 2.0 | Multiplataforma con Transformers, vLLM, SGLang, etc. |
| Qwen3.8-Flash-Next-strixw | no disponible | no disponible | strixw | no disponible | strixite sobre AMD Strix Halo |

La comparativa se limita a estas referencias porque la informacion disponible no aporta resultados de benchmarks ni especificaciones de otros modelos de la misma categoria. Frente al checkpoint original, la conversion reduce el peso en disco de 106 GiB a unos 47 GiB y evita la conversion en carga, a cambio de quedar atada a un unico motor y a un unico chip.

## Limitaciones y advertencias

- Solo funciona con strixite v0.8.0 o superior, y solo sobre AMD Strix Halo (gfx1151) con 128 GB de memoria. El autor solo garantiza el entorno probado: Linux con Fedora 43 en su propia maquina.
- El formato strixw no es GGUF ni safetensors: cada tensor esta en el layout del kernel que lo lee. Para Transformers, vLLM, SGLang u otros hay que partir del checkpoint original.
- La cuantizacion desplaza ligeramente las salidas respecto al modelo original; con sampling activado, el texto difiere del que produciria el modelo en BF16.
- Las imagenes funcionan (PNG, JPEG, WebP, GIF, BMP, TGA), pero el video no esta soportado.
- No hay datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni alineacion; todo lo que indique la model card del modelo original Qwen4-35B-A3B aplica tambien aqui.
- Licencia Apache 2.0 para los pesos convertidos; el motor strixite es un proyecto separado bajo AGPL-3.0, lo que conviene revisar si se integra en un producto.
- Mantenimiento de un solo desarrollador en una sola maquina; no hay garantia de soporte ni de compatibilidad futura mas alla de las versiones indicadas.

## Enlaces

- Hugging Face: https://huggingface.co/wemoh/Qwen4-35B-A3B-strixw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de strixite: https://github.com/shawnshekari/strixite
- Documentacion de herramientas de conversion: https://github.com/shawnshekari/strixite/blob/main/docs/tools.md
- Guia de actualizacion: https://github.com/shawnshekari/strixite/blob/main/docs/upgrading.md
- Modelo hermano Qwen3.8-Flash-Next-strixw: https://huggingface.co/wemoh/Qwen3.8-Flash-Next-strixw
