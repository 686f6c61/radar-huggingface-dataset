# Xylolabs/granite-speech-4.1-2b-Tenstorrent-Tensix

## Resumen

Granite Speech 4.1 2B en formato Tensix es una exportación cuantizada del modelo de reconocimiento automático del habla `ibm-granite/granite-speech-4.1-2b` de IBM, preparada por Xylolabs para ejecutarse en aceleradores Tenstorrent (arquitectura Tensix, en concreto Blackhole p300c). El modelo combina un codificador Conformer, un proyector Q-Former y un modelo de lenguaje Granite, y aquí se redistribuye con las 449 matrices principales almacenadas como tiles nativos de 32x32 en formato de coma flotante por bloques `bfloat8_b` (BFP8).

La relevancia de esta ficha radica en que permite ejecutar un sistema ASR multilingüe de 2.000 millones de parámetros sobre hardware alternativo a GPU (Tenstorrent), con un peso total de 2,654 GB y un consumo medido de 45,5 W en un único chip Blackhole p300c, alcanzando 16,2x tiempo real en decodificación voraz. Soporta inglés, francés, alemán, español, portugués y japonés, y se distribuye con licencia Apache 2.0.

El repo ocupa 2,7 GB y se actualizó el 24 de diciembre de 2026. Está pensado para el runner propio de Xylolabs (`tensix-runner`) y no para despliegue directo en GPU con `transformers`, aunque la evaluación de precisión publicada se realizó en host a partir de los tiles desempaquetados en BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer (codificador) + Q-Former (proyector) + Granite (decodificador de lenguaje) |
| Parámetros totales | 2B (según nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con ventanas de audio de 30 s) |
| Tipos de cuantización | BFP8 (`bfloat8_b`) en tiles 32x32 para 449 matrices; BF16 para tabla de posiciones relativas, convoluciones depthwise, normas, sesgos, embeddings y queries del Q-Former |
| Idiomas soportados | multilingüe: inglés, francés, alemán, español, portugués y japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con tiles Tensix empaquetados (`tensix-bfp-tiles`), más BF16 para componentes auxiliares |

## Arquitectura y entrenamiento

El modelo sigue un diseño de ASR encoder-decoder: un codificador Conformer procesa el audio, un proyector Q-Former comprime y adapta las representaciones al espacio del modelo de lenguaje, y un decodificador Granite genera la transcripción. En esta exportación, las 449 matrices principales (codificador Conformer, proyector Q-Former y LM Granite) se almacenan como tiles Tensix de 32x32 en `bfloat8_b`, mientras que los componentes sensibles a precisión (tabla de posiciones relativas, convoluciones depthwise, normas, sesgos, embedding de tokens y queries del Q-Former) permanecen en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La cuantización BFP8 se realizó con el pipeline `tensix-bfp-gptq` de Xylolabs (repositorio `XylolabsInc/tensix-bfp-gptq`). La decodificación es voraz y se evaluó con `max_new_tokens=256` y `transformers 5.27.0` sobre tiles desempaquetados en BF16.

## Capacidades

- Reconocimiento automático del habla multilingüe en inglés, francés, alemán, español, portugués y japonés.
- Transcripción de audio de 16 kHz mono con ventanas de 30 segundos (memoria de 2,798 GB en ese caso).
- Generación de texto a partir de transcripciones gracias al decodificador Granite.
- Ejecución nativa en aceleradores Tenstorrent Tensix (Blackhole p300c) mediante `tensix-runner`.
- Decodificación voraz con límite configurable de tokens (`max_new_tokens`).
- No se documentan capacidades de tool calling, agentes, visión, audio a texto con diarización ni modo de razonamiento explícito.

## Casos de uso

- Transcripción por lotes offline: usar `tensix-runner transcribe` sobre ficheros WAV de 16 kHz para procesar grabaciones completas con 16,2x tiempo real en un único chip Blackhole p300c, útil en pipelines internos de archivado.
- Servicio de subtitulado multilingüe: el soporte de seis idiomas permite transcribir contenido en inglés, francés, alemán, español, portugués y japonés con un único modelo desplegado.
- Procesamiento en el borde con bajo consumo: los 45,5 W medidos y los 2,654 GB de pesos lo hacen apto para equipos con presupuesto térmico y energético ajustado donde no hay GPU.
- Integración en flujos de datos con hardware Tenstorrent: equipos que ya operan tarjetas Blackhole pueden incorporar ASR sin dependencias de CUDA.
- Validación de calidad de transcripción en investigación: comparar WER contra referencias (LibriSpeech test-clean, FLEURS fr) para calibrar pipelines propios.
- Prototipado de asistentes de voz en multiidioma: encadenar la transcripción con el decodificador Granite para tareas de resumen o extracción de entidades sobre audio.

