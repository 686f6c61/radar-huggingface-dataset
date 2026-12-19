# ryugyosoft/onwx-dash

## Resumen

onwx-dash (nombre interno de la aplicación "onwx'") es un runtime de inferencia para modelos de lenguaje de gran tamano orientado a PCs con AMD Ryzen AI, desarrollado por ryugyosoft. No es un modelo de lenguaje en si mismo, sino una aplicacion que empaqueta y distribuye pesos GGUF de terceros (DeepSeek V4.1 Flash, MiniMax M3.1 Flash, Mistral 5 Flash, Nemotron 3.5 Bolt, Qwen3.6/3.8) junto con un motor de ejecucion que reparte el calculo entre la GPU Radeon integrada y la NPU XDNA2, y que permite agregar dos PCs mediante USB4.

Su relevancia radica en dos innovaciones tecnicas: (1) el uso conjunto de GPU y NPU para acelerar la lectura de prompt (1,2 a 2,7 veces mas rapido que llama.cpp solo con GPU en un solo equipo), y (2) un esquema de tensor-parallel sobre USB4 en el que ambas maquinas calculan todas las capas simultaneamente, a diferencia del RPC de llama.cpp que divide por capas y deja una maquina ociosa. Esto permite ejecutar modelos MoE de 428B y 748B parametros en dos equipos Ryzen AI Max de 128 GB, con contexto de hasta 1.048.576 tokens en el caso de DeepSeek V4.1 Flash.

El repositorio de Hugging Face ocupa 4,0 GB y contiene la aplicacion, instaladores y configuracion, no los pesos completos de los modelos (que se descargan desde otros repos de GGUF). La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: runtime de inferencia sobre llama.cpp y motores propios (gufo-org/gufo para DeepSeek V4.1) |
| Parametros totales | No disponible (depende del modelo cargado; soporta desde 22 GB GGUF hasta 301 GB) |
| Parametros activos | No disponible (los modelos MoE soportados activan 9B a 24B por token) |
| Longitud de contexto | Hasta 1.048.576 tokens con DeepSeek V4.1 Flash; 65.536 tokens con MiniMax M3.1 Flash |
| Tipos de cuantizacion | GGUF: IQ2_M, UD-IQ2_XXS, UD-Q2_K_XL (segun modelo); mmproj-F16 para vision |
| Idiomas soportados | No disponible (heredados del modelo cargado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelos de terceros); aplicacion en PowerShell (Windows) y shell (Linux) |

## Arquitectura y entrenamiento

onwx-dash no entrena modelos. Su arquitectura de software combina tres componentes: un motor de inferencia basado en llama.cpp para los modelos GGUF, un motor propio para DeepSeek V4.1 Flash (derivado de gufo-org/gufo, con carpeta libonwx_ds41x) y un modulo de comunicacion USB4 (modulo de kernel onwxtp para transferencia cruda, o TCP/IP sobre USB4 sin modulo). La NPU XDNA2 asiste a la GPU Radeon en la fase de lectura de prompt.

El esquema de dos equipos usa tensor-parallel real: cada PC mantiene la mitad de los pesos y ambas calculan todas las capas en paralelo, con hilos dedicados que intercambian sumas parciales solapadas con el calculo. En DeepSeek V4.1 Flash, las tablas Engram (135 GB) permanecen en SSD del equipo principal y se leen por filas bajo demanda, mientras las capas (165 GB) se reparten entre los dos nodos. Para MiniMax M3.1 Flash y Mistral 5 Flash se reparte el modelo completo. Se soporta decodificacion especulativa con drafters (DSpark de 8 GB para DeepSeek, MTP interno para Mistral 5 Flash y Qwen3.6).

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto largo (hasta 1M tokens en DeepSeek V4.1 Flash).
- Razonamiento con modo "pensar" activable o desactivable (en MiniMax M3.1 lo decide el modelo; en DeepSeek se controla desde la interfaz).
- Generacion de codigo (se reportan 63 tok/s en ingles escribiendo codigo con DeepSeek V4.1 Flash en dos equipos).
- Tool calling / function calling: soportado desde la version 2.2.1 en DeepSeek V4.1 y MiniMax M3.1.
- Entrada de imagenes (vision): soportada desde la version 2.3 en DeepSeek V4.1 Flash mediante mmproj-F16.gguf (0,97 GB), con 0,4 a 2,6 segundos por imagen en la GPU del equipo principal. No soportada en MiniMax M3.1 Flash.
- API compatible con OpenAI en http://localhost:8110/v1 y interfaz de chat en http://localhost:8110/chat.
- Gestion de modelos desde bandeja del sistema y descarga integrada con fusion de GGUF divididos.
- Ejecucion distribuida en dos PCs por USB4 (Linux), con transporte TCP/IP o transferencia cruda via modulo onwxtp.
- Aceleracion hibrida GPU + NPU XDNA2 para lectura de prompt.

