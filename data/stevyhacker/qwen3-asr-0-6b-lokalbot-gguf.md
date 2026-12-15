# stevyhacker/Qwen3-ASR-0.6B-LokalBot-GGUF

## Resumen

Qwen3-ASR-0.6B-LokalBot-GGUF es un ajuste fino cuantizado en Q8_0 del modelo de reconocimiento automático de voz Qwen/Qwen3-ASR-0.6B, desarrollado por Stevan Bogosavljević para su proyecto LokalBot. El objetivo es mejorar la transcripción en serbio, croata y bosnio (sr/hr/bs), incluyendo code-switching con inglés y alemán, y dictado con sesgo de vocabulario, manteniendo el resto de idiomas sin degradación apreciable.

El modelo conserva el codificador de audio original congelado (el `mmproj` es bit a bit idéntico al de ggml-org) y solo ajusta el decodificador mediante LoRA de rango 32 en las 196 proyecciones lineales de sus 28 capas. El resultado se distribuye en dos ficheros GGUF Q8_0 que suman aproximadamente 1,02 GB, ejecutables con `llama-server` de llama.cpp.

Es relevante porque demuestra que un ajuste fino pequeño (20,2 M de parámetros entrenables) sobre un modelo ASR de 0,6 B puede reducir el WER en eslavo del sur en más de 20 puntos porcentuales, eliminar la deriva a alfabeto no latino y aumentar el rendimiento (RTFx) en un 33 %, todo con datos de entrenamiento 100 % de licencia abierta (CC0/CC-BY-4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con codificador de audio congelado y proyector multimodal (`mmproj`); ajuste fino LoRA en el decodificador |
| Parametros totales | 751.632.384 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (decodificador y `mmproj`) |
| Idiomas soportados | en, hr, sr, bs, de, fr, es, ru, ja, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3-ASR-0.6B-LokalBot-v1-Q8_0.gguf` + `mmproj-Qwen3-ASR-0.6B-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-ASR-0.6B, un sistema ASR compuesto por un codificador de audio y un decodificador Qwen3 de 28 capas. El ajuste fino aplica LoRA (r=32, alpha=64, dropout=0,05) sobre las 196 proyecciones lineales q/k/v/o/gate/up/down del decodificador, con 20,2 M de parámetros entrenables. El `audio_tower` permanece congelado, de modo que el proyector multimodal `mmproj-Qwen3-ASR-0.6B-Q8_0.gguf` (214.392.480 bytes, SHA-256 `41a342b5e4c514e968cb756de6cd1b7be39eff43c44c57a2ef5fc6522e36603d`) es bit a bit idéntico al de ggml-org.

Los datos de entrenamiento son 100 % de licencia abierta (CC0 / CC-BY-4.0): FLEURS (sr, hr, bs, en, de, fr, es, ru, ja, zh), VoxPopuli (hr, en), ParlaSpeech-RS (sr, CC-BY-4.0), AMI (ihm + sdm de entrenamiento), concatenaciones bilingües sintéticas y pares de silencio acústico / habla baja. Se declara explícitamente cero datos CC-BY-SA, cero audio privado de usuarios y cero solapamiento con los conjuntos de desarrollo, holdout ni AMI-400 de test.

## Capacidades

- Reconocimiento automático de voz (ASR) multilingüe en 10 idiomas: inglés, croata, serbio, bosnio, alemán, francés, español, ruso, japonés y chino.
- Transcripción en eslavo del sur (sr/hr/bs) con reducción drástica de la deriva a alfabeto no latino (de 33,6 % a 0,02 % en modo automático).
- Code-switching bilingüe (EN+SR, EN+DE) con WER de 20,72 % frente a 49,21 % del modelo base.
- Dictado con sesgo de vocabulario: recuerdo de vocabulario del 100 % y WER sesgado de 10,67 %.
- Manejo de silencio limpio: 100 % de clips de silencio sin ecos ni palabras alucinadas.
- Transcripción de reuniones en campo cercano (`ihm`) y campo lejano (`sdm`) con AMI.
- Ejecución mediante `llama.cpp` (`llama-server` con `/completion` y `--mmproj`), compatible con endpoints.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; es un modelo específico de ASR.

## Casos de uso

- Dictado en dispositivo para serbio, croata y bosnio: el modelo reduce el WER a ~30 % en holdout ciego y elimina la deriva a alfabeto no latino, lo que lo hace adecuado para aplicaciones de dictado local en portátil o móvil con 1,02 GB de descarga combinada.
- Transcripción de reuniones con micrófono cercano (`ihm`): con 10,72 % de WER en AMI-400 y 0/200 clips vacíos, sirve para generar actas automáticas en entornos de oficina.
- Transcripción de reuniones en campo lejano (`sdm`): 26,23 % de WER en AMI-400, útil para salas con micrófono de mesa o conferencia.
- Code-switching en contextos bilingües (EN+SR, EN+DE): 20,72 % de WER frente a 49,21 % del base, adecuado para hablantes que alternan idiomas en la misma frase.
- Dictado con vocabulario técnico o nombres propios: el sesgo de vocabulario alcanza 100 % de recuerdo y reduce el WER sesgado a 10,67 %, útil para transcripción de términos médicos, jurídicos o de producto.
- Transcripción multilingüe general (EN/DE/FR/ES/RU/JA/ZH): mantiene 6,77 % de WER, solo +0,13 pp respecto al base, por lo que puede sustituir al modelo original sin pérdida apreciable en esos idiomas.
- Despliegue en servidor local con `llama-server`: el formato GGUF y la compatibilidad con endpoints permiten integrarlo en pipelines internos sin GPU dedicada de gran tamaño.

## Benchmarks y rendimiento

Evaluación head-to-head frente a `ggml-org/Qwen3-ASR-0.6B-GGUF` en Apple M4 Max con `llama-server` v1.0.0, decodificación greedy y el formato de prompt de producción de LokalBot.

### Holdout ciego (466 clips)

| Pilar | Stock 0.6B Q8_0 | LokalBot 0.6B v1 Q8_0 | Δ vs stock |
|---|---:|---:|---:|
| WER eslavo del sur auto (no latino %) | 52,26 % (33,6 %) | 30,57 % (0,02 %) | -21,69 pp (-33,6 pp no lat) |
| WER eslavo del sur fijado `hr` (no latino %) | 48,32 % (1,68 %) | 29,95 % (0,02 %) | -18,37 pp |
| WER OOD VoxPopuli hr auto | 46,95 % | 24,56 % | -22,39 pp |
| WER OOD VoxPopuli hr fijado | 37,92 % | 22,40 % | -15,52 pp |
| WER code-switch (EN+SR, EN+DE) (no latino %) | 49,21 % (22,1 %) | 20,72 % (0,0 %) | -28,49 pp |
| Silencio limpio en dictado (ecos / alucinaciones) | 100,0 % (0 / 0) | 100,0 % (0 / 0) | mantenido |
| Recuerdo de vocabulario / WER sesgado | 80,0 % / 16,33 % | 100,0 % / 10,67 % | +20,0 pp / -5,66 pp |
| WER distractor (inyecciones) | 30,50 % (0) | 23,05 % (0) | -7,45 pp |
| 7 idiomas de guarda (EN/DE/FR/ES/RU/JA/ZH) | 6,64 % | 6,77 % | +0,13 pp |
| AMI holdout (n=25 cada uno) `ihm` / `sdm` | 7,59 % / 25,71 % | 10,13 % / 26,29 % | +2,54 / +0,58 pp |
| Throughput (RTFx) | 39,67× | 52,72× | +32,9 % más rápido |

### AMI ampliado (400 clips: 200 ihm + 200 sdm)

| Micrófono AMI | Stock 0.6B Q8_0 | LokalBot 0.6B v1 Q8_0 | Δ vs stock |
|---|---:|---:|---:|
| AMI `ihm` (200 clips) | 10,87 % (0/200 vacíos) | 10,72 % (0/200 vacíos) | -0,15 pp |
| AMI `sdm` (200 clips) | 26,57 % (0/200 vacíos) | 26,23 % (1/200 vacíos) | -0,34 pp |
| Throughput (RTFx) | 51,87× | 51,30× | ~paridad |

## Requisitos de hardware

- Descarga combinada de 1,02 GB: `Qwen3-ASR-0.6B-LokalBot-v1-Q8_0.gguf` (804,7 MB) más `mmproj-Qwen3-ASR-0.6B-Q8_0.gguf` (214,4 MB).
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los ficheros Q8_0, el modelo cabe en GPU consumer de gama media y en memoria unificada de Apple Silicon.
- Rendimiento medido en Apple M4 Max con Metal: 52,7× RTFx en holdout ciego y 51,3× RTFx en AMI-400.
- GPU recomendadas: no se publican recomendaciones específicas; el benchmark de referencia usa Apple M4 Max. No hay datos para A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU consumer: sí, por tamaño (1,02 GB en Q8_0), aunque no se detallan modelos concretos.
- Opciones de despliegue: `llama.cpp` mediante `llama-server` con `/completion` y `--mmproj`; etiqueta `endpoints_compatible`.
- Latencia: no disponible en milisegundos; solo se reporta throughput en RTFx.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER eslavo del sur (auto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-LokalBot-GGUF (este) | 751.632.384 | no disponible | 30,57 % | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-ASR-0.6B (base) | no disponible | no disponible | 52,26 % | no disponible en la información | Hugging Face |
| ggml-org/Qwen3-ASR-0.6B-GGUF | no disponible | no disponible | 52,26 % (Q8_0) | no disponible en la información | GGUF en Hugging Face |

No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- El ajuste se centra en eslavo del sur y code-switching; en los 7 idiomas de guarda el WER empeora ligeramente (+0,13 pp), aunque de forma marginal.
- En AMI holdout con n=25 el WER de `ihm` empeora +2,54 pp frente al stock; en la evaluación ampliada de 400 clips la diferencia se reduce a -0,15 pp, por lo que el resultado depende del conjunto evaluado.
- En AMI `sdm` (200 clips) aparece 1 clip vacío de 200, frente a 0 del stock.
- El modelo es específico de ASR: no se documentan capacidades de razonamiento, tool calling ni agentes.
- Riesgo de alucinación en silencio: se reporta 100 % de clips de silencio limpios sin ecos ni palabras alucinadas en la evaluación, pero no hay garantía fuera de las condiciones probadas.
- La longitud de contexto no está documentada, lo que limita planificar transcripciones de audio muy largas sin trocear.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen/Qwen3-ASR-0.6B, cuya licencia no se detalla en la información disponible.
- El `mmproj` debe ser exactamente el fichero Q8_0 indicado (SHA-256 `41a342b5e4c514e968cb756de6cd1b7be39eff43c44c57a2ef5fc6522e36603d`); usar otro proyector invalida el ajuste.
- Solo se distribuye cuantización Q8_0; no hay versiones Q4, Q5 ni BF16 en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/stevyhacker/Qwen3-ASR-0.6B-LokalBot-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- GGUF de referencia: https://huggingface.co/ggml-org/Qwen3-ASR-0.6B-GGUF
- Proyecto LokalBot: https://github.com/stevyhacker/LokalBot
- Perfil del autor: https://stevan.bogosavljevic.me/
- X del autor: https://x.com/stevyhacker
- LinkedIn del autor: https://www.linkedin.com/in/stevan-bogosavljevic/
