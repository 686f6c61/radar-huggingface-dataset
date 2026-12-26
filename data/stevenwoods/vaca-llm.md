# StevenWoods/vaca-llm

## Resumen

Vaca LLM es un paquete de pesos en formato GGUF publicado por StevenWoods dentro del proyecto Vaca OS, un entorno de escritorio que integra un asistente local. No es un modelo entrenado desde cero: es una coleccion de artefactos que combina el modelo base Qwen2.5-Coder-7B-Instruct, afinado con un ajuste de estilo propio ("Vaca tone5"), con adaptadores LoRA para comandos y verbos, un modelo borrador para decodificacion especulativa y un modelo de vision SmolVLM2-256M para imagenes y camara.

El repositorio ocupa 5,8 GB y contiene seis ficheros GGUF: el chat principal en cuantizacion Q4_K_M (4,4 GB), el adaptador LoRA `next9-lora.gguf` (154 MB) y su version anterior `next5-lora.gguf`, el borrador Qwen2.5-0.5B-Instruct en Q4_K_M (469 MB), y los pesos y proyector multimodal de SmolVLM2-256M en Q8_0 (167 MB y 99 MB). Todo se ejecuta con llama.cpp, con un ejemplo de servidor que activa el adaptador y la decodificacion especulativa con ventana de 16384 tokens.

Su relevancia es acotada pero practica: sirve como referencia de como empaquetar un asistente de escritorio completo (modelo de chat, adaptador de intenciones, borrador y vision) sobre llama.cpp con pesos de licencia permisiva Apache-2.0. El autor reporta 550 descargas y una velocidad mediana de unos 75 tokens/s frente a 52 sin el modelo borrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-7B-Instruct) con adaptadores LoRA; el paquete incluye ademas el VLM SmolVLM2-256M |
| Parametros totales | No verificado (el recuento de parametros del repo esta sin verificar; no se infiere del tamano de los pesos). El modelo base de chat es Qwen2.5-Coder-7B-Instruct y el borrador es Qwen2.5-0.5B-Instruct |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16384 tokens (valor usado en el ejemplo de `llama-server` con `--ctx-size 16384`) |
| Tipos de cuantizacion | Q4_K_M (chat y borrador), Q8_0 (vision y proyector) |
| Idiomas soportados | Ingles (`en`) declarado; no se documenta soporte adicional |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero `mmproj` para el componente de vision |

## Arquitectura y entrenamiento

El componente principal es Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de la familia Qwen2.5 orientado a codigo e instrucciones, al que se ha aplicado un ajuste de tono propio del autor denominado "Vaca tone5". Sobre el se carga un adaptador LoRA GGUF (`next9-lora.gguf`) enfocado en comandos y verbos ("next9", "live"), que sustituye a la version anterior `next5-lora.gguf`, conservada por compatibilidad con instalaciones antiguas. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF, DPO u otro metodo de alineacion.

El despliegue incorpora dos piezas adicionales. Por un lado, un modelo borrador Qwen2.5-0.5B-Instruct en Q4_K_M para decodificacion especulativa con `--spec-draft-n-max 3` y `--spec-draft-ngl 99`, que segun el autor eleva la velocidad mediana de unos 52 a unos 75 tokens/s. Por otro, un modelo de vision SmolVLM2-256M-Video-Instruct en Q8_0 junto con su proyector `mmproj`, destinado a tareas de imagenes y camara dentro de Vaca OS.

## Capacidades

- Generacion de texto y chat en ingles con estilo ajustado al tono de Vaca OS.
- Generacion de codigo y asistencia de programacion, heredada del modelo base Qwen2.5-Coder-7B-Instruct.
- Ejecucion de comandos y verbos en lenguaje natural mediante el adaptador LoRA `next9-lora.gguf`.
- Comprension de imagenes (fotografias, camara) mediante SmolVLM2-256M y su proyector multimodal.
- Decodificacion especulativa asistida por un borrador de 0.5B para reducir la latencia.
- Despliegue como servidor local (`llama-server`) con alias de modelo `vaca-chat-7b` y contexto de 16384 tokens.
- Capacidades multilingues: solo se declara ingles; no disponible informacion sobre otros idiomas.
- Soporte de tool calling o function calling: no disponible (no se documenta en la model card).
- Capacidades de agente y razonamiento multi-paso: no disponible (no se documenta; el adaptador se limita a comandos y verbos segun la descripcion del autor).

## Casos de uso

