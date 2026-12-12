# ryugyosoft/onwx-dash

## Resumen

onwx-dash (estilizado como onwx') es una aplicación de inferencia local distribuida para equipos con AMD Ryzen AI, desarrollada por ryugyosoft. No se trata de un modelo de lenguaje en sí, sino de un runtime que permite ejecutar modelos GGUF de gran tamano aprovechando la GPU Radeon integrada y la NPU XDNA2 de los procesadores Ryzen AI Max (Strix Halo) y Ryzen AI 300, tanto en Windows como en Linux.

Su innovación principal es la capacidad de unir dos equipos mediante un cable USB4 para repartir un único modelo entre ambos, superando la limitación de memoria de un solo PC. Con dos máquinas de 128 GB puede ejecutar modelos MoE de hasta 748B parámetros (DeepSeek V4.1 Flash) con contextos de hasta 1.048.576 tokens, o modelos de 428B (MiniMax M3.1 Flash) con 65.536 tokens de contexto.

El proyecto incluye una interfaz de chat, una API compatible con OpenAI en el puerto 8110 y gestión de modelos desde la bandeja del sistema. El repositorio ocupa 3,4 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de inferencia (no es un modelo); motor basado en llama.cpp con aceleración GPU Radeon + NPU XDNA2 |
| Parametros totales | no disponible (depende del modelo cargado; soporta desde 27B hasta 748B) |
| Parametros activos | no disponible (depende del modelo; ejemplos: 16B por token en DeepSeek V4.1 Flash, 23B en MiniMax M3.1 Flash, 9B en Nemotron 3.5 Bolt) |
| Longitud de contexto | Hasta 1.048.576 tokens (DeepSeek V4.1 Flash en modo 2 equipos); 65.536 tokens (MiniMax M3.1 Flash) |
| Tipos de cuantizacion | GGUF (UD-IQ2_XXS, UD-Q2_K_XL, entre otras; el formato depende del modelo cargado) |
| Idiomas soportados | no disponible (depende del modelo cargado; la documentación está en japonés e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

onwx-dash no es un modelo entrenado, sino una aplicación de inferencia. Su motor se apoya en llama.cpp para la ejecución de modelos GGUF sobre la GPU Radeon integrada, mientras que la NPU XDNA2 asiste en el procesamiento de la fase de prompt (prefill). Según la documentación, esta asistencia acelera la carga de prompts entre 1,2 y 2,7 veces respecto a llama.cpp usando solo GPU.

La innovación técnica más destacable es el modo de dos equipos por USB4. A diferencia del modo RPC de llama.cpp, que divide las capas entre nodos y hace que uno espere al otro, onwx-dash calcula cada capa simultáneamente en ambos equipos y gestiona el intercambio de sumas parciales mediante hilos dedicados, solapando la comunicación con el cálculo. Ofrece dos modos de conexión: TCP/IP (plug and play) y transferencia cruda mediante un módulo de kernel propio (onwxtp) que evita la pila TCP/IP y permite agregar dos cables. En el caso de DeepSeek V4.1 Flash, las capas (165 GB) se reparten entre ambos equipos mientras las tablas Engram (135 GB) se leen bajo demanda desde el SSD del equipo principal, con decodificación especulativa mediante el draft model DSpark (8 GB).

## Capacidades

- Ejecución local de modelos LLM de gran tamano en hardware AMD Ryzen AI (GPU Radeon 8060S/8050S/890M/880M más NPU XDNA2).
- Inferencia distribuida entre dos equipos por USB4, con reparto de pesos y cálculo paralelo por capas.
- Interfaz de chat web en http://localhost:8110/chat.
- API compatible con OpenAI en http://localhost:8110/v1.
- Gestión de modelos desde la bandeja del sistema, con descarga y unión automática de GGUF fragmentados.
- Soporte de tool calling / function calling (desde la versión 2.2.1).
- Soporte de entrada de imágenes en DeepSeek V4.1 Flash (desde la versión 2.3, con mmproj-F16.gguf de 0,97 GB).
- Modo de razonamiento configurable ("pensar") en los modelos que lo soportan.
- Decodificación especulativa con draft models (DSpark, DFlash2) para acelerar la generación.
- Compatibilidad con Windows y Linux (Ubuntu 24.04 o superior).

## Casos de uso

- Ejecución de modelos de 748B en hardware de consumo: dos equipos Ryzen AI Max+ 395 de 128 GB conectados por USB4 permiten correr DeepSeek V4.1 Flash (301 GB en UD-IQ2_XXS) a 33-48 tok/s, algo imposible en un solo equipo.
- Asistente de código con contexto masivo: los 1.048.576 tokens de contexto de DeepSeek V4.1 Flash permiten analizar repositorios completos o documentación extensa en una sola sesión, con generación de código a 44 tok/s.
- Servicio de API local compatible con OpenAI: permite sustituir llamadas a la nube por inferencia local en http://localhost:8110/v1, útil para prototipos y aplicaciones que ya usan el SDK de OpenAI.
- Procesamiento de documentos con imágenes: la entrada multimodal de DeepSeek V4.1 Flash (0,4-2,6 s por imagen en la GPU del equipo principal) permite tareas de OCR, análisis de capturas o extracción de datos de formularios.
- Despliegue de agentes con tool calling: la compatibilidad con function calling permite construir agentes multi-paso que consulten APIs externas, ejecuten código o interactúen con bases de datos, todo en local.
- Investigación en hardware AMD: el proyecto sirve como banco de pruebas para medir el rendimiento de la NPU XDNA2 y de la interconexión USB4 en cargas de inferencia distribuidas.
- Chat multi-turno con contexto largo: MiniMax M3.1 Flash mantiene conversaciones de hasta 65.536 tokens con un throughput de prompt de 180-290 tok/s, adecuado para atención al cliente o asistentes documentales.

## Benchmarks y rendimiento

Datos medidos por el autor (versión 1.2.1, Ubuntu 26.04, decodificación greedy):

| tok/s | onwx' 1 equipo | onwx' 2 equipos TCP/IP | onwx' 2 equipos crudo | llama.cpp 1 equipo | llama.cpp 2 equipos (RPC) |
|---|---|---|---|---|---|
| Nemotron 3.5 Bolt 74B-A9B generación | 14,3 | 21,7 | 22,8 | 12,5 | 11,3 |
| Qwen3.6 35B-A3B generación | 25,2 | 36,9 | 38,6 | 24,4 | 22,1 |
| Qwen3.6 35B-A3B generación (draft MTP) | 33,9 | 45,6 | 47,4 | - | - |
| Qwen3.8 27B generación | 4,3 | 7,7 | 7,9 | 4,5 | 4,4 |
| Nemotron prompt 8.000 tokens | 270 | 412 | 404 | 184 | 284 |
| Qwen3.6 prompt 2.000 / 8.000 tokens | 1.018 / 1.043 | 1.342 / 1.500 | 1.357 / 1.488 | 528 / 503 | 715 / 729 |
| Qwen3.8 27B prompt 2.000 tokens | 183 | 286 | 288 | 143 | 167 |

Datos adicionales por modelo (dos equipos Ryzen AI Max+ 395 de 128 GB):

| Modelo | Generación | Prompt | Contexto máximo |
|---|---|---|---|
| DeepSeek V4.1 Flash 748B (UD-IQ2_XXS, 301 GB) | 33-48 tok/s (25 sin draft) | 110-160 tok/s | 1.048.576 tokens |
| MiniMax M3.1 Flash 428B (UD-Q2_K_XL, 144 GB) | ~19 tok/s | 180-290 tok/s | 65.536 tokens |

Datos de decodificación especulativa (1.2.4, 256 tokens, greedy):

| | 1 equipo | 1 equipo + draft | 2 equipos | 2 equipos + draft |
|---|---|---|---|---|
| Ternary Bonsai 2 27B, código | 10,8 | 21,6 | 17,2 | 28,1 |
| Ternary Bonsai 2 27B, explicación en japonés | 10,8 | 8,0 | 17,3 | 15,5 |
| Qwen3.8 27B, código | 4,3 | 16,1 | 7,6 | 24,2 |

## Requisitos de hardware

- CPU/SoC: AMD Ryzen AI Max (Strix Halo, Radeon 8060S/8050S) o Ryzen AI 300 (Radeon 890M/880M). Requiere NPU XDNA2 para la asistencia en prefill.
- Memoria: 32 GB mínimo para modelos pequenos; 64 GB para modelos de 27B-35B; 128 GB por equipo para modelos de 428B-748B en modo distribuido.
- Modo dos equipos: cable USB4/Thunderbolt (uno para TCP/IP, dos para transferencia cruda); Ubuntu 26.04 recomendado. El equipo principal necesita SSD con espacio para las tablas Engram (unos 135 GB adicionales en DeepSeek V4.1 Flash) y espacio libre temporal para unir los GGUF fragmentados (~140 GB en DeepSeek, ~50 GB en MiniMax).
- GPU dedicadas: no aplica; el proyecto está disenado para GPU integradas Radeon. No se documenta soporte para A100, H100 ni RTX 4090.
- Despliegue: instalador propio (PowerShell en Windows, script bash en Linux); no se menciona soporte para vLLM, Ollama ni TGI.
- Memoria por equipo en modo distribuido: ~95 GB (principal) y ~78 GB (auxiliar) con DeepSeek V4.1 Flash; ~74 GB por equipo con MiniMax M3.1 Flash más ~75 MB por cada 1.000 tokens de contexto.
- Tiempo de carga: ~2 minutos en modo dos equipos con los modelos grandes.
- Latencia de imagen: 0,4-2,6 s por imagen en la GPU del equipo principal (DeepSeek V4.1 Flash).

## Comparativa con modelos similares

| Herramienta | Tipo | Modelos soportados | Contexto máximo | Licencia | Hardware |
|---|---|---|---|---|---|
| onwx-dash | Runtime distribuido GPU+NPU | GGUF hasta 748B | 1.048.576 tokens | Apache 2.0 | Ryzen AI Max / Ryzen AI 300, 1-2 equipos |
| llama.cpp | Runtime de inferencia | GGUF amplio | Depende del modelo | MIT | CPU, GPU variadas |
| onwx (mismo autor) | Runtime solo NPU | GGUF | no disponible | Apache 2.0 | Ryzen AI (NPU XDNA2) |
| Ollama | Runtime con gestión de modelos | GGUF | Depende del modelo | MIT | CPU, GPU NVIDIA/AMD |

La comparativa se limita a runtimes porque onwx-dash no es un modelo. Frente a llama.cpp, ofrece cálculo paralelo por capas en dos equipos (hasta 1,8 veces más rápido en generación) y asistencia de NPU en prefill, a cambio de estar restringido a hardware AMD Ryzen AI.

## Limitaciones y advertencias

- No es un modelo: no tiene pesos, entrenamiento ni benchmarks propios de calidad; todas las capacidades dependen del modelo GGUF cargado.
- El modo de dos equipos solo funciona en Linux (Ubuntu 24.04 o superior); en Windows solo está disponible el modo de un equipo.
- La transferencia cruda requiere un módulo de kernel propio (onwxtp) y dos cables USB4.
- El repositorio tiene 0 descargas y 3 likes, con creación en octubre de 2026: proyecto muy reciente y con validación comunitaria limitada.
- La documentación está principalmente en japonés; la versión en inglés (README_en.md) puede estar incompleta.
- El rendimiento medido por el autor no ha sido verificado de forma independiente.
- La salida no es idéntica a la de llama.cpp en un solo equipo (coincidencia de 30-32 de los primeros 32 tokens), por el orden distinto de las sumas en el cálculo distribuido.
- Requiere hardware AMD Ryzen AI específico; no es portable a GPUs NVIDIA ni a CPU convencionales.
- El uso comercial está permitido por la licencia Apache 2.0, pero las licencias de los modelos GGUF cargados pueden imponer restricciones adicionales.
- Riesgo de alucinación y sesgos: inherentes al modelo de lenguaje subyacente, no documentados por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ryugyosoft/onwx-dash
- Proyecto onwx (solo NPU): https://huggingface.co/ryugyosoft/onwx
- DeepSeek V4.1 Flash GGUF (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- MiniMax M3.1 Flash GGUF (Unsloth): https://huggingface.co/unsloth/MiniMax-M3.1-Flash-GGUF