## Casos de uso

- Ejecucion local de modelos de 400B a 750B en dos equipos Ryzen AI Max de 128 GB: permite correr MiniMax M3.1 Flash (144 GB en UD-Q2_K_XL) y DeepSeek V4.1 Flash (301 GB en UD-IQ2_XXS) sin servidores GPU dedicados, a 19 tok/s y 42-63 tok/s respectivamente.
- Asistente de codigo con contexto de repositorio completo: DeepSeek V4.1 Flash con 1.048.576 tokens de contexto y tool calling permite cargar arboles de proyecto extensos (se miden 149 segundos de lectura de prompt para 196.000 tokens).
- Analisis de documentos largos y conversaciones extensas: MiniMax M3.1 Flash con 65.536 tokens sostiene conversaciones de 30.000 tokens a 14 tok/s, util para resumen y Q&A sobre informes extensos.
- Atencion al cliente automatizada en local: la API OpenAI-compatible en localhost:8110/v1 permite integrar el modelo en backends existentes sin salida a la nube, con tool calling para consultas a sistemas internos.
- Procesamiento de imagenes en local con vision: DeepSeek V4.1 Flash con mmproj-F16 procesa imagenes en 0,4-2,6 s por imagen en la GPU del equipo principal, adecuado para clasificacion o extraccion de datos de capturas y documentos escaneados.
- Laboratorio de investigacion en hardware de consumo: la combinacion GPU + NPU y el tensor-parallel sobre USB4 sirven para estudiar esquemas de particionado de modelos MoE y comparar latencias frente a llama.cpp RPC.
- Despliegue de agentes multi-paso: el soporte de tool calling y razonamiento activable permite cadenas de llamadas a herramientas en entornos donde no se admite enviar datos a APIs externas.

## Benchmarks y rendimiento

Rendimiento medido en la version 1.2.1 (un equipo: Ryzen AI 9 HX 470 con Radeon 890M y 64 GB; dos equipos: HX 470 + Ryzen AI 9 HX PRO 370):

| tok/s | onwx' 1 equipo | onwx' 2 equipos TCP/IP | onwx' 2 equipos crudo | llama.cpp 1 equipo | llama.cpp 2 equipos (RPC) |
|---|---|---|---|---|---|
| Nemotron 3.5 Bolt 74B-A9B generacion | 14,3 | 21,7 | 22,8 | 12,5 | 11,3 |
| Qwen3.6 35B-A3B generacion | 25,2 | 36,9 | 38,6 | 24,4 | 22,1 |
| Qwen3.6 35B-A3B generacion (MTP draft) | 33,9 | 45,6 | 47,4 | - | - |
| Qwen3.8 27B generacion | 4,3 | 7,7 | 7,9 | 4,5 | 4,4 |
| Nemotron prompt 8.000 tokens | 270 | 412 | 404 | 184 | 284 |
| Qwen3.6 prompt 2.000 / 8.000 tokens | 1.018 / 1.043 | 1.342 / 1.500 | 1.357 / 1.488 | 528 / 503 | 715 / 729 |
| Qwen3.8 27B prompt 2.000 tokens | 183 | 286 | 288 | 143 | 167 |

DeepSeek V4.1 Flash (748B MoE, 16B activos) en dos Ryzen AI Max+ 395 de 128 GB: generacion 42-63 tok/s con drafter (33 tok/s sin el), lectura de prompt 1.300-1.450 tok/s (2,6 s para 3.400 tokens, 33 s para 48.000, 149 s para 196.000), carga en unos 3 minutos.

MiniMax M3.1 Flash (428B MoE, 23B activos) en dos Ryzen AI Max+ 395: generacion ~19 tok/s (16 a 8.000 tokens, 14 a 30.000), lectura de prompt ~290 tok/s a 2.000 tokens, ~220 a 8.000 y ~180 a 30.000, carga en unos 2 minutos.

