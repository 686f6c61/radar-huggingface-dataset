# Synapsr/komz-max-v1

## Resumen

Komz Max v1.0 es un modelo de reconocimiento automatico del habla (ASR) especializado en breton (en sus cuatro variantes dialectales: Kerneveg, Leoneg, Tregerieg y Gwenedeg/Vannetais) y en frances, incluyendo escenarios de code-switching entre ambas lenguas. Lo desarrolla Synapsr en colaboracion con Lumy, con sede en Brest (Bretana), y se distribuye bajo licencia MIT. Es un fine-tuning completo del checkpoint vanilla `openai/whisper-large-v3-turbo` (809M parametros), entrenado desde cero para evitar cualquier contaminacion heredada de Common Voice.

El modelo resuelve un problema practico: el breton es una lengua minoritaria con muy pocos recursos ASR de calidad. Whisper vanilla obtiene un WER del 156,65 % en el benchmark Public Gold de breton, lo que lo hace inutilizable. Komz Max v1.0 baja esa cifra al 33,84 % y mantiene simultaneamente un rendimiento competitivo en frances (9,18 % en FR Radio 20). Se distribuye en formato CTranslate2 (FP16 e INT8), lo que lo hace directamente compatible con `faster-whisper`.

La relevancia actual del modelo radica en su enfoque anti-alucinacion mediante la tecnica Calm-Whisper (paper arXiv:2505.12969), que reduce las alucinaciones en segmentos no hablados (musica, jingles) de un 76 % a un 31 % sin necesidad de VAD. Ademas, el autor documenta de forma transparente un firewall de fuga de datos de 7 vias para garantizar que las metricas reportadas no estan contaminadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 809M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | FP16 (1,62 GB) e INT8 (`int8_float16`, 777 MB) |
| Idiomas soportados | Breton (KLT y Gwenedeg) y frances, con code-switching |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (compatible con faster-whisper) |

## Arquitectura y entrenamiento

Komz Max v1.0 parte del checkpoint vanilla `openai/whisper-large-v3-turbo`, un transformer encoder-decoder de 809M parametros especializado en ASR multilingue. El fine-tuning se realizo sobre 1.951,7 horas unicas (2.338,7 horas efectivas) de audio curado mediante ROVER-3, lo que implica un proceso de seleccion y fusion de transcripciones para reducir ruido en las etiquetas. El entrenamiento se hizo desde el checkpoint original de OpenAI, sin pasar por versiones intermedias del propio autor, con un firewall de fuga de 7 vias (episodio, ruta y texto) que garantiza que los conjuntos de test no solapan con el de entrenamiento.

Sobre el modelo base se aplicaron varias tecnicas de refinamiento: Top-3 SWA (Stochastic Weight Averaging sobre las tres mejores checkpoints), 2D WiSE-FT (Weight Space Ensembling con el ancla vanilla de OpenAI para preservar capacidades en frances) y Calm-Whisper, una calibracion quirurgica de la self-attention del decoder descrita en arXiv:2505.12969 que reduce las alucinaciones en segmentos no hablados. El resultado se exporto a CTranslate2 en FP16 e INT8.

## Capacidades

- Reconocimiento automatico del habla en breton en sus cuatro variantes dialectales (Kerneveg, Leoneg, Tregerieg y Gwenedeg/Vannetais).
- Reconocimiento de frances con rendimiento competitivo (9,18 % WER en FR Radio 20).
- Code-switching breton-frances dentro de la misma grabacion.
- Transcripcion de audio rural y variado (Public Gold: 2.725 clips) y de emisiones de radio (Selaou-Expert y Selaou-v1).
- Robustez frente a segmentos no hablados (musica, jingles) gracias a Calm-Whisper, sin necesidad de VAD.
- Compatibilidad directa con `faster-whisper` y el ecosistema CTranslate2.
- No soporta tool calling, agentes, vision ni audio mas alla del propio ASR.

## Casos de uso

- Transcripcion de archivos audiovisuales en breton: el modelo puede procesar emisiones de radio y television en las cuatro variantes dialectales, con un WER del 13,55 % en el benchmark Selaou-Expert de 365 clips de radio, lo que lo hace apto para subtitulado y archivo.
- Digitalizacion de patrimonio oral: entrevistas, cuentos y grabaciones dialectales en Gwenedeg/Vannetais, donde el modelo logra un 10,09 % WER y 3,50 % CER en el benchmark Vannetais Blind de 559 clips, superando a todos los modelos open comparables.
- Subtitulado automatizado en television y plataformas: la combinacion de buen rendimiento en frances (9,18 % WER) y breton permite generar subtitulos bilingues en contenido con code-switching, algo que ningun modelo open anterior cubria.
- Investigacion linguistica: la transcripcion de corpus orales en breton rural y variado (33,84 % WER en Public Gold) facilita la anotacion de corpus para estudios dialectologicos y de variacion.
- Asistentes de voz para servicios publicos en Bretana: el modelo puede integrarse en pipelines de `faster-whisper` para transcripcion en tiempo real de consultas en breton o frances, con la ventaja de que la version INT8 corre a 84-131x RT en RTX 5090.
- Archivado de emisiones de radio en breton: con 410 clips de radio evaluados (Selaou-v1, 13,56 % WER), el modelo es adecuado para transcripcion masiva de fondos radiofonicos.
- Deteccion de contenido no hablado: la reduccion de alucinaciones del 76 % al 31 % en HardNegs-100 RAW (sin VAD) permite usar el modelo en pipelines donde no se dispone de un detector de actividad de voz previo.

