# ZhangXinWhut/BiMTokenizer

## Resumen

BiMTokenizer es un tokenizador de voz neuronal bidireccional basado en Mamba, disenado para codificacion de voz a bajo bitrate (entre 1087,5 y 2200 bps). Lo desarrolla un equipo de investigacion liderado por Xin Zhang (ZhangXinWhut) y se publica bajo licencia Apache 2.0. Resuelve el problema del equilibrio entre informacion semantica y acustica en la tokenizacion de voz: en lugar de usar un transformer o un modelo puramente autorregresivo, emplea modelado de espacio de estados bidireccional para capturar dependencias en ambas direcciones de la senal.

El repositorio incluye seis checkpoints de 16 kHz de la misma familia, derivados de dos backbones distintos (Whisper y SenseVoice) y con diferentes configuraciones de codebook. La familia (8x2048) soporta bitrate controlable: cualquier numero de codebooks entre 1 y 8 puede usarse con el mismo checkpoint, anadiendo 137,5 bps por codebook. Es relevante ahora porque los codecs neuronales de bajo bitrate son la base de pipelines de speech-to-speech, agentes de voz y compresion eficiente de audio para LLM de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba bidireccional (state-space model) con cuantizador de codebooks (Leech) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio a 16 kHz; ventana no especificada) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos .pt; no se documenta cuantizacion del modelo) |
| Idiomas soportados | no disponible (entrenado con LibriSpeech y Emilia; idiomas no listados explicitamente) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) con config.yaml por variante |

## Arquitectura y entrenamiento

BiMTokenizer emplea una arquitectura Mamba bidireccional para la tokenizacion de voz. El modelado bidireccional del espacio de estados permite capturar dependencias tanto pasadas como futuras en la senal de audio, lo que segun los autores preserva mejor el equilibrio semantico-acustico en regimenes de bajo bitrate. La cuantizacion se realiza mediante codebooks Leech (incluidos en el repositorio de codigo bajo `bimtokenizer/modules/quantizer/cache/`).

Los datos de entrenamiento incluyen LibriSpeech y Emilia (variantes Emilia-2W). No se especifica en la informacion disponible el numero total de tokens de audio ni la composicion detallada del dataset, ni si hubo etapas de RLHF o DPO. Se ofrecen seis checkpoints: tres basados en Whisper y tres basados en SenseVoice, con configuraciones de codebook que van desde 5 x 196560 (1100 bps) hasta 1 semantico + 15 acusticos de 2048 (2200 bps). Las variantes (8x2048) permiten bitrate controlable entre 137,5 y 1100 bps seleccionando el numero de codebooks.

## Capacidades

- Codificacion y decodificacion de voz a bajo bitrate (1087,5 a 2200 bps) a 16 kHz.
- Tokenizacion de voz con separacion explicita entre informacion semantica y acustica (codebook semantico + codebooks acusticos en las variantes 8x2048 y 16x2048).
- Bitrate controlable en las variantes (8x2048): de 1 a 8 codebooks, con incrementos de 137,5 bps.
- Reconstruccion de audio (pipeline audio-to-audio) con metricas de calidad reportadas (SIM, STOI, PESQ, UTMOS, WER).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingues: no disponible explicitamente; los datasets de entrenamiento (LibriSpeech, Emilia) sugieren al menos ingles y posiblemente chino, pero no se confirma en la informacion disponible.
- No se documenta modo thinking, vision ni audio de entrada mas alla de la propia senal de voz.

## Casos de uso

