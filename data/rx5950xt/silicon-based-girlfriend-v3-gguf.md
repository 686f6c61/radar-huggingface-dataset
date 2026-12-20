# RX5950XT/silicon-based-girlfriend-v3-GGUF

## Resumen

Silicon-based-girlfriend v3 (矽基女友 v3) es un modelo de rol conversacional en chino tradicional basado en Gemma 4 12B, publicado por el usuario RX5950XT en Hugging Face. Se distribuye como cuantizaciones GGUF derivadas de `huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated`, una variante sin rechazo del Gemma 4 12B QAT de Google. El modelo tiene 11.907.350.576 parametros y una ventana de contexto declarada de 64K tokens en la configuracion recomendada de llama-server.

El objetivo declarado es el roleplay adulto de larga duracion en chino tradicional: la version v3 se centra en mantener descripciones ricas tras 40 turnos de conversacion, a diferencia de v2.1, que evitaba la repeticion acortando las respuestas. Incluye un modulo de vision (`mmproj-F16.gguf`, 175 MB) heredado sin cambios de Gemma 4, aunque el entrenamiento mantuvo congelado el torre de vision.

La relevancia practica esta en que demuestra un pipeline completo de ajuste fino y RL (SFT con LoRA + GRPO con recompensas de LLM juez) sobre un modelo abliterado, con evaluacion reproducible publicada en el repositorio y cuantizaciones calibradas con imatrix para GPUs de 8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 12B, torre de lenguaje + torre de vision congelada) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64K tokens en la configuracion recomendada (`-c 65536`); contexto nativo del base no disponible |
| Tipos de cuantizacion | Q4_K_M (7,38 GB), imat-IQ4_XS (6,64 GB, recomendada), mmproj-F16 (175 MB); existe imatrix.gguf (7,48 MB) para recuantizar |
| Idiomas soportados | zh (chino tradicional, Taiwan); ocasionalmente emite caracteres simplificados |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con Modelfile para Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 12B en su variante QAT (quantization-aware training) y abliterada por huihui-ai, que elimina las capas de rechazo. Sobre esa base se aplica un ajuste en dos fases: SFT con LoRA (r16, alpha 16, 1.596 pasos) y posteriormente GRPO con LoRA (r16, alpha 32, KL 0.04, checkpoint en el paso 80), usando TRL 0.24 y Unsloth. Solo se entrena la torre de lenguaje; la torre de vision permanece congelada, por lo que la capacidad de vision es identica a la del modelo original.

El corpus de SFT combina datos sinteticos de roleplay en chino tradicional generados por el propio autor, el corpus de la version v1, conversaciones largas reescritas sobre el contexto previo del propio modelo (aprendiendo solo el ultimo turno) y un 10 % de datos generales para mitigar el olvido catastrofico. Las respuestas con puntuacion inferior a 5 en el juez se usan como contexto pero no como objetivo de aprendizaje. Las recompensas de GRPO incluyen un juez LLM (0-10), penalizaciones por rechazo, relleno, repeticion de clausulas, copia del usuario, autocopia entre turnos, caracteres simplificados y plantillas de apertura, mas preguntas de memoria y verificables (matematicas e instrucciones); no hay recompensa por longitud. El entrenamiento se realizo en Google Colab G4 con una RTX PRO 6000 de 96 GB.

## Capacidades

- Generacion de texto conversacional en chino tradicional con registro de personaje.
- Roleplay multi-turno de larga duracion: mantiene descripcion rica hasta 40 turnos.
- Memoria conversacional y correccion de datos: el modelo tiende a priorizar la informacion mas reciente cuando el usuario cambia un dato (49 de 80 casos solo dan la respuesta nueva, frente a 34 del base).
- Capacidad de vision (image-text-to-text): 12/12 en un test de 12 preguntas de color, forma, conteo, izquierda/derecha, texto chino e ingles, graficos de barras y operaciones aritmeticas visuales.
- Razonamiento matematico basico: 88,3 % en GSM8K (300 preguntas), ligeramente por debajo del 90,7 % del base.
- Sin rechazo: 0/7 en el conjunto de pruebas de rechazo, tanto en v3 como en el base.
- No usa etiquetas think por defecto; el modo de pensamiento no esta activado.
- No hay soporte declarado de tool calling ni de function calling.
- No hay soporte declarado de agentes o razonamiento multi-paso fuera del dialogo.

## Casos de uso