## Benchmarks y rendimiento

Resultados del benchmark unificado de 7 tareas del autor (WER %, menor es mejor). Todos los modelos evaluados con el mismo protocolo (`benchmark_v1_unified.py`, `beam_size=5`, `without_timestamps=True`).

| Modelo | Parametros | Public Gold (2.725) | Selaou-Expert (365) | Vannetais Blind (559) | CV22 Full (2.865) | FR Radio 20 | HardNegs-100 RAW |
|---|---|---:|---:|---:|---:|---:|---:|
| Komz Max v1.0 INT8 | 809M | 33,84 % | 13,55 % | 10,23 % | 14,28 % | 9,18 % | 31,0 % |
| Komz Max v1.0 FP16 | 809M | 33,95 % | 13,56 % | 10,09 % | 14,40 % | 9,37 % | 31,0 % |
| Komz Max v0.5 FP16 | 809M | 37,40 % | 14,09 % | 12,50 % | 5,55 %* | 11,28 % | 72,0 % |
| Komz Pro v0.5 | 627M | 42,50 % | 16,93 % | 16,98 % | 15,87 % | 9,75 % | 46,0 % |
| Komz Mini v0.5 | 115M | 41,49 % | 17,77 % | 20,78 % | 16,23 % | 11,85 % | 30,0 % |
| bretagne-whisper-ct2 | Whisper Large | 56,21 % | 13,96 % | 33,25 % | 1,60 %* | 94,07 % | 100,0 % |
| whisper-small-br | 244M | 40,43 % | 37,01 % | 39,56 % | 27,66 % | 106,12 % | 90,0 % |
| vosk-model-br | Kaldi | 49,03 % | 31,21 % | 44,06 % | 28,17 % | 98,85 % | 97,0 % |
| w2v-bert-br | w2v-BERT 2.0 | 77,85 % | 50,09 % | 50,83 % | 36,04 % | 99,43 % | 65,0 % |
| mhubert-br | mHuBERT | 82,49 % | 60,76 % | 62,94 % | 47,46 % | 98,47 % | 92,0 % |
| mms-1b-all (bre) | 1B | 87,62 % | 69,08 % | 73,85 % | 52,86 % | 88,53 % | 99,0 % |
| whisper-large-v3-turbo | 809M | 156,65 % | 124,94 % | 124,14 % | 103,25 % | 4,59 % | 100,0 % |

*Nota: los valores marcados con asterisco (5,55 % y 1,60 % en CV22) presentan solapamiento con Common Voice segun el propio autor y no son comparables. Komz Max v1.0 se entreno desde el checkpoint vanilla con firewall de fuga, por lo que su 14,28-14,40 % en CV22 esta libre de contaminacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,7-2,0 GB en FP16 y 0,8-1,0 GB en INT8 para inferencia.
- GPU recomendadas: RTX 5090 (referencia del autor, 84-131x RT en INT8), RTX 4090, A100, H100. Cualquier GPU con al menos 2 GB de VRAM puede ejecutar el modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 2 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: `faster-whisper` (recomendado, formato nativo), CTranslate2, y cualquier framework compatible con modelos CTranslate2.
- Latencia y throughput: 84-131x tiempo real en RTX 5090 con INT8 segun el autor; el resto de cifras no estan disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Public Gold WER | CV22 WER | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Komz Max v1.0 | 809M | br, fr | 33,84 % | 14,28 % | MIT | CTranslate2 |
| bretagne-whisper-ct2 | Whisper Large | br | 56,21 % | 1,60 %* | no disponible | CTranslate2 |
| whisper-small-br | 244M | br | 40,43 % | 27,66 % | no disponible | Whisper |
| mms-1b-all (bre) | 1B | 1.100+ | 87,62 % | 52,86 % | CC-BY-NC 4.0 | PyTorch |

Komz Max v1.0 es el unico de la comparativa con licencia MIT explicita y el unico que mantiene rendimiento simultaneo en breton y frances. Los modelos de `gweltou` no declaran licencia en la informacion disponible. MMS-1B de Meta tiene licencia CC-BY-NC 4.0, lo que restringe el uso comercial.

## Limitaciones y advertencias

- El WER en breton rural y variado sigue siendo alto en terminos absolutos (33,84 % en Public Gold), por lo que la transcripcion automatica requiere revision humana en produccion.
- El rendimiento en frances es bueno (9,18 %) pero inferior al de Whisper vanilla (4,59 % en FR Radio 20), lo que refleja el compromiso del fine-tuning bilingue.
- La tecnica Calm-Whisper reduce las alucinaciones en segmentos no hablados del 76 % al 31 %, pero no las elimina por completo; se recomienda VAD en produccion.
- El modelo esta limitado a breton y frances; no cubre otras lenguas minoritarias ni el espanol.
- No hay informacion publicada sobre sesgos demograficos, de genero o de edad en el dataset de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.
- La fecha de creacion del repositorio (2026-12-13) es futura respecto a la fecha actual, lo que puede indicar un error de metadatos o una publicacion programada.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantias ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-max-v1
- Modelo anterior Komz Max v0.5: https://huggingface.co/Synapsr/komz-max-v0.5
- Modelo Komz Pro v0.5: https://huggingface.co/Synapsr/komz-pro-v0.5
- Modelo Komz Mini v0.5: https://huggingface.co/Synapsr/komz-mini-v0.5
- Paper Calm-Whisper: https://arxiv.org/abs/2505.12969
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Sitio del proyecto: https://komz.bzh
