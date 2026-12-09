# pwn-all/notes-models

## Resumen

`pwn-all/notes-models` no es un modelo de lenguaje propiamente dicho, sino un repositorio agregador de modelos ligeros en formato ONNX pensados para una aplicación de notas sin acceso a red. El autor, `pwn-all`, empaqueta cada modelo en un zip que contiene un `model.json` con metadatos (tipo, nombre, idiomas, licencia, autor, origen y hash SHA-256 de cada fichero), los ficheros originales del autor sin modificar, su licencia y un README con la revisión de origen. La integridad se verifica por hash, tanto por fichero como del zip completo mediante `SHA256SUMS`.

El contenido es heterogéneo: reconocimiento de voz en streaming (mayoritariamente arquitecturas Zipformer y FastConformer exportadas a ONNX para `sherpa-onnx`), OCR basado en PaddleOCR y corrección ortográfica. El repositorio ocupa 3,9 GB y aloja decenas de variantes de dictado para más de veinte idiomas, desde modelos de 14M de parámetros hasta variantes multilingües de más de 100 MiB. Resulta relevante para quien necesite desplegar dictado y OCR local, offline y multiplataforma sin depender de servicios en la nube.

La licencia es agregada: cada modelo conserva la suya (Apache-2.0, MIT, CC-BY-4.0, CC-BY-SA-4.0), y solo se incluyen aquellos cuya licencia permite redistribución. No hay información sobre benchmarks ni sobre el rendimiento comparado de las variantes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Variada: Zipformer (streaming), FastConformer (híbrido CTC/transducer), PaddleOCR, corrector ortográfico; todo exportado a ONNX |
| Parámetros totales | No disponible (cada modelo tiene su tamaño; los zips van de 19,1 MiB a 167,4 MiB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos de ASR en streaming, sin ventana de contexto de tipo LLM) |
| Tipos de cuantización | INT8 en varias variantes (`-int8`), además de pesos sin cuantizar en otras |
| Idiomas soportados | en, ru, id, zh, bn, de, es, fr, it, he, ko, nl, pt, sv, tr, et (y combinaciones bilingües zh-en, ru-en, et-en) |
| Licencia | Agregada, por modelo: Apache-2.0, MIT, CC-BY-4.0, CC-BY-SA-4.0 |
| Formato de pesos | ONNX, empaquetado en zip con `model.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: agrega artefactos de terceros. Las arquitecturas dominantes son Zipformer en modo streaming (de k2-fsa/icefall, Vosk, Banafo/Kroko, Bookbot, spacewave, TalTechNLP, shaojieli), FastConformer híbrido CTC/transducer de NVIDIA (variantes `stt_en_fastconformer_hybrid_large_streaming_multi` con latencia de 480 ms), transductores de GigaAM (SberDevices) y T-one (T-Software DC). También hay componentes de OCR (PaddleOCR) y corrección ortográfica, según las etiquetas del repositorio.

La innovación técnica no está en el entrenamiento sino en el empaquetado y la verificación: cada zip incluye metadatos declarativos y hashes SHA-256 por fichero, y el SHA-256 del zip completo permite a la app comprobar que el modelo instalado es exactamente uno de los publicados. El script `scripts/build-models.py` del repositorio de la app genera estos paquetes. No se dispone de información sobre datasets, número de tokens ni procesos de RLHF/DPO, ya que corresponde a cada modelo original.

## Capacidades

- Reconocimiento de voz en streaming de baja latencia (variantes FastConformer a 480 ms; Zipformer en modo streaming).
- Dictado multilingüe: más de veinte idiomas, con variantes bilingües (zh-en, ru-en, et-en).
- Transcripción con puntuación en algunas variantes (GigaAM transducer punct, ru-en).
- OCR de texto en imágenes mediante PaddleOCR.
- Corrección ortográfica (etiqueta `spell-correction`).
- Ejecución totalmente offline: la app no tiene acceso a red y el usuario instala los ficheros manualmente.
- Verificación de integridad por hash SHA-256 a nivel de fichero y de paquete.
- No se documentan tool calling, agentes, razonamiento multi-paso ni visión más allá del OCR.

## Casos de uso

- Dictado offline en aplicación de notas: el usuario selecciona un zip de `dictation/` (por ejemplo, `streaming-zipformer-es-kroko-2025-08-06.zip`, 114 MiB, CC-BY-SA-4.0) y la app transcribe en local sin enviar audio a ningún servidor.
- Subtitulado en tiempo real: las variantes FastConformer con 480 ms de latencia y las Zipformer en streaming permiten generar texto conforme se habla, adecuadas para reuniones o clases.
- Transcripción multilingüe de reuniones: combinando variantes zh-en o ru-en se cubren entornos bilingües sin cambiar de infraestructura.
- Digitalización de documentos escaneados: el componente PaddleOCR extrae texto de imágenes dentro de la app de notas, útil para capturar apuntes en papel.
- Corrección ortográfica de notas: el módulo de spell-correction limpia el texto dictado o pegado antes de guardarlo.
- Despliegue en dispositivos de bajos recursos: variantes de 14M–20M de parámetros (`streaming-zipformer-zh-14M`, `streaming-zipformer-en-20M`, 19–36 MiB) caben en móviles y equipos sin GPU.
- Entornos air-gapped: al no requerir red y verificar hashes, el paquete encaja en instalaciones con requisitos estrictos de integridad y confidencialidad.
- Archivado reproducible: el `model.json` con revisión de origen y SHA-256 permite auditar qué versión exacta de cada modelo se está usando.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye WER, latencia medida ni comparativas numéricas entre variantes.

## Requisitos de hardware

- VRAM estimada: los modelos son ligeros (19–167 MiB en disco); la inferencia ONNX puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; al ser ONNX, se puede usar CPU, GPU integrada o GPU dedicada con los execution providers de ONNX Runtime (CUDA, CoreML, DirectML), aunque no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: sí, con amplio margen; también en móviles y sistemas embebidos para las variantes pequeñas.
- Opciones de despliegue: `sherpa-onnx` (etiqueta del repositorio), ONNX Runtime; PaddleOCR para el componente OCR.
- Latencia y throughput: no disponibles; la única cifra publicada es la latencia objetivo de 480 ms de las variantes FastConformer de NVIDIA.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pwn-all/notes-models` | Agregador ONNX (ASR, OCR, spell) | 3,9 GB total; zips de 19–167 MiB | 16+ idiomas | Por modelo | Hugging Face |
| `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi` | ASR FastConformer | No disponible | en | CC-BY-4.0 | Hugging Face (incluido aquí) |
| `Banafo/Kroko-ASR` | ASR Zipformer | No disponible | de, en, es, fr, it, he, nl, pt, sv, tr | CC-BY-SA-4.0 | Hugging Face (incluido aquí) |
| `alphacep/vosk-model-small-streaming-*` | ASR Zipformer pequeño | No disponible | bn, ru | Apache-2.0 | Hugging Face (incluido aquí) |

