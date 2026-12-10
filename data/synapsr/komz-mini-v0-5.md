# Synapsr/komz-mini-v0.5

## Resumen

Komz Mini v0.5 es un modelo de reconocimiento automatico del habla (ASR) para breton y frances, desarrollado por Synapsr y publicado bajo licencia CC-BY-4.0. Se trata de un ajuste fino del modelo NVIDIA `stt_fr_fastconformer_hybrid_large_pc`, una arquitectura FastConformer hibrida (CTC + RNN-T) de aproximadamente 115 millones de parametros con entrada de 80 canales mel. Su proposito es ofrecer transcripcion de voz offline de alta calidad para una lengua de bajos recursos como el breton, incluyendo sus variantes dialectales (gwenedeg/vannetais), en dispositivos moviles y CPU sin GPU.

El modelo se distribuye en formato ONNX optimizado para sherpa-onnx, con un encoder cuantizado a INT8 (171,3 MB) y decoder/joiner en FP32 (16,7 MB y 5,7 MB respectivamente), lo que resulta en un paquete movil de aproximadamente 194 MB. Esta disenado explicitamente para inferencia en iOS, Android, escritorio y servidores sin GPU, alcanzando velocidades de 96-144x tiempo real en 4 hilos de CPU y 1.139-1.668x en GPU.

Su relevancia actual radica en que cubre una lengua con escasisimos recursos ASR, superando segun el autor a alternativas como Whisper large-v3-turbo (809M), whisper-small y modelos Vosk en los conjuntos de evaluacion reportados, manteniendo un tamano muy reducido y capacidades de despliegue en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA FastConformer Hybrid (CTC + RNN-T), 80-mel |
| Parametros totales | ~115M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, ventana de audio no especificada) |
| Tipos de cuantizacion | INT8 (encoder, MatMul-only QInt8), FP32 (decoder y joiner), BF16 (via NeMo) |
| Idiomas soportados | Breton (br), incluyendo gwenedeg/vannetais; frances (fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (sherpa-onnx), NeMo |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura FastConformer Hybrid de NVIDIA, que combina una salida CTC con una cabeza RNN-T (transducer) sobre un encoder Conformer con atencion subsampleada. El modelo base es `nvidia/stt_fr_fastconformer_hybrid_large_pc`, sobre el que Synapsr ha realizado un ajuste fino para incorporar breton (Peurunvan y Gwenedeg) junto con frances. El tokenizer es un BPE dedicado de 1.024 tokens que cubre breton y frances.

La model card no detalla el volumen exacto de datos de entrenamiento ni la composicion del dataset, aunque menciona el uso de corpus como BSDB/CRBC (archivos dialectales rurales), Lingua Libre, Mozilla Common Voice 22.0 y material de radio (Selaou). No se indica si se empleo RLHF o DPO, algo por otra parte poco habitual en modelos ASR. La innovacion tecnica destacable es la exportacion "zero-loss": mantener decoder y joiner en FP32 junto a un encoder INT8 evita la degradacion tipica de la cuantizacion movil, logrando 17,77% WER en Sherpa CPU frente a 17,79% en NeMo BF16 en el conjunto Selaou-Expert-Clean.

## Capacidades

- Transcripcion de voz a texto (speech-to-text) para breton y frances.
- Reconocimiento de variantes dialectales del breton, incluyendo gwenedeg/vannetais.
- Decodificacion CTC y RNN-T (hibrida).
- Soporte de modelo de lenguaje 5-gram para mejorar la decodificacion (mejora de WER reportada).
- Inferencia offline en movil y CPU (iOS, Android, escritorio, servidores sin GPU).
- Robustez frente a musica y jingles de radio (mejor tasa de alucinacion reportada entre 11 modelos probados: 30,0% RAW sin VAD).
- Capacidad bilingue breton-frances en audio de radio (WER 11,85% en conjunto fr-radio-20).
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo puramente ASR).
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Subtitulado y transcripcion de archivos de radio en breton: el modelo puede procesar emisiones de radio (conjunto Selaou) con WER del 17,77% en CPU, adecuado para generar transcripciones archivisticas de emisoras bretonas.
- Aplicaciones moviles de dictado en breton: con 194 MB en INT8 y 96-144x tiempo real en 4 hilos de CPU, puede integrarse en apps iOS/Android para dictado offline sin conexion.
- Digitalizacion de archivos dialectales rurales: su rendimiento en BSDB/CRBC (WER 41,49% en Public Gold Full) lo hace util para preservacion linguistica de grabaciones historicas, siempre con revision humana.
- Asistentes de voz en el borde para hablantes de breton: al ejecutarse en CPU y movil, permite comandos de voz locales en dispositivos sin GPU.
- Transcripcion bilingue breton-frances en entornos administrativos o educativos: el modelo maneja ambos idiomas (WER 11,85% en fr-radio-20) para actas o notas de reunion.
- Investigacion linguistica y corpus: permite generar transcripciones a escala de grabaciones en vannetais (WER 20,78% en Selaou-Vannetais-Eval) para estudios dialectales.
- Filtrado y moderacion de audio en emisiones: su robustez frente a musica y jingles (30,0% de alucinacion RAW) ayuda a distinguir voz de contenido musical en pipelines de radio.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Conjunto de evaluacion | WER Sherpa INT8 | CER Sherpa INT8 | WER NeMo BF16 + 5-gram LM |
|---|---|---|---|
| Public Gold Breton Full (2.725 segs) | 41,49% | 23,59% | 39,21% |
| Mozilla Common Voice 22.0 Breton (2.865 segs) | 16,23% | 6,79% | 14,36% |
| Selaou-Expert-Clean Breton Radio (365 segs) | 17,77% | 9,54% | 16,92% |
| Selaou-Vannetais-Eval Blind Gwenedeg (559 segs) | 20,78% | 7,31% | 19,18% |
| French Radio 20 Blind Bilingual (20 segs) | 11,85% | no disponible | 8,99% |

