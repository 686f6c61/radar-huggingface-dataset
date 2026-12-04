# Synapsr/komz-mini-v3

## Resumen

Komz Mini v3 es un modelo de reconocimiento automatico del habla (ASR) especializado en breton (br) y frances (fr), desarrollado por Synapsr dentro de la familia Komz. Se construye como un ajuste fino del checkpoint NVIDIA FastConformer Hybrid (CTC + RNN-T) `nvidia/stt_fr_fastconformer_hybrid_large_pc`, adaptado para transcribir audio en bretón con un tokenizador BPE dedicado (Peurunvan) de 1.024 tokens. Resuelve el problema de la transcripcion automatica de una lengua minoritaria con pocos recursos, donde los modelos generalistas como Whisper presentan un rendimiento deficiente.

El modelo se distribuye empaquetado para `sherpa-onnx`, con pesos ONNX cuantizados a INT8 de solo 136,5 MB, lo que permite inferencia en CPU, dispositivos moviles y entornos sin GPU. Segun el autor, alcanza 86,3 veces tiempo real en 4 hilos de CPU y 1.458,9 veces en GPU BF16, con cero bucles de alucinacion en pruebas de silencio y musica.

La relevancia actual reside en su relacion tamano/rendimiento: supera en WER al modelo de referencia `Synapsr/bretagne-whisper-ct2` en el conjunto Public Gold (46,00 % frente a 52,21 %) con una huella 12 veces menor que Whisper Large-v3-Turbo. La version v3.0 se presenta como la release de produccion recomendada de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA FastConformer Hybrid (CTC + RNN-T) |
| Parametros totales | 115 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz mono, `feature_dim=80`) |
| Tipos de cuantizacion | INT8 (ONNX) y BF16 (NeMo) |
| Idiomas soportados | Breton (br) y frances (fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`) y NeMo (`.nemo`) |
| Tamano del paquete INT8 | 136,5 MB |
| Frecuencia de muestreo | 16 kHz mono PCM |
| Tokenizador | BPE dedicado bretón (Peurunvan) + frances, 1.024 tokens |
| Modelo base | `nvidia/stt_fr_fastconformer_hybrid_large_pc` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura FastConformer Hybrid de NVIDIA, que combina una cabeza CTC con una cabeza RNN-T sobre un encoder Conformer con atencion submuestreada. Esta doble cabeza permite elegir entre decodificacion CTC (mas rapida, valida para `sherpa-onnx`) y RNN-T (mayor precision, usada en la ruta NeMo). El checkpoint base es el modelo frances `stt_fr_fastconformer_hybrid_large_pc`, sobre el que se realiza el ajuste fino con un tokenizador bilingue especifico.

El corpus de entrenamiento asciende a 544,7 horas de audio curado: 452 h de radio bretona de seis emisoras generadas mediante consenso de doble arquitectura, 29,2 h de bretón Gold anotado por humanos y 14,2 h de radio francesa. El entrenamiento se realizo en dos etapas: una primera fase mixta completa y una segunda de pulido de alta precision sobre el conjunto Gold. No se menciona uso de RLHF ni DPO, al tratarse de una tarea ASR supervisada.

## Capacidades

- Transcripcion de voz a texto en bretón (variante Peurunvan) y frances.
- Manejo de cambio de codigo bilingue bretón-frances (10,71 % WER en prueba de radio con code-switching).
- Decodificacion CTC y RNN-T segun el runtime (sherpa-onnx o NeMo).
- Inferencia en CPU (INT8) y GPU (BF16).
- Integracion con VAD (Silero) para suprimir alucinaciones en silencio y musica (100 % PASS declarado).
- Sin bucles de alucinacion en las pruebas reportadas (0 loops).
- No soporta tool calling, agentes, vision ni audio de salida; es un modelo puramente ASR.

## Casos de uso

- Subtitulado de emisiones de radio y television en bretón: el modelo transcribe audio de 16 kHz con un WER del 19 % en radio Gold, adecuado para generar subtitulos asistidos por revision humana.
- Archivo y documentacion de patrimonio linguistico: digitalizacion de grabaciones historicas en bretón con un paquete INT8 de 136 MB desplegable en servidores sin GPU.
- Aplicaciones moviles de dictado en bretón: el tamano reducido y el soporte `sherpa-onnx` permiten empaquetar el modelo en apps iOS/Android con inferencia local.
- Transcripcion de reuniones bilingues bretón-frances: la capacidad de code-switching (10,71 % WER) permite procesar conversaciones mixtas sin segmentacion manual por idioma.
- Investigacion linguistica y corpus: generacion de transcripciones a gran escala para estudios de fonetica y lexico bretón, con cuantizacion INT8 que reduce coste de computo.
- Asistentes de voz para servicios publicos en Bretaña: integracion en IVR o chatbots de voz con VAD para evitar falsos positivos en silencios.
- Pipeline de accesibilidad: transcripcion en tiempo real (86,3 veces RT en 4 hilos de CPU) para subtitulado en directo de eventos locales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), sobre conjuntos de test estrictamente separados:

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Mini v3 (CPU INT8) | 136,5 MB | 86,3× RT CPU (4 hilos) | 19,02 % / 10,20 % | 46,00 % / 25,42 % | 22,52 % / 10,10 % | 0 |
| Komz Mini v3 (GPU BF16) | NeMo | 1.458,9× RT GPU | 18,76 % / 10,01 % | no disponible | 21,50 % / 9,24 % | 0 |
| `Synapsr/bretagne-whisper-ct2` (referencia) | 1.620 MB | 2,6× CPU / 54,9× GPU | 15,10 % / 8,51 % | 52,21 % / 29,79 % | 17,14 % / 11,79 % | 1 |

- Prueba de estres de code-switching frances (20 clips de radio): 10,71 % WER.
- Pruebas de silencio y musica con Silero VAD: 100 % PASS (cero alucinaciones).
- Perdida por cuantizacion BF16 a INT8: 0,26 puntos de WER (18,76 % a 19,02 %).

## Requisitos de hardware

- VRAM para BF16 en GPU: no disponible de forma explicita; con 115 M de parametros la huella es inferior a 1 GB.
- CPU: inferencia INT8 con 136,5 MB de pesos; funciona en cualquier CPU moderna con 4 hilos recomendados.
- GPU recomendadas: cualquier GPU NVIDIA compatible con NeMo (A100, H100, RTX 4090, RTX 3090, etc.) para la ruta BF16.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con al menos 1-2 GB de VRAM; tambien en CPU y moviles.
- Opciones de despliegue: `sherpa-onnx` (CPU, movil, escritorio) y NVIDIA NeMo (GPU BF16).
- Throughput declarado: 86,3 veces tiempo real en 4 hilos de CPU; 1.458,9 veces tiempo real en GPU BF16.
- Latencia: no disponible de forma numerica; la velocidad en tiempo real sugiere baja latencia para streaming por segmentos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER Public Gold | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Komz Mini v3 | 115 M | no disponible | 46,00 % | CC-BY-4.0 | Hugging Face, sherpa-onnx |
| `Synapsr/bretagne-whisper-ct2` | no disponible (1.620 MB) | no disponible | 52,21 % | no disponible | Hugging Face |
| Whisper Large-v3-Turbo | no disponible (1.620 MB) | no disponible | no disponible | no disponible | OpenAI / Hugging Face |
| `nvidia/stt_fr_fastconformer_hybrid_large_pc` (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Komz Mini v3 mejora a `bretagne-whisper-ct2` en Public Gold (46,00 % frente a 52,21 %) y en CER de Common Voice 22 (10,10 % frente a 11,79 %), aunque pierde en Selaou Gold Radio (19,02 % frente a 15,10 %) y en WER de Common Voice 22 (22,52 % frente a 17,14 %). Su ventaja principal es el tamano (12 veces menor que Whisper Large-v3-Turbo) y la ausencia de bucles de alucinacion.

## Limitaciones y advertencias

- Resultados de benchmarks declarados por el autor y marcados como no verificados; no hay validacion independiente.
- El WER en Public Gold Dev (46,00 %) es alto en terminos absolutos, lo que limita su uso sin revision humana en ese dominio.
- Rendimiento inferior a Whisper en Selaou Gold Radio y en WER de Common Voice 22, pese a superarlo en CER y en Public Gold.
- Cobertura limitada a bretón y frances; no soporta otros idiomas.
- Dependencia de la variante ortografica Peurunvan del bretón; otras convenciones pueden degradar la transcripcion.
- Requiere audio a 16 kHz mono; el remuestreo incorrecto puede afectar la calidad.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar los terminos del modelo base NVIDIA y de los datos de entrenamiento.
- Riesgo de alucinacion en audio no vocal mitigado con VAD, pero no eliminado en todos los escenarios.
- Sin soporte de tool calling, agentes ni multimodalidad; es exclusivamente ASR.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/komz-mini-v3
- Sitio del proyecto Komz: https://komz.synapsr.io
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo base NVIDIA: https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
- Modelo de referencia: https://huggingface.co/Synapsr/bretagne-whisper-ct2
- Dataset Common Voice 22.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
