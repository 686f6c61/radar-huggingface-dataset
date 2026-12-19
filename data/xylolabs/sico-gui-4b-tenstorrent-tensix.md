# Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix

## Resumen

Sico-GUI-4B-Tenstorrent-Tensix es una versión cuantizada en formato block-floating-point (BFP4 y BFP8) del modelo multimodal microsoft/Sico-GUI-4B, preparada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (Blackhole). El modelo original es un agente GUI para Android desarrollado por Microsoft Sico, con 4.000 millones de parámetros, arquitectura decoder-only multimodal (imagen + texto → texto) y una ventana de contexto de 262.144 tokens, derivado de Qwen3.5-4B mediante siete rondas de co-evolución datos-modelo.

Este repositorio no contiene un modelo nuevo, sino pesos cuantizados específicamente para el hardware Tensix: la cuantización cubre tanto el codificador de visión como el modelo de lenguaje, mientras que embeddings, normalizaciones, convoluciones y la cabeza de salida permanecen en BF16. Es relevante porque permite desplegar un agente GUI de 4B en Blackhole con rendimiento medido (hasta 173,83 tok/s sostenidos en configuración de 4 chips con BFP4) y una paridad codiciosa casi total frente a la referencia en CPU.

La ficha describe tanto el modelo base (capacidades, casos de uso, limitaciones) como los artefactos y benchmarks propios de esta cuantización para Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal decoder-only (imagen + texto → texto), basada en Qwen3.5-4B |
| Parametros totales | 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BFP4 y BFP8 (block-floating-point para Tensix); embeddings, normas, convoluciones y cabeza de salida en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp8/`); repo de 18,2 GB |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-4B es un modelo de lenguaje multimodal decoder-only fine-tuneado a partir de Qwen3.5-4B. Su entrada combina la tarea del usuario en texto, la captura de pantalla actual y resúmenes de pasos previos; su salida es un bloque de razonamiento y resumen de paso seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML (tap, type, scroll, navigate, answer). El entrenamiento del modelo original se realizó entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,4 días repartidos en siete rondas de co-evolución datos-modelo, un bucle cerrado en el que las interacciones del modelo generan nuevos datos de entrenamiento que refinan la siguiente iteración.

La contribución de Xylolabs en este repositorio es la cuantización block-floating-point para Tensix: 248 matrices del modelo de lenguaje y 98 del codificador de visión se convierten a BFP4 o BFP8. En BFP4 la PCC mínima de salida es 0,991458 (lenguaje) y 0,989297 (visión), con error L2 relativo medio de 0,11357 y 0,11648 respectivamente; en BFP8 la PCC mínima sube a 0,999963 y 0,999953, con error L2 relativo medio de 0,00759 y 0,00772. No se especifican detalles sobre RLHF, DPO ni composición del dataset de entrenamiento en la información disponible.

## Capacidades

- Control de interfaces gráficas de Android mediante capturas de pantalla: emite acciones estructuradas (tap, type, scroll, navigate, answer) en formato JSON etiquetado en XML.
- Razonamiento explícito por pasos: genera un bloque de razonamiento y un resumen de paso antes de cada acción.
- Comprensión de imagen y texto combinados (pipeline image-text-to-text).
- Soporte de tool calling mediante el bloque de llamada a herramienta con acción JSON.
- Ejecución de tareas de múltiples pasos de forma autónoma (agente multi-step) con memoria resumida de pasos anteriores.
- Ventana de contexto de 262.144 tokens, adecuada para historiales largos de interacción.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ejecución en hardware Tenstorrent Blackhole mediante `tensix-runner` y `tensix-kernels`.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo recibe la captura de pantalla actual y la tarea y emite las acciones necesarias para recorrer flujos de la aplicación, lo que permite generar pruebas end-to-end sin scripts manuales.
- Asistentes de accesibilidad para dispositivos móviles: el agente interpreta la pantalla y ejecuta acciones en nombre del usuario (por ejemplo, navegar ajustes o rellenar formularios) a partir de instrucciones en lenguaje natural.
- Automatización de tareas repetitivas en el móvil: aprovecha la ventana de 262.144 tokens para mantener el historial completo de pasos y ejecutar secuencias largas con resúmenes intermedios.
- Evaluación y validación de agentes GUI: el bloque de razonamiento y la acción JSON estructurada facilitan la inspección y el análisis de fallos en pipelines de evaluación.
- Despliegue en entornos con aceleradores Tenstorrent: las carpetas `bfp4/` y `bfp8/` permiten ejecutar el agente en Blackhole (TT-QuietBox 2) con `tensix-runner`, útil cuando no se dispone de GPU NVIDIA.
- Investigación en co-evolución datos-modelo: el modelo sirve como punto de partida para experimentos de generación de datos de interacción y refinamiento iterativo en el dominio GUI.
- Prototipado de agentes multimodales de bajo coste: con 4B parámetros y licencia MIT, es viable integrarlo en proyectos propios o comerciales.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación de texto trazada, MTP desactivado, `max_seq=4224`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energía (J/tok) | Paridad vs ref. CPU |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp4/` | 1 | 3.790,49 | 89,78 | 86,37 | 98,97 | 64,9 | 0,655 | 32/32 greedy (PCC mín. 0,999990) |
| `bfp4/` | 2 | 5.397,77 | 118,65 | 115,71 | 131,47 | 118,0 | 0,897 | 32/32 greedy (PCC mín. 0,999988) |
| `bfp4/` | 4 | 5.192,60 | 159,25 | 155,78 | 173,83 | 205,9 | 1,184 | 31+1/32 greedy (PCC mín. 0,999983) |
| `bfp8/` | 1 | 2.969,15 | 49,71 | 48,81 | 51,47 | 60,2 | 1,169 | 32/32 greedy (PCC mín. 0,999986) |
| `bfp8/` | 2 | 4.869,56 | 76,34 | 72,25 | 80,69 | 119,1 | 1,477 | 32/32 greedy (PCC mín. 0,999986) |
| `bfp8/` | 4 | 4.996,87 | 111,17 | 109,62 | 123,43 | 220,0 | 1,782 | 32/32 greedy (PCC mín. 0,999987) |