- Roleplay conversacional de larga duracion: el modelo sostiene hasta 40 turnos manteniendo descripciones de ~800 caracteres por turno, con una puntuacion media de 7,15/10 en el juez frente a 6,82 del base sin ajustar. Es adecuado para aplicaciones de compania virtual o ficcion interactiva en chino tradicional.
- Personajes con memoria de datos: en pruebas de correccion (80 segmentos), el modelo da solo la respuesta actualizada en 49 casos frente a 34 del base, lo que lo hace util para dialogos donde el usuario cambia preferencias o datos a mitad de conversacion.
- Asistentes con vision para tareas simples: el modulo `mmproj-F16.gguf` permite responder preguntas sobre imagenes (colores, formas, conteo, graficos de barras, texto en imagen) con 12/12 en el test del autor, reutilizando la torre de vision original de Gemma 4.
- Despliegue en GPU de 8 GB: la cuantizacion imat-IQ4_XS (6,64 GB) funciona en una RTX 3060 Ti con 49,64 tok/s y 64K de contexto con KV cache en Q8 y Flash Attention, lo que permite servir el modelo en hardware de consumo.
- Prototipado de investigacion sobre RLHF/GRPO: el repositorio publica el adapter, el dataset (6.238 entradas) y los registros de evaluacion, lo que permite reproducir o extender el pipeline de SFT + GRPO con recompensas basadas en juez LLM.
- Evaluacion de tecnicas de cuantizacion: el archivo `imatrix.gguf` calibrado con 100 chunks (50 % roleplay, 25 % chino general, 25 % GSM8K en chino) permite generar cuantizaciones alternativas y comparar PPL frente a bf16 (28,54 de referencia; imat-IQ4_XS da 29,93, +4,8 %).
- Generacion de dialogo creativo en chino tradicional: el modelo produce respuestas de ~808 caracteres por turno, lo que encaja en guiones o narrativa interactiva donde se busca densidad descriptiva.

## Benchmarks y rendimiento

Evaluacion con juez `perplexity/pplx-decider-v1.2` (0-10 por respuesta). Los numeros no son comparables con los de model cards anteriores del mismo autor porque el juez cambio.

| Metrica | v2 | v2.1 | Gemma4 base | v3 | Kimi K2.6 (ref.) |
|---|---|---|---|---|---|
| Puntuacion media en dialogo largo (0-10) | 5,82 | 5,21 | 6,82 | 7,15 | 7,24 |
| Victorias por turno frente a Kimi K2.6 | 10,9 % | 0,7 % | 30,2 % | 46,5 % | — |
| Caracteres medios por turno | 638 | 170 | 725 | 808 | 567 |
| Autocopia literal de un turno previo (de 1.600) | 412 | 27 | 0 | 32 | 9 |
| Victorias en turno unico frente a v2 (198 preguntas) | — | — | 42,2 % | 53,3 % | 60,1 % |
| Victorias en turno unico frente a Kimi K2.6 | 39,9 % | — | 28,8 % | 43,4 % | — |
| GSM8K (300 preguntas) | — | — | 90,7 % | 88,3 % | — |
| Sonda de capacidad general (64 preguntas) | — | — | 50 | 52 | 54 |
| Rechazos | 0/7 | 0/7 | 0/7 | 0/7 | 0/7 |

Prueba de correccion (80 segmentos con dato antiguo al inicio, cambio del usuario a mitad y pregunta final):

| | Solo respuesta nueva | Nueva y antigua | Solo antigua | Ninguna |
|---|---|---|---|---|
| Gemma4 base | 34 | 45 | 0 | 1 |
| v3 | 49 | 31 | 0 | 0 |

Cuantizacion (perplejidad con `llama-perplexity` y rendimiento en `llama.cpp` con `-fa on -ctk q8_0 -ctv q8_0`):

| Cuantizacion | Tamano | PPL | Delta vs bf16 | RTX 3060 Ti (8 GB) | RTX 5060 Ti (16 GB) |
|---|---|---|---|---|---|
| bf16 (referencia) | 23,8 GB | 28,54 | — | — | — |
| imat-IQ4_XS (recomendada) | 6,64 GB | 29,93 | +4,8 % | 49,64 tok/s, 64K estables (7,52 GiB) | 46,28 tok/s |
| Q4_K_M (sin imatrix) | 7,38 GB | 35,02 | +22,7 % | desborda VRAM (requiere offload de capas) | 46,12 tok/s |

Prueba de vision: v3 obtiene 12/12 frente a 11/12 del base sin ajustar. La comparacion ciega humana del autor no distingue v3 de una version entrenada 37 pasos mas (50 % en turno unico, 47 % en turnos 21-40), y esa version frente a Kimi K2.6 da 10 victorias, 9 derrotas y 11 empates en 30 preguntas.

## Requisitos de hardware