- Compresion de voz para transmision de bajo ancho de banda: el modelo codifica voz a 1100 bps (frente a los 16-64 kbps de codecs tradicionales), adecuado para comunicaciones con restricciones severas de red o almacenamiento masivo de grabaciones.
- Pipelines de speech-to-speech con LLM de audio: los tokens discretos generados pueden alimentar modelos de lenguaje de audio que razonan sobre la voz y generan respuesta hablada, usando el tokenizador como interfaz entre audio y texto discreto.
- Agentes de voz en tiempo real: la baja tasa de bits reduce la latencia de transmision y el coste de almacenamiento en conversaciones multi-turno, y la naturaleza bidireccional mejora la reconstruccion de prosodia y contenido semantico.
- Archivado y recuperacion de corpus de voz: la compresion a ~1 kbps permite almacenar grandes volumenes de audio (por ejemplo, datasets de investigacion) con calidad reconstruida medida por STOI (0,94-0,95) y PESQ-NB (3,42-3,56).
- Evaluacion de calidad de codecs neuronales: el repositorio incluye un pipeline de evaluacion sobre LibriSpeech test-clean con metricas SIM, STOI, PESQ-NB, PESQ-WB, UTMOS y WER, util para comparar variantes y configuraciones de codebook.
- Investigacion en tokenizacion de voz: las seis variantes permiten estudiar el compromiso entre backbone (Whisper vs SenseVoice), granularidad de codebook (5 x 196560 vs 8 x 2048 vs 16 x 2048) y bitrate, con puntos de operacion controlables.
- Integracion en sistemas de transcripcion y resumen de audio: al preservar la inteligibilidad (WER de 2,44-2,56 frente a 2,16 del ground truth en LibriSpeech test-clean), los tokens pueden alimentar modelos ASR o de comprension de audio sin degradar significativamente la transcripcion.

## Benchmarks y rendimiento

Resultados en LibriSpeech test-clean (los dos ultimos medidos con el pipeline de evaluacion del release; el resto, segun el paper):

| Modelo | SIM ↑ | STOI ↑ | PESQ-NB ↑ | PESQ-WB ↑ | UTMOS ↑ | WER ↓ |
|---|---|---|---|---|---|---|
| Ground Truth | 1,00 | 1,00 | 4,55 | 4,64 | 4,09 | 2,16 |
| BiMTokenizer-Whisper | 0,87 | 0,95 | 3,56 | 3,03 | 4,21 | 2,44 |
| BiMTokenizer-SenseVoice | 0,85 | 0,94 | 3,45 | 2,85 | 4,18 | 2,53 |
| BiMTokenizer-SenseVoice (32768+4096) | 0,86 | 0,94 | 3,46 | 2,89 | 4,20 | 2,48 |
| BiMTokenizer-Whisper (8x2048) | 0,85 | 0,94 | 3,48 | 2,84 | 4,06 | 2,55 |
| BiMTokenizer-SenseVoice (8x2048) | 0,86 | 0,94 | 3,42 | 2,78 | 4,12 | 2,56 |

No se han publicado resultados de benchmarks comparativos con otros codecs neuronales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El tamano total del repositorio es de 8,0 GB, pero incluye seis checkpoints; cada checkpoint individual es sustancialmente menor. No se especifica el numero de parametros por checkpoint.
- GPU recomendadas: no disponible. El script de inferencia acepta `--device cuda`, por lo que se espera ejecucion en GPU NVIDIA; no se indican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en consumer GPU: no disponible; no se documenta el consumo de memoria por checkpoint.
- Opciones de despliegue: inferencia via script `inference.py` del repositorio de GitHub (PyTorch, `--device cuda`, `--batch_size`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares (otros codecs neuronales como EnCodec, SoundStream, DAC o SpeechTokenizer) en la informacion disponible. Los unicos puntos de referencia son las metricas frente a Ground Truth en LibriSpeech test-clean mostradas en la seccion de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; el entrenamiento con LibriSpeech y Emilia puede introducir sesgos de dominio (ingles y posiblemente chino, audio limpio de lectura).
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero la reconstruccion de audio puede introducir artefactos; el WER reconstruido (2,44-2,56) es ligeramente superior al ground truth (2,16).
- Limitaciones de contexto o idioma: la ventana de contexto no esta documentada; los idiomas soportados no se listan explicitamente. Todos los checkpoints operan a 16 kHz, por lo que audio de otra frecuencia requiere remuestreo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Caveats para produccion: cada checkpoint debe emparejarse con su `config.yaml` correspondiente (no mezclar variantes); los codebooks Leech fijos necesarios estan en el repositorio de codigo, no en el de pesos; el contador de descargas es a nivel de repositorio y no identifica descargas individuales; el modelo no es un LLM y no soporta tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/ZhangXinWhut/BiMTokenizer
- Paper: https://huggingface.co/papers/2609.00562
- Codigo: https://github.com/ZhangXinWhut/BiMTokenizer
- Demo de audio: https://zhangxinwhut.github.io/BiMTokenizer/
