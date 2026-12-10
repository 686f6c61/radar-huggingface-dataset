# Synapsr/komz-pro-v4

## Resumen

Komz Pro v0.4 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón (peurunvan) y francés, desarrollado por Synapsr dentro de la familia Komz. Se construye sobre el checkpoint NVIDIA Parakeet-TDT 0.6b v3, un transformer FastConformer acoplado a un transductor Token-and-Duration (TDT) de 627 millones de parámetros, y se distribuye empaquetado para sherpa-onnx en formato ONNX con cuantización INT8 selectiva.

El modelo resuelve el problema de la transcripción de voz en bretón, un idioma de bajos recursos con escasa cobertura en sistemas ASR comerciales. Frente a alternativas basadas en Whisper, Komz Pro v0.4 declara mejoras notables en CER sobre conjuntos de evaluación bretón y elimina los bucles de repetición típicos de los decodificadores seq2seq en lenguas de bajos recursos. La versión incluida en este repositorio (v0.4) aparece marcada como legacy en la model card, superada por v0.5 en siete benchmarks, aunque sigue distribuyéndose como referencia de producción estable.

La relevancia actual reside en su empaquetado ligero (922,7 MB en INT8), su velocidad en CPU (49,0× tiempo real con 4 hilos) y su compatibilidad directa con sherpa-onnx, lo que permite integrarlo en aplicaciones móviles y de escritorio sin infraestructura GPU. El repositorio ocupa 3,4 GB e incluye tanto los artefactos ONNX como el checkpoint NeMo para inferencia en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Parakeet-TDT (FastConformer + Token-and-Duration Transducer) |
| Parametros totales | 627 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz mono PCM, `feature_dim=128`) |
| Tipos de cuantizacion | INT8 (encoder MatMul-only `per_channel` QInt8 + decoder/joiner FP32), BF16 (checkpoint NeMo) |
| Idiomas soportados | bretón (br, peurunvan), francés (fr) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder/decoder/joiner), NeMo `.nemo` (BF16) |
| Modelo base | nvidia/parakeet-tdt-0.6b-v3 |
| Tokenizer | BPE bretón + francés, 2.048 tokens |
| Tamano del paquete INT8 | 922,7 MB |
| Libreria de inferencia | sherpa-onnx |
| Entrada de audio | 16 kHz mono PCM |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Parakeet-TDT de NVIDIA: un encoder FastConformer (variante eficiente de Conformer con atencion subsamplada) seguido de un transductor Token-and-Duration que predice conjuntamente tokens y duraciones, lo que acelera la decodificacion frente a transductores clasicos. El tokenizer es un BPE especifico de 2.048 tokens para breton y frances, cuatro veces mas compacto que el del checkpoint v3 original, lo que reduce el coste de decodificacion y mejora la adaptacion al breton.

El entrenamiento se realizo sobre 854,2 horas de audio breton y bilinguee equilibrado por dialectos, compuesto por 89,3 horas de oro humano puro, 586 horas de radio bretona de seis emisoras etiquetadas por consenso entre dos arquitecturas (incluyendo 134,7 horas de etiquetas de contexto largo generadas por Komz Max v0.4) y 14,2 horas de frances. Se aplicaron tecnicas de FOCUS subword warm-start, restauracion de TDTLoss, SpeedPerturbation, BPE-dropout (0,1), un pulido Gold de 25 horas por emisora en seis dialectos y un SWA Soup entre fases. La cuantizacion INT8 se limita a las MatMul del encoder en `per_channel`, manteniendo decoder y joiner en FP32 para evitar el colapso de los logits de duracion del TDT (que en cuantizacion ingenua anadia +9,64 puntos de WER en CV22, reducidos a +0,58 con esta estrategia).

## Capacidades