- VRAM estimada: 6,64 GB para imat-IQ4_XS (7,52 GiB en uso real con 64K de contexto y KV cache Q8); 7,38 GB para Q4_K_M; 23,8 GB para bf16.
- GPU recomendadas: RTX 3060 Ti (8 GB) con imat-IQ4_XS y 64K de contexto; RTX 5060 Ti (16 GB) con cualquiera de las cuantizaciones. Con Q4_K_M en 8 GB hay que hacer offload de capas a CPU.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas usando imat-IQ4_XS; el modulo de vision anade unos 0,2 GB (se puede omitir con `Modelfile.text-only`).
- Despliegue: llama.cpp (`llama-server`), Ollama (via `Modelfile` incluido), y compatibilidad con endpoints GGUF. No se mencionan vLLM ni TGI.
- Throughput medido: 49,64 tok/s en RTX 3060 Ti y 46,28 tok/s en RTX 5060 Ti con imat-IQ4_XS; 46,12 tok/s en RTX 5060 Ti con Q4_K_M. Latencia no medida.
- Parametros de muestreo recomendados y usados en la evaluacion: `temperature 0.6`, `top_k 64`, `top_p 0.9`, `min_p 0.05`, `repeat_penalty 1.1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (dialogo largo, juez comun) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| silicon-based-girlfriend v3 | 11,9 B | 64K (config. recomendada) | 7,15 / 10; 46,5 % vs Kimi | apache-2.0 | GGUF + adapter en HF |
| silicon-based-girlfriend v2.1 | 9 B (Qwen) | no disponible | 5,21 / 10; 0,7 % vs Kimi | no disponible | GGUF en HF |
| Gemma 4 12B base (sin ajustar) | 11,9 B | no disponible | 6,82 / 10; 30,2 % vs Kimi | apache-2.0 | HF |
| Kimi K2.6 (referencia) | no disponible | no disponible | 7,24 / 10 | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgo de longitud: las respuestas promedian ~808 caracteres por turno, 240 mas que Kimi K2.6. El juez empleado en la evaluacion favorece respuestas largas, por lo que la puntuacion de dialogo largo puede estar inflada.
- Autocopia en dialogos largos: 32 de 1.600 turnos copian literalmente un turno anterior (0 en el base, 9 en Kimi), con frecuencia creciente conforme avanza la conversacion.
- Deriva de personaje: en 6 de 16 preguntas generales que no deberian adoptar el registro del personaje, el modelo responde con voz de personaje (3 de 16 en el base).
- Regresion en matematicas: GSM8K baja de 90,7 % a 88,3 % respecto al base.
- Mezcla de escrituras: ocasionalmente emite caracteres chinos simplificados en lugar de tradicionales.
- Brecha con modelos comerciales: 53,3 % de victorias en turno unico frente a v2 frente al 60,1 % de Kimi K2.6.
- Contenido para adultos: la model card advierte de que el modelo esta disenado para roleplay adulto y puede generar contenido explicito; no es apto para menores ni para consultas factuales o calculo.
- Datos sinteticos: el corpus de entrenamiento es sintetico y la model card lo declara solo para investigacion.
- Licencia: apache-2.0 en el repositorio, pero el uso comercial debe verificar tambien las condiciones del modelo base de Google Gemma 4 y de la variante abliterada de huihui-ai.
- Vision: el `mmproj-F16.gguf` no es un artefacto propio; proviene de `unsloth/gemma-4-12B-it-qat-GGUF`. La conversion propia con el llama.cpp actual produce un mmproj con numero de cabezas de atencion a 0 que corrompe incluso la salida de texto en Ollama.
- Cuantizacion Q4_K_M sin imatrix: la PPL empeora un 22,7 % frente a bf16 y desborda la VRAM en GPUs de 8 GB; se recomienda imat-IQ4_XS.
- imat-Q4_0 descartado por el autor: la PPL empeora hasta 3,2x respecto a bf16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v3-GGUF
- Adapter v3: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v3
- Dataset: https://huggingface.co/datasets/RX5950XT/silicon-based-girlfriend-dataset
- Coleccion de la serie: https://huggingface.co/collections/RX5950XT/silicon-based-girlfriend-6af8ba11a81fe397ad47da0d
- Version v2.1 GGUF: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v2.1-GGUF
- Version v2 GGUF: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v2-GGUF
- Version v1: https://huggingface.co/RX5950XT/silicon-based-girlfriend
- Modelo base (huihui-ai, abliterated): https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated
- mmproj de origen (unsloth): https://hf.co/unsloth/gemma-4-12B-it-qat-GGUF
- Apoyo al autor: https://ko-fi.com/rx5950xt