Comparativas citadas por el autor: en Public Gold Full, 41,49% WER frente a 56,21% de `Bretagne/whisper-large-v3-turbo` (809M) y 49,03% de `gweltou/vosk-model-br-26.01`. En Selaou-Vannetais-Eval, 20,78% frente a 33,25% de Whisper large-v3-turbo, 39,56% de `gweltou/whisper-small` y 44,06% de `gweltou/vosk`. En Common Voice 22.0, 16,23% frente a 27,66% de whisper-small y 28,17% de vosk. En robustez frente a musica (HardNegs-100, sin VAD), 30,0% frente a 37% de Mini v0.4, 65% de w2v-bert, 90% de whisper-small y 97% de vosk.

## Requisitos de hardware

- VRAM estimada: no aplica para despliegue en CPU; en GPU, el modelo BF16 ocupa un espacio reducido (menos de 1 GB), aunque no se especifica cifra exacta.
- GPU recomendadas: cualquier GPU moderna para la variante NeMo BF16; el autor reporta 1.139-1.668x tiempo real en GPU sin especificar modelo.
- Cabe en GPU de consumo: si, cualquier GPU consumer puede ejecutarlo; en CPU funciona con 4 hilos a 96-144x tiempo real.
- Opciones de despliegue: sherpa-onnx (principal, formato ONNX INT8), NeMo (BF16), y potencialmente otros runtimes ONNX.
- Latencia y throughput: 96-144x tiempo real en 4 hilos de CPU; 1.139-1.668x en GPU (cifras del autor).
- Tamano de despliegue: ~194 MB en movil INT8 (encoder 171,3 MB + decoder 16,7 MB + joiner 5,7 MB).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER Selaou-Vannetais | WER Common Voice 22 | Licencia |
|---|---|---|---|---|---|
| Komz Mini v0.5 | ~115M | br, fr | 20,78% | 16,23% | CC-BY-4.0 |
| Bretagne/whisper-large-v3-turbo | 809M | multi (br incluido) | 33,25% | no disponible | no disponible |
| gweltou/whisper-small | ~244M | multi (br) | 39,56% | 27,66% | no disponible |
| gweltou/vosk-model-br-26.01 | no disponible | br | 44,06% | 28,17% | no disponible |

Los datos de WER de los competidores proceden de la model card del autor y no se han verificado de forma independiente.

## Limitaciones y advertencias

- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) y proceden del propio autor; deben tomarse con cautela.
- WER elevado en archivos dialectales rurales (41,49% en Public Gold Full), lo que limita su uso sin revision humana en ese dominio.
- El conjunto French Radio 20 es muy pequeno (20 segmentos), por lo que la cifra bilingue tiene baja significancia estadistica.
- No se detalla la composicion ni el volumen de datos de entrenamiento, lo que dificulta evaluar sesgos y cobertura dialectal.
- Riesgo de alucinacion en audio musical o ruidoso, aunque el autor reporta la tasa mas baja entre los modelos probados (30,0% RAW sin VAD).
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar los terminos de los corpus de origen (Common Voice, BSDB/CRBC, Lingua Libre) por posibles restricciones adicionales.
- Modelo limitado a breton y frances; no cubre otras lenguas.
- No dispone de VAD integrado; el autor recomienda combinarlo con Silero VAD en algunos escenarios.
- Al ser un modelo ASR, no ofrece capacidades generativas, de razonamiento ni de tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/komz-mini-v0.5
- Sitio del proyecto: https://komz.synapsr.io
- Modelo base: https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Mozilla Common Voice 22.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
