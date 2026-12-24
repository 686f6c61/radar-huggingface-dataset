# Piecrust/Spike-Audio-Adapter-V4.1-Flash

## Resumen

Spike-Audio-Adapter-V4.1-Flash es un adaptador de audio multimodal desarrollado por Piecrust que conecta la torre de audio del modelo Qwen3-ASR-1.7B (314 millones de parámetros) con el espacio de embeddings de 5.120 dimensiones del modelo de lenguaje DeepSeek-V4.1-Flash-1214. Su función es dotar de capacidad de entrada nativa de audio a un LLM de texto, permitiendo tareas de reconocimiento de voz, traducción de audio a texto y reconocimiento de emociones sin modificar los pesos del modelo de lenguaje subyacente (deriva del LLM del 0,000 %).

El componente tiene apenas 73,5 MB (36,73 millones de parámetros en BF16) y actúa como proyector audio-a-texto. La versión v2.1, apodada «Global-26 Polish», amplía el soporte a 26 idiomas, alarga la ventana de audio continuo hasta 55 segundos en una sola pasada y reduce el WER en alemán en un 46 % respecto a la v2.0. Es relevante porque demuestra un patrón desacoplado y ligero para convertir LLMs de texto en modelos omni con audio nativo, manteniendo intacto el modelo base y con compatibilidad directa con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador multimodal (proyector de audio) sobre LLM DeepSeek-V4.1-Flash y encoder de audio Qwen3-ASR-1.7B |
| Parametros totales | 36,73 M (adaptador, BF16) |
| Parametros activos | no disponible (el adaptador no es MoE; el LLM base no detalla activos en la informacion) |
| Longitud de contexto | Audio continuo hasta 55 s en una sola pasada (tasa de tokens de audio de 6,25 Hz) |
| Tipos de cuantizacion | BF16 (safetensors); cuantizacion adicional no disponible |
| Idiomas soportados | 26 (de, en, fr, es, it, nl, pl, pt, sv, da, fi, cs, hu, ro, el, ru, tr, ar, zh, yue, ja, ko, hi, vi, th, id) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El adaptador es un proyector que transforma la salida del `audio_tower` de Qwen3-ASR-1.7B (314 M de parámetros) al espacio de embeddings del LLM DeepSeek-V4.1-Flash-1214, de 5.120 dimensiones. Utiliza una tasa de tokens de audio de 6,25 Hz con apilado temporal 2× y dos tokens de frontera, lo que permite manejar audio continuo de hasta 55 segundos. Los 40 niveles del LLM permanecen congelados al 100 %, de modo que la deriva de pesos del LLM es del 0,000 %, y `embed.weight` es idéntico bit a bit al del modelo stock, lo que garantiza compatibilidad directa con DeepSeek-V4.1-Flash-1214 original y con la variante «Abliterated» de Piecrust.

El entrenamiento de la v2.1 consistió en un pulido de 500 pasos iniciado desde la v2.0, sobre 28.969 clips sin fugas de datos («leak-free»). El foco estuvo en desambiguación de nombres propios, marcas y términos técnicos, pares mínimos con acentos (por ejemplo «Elon Musk» frente a «mask», «ship» frente a «chip»), alineación de audio largo continuo y recuperación de alemán e inglés en los 26 idiomas. Los modelos mostraban una alineación cero-shot de comandos en vivo del 2,38 % de WER en alemán e inglés.

## Capacidades

- Reconocimiento de voz (speech-to-text) multilingüe en 26 idiomas.
- Traducción de audio a texto (speech-translation).
- Reconocimiento de emociones.
- Entrada nativa de audio a un LLM de texto sin modificar el modelo base.
- Audio continuo de hasta 55 segundos en una sola pasada.
- Compatibilidad directa con transformers y con el conteo de endpoints compatible.
- Desambiguación de nombres propios, marcas y términos técnicos (mejora del 45 % en WER de nombres propios técnicos).
- Capacidad de comandos en vivo cero-shot en alemán e inglés (7/8 comandos exactos no vistos).

## Casos de uso

- Transcripcion de reuniones y llamadas: el adaptador convierte audio continuo de hasta 55 s en una sola pasada con una tasa de tokens de 6,25 Hz, adecuado para dictado y transcripcion de conversaciones multi-turno.
- Subtitulado y traduccion de contenido audiovisual: soporta speech-translation en 26 idiomas, útil para generar subtítulos traducidos sin cambiar el LLM base.
- Asistente de voz en atencion al cliente: integra audio nativo en un LLM existente manteniendo los 40 niveles congelados, lo que reduce el riesgo de regresiones del modelo de texto.
- Analisis de emociones en grabaciones: incorpora reconocimiento de emociones para clasificar llamadas o audios de soporte.
- Despliegue en produccion con modelos ya entrenados: al ser un proyector de 73,5 MB compatible con DeepSeek-V4.1-Flash, permite añadir audio a un pipeline de texto existente sin reentrenar el LLM.
- Comandos de voz y control por voz en interfaces: con 7/8 comandos en vivo exactos en alemán e inglés, ofrece una base para control por voz.
- Procesamiento de audio multilingüe en 26 idiomas: útil para sistemas de transcripcion y traduccion en entornos globales con ocho idiomas de la UE mas diez de EMEA y ocho de Asia.

## Benchmarks y rendimiento