Mistral 5 Flash Preview (422B MoE, 24B activos) en dos Ryzen AI Max+ 395: lectura de prompt ~350 tok/s, generacion 20-22 tok/s con MTP. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; solo se reporta coincidencia casi exacta de los primeros 32 tokens frente a llama.cpp en CPU.

## Requisitos de hardware

- GPU objetivo: AMD Radeon 8060S / 8050S (Ryzen AI Max, Strix Halo) y Radeon 890M / 880M (Ryzen AI 300), con NPU XDNA2 para la asistencia en lectura de prompt.
- Modo un equipo: modelos de hasta ~22 GB GGUF (Nemotron 3.5 Bolt 74B-A9B) en 64 GB de memoria; modelos mas grandes no caben.
- Modo dos equipos (Linux, Ubuntu 24.04 o superior): MiniMax M3.1 Flash requiere unos 74 GB por equipo mas ~4,9 GB de contexto; DeepSeek V4.1 Flash requiere ~79 GB en el equipo principal y ~97 GB en el auxiliar, mas SSD con unos 140 GB libres para las tablas Engram y un SSD con ~140 GB extra durante la fusion de GGUF.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.): el stack esta ligado a APUs AMD Ryzen AI y a memoria unificada.
- Opciones de despliegue: instalador propio para Windows (PowerShell) y Linux (shell), API OpenAI-compatible, interfaz de chat y bandeja del sistema. No se menciona soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: ver tabla de benchmarks; lectura de prompt de 2.000 tokens en 1,5-2,6 s segun modelo y configuracion.

## Comparativa con modelos similares

| Criterio | onwx-dash | llama.cpp (RPC 2 equipos) | onwx (solo NPU) |
|---|---|---|---|
| Tipo | Runtime GPU + NPU + USB4 | Runtime CPU/GPU con RPC | Runtime solo NPU |
| Modelos soportados | GGUF hasta 301 GB (DeepSeek V4.1 Flash) | GGUF hasta el limite de memoria | Modelos pequenos para NPU |
| Contexto maximo | 1.048.576 tokens | No disponible | No disponible |
| Generacion (Qwen3.6 35B-A3B, 2 equipos) | 38,6 tok/s (crudo) | 22,1 tok/s | No aplica |
| Licencia | Apache 2.0 | MIT (llama.cpp) | Apache 2.0 |
| Plataforma | Windows y Linux (2 equipos solo Linux) | Multiplataforma | Ryzen AI |

## Limitaciones y advertencias

- El modo de dos equipos solo funciona en Linux (Ubuntu 24.04 o superior) y requiere cable USB4; la transferencia cruda necesita el modulo de kernel onwxtp.
- El stack esta restringido a APUs AMD Ryzen AI Max y Ryzen AI 300; no hay soporte para GPU NVIDIA, AMD discretas ni Apple Silicon.
- Los pesos de los modelos no estan en este repositorio (4,0 GB): se descargan de terceros (Unsloth, ggml-org) y la calidad depende de esas cuantizaciones de 2 bits, con perdida esperable frente a pesos de mayor precision.
- La coincidencia con llama.cpp es alta pero no exacta (cambia el orden de las sumas en el reparto de dos equipos).
- No se publican evaluaciones de calidad (benchmarks academicos) ni datos de sesgo o alucinacion.
- El soporte de vision solo existe para DeepSeek V4.1 Flash; MiniMax M3.1 Flash no admite imagenes.
- La licencia Apache 2.0 cubre la aplicacion; los modelos descargados tienen sus propias licencias que deben verificarse antes de uso comercial.
- El proyecto tiene 0 descargas y 4 likes en Hugging Face, con versiones muy recientes (2.8); la madurez en produccion es limitada y las cifras de rendimiento provienen de mediciones del propio autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryugyosoft/onwx-dash
- Version solo NPU: https://huggingface.co/ryugyosoft/onwx
- Mistral 5 Flash Preview GGUF (ggml-org): https://huggingface.co/ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF
- DeepSeek V4.1 Flash GGUF (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- MiniMax M3.1 Flash GGUF (Unsloth): https://huggingface.co/unsloth/MiniMax-M3.1-Flash-GGUF
- Motor gufo-org/gufo (referenciado en la model card): no disponible como URL directa en la informacion proporcionada
