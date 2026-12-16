# Nice0o0/RWKV7-G1n-2.9B-L2-FullDuplex

## Resumen

RWKV7-G1n-2.9B-L2-FullDuplex es un conjunto de pesos de la fase 2 (L2 Full-Duplex) para el proyecto RWKV-Full-Duplex, desarrollado por el usuario Nice0o0. Se trata de un adaptador sobre el backbone RWKV-7 G1n de 2.9B parametros (L=32, C=2560, V=65536) que habilita conversacion de audio full-duplex en tiempo real: el modelo escucha y responde de forma simultanea, gestionando interrupciones, silencios e incompletitud del habla del interlocutor mediante tokens de control.

El repositorio incluye los pesos cuantizados listos para ejecutar (W8A16 `.rwkvq`), los pesos BF16 sin cuantizar (`.pth`), un delta LoRA independiente con los tokens de control, un proyector de audio causal y un bundle ONNX + NumPy del frontend de audio basado en SenseVoiceSmall, todo ello pensado para inferencia sin PyTorch. Su relevancia radica en que demuestra un pipeline completo de ASR y generacion de respuesta full-duplex con latencia de ~100 ms por rodaja de 360 ms sobre una GPU de consumo (RTX 5070 Ti), con un margen de 3,5x respecto al presupuesto de tiempo real.