No se han publicado resultados de benchmarks de tareas (tipo MMLU, HumanEval o GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: no disponible (los artefactos están orientados a Tenstorrent Tensix, no a GPU NVIDIA/AMD).
- Hardware objetivo: Tenstorrent Blackhole `p300c` (TT-QuietBox 2), en configuraciones de 1, 2 o 4 chips con `FABRIC_1D_RING`.
- Consumo medido: 60,2–64,9 W con 1 chip, 118,0–119,1 W con 2 chips y 205,9–220,0 W con 4 chips.
- Eficiencia energética: 0,655 J/tok (BFP4, 1 chip) hasta 1,782 J/tok (BFP8, 4 chips).
- Despliegue: `tensix-runner` con `tensix-kernels`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Throughput sostenido (tg512): 51,47 tok/s (BFP8, 1 chip) hasta 173,83 tok/s (BFP4, 4 chips).
- No se indica si el modelo cabe en GPU de consumo; el repositorio de 18,2 GB sugiere que no está pensado para ese escenario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Sico-GUI-4B-Tenstorrent-Tensix (este) | 4B | 262.144 | MIT | Hugging Face, pesos BFP4/BFP8 | Cuantización para Tensix; rendimiento medido en Blackhole |
| microsoft/Sico-GUI-4B | 4B | 262.144 | MIT | Hugging Face | Modelo base sin cuantizar para Tensix |
| microsoft/Sico-GUI-2B | 2B | No disponible | MIT | Hugging Face | Misma familia, menor tamaño |
| microsoft/Sico-GUI-9B | 9B | No disponible | MIT | Hugging Face | Misma familia, mayor tamaño |

No se dispone de datos comparativos de rendimiento en tareas frente a estas alternativas.

## Limitaciones y advertencias

- El modelo está especializado en agentes GUI para Android; su uso fuera de ese dominio no está validado.
- La cuantización BFP4 introduce un error L2 relativo medio de aproximadamente 0,11 en lenguaje y visión, con PCC mínima de salida cercana a 0,99; en BFP8 el error baja a menos de 0,008.
- En BFP4 con 4 chips la paridad codiciosa es de 31+1/32 frente a la referencia en CPU, es decir, una divergencia en la generación.
- Los benchmarks publicados son de rendimiento de inferencia (tok/s, potencia, energía) y de fidelidad de cuantización, no de calidad en tareas GUI.
- No se especifican sesgos conocidos, idiomas soportados ni riesgos de alucinación en la información disponible.
- La licencia MIT permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Los pesos están pensados para hardware Tensix; no se garantiza su funcionamiento en otros backends.
- La model card indica que el contenido de la misma es material de referencia y no instrucciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Modelo Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Colección Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
