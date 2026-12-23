# Synapsr/komz-pro-v1

## Resumen

Komz Pro v1 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón (tanto klt como gwenedeg/vannetais) y francés, desarrollado por Synapsr a partir del modelo base nvidia/parakeet-tdt-0.6b-v3. Emplea una arquitectura Parakeet-TDT (transducer) de 627 millones de parámetros con un tokenizador BPE-2048 dedicado al bretón, y se distribuye en formato sherpa-onnx cuantizado (923 MB) para ejecución offline en CPU de escritorio y dispositivos móviles de gama alta.

El modelo se presenta como la variante de alta precisión de la familia Komz 1.x, orientada a entornos sin GPU, y declara mejoras sustanciales frente a Komz Pro v0.5: 4,40 puntos menos de WER en la prueba ciega de vannetais (17,14 % a 12,73 %) y 2,28 puntos menos en habla rural de Public Gold (42,39 % a 40,11 % en GPU). Su relevancia radica en ofrecer ASR de bretón con precisión competitiva frente a Whisper, Vosk y MMS-1B en CPU, con una velocidad declarada de 65-85× RT en 4 hilos de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet-TDT (transducer TDT/RNNT), modelo base nvidia/parakeet-tdt-0.6b-v3 |
| Parametros totales | 627 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 híbrido: encoder MatMul per-channel INT8 + decoder/joiner TDT en FP32 (sherpa-onnx); también distribuido en FP16/NeMo (.nemo) |
| Idiomas soportados | Bretón (klt y gwenedeg/vannetais) y francés |
| Licencia | CC-BY-4.0 |
| Formato de pesos | sherpa-onnx / ONNX (923 MB en la raíz del repo) y .nemo (nemo/komz-pro-v1.nemo) |

## Arquitectura y entrenamiento

Komz Pro v1 deriva de nvidia/parakeet-tdt-0.6b-v3, un modelo transducer TDT (Token-and-Duration Transducer) de 627 millones de parámetros. La adaptación al bretón incluye un tokenizador BPE-2048 específico para esta lengua, lo que permite modelar la morfología y el vocabulario bretón con mayor fidelidad que los tokenizadores multilingües genéricos. La cuantización de sherpa-onnx es híbrida y "zero-loss": el encoder se cuantiza a INT8 por canal (solo operaciones MatMul) mientras que el decoder y el joiner TDT permanecen en FP32, de modo que la degradación por cuantización es despreciable (12,73 % en CPU frente a 12,78 % en GPU en la prueba de vannetais).

No se dispone de información detallada sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos no están disponibles en la información proporcionada. El autor declara que la evaluación se realizó sobre un conjunto congelado y sin solapamiento entre dev y test (`eval_v3_clean/test`, 0 % de fuga), con una función de normalización unificada. También se indica que, al ser un transducer TDT/RNNT sin token nativo `<|nospeech|>`, debe emparejarse con un VAD ligero (por ejemplo, Silero VAD) en flujos continuos o con música.

## Capacidades

- Transcripción de voz a texto en bretón (klt y gwenedeg/vannetais) y francés.
- Reconocimiento offline en CPU y dispositivos móviles de gama alta, sin conexión a red.
- Ejecución con sherpa-onnx (ONNX Runtime) y con NeMo en GPU.
- Rendimiento declarado de 65-85× RT en 4 hilos de CPU y más de 1.000× RT en GPU con el archivo .nemo.
- Cuantización híbrida sin pérdida apreciable de precisión (INT8 en encoder, FP32 en decoder/joiner).
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Transcripción offline en aplicaciones móviles: el paquete sherpa-onnx de 923 MB cabe en dispositivos de gama alta y permite dictado o subtitulado en bretón y francés sin conexión, con 65-85× RT en CPU.
- Subtitulado de radio y televisión en bretón: el modelo obtiene 16,11 % de WER en el conjunto Selaou Expert Verified Breton Radio (363 clips), lo que lo hace adecuado para transcripción de archivo radiofónico con revisión humana posterior.
- Procesamiento de archivos de audio en servidores sin GPU: al ejecutarse en CPU con sherpa-onnx, permite transcribir lotes de grabaciones en infraestructura estándar sin aceleradores.
- Preservación y documentación lingüística: la cobertura específica de gwenedeg/vannetais (12,73 % de WER en la prueba ciega de 559 clips) lo hace útil para transcribir grabaciones dialectales y corpus de campo.
- Integración en pipelines de accesibilidad: generación de subtítulos en directo para contenidos en bretón y francés, siempre que se anteponga un VAD para segmentar el audio.
- Evaluación comparativa de ASR de lenguas minoritarias: sirve como referencia reproducible (conjunto de evaluación congelado y sin fuga) para comparar sistemas de ASR en bretón.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| Public Gold Breton Rural Test (1.902 clips disjuntos) | WER Sherpa CPU INT8 | 40,41 % |
| Public Gold Breton Rural Test (1.902 clips disjuntos) | WER NeMo GPU | 40,11 % |
| Selaou Expert Verified Breton Radio (363 clips) | WER Sherpa CPU INT8 | 16,11 % |
| Vannetais / Gwenedeg Blind Test (559 clips) | WER Sherpa CPU INT8 | 12,73 % |
| Mozilla Common Voice 22.0 Breton Test (2.865 clips, 0 % fuga) | WER Sherpa CPU INT8 | 16,14 % |

