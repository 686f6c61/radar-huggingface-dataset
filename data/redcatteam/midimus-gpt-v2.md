# RedCatTeam/MidiMus-GPT-v2

## Resumen

MidiMus-GPT v2 es un modelo generativo de música simbólica desarrollado por RedCatTeam que convierte descripciones textuales en archivos MIDI. Se trata de un Transformer decoder-only de 11,5 millones de parámetros (arquitectura de 6 capas, dimensión 384 y 6 cabezas de atención), una cifra muy reducida en comparación con los modelos de generación musical de gran escala, lo que permite su ejecución en CPU y su entrenamiento completo en 23 minutos sobre una única GPU RTX 5070 Ti.

La versión v2 amplía el entrenamiento respecto a v1 incorporando el corpus MidiMus-XL (197.944 piezas) junto con extractos reales de MidiCaps (81.175 melodías con bajo), lo que eleva la longitud media de las melodías generadas de 4 a 48 notas y duplica la ventana de contexto de 640 a 1.024 tokens. El modelo produce únicamente dos pistas (melodía y bajo), sin acordes ni percusión, y admite tanto plantillas estructuradas de MidiMus como descripciones libres al estilo de MidiCaps.

Es relevante ahora porque demuestra que un modelo de 11,5M de parámetros puede superar a Text2midi (250M parámetros, AAAI 2025) en el benchmark MidiEval-V1 (32,43 frente a 24,73 en `n_accuracy`) con una fracción del coste computacional, y publica de forma transparente sus métricas, limitaciones y posibles repeticiones de material de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 6 capas, d=384, 6 cabezas de atención |
| Parametros totales | 11.525.376 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (prompts en inglés; vocabulario de 982 palabras) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Representación por nota: time shift, track (melodía/bajo), pitch y duración.

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only con la misma arquitectura que v1: 6 capas, dimensión de modelo 384 y 6 cabezas de atención. Cada evento musical se tokeniza como una secuencia de cuatro campos por nota (desplazamiento temporal, pista de melodía o bajo, altura y duración), y el vocabulario completo contiene 982 palabras léxicas más tokens especiales; las palabras desconocidas se mapean a `unk`.

El entrenamiento emplea dos fuentes. MidiMus-XL aporta 197.944 piezas por época. MidiCaps aporta 35.000 extractos de melodía y bajo por época (sobre un total de 81.175 preparados), lo que representa alrededor del 15 % de los ejemplos y el 30 % de los tokens. De los 151.547 archivos de MidiCaps fuera del conjunto de test, 82.675 pasaron los filtros (melodía compatible con la tonalidad descrita en al menos el 90 % de notas, sin duplicados y con melodía utilizable), con cortes de 8, 16 o 32 compases. La receta es de 10 épocas con AdamW, learning rate 1e-3 con warm-up y decaimiento coseno, lotes de 56.000 tokens en bf16. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de música simbólica en formato MIDI (texto a MIDI) con pistas de melodía y bajo.
- Control explícito de tonalidad y escala mediante el prompt; la métrica in-key alcanza el 98,9 % en MidiEval-V1.
- Control del número de notas en prompts con plantilla MidiMus de entre 16 y 32 notas: cumplimiento exacto del 97 % en 400 prompts de prueba.
- Interpretación de descripciones libres al estilo MidiCaps (mood, género, instrumento, BPM, compás).
- Tempo y compás se extraen del prompt, pero el modelo no genera cambios de tempo ni eventos que no sean notas; el instrumento de melodía y el tempo los aplica el script `generate.py`.
- Generación determinista opcional mediante `seed`.
- No soporta tool calling, ni visión, ni audio, ni modo de razonamiento.

## Casos de uso

- Generación de pistas de melodía y bajo como borrador inicial en producción musical: el modelo produce un MIDI editable con tonalidad, escala, BPM y compás controlados por el prompt, útil como punto de partida para compositores.
- Banda sonora procedural para videojuegos o aplicaciones interactivas: al ejecutarse en CPU y requerir 11,5M de parámetros, puede embeberse en el cliente o en el servidor para generar fragmentos musicales bajo demanda a partir de descripciones de mood e instrumento.
- Entorno educativo de teoría musical: el control del número de notas (hasta 32, con 97 % de exactitud en plantilla MidiMus) permite pedir ejercicios arpegiados, progresiones I–vi–IV–V o melodías acotadas y comprobar la tonalidad resultante.
- Aumentación de datos para entrenamiento musical: la generación rápida en CPU permite crear miles de pares texto-MIDI para preentrenar o evaluar otros modelos de generación.
- Prototipado de pipelines text-to-audio: cuando solo se necesita una pista simbólica ligera como entrada a un sintetizador o sampler posterior, el modelo evita el coste de un generador de audio neuronal.
- Evaluación y benchmarking de música simbólica: la publicación de MidiEval-V1 y del script de generación facilita reproducir la métrica `n_accuracy` y comparar nuevos modelos con Text2midi y con la línea base aleatoria en condiciones controladas.
- Escritura de bajos complementarios: la pista de bajo se genera junto con la melodía, lo que sirve para construir líneas de bajo sobre un estilo o instrumento descrito en el prompt.