La comparativa real es con los modelos originales, ya que este repositorio los redistribuye sin modificarlos; la diferencia está en el empaquetado, la verificación por hash y la integración en la app.

## Limitaciones y advertencias

- No es un modelo único: evaluar "el repositorio" como si fuera un LLM lleva a error; hay que valorar cada zip por separado.
- Licencias heterogéneas: CC-BY-SA-4.0 (Kroko) impone compartir-al-igual; conviene revisar la licencia de cada zip antes de uso comercial.
- Sin datos de benchmarks: no hay WER ni latencia medidos en la información disponible, por lo que la calidad relativa entre variantes es desconocida.
- Idiomas limitados por variante: no existe cobertura universal; el español solo aparece en `streaming-zipformer-es-kroko-2025-08-06.zip` y `zipformer-streaming-robust-es-v0.zip`.
- Riesgo de errores de transcripción y OCR inherente a los modelos originales; no se documentan tasas.
- Dependencia de `sherpa-onnx` y ONNX Runtime para el despliegue; el OCR requiere PaddleOCR.
- Algunos modelos originales no se incluyen por restricciones de licencia y solo se enlazan desde la app.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria.

## Enlaces

- Repositorio: https://huggingface.co/pwn-all/notes-models
- Licencia agregada: https://huggingface.co/pwn-all/notes-models/blob/main/README.md
- NVIDIA FastConformer: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
- GigaAM (SberDevices): https://github.com/salute-developers/GigaAM
- Bookbot pruned transducer (id): https://huggingface.co/bookbot/sherpa-onnx-pruned-transducer-stateless7-streaming-id
- T-one (T-Software DC): https://github.com/voicekit-team/T-one
- icefall (k2-fsa): https://github.com/k2-fsa/icefall
- Vosk bn: https://huggingface.co/alphacep/vosk-model-small-streaming-bn
- Vosk ru: https://huggingface.co/alphacep/vosk-model-small-streaming-ru
- Kroko ASR (Banafo): https://huggingface.co/Banafo/Kroko-ASR
- shaojieli fr: https://huggingface.co/shaojieli/sherpa-onnx-streaming-zipformer-fr-2023-04-14
- TalTechNLP et-en: https://huggingface.co/TalTechNLP/streaming-zipformer.et-en
- spacewave id: https://huggingface.co/spacewave/sherpa-onnx-streaming-zipformer2-id
- Bookbot es: https://huggingface.co/bookbot/sherpa-onnx-zipformer-stream