El modelo esta orientado a conversacion de voz en chino e ingles, con licencia Apache 2.0, y se distribuye como artefactos de investigacion y despliegue local para el framework RWKV-Full-Duplex.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (backbone G1n) + proyector de audio causal + encoder SenseVoiceSmall |
| Parametros totales | 2.9B (backbone); LoRA r=32 con 192 matrices en el delta L2 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65536 tokens (backbone base `rwkv7-g1n-2.9b-20261212-ctx65536`) |
| Tipos de cuantizacion | W8A16 (`.rwkvq`); BF16 sin cuantizar (`.pth`); INT8 dinamico ONNX para el encoder de audio |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rwkvq` (W8A16), `.pth` (BF16), `.npz` (LoRA + delta de tokens de control), `.pt`/`.npz` (proyector de audio), `.onnx` (encoder SenseVoice) |

## Arquitectura y entrenamiento

El backbone es RWKV-7 G1n de 2.9B parametros con L=32 capas, dimension C=2560 y vocabulario V=65536, un modelo de estado recurrente (no transformer) que permite inferencia con memoria constante. Sobre este backbone se entrena un proyector de audio causal (`CausalAudioProjector`) que mapea embeddings de 512 dimensiones del encoder SenseVoiceSmall a 2560 dimensiones del RWKV-7 a una frecuencia de 8,33 Hz. El frontend de audio usa un pipeline Kaldi de 80 mel + LFR(7,6) + CMVN, con un encoder ONNX de INT8 dinamico y una cabeza CTC de ASR en NumPy puro para el modo L2-Hybrid offline.

El entrenamiento de la fase 2 se realizo sobre 500 conversaciones full-duplex en chino de doble canal del dataset `qualialabsAI/SmoothConv` (39,32 h de perspectiva dual, 3.435 ventanas de entrenamiento y 180 de validacion, con lookback causal estricto de 1,80 s y protocolo de rodajas de 360 ms). Se introdujeron seis tokens de control en el rango 65530..65535 (`a_start`, `a_end`, `incomplete`, `ignore`, `response`, `interrupted`) mas EOT=0. El entrenamiento progreso en tres etapas sobre Colab L4: Stage 2.1 (300 pasos, backbone congelado, val_loss=2.3048, ctrl3_overall=86.1%), Stage 2.2 (600 pasos con LoRA r=32, val_loss=1.6078, ctrl3_overall=90.4%) y Stage 2.3 (300 pasos con regularizacion de identidad en silencio `L_PID`, val_loss=1.5580, ctrl3_overall=90.3%). El delta LoRA se fusiona sin perdidas en el backbone base con un error medio maximo de 7,35e-10.

## Capacidades

- Conversacion de audio full-duplex en tiempo real con gestion de interrupciones, silencios e incompletitud del habla.
- Clasificacion de estados de control mediante tokens dedicados: `incomplete` (96,7%), `ignore` (88,9%), `response` (70,1%) e `interrupted` (82,7%).
- ASR offline en modo L2-Hybrid mediante la cabeza CTC y el vocabulario BPE de 25.055 tokens.
- Generacion de texto en chino e ingles heredada del backbone RWKV-7 G1n.
- Razonamiento y generacion de codigo en chino (se verifica que el backbone mantiene sus capacidades tras el entrenamiento de la fase 2).
- Estabilidad ante silencios largos: 100% de recuerdo exacto de digitos tras 10,8 s (30 rodajas de silencio) y 21,6 s (60 rodajas).
- Inferencia sin PyTorch mediante el bundle ONNX + NumPy del frontend de audio.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de voz full-duplex en tiempo real: el modelo puede mantener una conversacion hablada continua con un usuario, detectando cuando el interlocutor ha terminado, cuando esta incompleto o cuando interrumpe, gracias a los tokens de control y a la latencia de ~100 ms por rodaja de 360 ms.
- Atencion al cliente telefónica automatizada: la capacidad de gestionar interrupciones y silencios permite conversaciones naturales multi-turno sin turnos rigidos, con contexto de hasta 65536 tokens en el backbone.
- Transcripcion y diarizacion offline: el modo L2-Hybrid con la cabeza CTC y el vocabulario BPE permite ASR sin GPU dedicada, usando solo el bundle ONNX + NumPy.
- Sistemas de agentes por voz con interrupcion: al soportar el token `interrupted`, el modelo puede integrarse en pipelines donde el usuario corrige o interrumpe al asistente a mitad de respuesta.
- Evaluacion de modelos full-duplex en investigacion: el repositorio incluye metricas de validacion y una comparativa de precision de control de tres vias (85,4% en dialogo estereo no visto), util para reproducir y comparar aproximaciones.
- Despliegue local en GPU de consumo: con ~5,3 GB de VRAM total y 3,5x de margen en tiempo real sobre una RTX 5070 Ti, es adecuado para prototipos y demos en estaciones de trabajo.
- Aplicaciones de accesibilidad: conversacion por voz en tiempo real para usuarios con movilidad reducida, con gestion de silencios largos verificada (100% de recuerdo exacto tras 21,6 s de silencio).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| val_loss Stage 2.1 | 2.3048 |
| val_loss Stage 2.2 | 1.6078 |
| val_loss Stage 2.3 | 1.5580 |
| ctrl3_overall Stage 2.1 | 86.1% |
| ctrl3_overall Stage 2.2 | 90.4% |
| ctrl3_overall Stage 2.3 | 90.3% |
| incomplete (Stage 2.3) | 96.7% |
| ignore (Stage 2.3) | 88.9% |
| response (Stage 2.3) | 70.1% |
| interrupted (Stage 2.3) | 82.7% |
| Precision control 3 vias, estereo no visto (cuantizado) | 85.4% (incomplete 99,0%, ignore 78,8%, response 69,0%) |
| Latencia por rodaja de 360 ms | 100,2 – 102,8 ms (~84 ms CPU SenseVoice + 15–19 ms GPU RWKV-7) |
| Margen tiempo real | 3,5x |
| Recuerdo exacto de digitos tras 10,8 s / 21,6 s de silencio | 100% / 100% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~2,92 GB solo para los pesos W8A16; ~5,3 GB de VRAM total en el entorno de verificacion (W8A16 + INT8 ONNX, sin PyTorch).
- GPU recomendadas: RTX 5070 Ti (verificada en la model card con 12 GB); cualquier GPU con al menos 6 GB de VRAM para el modo cuantizado.
- Cabe en GPU de consumo: si, verificada en RTX 5070 Ti con ~5,3 GB / 12 GB.
- Opciones de despliegue: RWKV-Infer4CUDA (para `.rwkvq`), RWKV-Full-Duplex (servidor WebRTC local en modo L2-Hybrid), ONNX Runtime para el encoder de audio, NumPy puro para la cabeza CTC. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~100,2–102,8 ms por rodaja de 360 ms (~84 ms CPU SenseVoice + 15–19 ms GPU RWKV-7); margen de 3,5x en tiempo real.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (RWKV full-duplex de audio) ni sus metricas.

## Limitaciones y advertencias

- El modelo esta entrenado sobre conversaciones en chino de `qualialabsAI/SmoothConv`; el soporte en ingles proviene del backbone base y no se detalla su rendimiento en audio en ingles.
- La precision de la clase `response` es la mas baja (70,1% en validacion, 69,0% en estereo no visto), lo que puede provocar respuestas prematuras o ausencias de respuesta en produccion.
- La precision de `ignore` en estereo no visto cae al 78,8%, por debajo del 88,9% de validacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto de investigacion sin validacion externa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de `FunAudioLLM/SenseVoiceSmall` para el encoder de audio, cuyos terminos deben verificarse por separado.
- La cuantizacion W8A16 puede introducir degradacion adicional frente a los pesos BF16; no se proporcionan metricas comparativas BF16 vs W8A16.
- La inferencia requiere el framework RWKV-Full-Duplex o RWKV-Infer4CUDA; no hay soporte documentado en ecosistemas estandar como vLLM o llama.cpp.
- El contexto de 65536 tokens es del backbone, pero el entrenamiento full-duplex se realizo con lookback causal de 1,80 s y rodajas de 360 ms, por lo que el comportamiento mas alla de esas ventanas no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Nice0o0/RWKV7-G1n-2.9B-L2-FullDuplex
- Repositorio RWKV-Full-Duplex: https://github.com/Nice0o0/RWKV-Full-Duplex
- Repositorio RWKV-Infer4CUDA: https://github.com/Nice0o0/RWKV-Infer4CUDA
- Dataset SmoothConv: https://huggingface.co/datasets/qualialabsAI/SmoothConv
- Encoder SenseVoiceSmall: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