## Benchmarks y rendimiento

Evaluación completa sobre MidiEval-V1 (500 piezas, una generación por caption, temperatura 1.0):

| Modelo | Params | n_accuracy | In key | Skyline notes |
|---|---|---|---|---|
| MidiMus-GPT v2 (este modelo) | 11,5M | 32,43 | 98,9 % | 53,7 |
| Misma receta, solo MidiMus-XL | 11,2M | 32,52 | 99,9 % | 29,2 |
| Text2midi (AAAI 2025) | 250M | 24,73 | 55,4 % | 94,0 |
| MidiMus-GPT v1 | 11M | 22,87 | 99,6 % | 11,3 |
| Notas aleatorias | – | 29,32 | 53,6 % | 110,5 |
| Notas aleatorias en la tonalidad correcta | – | 48,47 | 100 % | 110,5 |

La ventaja sobre Text2midi es de +7,70 puntos (IC 95 % [6,55, 8,84]) y sobre notas aleatorias de +3,11 ([2,15, 4,06]). Incorporar MidiCaps no mejoró la puntuación (−0,09, IC [−0,94, 0,77]), pero aumentó la longitud de las piezas y permitió leer descripciones libres. La métrica `n_accuracy` compara contenido melódico de altura con una referencia y no mide calidad musical; además, MidiEval-V1 emplea el vocabulario MidiMus, lo que favorece a este modelo frente a Text2midi.

Cumplimiento del prompt en prompts apartados:

| Estilo de prompt | Notas en tonalidad | Notas pedidas / escritas | Número exacto de notas |
|---|---|---|---|
| Plantilla MidiMus, 16 a 32 notas (400 prompts) | – | 24 / 24 | 97 % |
| Descripción MidiCaps (358 prompts) | 97,5 % | 61 / 66 | 1 % |

## Requisitos de hardware

- Inferencia en CPU por defecto: el script de generación usa CPU, coherente con los 11,5M de parámetros.
- VRAM estimada en CPU: no aplica; en GPU el peso en fp16 ronda decenas de megabytes, por lo que cabe en cualquier GPU consumer.
- GPU de entrenamiento documentada: una RTX 5070 Ti, 23 minutos para las 10 épocas.
- Despliegue: el repositorio incluye `generate.py` (requiere torch, mido y safetensors) y descarga con `hf download`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | n_accuracy (MidiEval-V1) | In key | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MidiMus-GPT v2 | 11,5M | 1.024 tokens | 32,43 | 98,9 % | Apache-2.0 | Hugging Face, Space de demo |
| Text2midi | 250M | no disponible | 24,73 | 55,4 % | no disponible | publicación AAAI 2025 |
| MidiMus-GPT v1 | 11M | 640 tokens | 22,87 | 99,6 % | Apache-2.0 (según colección RedCatTeam) | Hugging Face |

Solo se comparan modelos presentes en los datos de evaluación del autor; no se dispone de información de otros generadores text-to-MIDI.

## Limitaciones y advertencias

- Solo melodía y bajo: no genera acordes, batería ni arreglos completos.
- No sigue de forma fiable peticiones de más de 32 notas; 9 de las 500 piezas de MidiEval alcanzaron el límite de contexto.
- El vocabulario tiene 982 palabras y las palabras desconocidas se ignoran (`unk`), lo que limita la expresividad de los prompts fuera de los estilos MidiMus y MidiCaps.
- Riesgo de memorización: 2 de 358 piezas generadas con prompts estilo MidiCaps contenían una secuencia de 25 notas presente en los extractos de entrenamiento; conviene revisar la salida antes de publicarla.
- Los datos de MidiCaps provienen de Lakh MIDI, que incluye versiones MIDI de canciones existentes cuyos autores pueden conservar derechos; la licencia Apache-2.0 de los pesos no extiende automáticamente esos derechos al contenido generado.
- Los prompts están en inglés; no hay cobertura multilingüe documentada.
- `n_accuracy` no mide calidad musical y el benchmark MidiEval-V1 favorece al modelo por compartir vocabulario con MidiMus.
- El número exacto de notas solo se cumple en prompts con plantilla MidiMus de 16 a 32 notas; en descripciones libres la exactitud cae al 1 %.
- El tempo, el compás y el instrumento de melodía se extraen del prompt mediante el script externo; el modelo no los produce por sí mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedCatTeam/MidiMus-GPT-v2
- Demo en Space: https://huggingface.co/spaces/RedCatTeam/MidiMus-GPT
- Dataset MidiEval-V1: https://huggingface.co/datasets/RedCatTeam/MidiEval-V1
- Modelo v1: https://huggingface.co/RedCatTeam/MidiMus-GPT
- Colección MidiMus: https://huggingface.co/collections/RedCatTeam/midimus-6b1513bf8661322c1844fefb
- Dataset MidiMus-XL: https://huggingface.co/datasets/RedCatTeam/MidiMus-XL
- Dataset MidiCaps: https://huggingface.co/datasets/amaai-lab/MidiCaps
- Lakh MIDI Dataset: https://colinraffel.com/projects/lmd/
- Artículo de referencia MidiCaps (arXiv): https://arxiv.org/abs/2406.02255
