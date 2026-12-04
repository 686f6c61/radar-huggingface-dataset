# VisualInference/Lumine2-EN-MLX-5bit

## Resumen

Lumine2-EN es un agente de juego generalista desarrollado por LumineResearch: un modelo vision-lenguaje de 9,7 mil millones de parámetros construido sobre Qwen3.5-9B que observa la pantalla del juego y emite acciones de teclado y ratón, razonando en inglés cuando la interfaz del juego está en inglés. El repositorio que nos ocupa, VisualInference/Lumine2-EN-MLX-5bit, es una cuantización de 5 bits del modelo original en formato mlx-vlm para Apple Silicon, con 6,6 GiB de pesos y pensada para Macs con 16 GB de memoria unificada.

La relevancia de esta build radica en que hace viable un agente multimodal de casi 10B parámetros en hardware de consumo de Apple, manteniendo la torre de visión en bf16 y cuantizando únicamente el modelo de lenguaje a 5 bits con grupo de 64. El autor documenta explícitamente que descartó las recetas de 4 bits uniforme y mixta 4/6 porque degradaban una respuesta de razonamiento del smoke test, lo que da una idea del compromiso entre compresión y fidelidad.

Se distribuye bajo licencia Apache 2.0, soporta inglés y chino, y mantiene las capacidades de chat e imagen del modelo base además del bucle de agente de juego. No obstante, el bucle de control real (servidor en tiempo real y cliente Windows) del repositorio original está orientado a CUDA, por lo que esta build entrega el modelo en Mac, no el sistema completo de control de juegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3.5-9B como backbone de lenguaje, con torre de visión) |
| Parametros totales | 9.409.813.744 (9,41B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits, group size 64; torre de vision en bf16; 5,86 bits por peso efectivos |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato mlx-vlm (MLX) |

## Arquitectura y entrenamiento

El modelo base es un vision-lenguaje de 9,7B construido sobre Qwen3.5-9B, con una torre de visión que procesa fotogramas de pantalla y un modelo de lenguaje que genera tanto razonamiento como acciones. Incorpora un esquema de memoria denominado SASH (fotogramas recientes más episodios de razonamiento) y un formato de acción delimitado por tokens especiales (action_start, action_sep, action_end, además de thought_start y sus cierres). El modelo original incluye una cabeza MTP (multi-token prediction) de una capa.

Esta build MLX se generó con `mlx_vlm.convert` a partir de los safetensors bf16 originales, sin más cambios: tokenizer, chat template y configuraciones del procesador son los originales. La cabeza MTP de una capa se omitió deliberadamente: usada como drafter especulativo (`--draft-kind mtp`) en un M4 Pro aceptaba el 60% de los borradores pero reducía la velocidad de decodificación de 35,6 a 22,9 tok/s en la build de 6 bits, por lo que no compensaba. No se dispone de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento paso a paso (el smoke test muestra resolución de un problema de palabras con desglose explícito de pasos).
- Generación de código (el smoke test reproduce una función `merge_intervals` en Python).
- Comprensión de imágenes: lectura de texto en pantalla y descripción de formas y colores.
- Emisión de acciones de teclado y ratón en formato estructurado mediante tokens especiales de acción.
- Razonamiento multimodal con memoria de episodios (esquema SASH: fotogramas recientes más razonamiento previo).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: orientado a agentes de juego, con prompts de sistema por juego que definen controles y bindings.
- Capacidad multilingüe limitada a inglés y chino (el smoke test muestra traducción al español, pero no está listado como idioma soportado).

## Casos de uso

- Agente de juego supervisado en local: el modelo observa fotogramas de pantalla y emite secuencias de acciones (delta de ratón, rueda, teclas) que un cliente traduce a entrada del sistema operativo; adecuado para investigación en agentes visuales sobre hardware Apple.
- Investigación en agentes multimodales: el formato de acción estructurado y el esquema de memoria SASH permiten estudiar planificación multi-paso y memoria episódica sin depender de infraestructura CUDA.
- Automatización de pruebas de videojuegos: un agente que juega el mismo tramo repetidamente puede usarse para detectar regresiones de jugabilidad o bloqueos, con supervisión humana.
- Análisis de capturas de pantalla: lectura de texto en imágenes y descripción de elementos visuales, útil para tareas de OCR ligero o verificación de UI.
- Asistente de código y razonamiento en Mac: la build responde a preguntas de programación y problemas matemáticos con velocidades de 41-44 tok/s en un M4 Pro, suficiente para uso interactivo.
- Prototipado de asistentes bilingües inglés-chino: conversación y generación de texto en ambos idiomas en un equipo de 16 GB.
- Evaluación de cuantizaciones: sirve como referencia práctica de hasta dónde se puede comprimir un VLM de 9,7B sin degradar el razonamiento (el autor descartó 4 bits por ese motivo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas de velocidad y memoria del smoke test, medidas con decodificación greedy en un Mac mini (M4 Pro, 48 GB) con mlx-vlm:

| Metrica | Valor |
|---|---|
| Pesos | 6,6 GiB |
| Bits por peso | 5,86 |
| Mac minima | 16 GB |
| Velocidad de decodificacion | 41,3 tok/s (rango 41,3-44,1 tok/s en el smoke test) |
| Memoria pico (smoke test) | 7,7 GiB |
| Tamano del repo | 7,1 GB |

Comparativa de builds del mismo modelo según el autor:

| Build | Pesos | Bits por peso | Mac minima | Velocidad de decodificacion | Memoria pico |
|---|---|---|---|---|---|
| bf16 original | 18,0 GiB | 16 | 32 GB | no ejecutada | no disponible |
| 5bit (esta) | 6,6 GiB | 5,86 | 16 GB | 41,3 tok/s | 7,7 GiB |
| 6bit | 7,6 GiB | 6,79 | 16 GB | 35,6 tok/s | 8,7 GiB |

La pérdida held-out frente al original y las comprobaciones de tareas están pendientes según el autor.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 7,7 GiB de pico en el smoke test; 6,6 GiB de pesos.
- Mac mínima: 16 GB de memoria unificada.
- Hardware recomendado: Apple Silicon (medido en Mac mini M4 Pro con 48 GB); no se reportan datos para otras GPUs.
- Cabe en GPU de consumo: sí, en Macs de 16 GB o más; no hay información sobre GPUs NVIDIA para esta build MLX.
- Opciones de despliegue: mlx-vlm (CLI `mlx_vlm.generate` y API Python `load`/`generate`); vLLM, llama.cpp, Ollama y TGI no están indicados para este formato.
- Latencia y throughput: 41,3 tok/s en decodificación greedy para la respuesta de razonamiento (269 tokens); 41,6 tok/s en código (109 tokens); 44,1 tok/s en acción de juego (14 tokens).
- Nota: pasar `skip_special_tokens=False` para conservar los marcadores de acción y pensamiento, que de lo contrario se eliminan.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única comparación disponible es interna, entre las builds del mismo modelo (bf16 original, 5bit y 6bit), detallada en la sección de benchmarks.

## Limitaciones y advertencias

- El bucle de control real (servidor en tiempo real y cliente Windows) del repositorio original está orientado a CUDA; esta build entrega el modelo en Mac, no el sistema de control de juegos.
- El modelo envía entrada real del sistema operativo cuando lo dirige el cliente de los autores: ejecutarlo en una máquina dedicada y bajo supervisión.
- Uso para hacer trampas en juegos en línea desaconsejado explícitamente por los autores.
- Idiomas limitados a inglés y chino; el español aparece en el smoke test pero no está listado como idioma soportado.
- No se han publicado métricas de calidad (held-out loss, benchmarks de tareas) frente al original; solo pruebas de humo cualitativas.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no disponible.
- La cuantización a 4 bits se descartó por degradar el razonamiento, lo que sugiere sensibilidad del modelo a compresiones agresivas; no se recomienda bajar de 5 bits.
- Licencia Apache 2.0 permite uso comercial, pero el uso como agente que controla entrada del sistema conlleva riesgos operativos y de seguridad que deben gestionarse.
- Longitud de contexto no disponible, lo que limita la planificación de despliegues con historiales largos.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/VisualInference/Lumine2-EN-MLX-5bit
- Modelo base: https://huggingface.co/LumineResearch/Lumine2-EN
- Build 6bit: https://huggingface.co/VisualInference/Lumine2-EN-MLX-6bit
- Repositorio GitHub de Lumine2: https://github.com/LumineResearch/Lumine2
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Licencia del modelo base: https://huggingface.co/LumineResearch/Lumine2-EN/blob/main/README.md#license