- Asistente de escritorio local en Vaca OS: el instalador descarga los ficheros en `/var/lib/vassist/models` y `llama-server` sirve el chat con el adaptador LoRA cargado, de modo que el usuario dispone de un asistente sin depender de la nube.
- Automatizacion de comandos del sistema: el LoRA `next9` esta orientado a "comandos y verbos", por lo que encaja en interfaces donde una orden en ingles del usuario se traduce en una accion concreta del escritorio.
- Ayuda a la programacion en el escritorio: el modelo base Qwen2.5-Coder-7B-Instruct aporta generacion y explicacion de codigo en un contexto de 16384 tokens, suficiente para ficheros y fragmentos de proyecto de tamano medio.
- Descripcion y analisis de imagenes o camara: los ficheros de SmolVLM2-256M y su proyector permiten tareas de vision como describir una fotografia o procesar una captura de camara sin salir de la maquina.
- Instalaciones con recursos limitados: la cuantizacion Q4_K_M del chat (4,4 GB) y del borrador (469 MB) permite ejecutar el asistente en equipos de consumo, y el servidor remoto evita descargar los pesos cuando se usa el modo servidor.
- Evaluacion de decodificacion especulativa en llama.cpp: el paquete incluye borrador, flags y cifras de referencia (52 frente a 75 tokens/s), lo que lo convierte en un ejemplo reproducible para medir ganancias de latencia en GPUs locales.
- Despliegue de referencia para construir asistentes empaquetados: los ficheros y el comando de arranque sirven como plantilla para combinar modelo base, LoRA, borrador y VLM en un unico pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica cifra de rendimiento aportada por el autor es de velocidad de inferencia: mediana de aproximadamente 75 tokens/s con decodificacion especulativa (`--spec-draft-n-max 3`) frente a unos 52 tokens/s sin el modelo borrador, medida "on the box" (hardware no especificado).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial; los pesos del chat Q4_K_M ocupan 4,4 GB, el borrador 469 MB, el LoRA 154 MB y los ficheros de vision 167 MB mas 99 MB de proyector. El ejemplo del autor usa `--spec-draft-ngl 99`, lo que implica descargar el borrador en GPU.
- GPU recomendadas: no disponible (la model card no indica modelos concretos).
- Cabe en GPU de consumo: la model card no lo afirma explicitamente, pero el tamano de los ficheros (4,4 GB de chat en Q4_K_M) es compatible con tarjetas de 8 GB o superiores si se cargan en GPU; no disponible como dato verificado.
- Opciones de despliegue: llama.cpp, en concreto `llama-server` con los parametros `--lora`, `--spec-type draft-simple`, `--spec-draft-model`, `--spec-draft-ngl 99`, `--spec-draft-n-max 3` y `--ctx-size 16384`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: mediana de unos 75 tokens/s con borrador especulativo y unos 52 tokens/s sin el, segun el autor; hardware de medida no disponible.
- Modo servidor: cuando Vaca LLM funciona en modo servidor, la maquina cliente no descarga los modelos.
- Rutas de instalacion: los ficheros se descargan en `/var/lib/vassist/models`, los adaptadores en `adapters/` y el borrador en `draft/`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion en el repo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vaca LLM (Qwen2.5-Coder-7B ajustado + LoRA) | No verificado; base de 7B | 16384 tokens | Q4_K_M + LoRA GGUF | Apache-2.0 | Repo HF con 6 GGUF |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | No disponible en esta ficha | No aplica | Apache-2.0 | Modelo publico de la familia Qwen2.5 |
| Qwen2.5-0.5B-Instruct (usado como borrador en este repo) | 0,5B | No disponible en esta ficha | Q4_K_M | Apache-2.0 | Incluido en el repo |
| SmolVLM2-256M-Video-Instruct (vision en este repo) | 256M | No disponible en esta ficha | Q8_0 + `mmproj` | Apache-2.0 | Incluido en el repo |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- El recuento de parametros del repositorio esta sin verificar; el tamano exacto del modelo efectivo y de los adaptadores no esta confirmado.
- Solo se declara soporte de ingles; el comportamiento en castellano u otros idiomas no esta documentado.
- No hay informacion sobre sesgos, datos de entrenamiento ni procedimiento de alineacion, por lo que el riesgo de alucinacion no puede acotarse con datos.
- No se documentan capacidades de tool calling ni de razonamiento multi-paso; asumir su presencia en produccion no esta respaldado por la model card.
- El adaptador `next5-lora.gguf` se conserva solo por compatibilidad con instalaciones antiguas; el autor indica que `next9-lora.gguf` es el que usa Vaca OS actualmente. Cargar el adaptador equivocado puede degradar el comportamiento en comandos y verbos.
- La decodificacion especulativa depende de la combinacion concreta de borrador y parametros (`--spec-draft-n-max 3`, `--spec-draft-ngl 99`); las cifras de velocidad reportadas corresponden a un equipo no especificado y no son extrapolables sin medir.
- La licencia declarada es Apache-2.0 para el paquete y los modelos de origen, pero los adaptadores LoRA son entrenados por el proyecto Vaca OS; conviene verificar la procedencia y los terminos en el repositorio para usos comerciales.
- El modelo de vision incluido es de 256M de parametros en Q8_0, con capacidad limitada de comprension visual; el autor lo describe para "pictures, camera", sin mas detalle sobre precision.
- El pipeline de Hugging Face no esta declarado, lo que puede complicar la integracion con herramientas que dependen de esa metainformacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StevenWoods/vaca-llm
- Dataset con la imagen del sistema operativo y sistema de ficheros raiz: https://huggingface.co/datasets/StevenWoods/vaca-os
- Instalador de Vaca OS (GitHub): https://github.com/Demorolled/vaca-os
