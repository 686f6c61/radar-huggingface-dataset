# Xylolabs/granite-speech-4.1-2b-Tenstorrent-Tensix

## Resumen

`Xylolabs/granite-speech-4.1-2b-Tenstorrent-Tensix` es una exportación cuantizada del modelo de reconocimiento automático del habla `ibm-granite/granite-speech-4.1-2b` de IBM, adaptada específicamente para ejecutarse en aceleradores Tenstorrent Tensix (arquitectura Blackhole p300c). El trabajo lo firma Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y redistribuye los pesos bajo licencia Apache 2.0.

El modelo base combina un codificador Conformer, un proyector Q-Former y un modelo de lenguaje Granite de 2.000 millones de parámetros, lo que permite transcribir voz a texto en seis idiomas (inglés, francés, alemán, español, portugués y japonés). La contribución de esta versión es el empaquetado de las 449 matrices del codificador, el proyector y el LM en baldosas nativas de 32x32 con formato de coma flotante por bloques `bfloat8_b` (BFP8), manteniendo en BF16 las tablas de posición relativa, convoluciones depthwise, normalizaciones, sesgos, embeddings y consultas del Q-Former.

Su relevancia radica en que demuestra la viabilidad de ejecutar un modelo ASR de 2B en hardware Tensix con un factor de tiempo real (RTF) de 0,0618 en estado estacionario, es decir, 16,2 veces más rápido que el tiempo real, con un consumo de 45,5 W por chip y una precisión de 1,51 % de WER en LibriSpeech test-clean. El repositorio ocupa 2,7 GB y la carpeta `bfp8/` 2,654 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (codificador) + Q-Former (proyector) + Granite LM |
| Parametros totales | 2B (modelo base granite-speech-4.1-2b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`, baldosas 32x32) para 449 matrices; BF16 para tablas de posición relativa, convoluciones depthwise, normalizaciones, sesgos, embeddings y consultas Q-Former |
| Idiomas soportados | Multilingüe: inglés (en), francés (fr), alemán (de), español (es), portugués (pt) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con empaquetado nativo de baldosas Tensix (`tensix-bfp-tiles`) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño del modelo base `granite-speech-4.1-2b`: un codificador Conformer que procesa la señal de audio, un proyector Q-Former que reduce y alinea las representaciones acústicas con el espacio del modelo de lenguaje, y un LM Granite de 2B parámetros que genera la transcripción. Esta exportación no reentrena el modelo, sino que aplica una cuantización post-entrenamiento con empaquetado de baldosas Tensix: las 449 matrices del Conformer, el Q-Former y el LM se almacenan como matrices `bfloat8_b` en baldosas de 32x32, mientras que los componentes sensibles a la precisión (tablas de posición relativa, convoluciones depthwise, normalizaciones, sesgos, embeddings de tokens y consultas del Q-Former) permanecen en BF16.

La cuantización es un GPTQ por bloques en formato de coma flotante por bloques (`tensix-bfp-gptq`), según se deduce de la URL del repositorio de assets. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos datos corresponden a la model card de `ibm-granite/granite-speech-4.1-2b`, que no se ha proporcionado. Como innovación técnica destacable, el empaquetado nativo en baldosas Tensix permite la ejecución directa en hardware Blackhole sin reempaquetado en tiempo de carga, y el runner `tensix-runner` ofrece un comando `transcribe` para inferencia de extremo a extremo.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en inglés, francés, alemán, español, portugués y japonés.
- Transcripción de audio mono de 16 kHz con decodificación greedy y soporte de hasta 30 segundos de audio por pasada (memoria estimada de 2,798 GB en ese régimen).
- Generación de hasta 256 tokens nuevos (`max_new_tokens=256`) por transcripción.
- Normalización de texto mediante `BasicTextNormalizer` en la evaluación reportada.
- Ejecución optimizada en aceleradores Tenstorrent Tensix (Blackhole p300c) mediante `tensix-runner`.
- No se ha documentado soporte de tool calling, function calling, modo agente, razonamiento multi-paso ni capacidades de visión o audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y llamadas multilingües: el modelo cubre seis idiomas y procesa audio de 16 kHz en ventanas de hasta 30 segundos, lo que permite transcribir conversaciones con hablantes de distintos idiomas sin cambiar de modelo.
- Subtitulado y accesibilidad en tiempo real: con un RTF de 0,0618 en un solo chip Blackhole p300c, el modelo procesa audio 16,2 veces más rápido que el tiempo real, suficiente para generar subtítulos con margen de latencia en emisiones en directo.
- Procesamiento por lotes de archivos de audio en servidores con aceleradores Tenstorrent: el bajo consumo de 45,5 W por chip y la velocidad de 16,2x permiten desplegar transcripción masiva con alta eficiencia energética frente a GPU.
- Integración en pipelines de archivado y búsqueda documental: la salida de texto normalizada (`BasicTextNormalizer`) se puede indexar directamente en motores de búsqueda para hacer recuperable el contenido de grabaciones históricas.
- Evaluación y benchmarking de hardware Tensix: el repositorio incluye métricas reproducibles (WER en LibriSpeech test-clean y FLEURS fr) que sirven para validar el rendimiento de chips Blackhole en cargas ASR reales.
- Investigación en cuantización BFP8 para ASR: al publicar los pesos empaquetados y los scripts de evaluación, el modelo sirve como referencia para estudiar el impacto de la cuantización por bloques en la precisión de transcripción (1,51 % de WER en inglés frente a 9,93 % en francés).
- Transcripción de voz para asistentes y aplicaciones de dictado: el modelo base de 2B parámetros y la licencia Apache 2.0 permiten integrarlo en productos comerciales de dictado o asistentes de voz sin restricciones de licencia.

## Benchmarks y rendimiento

Evaluación en host con decodificación greedy (`max_new_tokens=256`, `transformers 5.27.0`) a partir de las baldosas BF16 desempaquetadas:

| Pesos | LibriSpeech test-clean (2.620 clips) | FLEURS fr test (676 clips) |
|---|---:|---:|
| Xylolabs `bfp8/` | 1,51 % (793/52.576) | 9,93 % (1.703/17.151) |

Rendimiento en un chip Tenstorrent Blackhole p300c (batch 1, decodificación greedy, relojes de fábrica, `ttnn 0.83.0`, `tensix-runner` commit `61c7a31`) sobre 40 clips de LibriSpeech test-clean (361,96 s de audio mono a 16 kHz, `BasicTextNormalizer`):

| Carpeta | Chips | RTF en estado estacionario | RTF en frío (pasada 1) | Velocidad (estacionaria) | WER (40 clips) | Potencia del chip (W) | Carga (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8/` | 1 | 0,0618 | 0,97 | 16,2x tiempo real | 1,69 % | 45,5 | 14,7 |

La pasada 1 calienta la caché de programas; la pasada 2 mide ejecución en estado estacionario y la potencia del chip vía `hwmon` de TT-KMD.

## Requisitos de hardware

- VRAM/memoria estimada: 2,798 GB de memoria en inferencia para audio de 30 segundos; el repositorio pesa 2,7 GB y la carpeta `bfp8/` 2,654 GB.
- Hardware objetivo: un chip Tenstorrent Blackhole p300c; no se documenta soporte para Wormhole ni para GPU convencionales en la información disponible.
- No cabe en GPU de consumo de forma nativa: los pesos están empaquetados en baldosas Tensix de 32x32 con formato `bfloat8_b`, por lo que no son directamente utilizables en CUDA sin desempaquetado previo.
- Opciones de despliegue: `tensix-runner` (comando `transcribe`), con descarga vía `hf download`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,0618 en estado estacionario (16,2x tiempo real) y RTF de 0,97 en la primera pasada en frío; tiempo de carga de 14,7 s; consumo de 45,5 W por chip.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs granite-speech-4.1-2b-Tenstorrent-Tensix | 2B | no disponible | 1,51 % WER LibriSpeech test-clean; 9,93 % FLEURS fr | Apache 2.0 | Hugging Face, pesos empaquetados para Tensix |
| ibm-granite/granite-speech-4.1-2b (base) | 2B | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face, pesos estándar |
| Otros modelos ASR de 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base del que deriva esta exportación; no se han proporcionado resultados de benchmarks de alternativas de la misma categoría, por lo que no se puede establecer una comparativa cuantitativa con otros sistemas ASR.

## Limitaciones y advertencias

- La cuantización BFP8 degrada la precisión en idiomas distintos del inglés: el WER en FLEURS francés es de 9,93 % frente al 1,51 % en LibriSpeech test-clean en inglés, una diferencia de más de seis puntos porcentuales.
- No se han publicado resultados de benchmarks para español, alemán, portugués ni japonés en la información disponible, por lo que el rendimiento en esos idiomas es desconocido.
- El modelo está empaquetado para hardware Tensix (Blackhole p300c) y no es directamente ejecutable en GPU o CPU sin desempaquetado y conversión previa; el soporte de despliegue se limita a `tensix-runner`.
- La longitud de contexto y el número máximo de tokens de audio no están documentados; la evaluación se ha realizado con audio de hasta 30 segundos y `max_new_tokens=256`.
- El proyecto es comunitario e independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc., y las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero los cambios respecto al modelo base se documentan en el archivo `NOTICE`, que conviene revisar antes de redistribuir.
- No se dispone de información sobre sesgos del modelo base, riesgo de alucinación en transcripciones ni comportamiento ante audio con ruido, solapamiento de hablantes o acentos no representados en los conjuntos de evaluación.
- Los conjuntos de evaluación LibriSpeech y FLEURS están bajo CC BY 4.0; su uso en productos debe respetar esa atribución.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/granite-speech-4.1-2b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-4.1-2b
- Repositorio `tensix-bfp-gptq` (assets y cuantización): https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Assets de marca de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