## Benchmarks y rendimiento

Evaluación en host con decodificación voraz (`max_new_tokens=256`, `transformers 5.27.0`) sobre tiles desempaquetados en BF16:

| Pesos | LibriSpeech test-clean (2.620 clips) | FLEURS fr test (676 clips) |
|---|---:|---:|
| Xylolabs `bfp8/` | 1,51 % (793/52.576) | 9,93 % (1.703/17.151) |

Medición en un chip Tenstorrent Blackhole p300c (batch 1, decodificación voraz, relojes de fábrica, `ttnn 0.83.0`, `tensix-runner` del 18-12-2026) sobre 40 clips de LibriSpeech test-clean (361,96 s de audio mono a 16 kHz, `BasicTextNormalizer`):

| Carpeta | Chips | RTF en régimen | RTF en frío (pasada 1) | Velocidad en régimen | WER (40 clips) | Potencia del chip (W) | Carga (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8/` | 1 | 0,0618 | 0,97 | 16,2x tiempo real | 1,69 % | 45,5 | 14,7 |

## Requisitos de hardware

- VRAM estimada: no aplica en GPU para este formato; los pesos ocupan 2,654 GB en disco (BFP8) y 2,798 GB de memoria en inferencia a 30 s.
- GPU recomendadas: no aplica; el formato está diseñado para chips Tensix de Tenstorrent, no para CUDA. Para ejecución en GPU sería necesario usar el modelo base en BF16 o cuantizarlo de nuevo.
- Compatibilidad con consumer GPU: no disponible en formato nativo; el repo de 2,7 GB no está destinado a tarjetas RTX.
- Acelerador objetivo: un único Tenstorrent Blackhole p300c (un chip), con `tensix-runner` como runtime.
- Opciones de despliegue: `tensix-runner` (repositorio GitHub de Xylolabs); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: RTF 0,0618 en régimen (16,2x tiempo real) y 0,97 en frío; carga del modelo 14,7 s; 45,5 W de potencia en el chip.
- Memoria: 2,798 GB a 30 s de audio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/ventana | Idiomas | Licencia | Hardware específico | Notas |
|---|---|---|---|---|---|---|
| Xylolabs `granite-speech-4.1-2b-Tenstorrent-Tensix` | 2B | ventana de audio 30 s | en, fr, de, es, pt, ja | Apache 2.0 | Tenstorrent Blackhole p300c | BFP8 en tiles; WER 1,51 % LibriSpeech test-clean |
| `ibm-granite/granite-speech-4.1-2b` | 2B | no disponible | en, fr, de, es, pt, ja | Apache 2.0 | GPU/CPU estándar (BF16) | Modelo base sin cuantizar |
| Alternativas ASR de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible | No se han encontrado comparadores con datos en la información proporcionada |

La única comparación disponible en la información es frente al modelo base de IBM; no hay datos de benchmarks de terceros incluidos en la model card.

## Limitaciones y advertencias

- El repo solo está pensado para ejecutarse en hardware Tenstorrent Tensix; no es un formato portable para GPU ni CPU con `transformers` sin desempaquetar los tiles.
- Los WER de francés (9,93 %) son notablemente superiores a los de inglés (1,51 % en LibriSpeech), lo que indica rendimiento desigual entre idiomas.
- La cuantización BFP8 introduce pérdida de precisión respecto al modelo base; la evaluación publicada solo cubre inglés y francés, no alemán, español, portugués ni japonés.
- La ventana de audio documentada en los benchmarks es de 30 s; no se especifica el comportamiento con audio más largo.
- El modelo es ASR: no tiene soporte documentado de tool calling, agentes ni visión, y su uso se limita a transcripción y generación derivada.
- Licencia Apache 2.0 permite uso comercial, pero es necesario conservar el fichero `LICENSE` y el `NOTICE` del autor.
- El proyecto es comunitario e independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- La carga inicial en frío tarda 14,7 s y la primera pasada es mucho más lenta (RTF 0,97) por el calentamiento de la caché del programa; hay que precalentar antes de medir rendimiento.
- Riesgo de alucinación en transcripciones fuera de dominio o con ruido no cuantificado; no hay datos de evaluación en esos escenarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-speech-4.1-2b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-4.1-2b
- Model Zoo (guía de ejecución): https://modelzoo.xylolabs.com/m/granite-speech-4.1-2b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio de activos (logos): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/
