# Praha-Labs/Qwen3.5-9B-TikZ-Q4mix-SFT

## Resumen

Qwen3.5-9B-TikZ-Q4mix-SFT es un modelo denso de 9.653 millones de parametros desarrollado por Praha-Labs mediante ajuste fino supervisado (SFT) sobre Qwen/Qwen3.5-9B. Su proposito es la generacion de codigo TikZ (el lenguaje de dibujo vectorial integrado en LaTeX) a partir de descripciones en lenguaje natural, orientado a la produccion de figuras cientificas y diagramas tecnicos compilables.

La contribucion principal del modelo no reside en una arquitectura novedosa, sino en la estrategia de destilacion de datos: en lugar de entrenar sobre el corpus original DaTikZ (codigo escrito por humanos), el autor regenero las instrucciones con un modelo mayor, Qwen4-35B-A3B, aplicando un bucle de reparacion de errores de compilacion con pdflatex. Con la misma receta y el mismo modelo base, esta sustitucion elevo la puntuacion media de tres jueces VLM de 0,518 a 0,789.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors, con un repositorio de 19,3 GB, y esta pensado como punto de partida del modelo posterior Qwen3.5-9B-TikZ-Q4mix-GDPO. Es relevante para equipos que necesitan automatizar la generacion de diagramas LaTeX con calidad de compilacion alta sin depender de modelos de 35B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el nombre "Q4mix" hace referencia a la mezcla de datos Q4, no a una cuantizacion de 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de aproximadamente 9,65B parametros. El ajuste se realizo con LoRA de rango 64, posteriormente fusionado en los pesos finales, con tasa de aprendizaje 1e-4, una sola epoca y un total de 440.000 ejemplos. La model card referencia la clase `AutoModelForImageTextToText` de Transformers para la carga, lo que sugiere que el modelo base conserva el procesador multimodal de la familia Qwen3.5, aunque el entrenamiento y el uso descritos se centran exclusivamente en generacion de texto a codigo.

El conjunto de datos combina dos fuentes: 340.000 ejemplos derivados de las instrucciones DaTikZ-V4, cuyo codigo TikZ fue regenerado por Qwen4-35B-A3B (sin ajuste fino, con modo thinking desactivado) bajo un system prompt de buenas practicas, una correccion mecanica de preambulo y hasta tres rondas de reparacion de errores de compilacion pdflatex, publicados como `Praha-Labs/tikz-qwen4-datikz-422k`; y 100.000 prompts sinteticos de diagramas de proposito general con codigo de Qwen4, publicados como `Praha-Labs/tikz-qwen4-synth-100k`. No se menciona uso de RLHF ni DPO en esta version; el refinamiento por preferencias se reserva para el modelo GDPO posterior. La innovacion tecnica destacable es el filtrado por compilacion real y la destilacion desde un modelo mayor como mecanismo para superar la calidad del corpus humano original.

## Capacidades

- Generacion de codigo TikZ completo y compilable a partir de descripciones en lenguaje natural, incluyendo documento LaTeX autonomo con preambulo.
- Generacion de codigo LaTeX asociado a las figuras.
- Razonamiento geometrico y de layout para diagramas cientificos: triangulos etiquetados, ejes, nodos, flechas y estructuras de datos.
- Reparacion implicita de errores de compilacion, aprendida de las rondas de pdflatex aplicadas durante la generacion de datos.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Modo thinking desactivable; el uso recomendado es con thinking desactivado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion automatica de figuras en articulos cientificos: dado un parrafo que describe una figura, el modelo emite un documento LaTeX standalone con TikZ que se compila directamente con pdflatex, lo que reduce el trabajo manual de dibujo en flujos de escritura academica.
- Documentacion tecnica y manuales: conversion de descripciones de arquitecturas, diagramas de flujo o esquemas de red en codigo TikZ versionable junto al resto de fuentes LaTeX del repositorio.
- Pipelines de publicacion con integracion continua: el codigo generado se puede compilar en un paso de CI y validar con el mismo criterio de puerta anti-trampas descrito en la model card (deteccion de texto superpuesto, lineas sobre texto, texto oculto o cajas sobre datos).
- Material docente y libros de texto: generacion de diagramas geometricos y matematicos etiquetados, como triangulos con lados y angulos rotulados, a partir de enunciados en lenguaje natural.
- Asistente integrado en editores LaTeX: sugiere y reescribe bloques TikZ dentro de un documento existente, con el system prompt de experto en LaTeX y TikZ que recomienda el autor.
- Generacion de diagramas de proposito general: los 100.000 prompts sinteticos de diagramas amplian la cobertura mas alla de los estilos DaTikZ, lo que permite usarlo en esquemas de procesos, organigramas y diagramas de bloques.
- Base para refinamiento posterior: sirve como punto de partida documentado para el modelo GDPO de la misma familia, util para equipos que quieran reproducir o extender la receta.

## Benchmarks y rendimiento

Evaluacion sobre 150 prompts retenidos (100 estilo DaTikZ y 50 de lenguaje natural general), con 3 semillas, 450 respuestas por modelo, temperatura 0,7, top_p 0,8 y top_k 20. Cada respuesta se compila con pdflatex y pasa por una puerta anti-trampas determinista; las fallidas puntuan 0. La columna 3-Family es la media de tres jueces VLM de familias distintas.