Comparativa declarada por el autor frente a modelos externos en los mismos conjuntos:

| Modelo | Public Gold Rural | Selaou Expert | Vannetais Blind | CV22 Full | French Clean |
|---|---:|---:|---:|---:|---:|
| Komz Pro v1 (Sherpa INT8) | 40,41 % | 16,11 % | 12,73 % | 16,14 % | 9,63 % |
| Komz Max v1.1 (FP16) | 33,29 % | 12,55 % | 10,30 % | 11,00 % | 5,07 % |
| Komz Mini v1 (Sherpa INT8) | 40,04 % | 16,67 % | 14,05 % | 16,26 % | 8,05 % |
| Komz Pro v0.5 | 42,39 % | 16,36 % | 17,14 % | 15,76 % | 8,45 % |
| bretagne-whisper-ct2 | 56,21 % | 13,96 % | 33,25 % | 1,60 %* | 94,07 % |
| whisper-small-br | 40,43 % | 37,01 % | 39,56 % | 27,66 % | 106,12 % |
| vosk-model-br | 49,03 % | 31,21 % | 44,06 % | 28,17 % | 98,85 % |
| w2v-bert-br | 77,85 % | 50,09 % | 50,83 % | 36,04 % | 99,43 % |

*El autor marca este resultado como afectado por fuga en Common Voice.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo sherpa-onnx CPU (923 MB de pesos); en GPU con el archivo .nemo, el modelo tiene 627 M de parámetros, por lo que la VRAM necesaria es moderada (no se proporciona cifra exacta).
- GPU recomendadas: no se especifican modelos concretos; el autor indica más de 1.000× RT en GPU con NeMo.
- CPU: 65-85× RT en 4 hilos de CPU con sherpa-onnx INT8.
- Cabe en GPU de consumo: sí, por tamaño (627 M de parámetros), aunque no se dan cifras de VRAM ni modelos concretos.
- Opciones de despliegue: sherpa-onnx (ONNX, CPU/móvil) y NeMo (GPU, archivo .nemo).
- Latencia y throughput: 65-85× RT en CPU (4 hilos) y más de 1.000× RT en GPU, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | WER Vannetais | Licencia | Ejecucion |
|---|---|---|---|---|---|
| Komz Pro v1 | 627 M | Parakeet-TDT, bretón + francés | 12,73 % | CC-BY-4.0 | CPU/móvil (sherpa-onnx) y GPU (NeMo) |
| Komz Max v1.1 | 809 M | Whisper Turbo, bretón + francés | 10,30 % | No disponible en la informacion | GPU (CT2) |
| Komz Mini v1 | 115 M | FastConformer, bretón + francés | 14,05 % | No disponible en la informacion | CPU/móvil (sherpa-onnx) |
| whisper-small-br | 244 M | Whisper Small | 39,56 % | No disponible en la informacion | GPU |
| vosk-model-br | No disponible | Kaldi/Vosk | 44,06 % | No disponible en la informacion | CPU |

Komz Pro v1 se sitúa entre Komz Max v1.1 (mayor precisión, requiere GPU) y Komz Mini v1 (más rápido y ligero, algo menos preciso), con la ventaja de ejecutarse en CPU a 65-85× RT.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- Al ser un transducer TDT/RNNT sin token nativo `<|nospeech|>`, el modelo no detecta silencios ni música por sí mismo: en flujos continuos o con música debe combinarse con un VAD (por ejemplo, Silero VAD). El autor reporta 58,6 % de WER en HardNegs RAW sin VAD.
- El WER en habla rural de Public Gold es alto (40,41 % en CPU), lo que indica dificultades en dominios acústicos o dialectales muy alejados de los datos de entrenamiento.
- Cobertura limitada a bretón y francés; no se declaran otros idiomas.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no se detallan restricciones adicionales del modelo base nvidia/parakeet-tdt-0.6b-v3 en la información proporcionada.
- No se dispone de información sobre sesgos, datos de entrenamiento ni evaluación de alucinaciones más allá de las métricas de WER.
- El repositorio tiene pocas descargas (29) y ningún like en el momento de la consulta, lo que refleja un uso todavía muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-pro-v1
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Komz Max v1.1: https://huggingface.co/Synapsr/komz-max-v1.1
- Komz Mini v1: https://huggingface.co/Synapsr/komz-mini-v1
- Komz Pro v0.5: https://huggingface.co/Synapsr/komz-pro-v0.5
- Komz Max v1.0: https://huggingface.co/Synapsr/komz-max-v1
- Komz Max v0.5: https://huggingface.co/Synapsr/komz-max-v0.5
- Komz Mini v0.5: https://huggingface.co/Synapsr/komz-mini-v0.5
- Proyecto Komz: https://komz.bzh
