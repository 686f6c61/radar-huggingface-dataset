# Willdev61/pianoscript-keyboards

## Resumen

Pianoscript-keyboards es una coleccion de checkpoints de ajuste fino (fine-tuning) del modelo de transcripcion de piano de alta resolucion de ByteDance (Kong et al., 2021), orientados especificamente a la transcripcion de las partes de teclado en grabaciones de banda, con especial enfasis en musica gospel y de adoracion. El autor, Willdev61, los desarrollo para PianoScript, una herramienta que convierte grabaciones de musicos en partituras de piano. El problema que resuelven es concreto: el modelo original fue entrenado solo con piano solista y, ante organos, pads o cuerdas mantenidas, detecta ataques inexistentes y genera rachas de notas repetidas, ademas de perder gran parte de la armonia.

La relevancia de esta ficha es limitada en el contexto de modelos de lenguaje: no se trata de un LLM ni de un modelo multimodal de proposito general, sino de un modelo de transcripcion musical automatica (AMT) de dominio muy especifico. Su interes radica en que documenta un caso de ajuste fino sobre una arquitectura existente para corregir un sesgo de dominio (piano solista frente a teclados en banda), con evaluaciones cuantitativas honestas y versionado incremental (v1 a v5) en apenas dos meses.

El repositorio ocupa 0,9 GB y contiene seis archivos de pesos en formato PyTorch (`.pth`). La version actual es v5, publicada el 2026-12-10, que anade un modelo auxiliar (`note_families_v1.pth`) para asignar cada nota detectada al teclado que la interpreta. La licencia es CC-BY-4.0 y el modelo se distribuye sin pipeline declarado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la del checkpoint original `Note_pedal` de Kong et al., 2021) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.pth` (PyTorch, dict con entradas `model` que contiene `note_model` y `pedal_model`) |

## Arquitectura y entrenamiento

Los checkpoints conservan la arquitectura y el formato de archivo del modelo original de transcripcion de piano de alta resolucion de ByteDance (Kong et al., 2021). No se detalla en la informacion disponible la composicion interna de esa arquitectura, aunque el modelo original combina una red convolucional con atencion para la deteccion de onsets, offsets y notas, junto con un modelo de pedal independiente. La entrada esperada son las pistas de teclado aisladas: PianoScript alimenta al modelo los stems `other` y `bass` de Demucs `htdemucs`, con voces y bateria ya eliminadas.

El entrenamiento es incremental por versiones. v3 se entreno con 1.500 canciones de banda generadas sinteticamente mas piano real, solo y dentro de banda. v4 parte del checkpoint original y anade 2.000 canciones generadas (19,6 horas), de las cuales cuatro de cada cinco incorporan una segunda parte de teclado (lead de sintetizador, seccion de metales o cuerdas), usando dos fuentes de sonido General MIDI adicionales en las ultimas 500. v5 parte de v4 y anade 600 canciones generadas (6 horas) con solos rapidos de sintetizador: rachas de 4 a 24 notas separadas entre 0,07 y 0,14 s que aterrizan sobre una nota de acorde mantenida, con un 62 % de notas seguidas a menos de 0,11 s. v5 usa una tasa de aprendizaje de 5e-5 y el checkpoint publicado corresponde al paso 800 de 2.400. El entrenamiento completo de v5 requirio dos horas en una unica GPU RTX 3060 Laptop. No se menciona RLHF ni DPO, por tratarse de un modelo de regresion/clasificacion de eventos musicales.

## Capacidades

- Transcripcion de audio musical a eventos de nota (onset, offset, pitch) y salida en formato MIDI.
- Transcripcion de partes de piano, organo, sintetizador, metales y cuerdas en grabaciones de banda.
- Deteccion de pedal (modelo `pedal_model` dentro del checkpoint).
- Modelo auxiliar `note_families_v1.pth` que asigna cada nota detectada por v4 o v5 al teclado que la interpreta (familia de instrumento).
- Manejo de pasajes rapidos de sintetizador (rachas de hasta 24 notas a 0,07-0,14 s de separacion) en v5.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No soporta vision, audio general ni capacidades multilingues mas alla de la musica.

## Casos de uso

- Generacion de partituras para musicos de gospel: PianoScript usa el modelo para convertir la grabacion de una banda en una partitura de piano, aprovechando que v5 mantiene la precision en piano real dentro de banda (0,77) y reduce notas repetidas en exceso (175 frente a 186 de v4).
- Separacion y transcripcion de partes de teclado en produccion musical: con los stems `other` y `bass` de Demucs como entrada, el modelo aísla la interpretacion de teclados y produce un MIDI editable para su reorquestacion.
- Analisis musicologico de grabaciones de adoracion: el modelo auxiliar de familias de notas permite estudiar que teclado (piano, organo, sintetizador, metales, cuerdas) toca cada nota, con una cobertura del 99 % en piano, organo, sintetizador y metales y del 50 % en cuerdas.
- Creacion de librerias MIDI de referencia para iglesias y coros: transcripcion masiva de grabaciones de culto para construir un archivo consultable de arreglos de teclado.
- Entrenamiento de modelos de transcripcion especificos de dominio: los checkpoints v1-v5 sirven como punto de partida documentado para ajustar el modelo de Kong et al. a otros generos con instrumentacion densa.
- Investigacion en AMT (automatic music transcription): el repositorio publica tablas de evaluacion por version con la misma metrica y codigo de puntuacion, lo que facilita la reproducibilidad de experimentos de ajuste fino.
- Herramienta de practica para teclistas: dado un solo de sintetizador real de 5 min 48 s, v5 encuentra el 65 % de las notas escritas (frente al 63 % de v4), util para transcribir solos y estudiarlos.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la evaluacion propia del autor. Una nota cuenta como acierto si su onset esta dentro de 50 ms; en el solo real de sintetizador, si se encuentra dentro de 0,6 s.

| Metrica | v4 | v5 (paso 800) | paso 1.600 | paso 2.400 |
|---|---:|---:|---:|---:|
| Canciones de banda sinteticas: precision | 0,78 | 0,78 | 0,77 | 0,78 |
| Notas de piano encontradas | 0,78 | 0,78 | 0,80 | 0,80 |
| Notas de organo encontradas | 0,48 | 0,47 | 0,54 | 0,52 |
| Notas de sintetizador encontradas | 0,86 | 0,88 | 0,92 | 0,92 |
| Notas de metales encontradas | 0,66 | 0,75 | 0,82 | 0,79 |
| Notas de cuerdas encontradas | 0,38 | 0,36 | 0,48 | 0,47 |
| Notas repetidas en exceso | 107 | 105 | 138 | 128 |
| Gospel real en banda: precision | 0,77 | 0,77 | 0,75 | 0,76 |
| Gospel real en banda: recall | 0,42 | 0,42 | 0,44 | 0,43 |
| Gospel real en banda: notas repetidas en exceso | 186 | 175 | 218 | 217 |
| Piano real en banda: F1 | 0,60 | 0,60 | 0,61 | 0,61 |
| Piano real en banda: notas repetidas en exceso | 209 | 199 | 240 | 224 |
| Solo real de sintetizador: notas escritas encontradas | 0,63 | 0,65 | 0,67 | 0,66 |

En resumen, v5 mejora las notas de metales (0,66 a 0,75) y ligeramente las de sintetizador (0,86 a 0,88), mantiene el piano en el nivel de v4 y reduce las notas repetidas en exceso. Los pasos posteriores (1.600 y 2.400) encuentran mas notas pero generan mas repeticiones en piano real, motivo por el que el autor publica el paso 800.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 0,9 GB, lo que sugiere un modelo pequeno que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor entreno v5 en una unica RTX 3060 Laptop, por lo que una GPU de ese rango es suficiente tanto para entrenamiento como para inferencia.
- Cabe en GPU de consumo: si, segun la evidencia del entrenamiento en RTX 3060 Laptop.
- Opciones de despliegue: el paquete `piano_transcription_inference` 0.0.6 (ejemplo con `device="cpu"`), que carga el checkpoint mediante `PianoTranscription`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pianoscript-keyboards v5 | No disponible | No aplica (audio) | F1 0,60 en piano real en banda; 0,65 en solo real de sintetizador | CC-BY-4.0 | Hugging Face |
| Modelo original de Kong et al. (2021) | No disponible | No aplica (audio) | Entrenado solo con piano solista; no evaluado en banda en la informacion disponible | No disponible en la informacion | Checkpoint `Note_pedal` referenciado |
| Alternativas AMT de proposito general | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye comparaciones con otros modelos de transcripcion mas alla del checkpoint original de ByteDance, por lo que la comparativa con alternativas de la misma categoria queda como no disponible.

## Limitaciones y advertencias

- El modelo espera las pistas de teclado aisladas; requiere un paso previo de separacion de fuentes (Demucs `htdemucs`, stems `other` + `bass`). Con la mezcla completa el rendimiento no esta documentado.
- Para piano solista el autor recomienda explicitamente usar el checkpoint original, no estos fine-tunes.
- El recall en gospel real dentro de banda es bajo (0,42), por lo que se pierden mas de la mitad de las notas reales en ese escenario.
- Persisten notas repetidas en exceso en piano real en banda (175 en v5), un artefacto heredado del modelo original ante sonidos mantenidos.
- La cobertura del modelo auxiliar de familias es del 50 % en cuerdas (12 de 24 notas), muy inferior al resto de familias.
- Los benchmarks son evaluaciones propias del autor con codigo de puntuacion propio; no hay validacion independiente publicada en la informacion disponible.
- El modelo no es un LLM: no procesa texto, no soporta agentes, tool calling ni capacidades multilingues, y no debe evaluarse con metricas tipo MMLU o HumanEval.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene verificar las condiciones del modelo base de ByteDance del que deriva.
- Riesgo de sobreajuste a los datos sinteticos generados (canciones de banda con fuentes General MIDI), que pueden no representar la variabilidad de grabaciones reales.

## Enlaces

- Hugging Face: https://huggingface.co/Willdev61/pianoscript-keyboards
- Repositorio de inferencia `piano_transcription_inference`: https://github.com/qiuqiangkong/piano_transcription_inference
- Modelo original de Kong et al. (2021), referencia citada en la model card: no disponible como enlace directo en la informacion proporcionada.