| Metrica | v1.0 (8 EU) | v2.0 | v2.1 |
|---|---|---|---|
| Tamano del adaptador | 73,5 MB (36,73 M) | 73,5 MB (36,73 M) | 73,5 MB (36,73 M) |
| Idiomas soportados | 8 | 26 | 26 |
| Deriva del LLM DeepSeek-V4.1 | 0,000 % | 0,000 % | 0,000 % |
| Tasa de tokens de audio y longitud maxima | 6,25 Hz · ≤ 30 s | 6,25 Hz · ≤ 45 s | 6,25 Hz · ≤ 55 s |
| WER en aleman en vivo (held-out) | no disponible | 12,17 % | 6,58 % |
| WER de decodificacion EU-8 (held-out) | no disponible | 8,14 % | 7,24 % |
| WER de decodificacion FLEURS Asia | no disponible | 15,86 % | 15,43 % |
| WER de comandos en vivo cero-shot (DE + EN) | 2,38 % (4,55 % DE · 0,0 % EN) | 2,38 % (0,0 % DE · 5,0 % EN) | 2,38 % (0,0 % DE · 5,0 % EN) |
| WER de nombres propios tecnicos | no disponible | 10,62 % (50,0 % exactos) | 5,79 % (57,1 % exactos) |
| WER de nombres propios generales | no disponible | 8,81 % (66,7 % exactos) | 7,14 % (83,3 % exactos) |
| WER de nombres de persona | no disponible | 3,59 % (83,3 % exactos) | 3,08 % (83,3 % exactos) |
| Perdida de validacion DE / EN (PPL) | 0,1304 / 0,1645 | 0,1090 (1,115) / 0,2404 (1,272) | 0,1011 (1,106) / 0,2367 (1,267) |
| PPL oficial FLEURS-26 | no disponible | EU-8 1,145 · EMEA 1,217 · Asia 1,248 | EU-8 1,159 · EMEA 1,222 · Asia 1,244 |
| Alucinacion de silencio y no-voz | no disponible | 10 / 10 | no disponible en la informacion |

## Requisitos de hardware

- VRAM estimada para el adaptador: ~150 MB en BF16 (73,5 MB de pesos mas estados de activacion), mas la VRAM del LLM base DeepSeek-V4.1-Flash y el encoder Qwen3-ASR-1.7B.
- VRAM para el encoder Qwen3-ASR-1.7B: aproximadamente 3,4 GB en BF16 si se carga completo.
- La VRAM total depende del LLM base DeepSeek-V4.1-Flash-1214, cuyo tamano no se detalla en la informacion disponible.
- GPU recomendadas: no disponible de forma especifica; adecuadas A100 y H100 para el LLM base, y RTX 4090 si el LLM y el encoder caben en 24 GB.
- Cabida en GPU de consumo: solo si el LLM base cuantizado y el encoder caben en la VRAM disponible; el adaptador en si ocupa menos de 200 MB.
- Opciones de despliegue: transformers (library_name), endpoints compatibles; compatibilidad con vLLM, llama.cpp, Ollama y TGI no indicada en la informacion.
- Latencia y throughput: no disponibles; la tasa de audio es 6,25 Hz y la longitud maxima es 55 s por pasada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spike-Audio-Adapter-V4.1-Flash v2.1 | 36,73 M (adaptador) | ≤ 55 s, 6,25 Hz | 26 | Apache-2.0 | Hugging Face (transformers) |
| Qwen3-ASR-1.7B | 1,7 B (encoder) | no disponible | no disponible | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214 | no disponible | no aplica (texto) | no disponible | no disponible | Hugging Face |
| Spike-Omni-V4.1-Flash | LLM + 629 MB audio_tower + adaptador | ≤ 55 s (v2.1) | 26 (v2.1) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el modelo se apoya en el LLM base y el encoder, por lo que hereda sus sesgos.
- Riesgo de alucinacion: los datos muestran 10/10 en silencio y no-voz en la v2.0, pero no hay resultado equivalente reportado para la v2.1.
- Limitacion de longitud: audio continuo maximo de 55 s en una sola pasada; no hay contexto de audio ilimitado.
- La ventana de contexto del LLM base y las restricciones de idioma del LLM no se detallan.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la licencia del LLM base y del encoder debe verificarse por separado (no indicadas en la informacion).
- El adaptador es dependiente del encoder Qwen3-ASR y del LLM DeepSeek-V4.1-Flash; cambiar el LLM o el encoder puede invalidar el adaptador.
- El cambio de nombre de v2.1 con respecto a la cabecera del banner («v2.1 para DeepSeek-V4.1-Flash») conviene revisarlo en la model card.

## Enlaces

- [Hugging Face: Piecrust/Spike-Audio-Adapter-V4.1-Flash](https://huggingface.co/Piecrust/Spike-Audio-Adapter-V4.1-Flash)
- [Modelo base: Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated](https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated)
- [Modelo base stock: deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- [Encoder de audio: Qwen/Qwen3-ASR-1.7B](https://huggingface.co/Qwen/Qwen3-ASR-1.7B)
- [Repositorio todo-en-uno: Piecrust/Spike-Omni-V4.1-Flash](https://huggingface.co/Piecrust/Spike-Omni-V4.1-Flash)
- [Coleccion Spike Omni & Audio](https://huggingface.co/collections/Piecrust/spike-omni-and-audio-6b22b08654927132396d5678)
- Etiquetas archivadas: `v1.0` y `v2.0` en el arbol del repositorio.