| Modelo | Compila | Puerta superada | Bucles | Solapamiento | Gemma-4-26B | Qwen3.8-27B (retenido) | Inkling-2-Mini (retenido) | 3-Family |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Campeon MoE 35B (Qwen3.6-35B-A3B GDPO v3) | 93,3% | 91,3% | 0,9% | 35,3% | 0,698 | 0,779 | 0,749 | 0,742 |
| Qwen4-35B-A3B + bucle de reparacion (generador de datos) | 93,8% | 93,1% | 0,7% | 41,1% | 0,757 | 0,807 | 0,794 | 0,786 |
| Qwen3.5-9B SFT sobre DaTikZ original | 81,1% | 75,8% | 8,4% | 42,6% | 0,468 | 0,538 | 0,549 | 0,518 |
| Qwen3.5-9B SFT sobre datos Qwen4 (Q4-mix SFT) | 94,7% | 94,4% | 1,6% | 42,1% | 0,761 | 0,815 | 0,793 | 0,789 |

Por subconjuntos, el modelo obtiene 0,903 en los 50 prompts generales y 0,733 en los 100 prompts estilo DaTikZ. Destaca que supera en la metrica 3-Family al campeon MoE de 35B (0,789 frente a 0,742) y se queda a tres milesimas del propio generador de datos de 35B (0,786), con un modelo denso de 9B. La tasa de compilacion (94,7%) es la mas alta de la tabla.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 19,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda un minimo de 24 GB.
- Cuantizacion a 8 bits: alrededor de 10-11 GB de pesos, viable en GPUs de 16-24 GB.
- Cuantizacion a 4 bits: alrededor de 5-6 GB de pesos, viable en GPUs de consumo de 8 GB en adelante con llama.cpp u Ollama, aunque la cuantizacion no esta documentada por el autor.
- GPUs recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para BF16; RTX 3090/4090 o A10G para 8 bits; RTX 3060 12 GB o superiores para 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en BF16 (24 GB) y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: vLLM (`vllm serve Praha-Labs/Qwen3.5-9B-TikZ-Q4mix-SFT`), Transformers con `AutoModelForImageTextToText` y `device_map="auto"`. Soporte en llama.cpp, Ollama o TGI: no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles. La generacion recomendada usa `max_new_tokens=4096`, lo que implica salidas largas y coste de decodificacion proporcional.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | 3-Family | Compila | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen3.5-9B-TikZ-Q4mix-SFT | 9,65B | Denso | 0,789 | 94,7% | Apache 2.0 | Hugging Face |
| Qwen3.5-9B SFT sobre DaTikZ original | 9,65B | Denso | 0,518 | 81,1% | Apache 2.0 (base) | Hugging Face |
| Qwen3.6-35B-A3B GDPO v3 (campeon MoE) | 35B totales (MoE) | MoE | 0,742 | 93,3% | no disponible | no disponible |
| Qwen4-35B-A3B + bucle de reparacion | 35B totales (MoE) | MoE | 0,786 | 93,8% | no disponible | no disponible |

La comparativa se limita a los modelos evaluados en la propia model card. Frente al mismo modelo base entrenado con datos humanos, la mejora es de 0,271 puntos en 3-Family y de 13,6 puntos porcentuales en tasa de compilacion. Frente a los modelos MoE de 35B, iguala o supera la calidad media con un tercio de los parametros, aunque con mayor tasa de solapamiento grafico (42,1% frente a 35,3% del campeon MoE).

## Limitaciones y advertencias

- El modelo esta especializado en TikZ y LaTeX; su utilidad fuera de la generacion de figuras no esta evaluada y probablemente sea limitada respecto al modelo base.
- Tasa de solapamiento grafico elevada (42,1% de las figuras que pasan la puerta presentan texto superpuesto, lineas sobre texto, texto oculto o cajas sobre datos), superior a la del campeon MoE de 35B; en produccion conviene aplicar una validacion visual o la misma puerta anti-trampas.
- Tasa de bucles del 1,6%, superior a la de los modelos de 35B (0,7-0,9%); puede requerir deteccion de repeticiones en la salida.
- Rendimiento inferior en el subconjunto estilo DaTikZ (0,733) que en prompts generales (0,903), lo que sugiere menor fidelidad a convenciones del corpus original.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion en la geometria de la figura: el codigo puede compilar pero representar una estructura distinta a la descrita; la compilacion correcta no garantiza correccion semantica.
- Idiomas soportados: no disponibles; el entrenamiento descrito esta en ingles.
- Longitud de contexto: no disponible.
- Licencia Apache 2.0, permisiva para uso comercial, pero el autor no ofrece garantias sobre el codigo generado ni sobre la originalidad de los datos sinteticos derivados de Qwen4.
- Modelo con cero descargas y cero likes en el momento de la consulta; sin validacion independiente por parte de la comunidad.
- El uso recomendado exige thinking desactivado y un system prompt concreto; desviarse de esa configuracion puede degradar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Praha-Labs/Qwen3.5-9B-TikZ-Q4mix-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo posterior con GDPO: https://huggingface.co/Praha-Labs/Qwen3.5-9B-TikZ-Q4mix-GDPO
- Dataset de instrucciones DaTikZ regeneradas: https://huggingface.co/datasets/Praha-Labs/tikz-qwen4-datikz-422k
- Dataset de diagramas sinteticos: https://huggingface.co/datasets/Praha-Labs/tikz-qwen4-synth-100k