- Transcripcion de voz a texto en breton (peurunvan) y frances, con soporte de code-switching bilinguee.
- Reconocimiento de seis dialectos bretones gracias al corpus equilibrado por dialecto.
- Inferencia en tiempo real en CPU mediante sherpa-onnx (49,0× RT con 4 hilos en INT8).
- Inferencia de alto rendimiento en GPU con el checkpoint NeMo BF16 (610,2× RT).
- Robustez frente a silencios y musica: 100 % de exito en pruebas de estres con VAD Silero, sin alucinaciones.
- Ausencia de bucles de repeticion (0 loops) en los conjuntos de evaluacion declarados.
- No soporta tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Subtitulado de emisiones de radio bretona: el modelo esta entrenado sobre 586 horas de radio de seis emisoras y logra 17,82 % de WER en BF16 sobre Selaou Gold Radio, por lo que es adecuado para generar subtitulos de archivo y directo en emisoras regionales.
- Transcripcion de archivos audiovisuales en Bretana: su soporte de code-switching frances-breton (10,71 % de WER en pruebas de estres) permite procesar entrevistas y documentales donde los hablantes alternan idiomas.
- Aplicaciones moviles de dictado en breton: el paquete INT8 de 922,7 MB y la integracion nativa con sherpa-onnx permiten desplegar dictado offline en Android e iOS sin conexion ni GPU.
- Digitalizacion de archivos orales y patrimonio linguistico: la ventana de contexto larga del encoder FastConformer y el entrenamiento con etiquetas de contexto largo facilitan la transcripcion de grabaciones historicas de varias horas.
- Investigacion linguistica y corpus: la salida con marcas de tiempo a nivel de token del TDT permite alinear audio y texto para estudios foneticos y dialectologicos en breton.
- Accesibilidad en servicios publicos: transcripcion en tiempo real de atencion al ciudadano en breton y frances en quioscos o mostradores, con latencia baja en CPU y sin dependencia de la nube.
- Transcripcion de reuniones bilinguees: el modelo puede procesar audio de 16 kHz mono procedente de sistemas de videoconferencia y generar actas en ambos idiomas con el checkpoint BF16 en GPU.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre conjuntos de test estrictamente reservados, sin solapamiento de hablantes ni episodios con el entrenamiento:

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 (WER / CER) | Bucles |
|---|---|---:|---:|---:|---:|---:|
| Komz Pro v0.4 (CPU INT8) | 922,7 MB | 49,0× RT CPU (4 hilos) | 18,15 % / 9,47 % | 46,25 % / 24,36 % | 20,25 % / 8,50 % | 0 |
| Komz Pro v0.4 (GPU BF16) | NeMo | 610,2× RT GPU | 17,82 % / 9,22 % | 45,49 % / 23,79 % | 19,67 % / 8,13 % | 0 |
| Synapsr/bretagne-whisper-ct2 (referencia) | 1.620 MB | 2,6× CPU / 54,9× GPU | 15,10 % / 8,51 % | 52,21 % / 29,79 % | 17,14 % / 11,79 % | 1 |

Pruebas adicionales declaradas: 10,71 % de WER en un test de estres de code-switching frances (20 clips de radio) y 100 % de exito en pruebas de silencio y musica con VAD Silero (cero alucinaciones).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint NeMo BF16 de 627 M de parametros requiere aproximadamente 1,3 GB solo para pesos, mas activaciones, por lo que una GPU con 4-8 GB es suficiente.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16 (RTX 3060, RTX 4090, A100, H100); el modelo no necesita GPUs de gran formato.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna con 4 GB o mas; tambien funciona en CPU sin GPU.
- Despliegue: sherpa-onnx (CPU, movil, escritorio y servidor), NeMo para el checkpoint BF16 en GPU. No se mencionan vLLM, llama.cpp ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput declarados: 49,0× tiempo real en CPU con 4 hilos (INT8) y 610,2× tiempo real en GPU (BF16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER Selaou | WER CV22 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Komz Pro v0.4 | 627 M | no disponible | 18,15 % (INT8) / 17,82 % (BF16) | 20,25 % / 19,67 % | CC BY 4.0 | Hugging Face (sherpa-onnx + NeMo) |
| Synapsr/bretagne-whisper-ct2 | no disponible | no disponible | 15,10 % | 17,14 % | no disponible | Hugging Face |
| Komz Pro v0.5 | no disponible | no disponible | no disponible (declara -15,52 pts en Vannetais ciego) | 15,87 % (declarado) | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros sistemas ASR en breton en la informacion proporcionada.

## Limitaciones y advertencias

- Version legacy: la model card indica que v0.4 esta superada por v0.5, que mejora en 7 de 7 benchmarks (incluyendo -15,52 puntos en Vannetais ciego y -2,57 en CV22 limpio); para nuevos despliegues se recomienda evaluar v0.5.
- Rendimiento desigual segun dominio: el WER en Public Gold Dev es muy superior (45,49 % BF16) al de radio (17,82 %), lo que sugiere sensibilidad al dominio y a la calidad de grabacion.
- Sesgos dialectales: aunque el corpus esta equilibrado por dialectos, el rendimiento en variantes como el Vannetais es notablemente peor (la propia v0.5 lo reporta como caso dificil).
- Riesgo de alucinacion: mitigado con VAD Silero en las pruebas declaradas, pero no se garantiza en audio fuera de dominio, con ruido o con musica sin VAD.
- Cobertura limitada a breton y frances; no soporta otros idiomas ni tareas distintas de ASR.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero exige citar al autor y conservar la licencia en redistribuciones.
- Los benchmarks son declarados por el autor y no estan verificados (`verified: false`); conviene replicarlos antes de adoptar el modelo en produccion.
- El modelo base NVIDIA Parakeet-TDT 0.6b v3 puede tener sus propias condiciones de uso que conviene revisar antes de redistribuir derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-pro-v4
- Version supersedente v0.5: https://huggingface.co/Synapsr/komz-pro-v0.5
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Proyecto Komz: https://komz.synapsr.io
- Referencia Whisper bretona: https://huggingface.co/Synapsr/bretagne-whisper-ct2
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Dataset Common Voice 22.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
