# Nice0o0/RWKV7-G1n-2.9B-L2-FullDuplex

## Resumen

RWKV7-G1n-2.9B-L2-FullDuplex es un checkpoint de la fase 2 (L2, full-duplex) de un modelo de voz conversacional construido sobre el backbone RWKV-7 «G1n» de 2.9B parámetros (L=32, C=2560, V=65536), publicado por el usuario Nice0o0. El modelo resuelve el problema de la conversación de audio en tiempo real y dúplex completo: procesa flujo de audio continuo y decide, en cada franja temporal, si debe permanecer en silencio, responder, ignorar o marcar una intervención incompleta o interrumpida, mediante seis tokens de control dedicados.

El pipeline declarado es `audio-text-to-text`: un encoder SenseVoiceSmall (SAN-M, congelado) extrae representaciones de audio a 8,33 Hz que un proyector causal (`CausalAudioProjector`, 512d → 2560d) inyecta en RWKV-7. El repo incluye pesos cuantizados W8A16 (`.rwkvq`), BF16 sin cuantizar (`.pth`), un delta LoRA `r=32` independiente y un bundle ONNX + NumPy para inferencia sin PyTorch.

Su relevancia radica en que es una de las pocas implementaciones abiertas de full-duplex sobre una arquitectura recurrente (RWKV-7) con licencia Apache 2.0, con presupuesto de latencia verificado de 360 ms por franja y un consumo de VRAM de aproximadamente 5,3 GB, lo que permite despliegue en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (recurrente, no transformer) con encoder de audio SenseVoiceSmall SAN-M y proyector causal |
| Parametros totales | 2.9B (backbone RWKV-7 G1n; L=32, C=2560, V=65536) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65536 tokens (backbone `rwkv7-g1n-2.9b-20261212-ctx65536`) |
| Tipos de cuantizacion | W8A16 (`.rwkvq`), BF16 sin cuantizar (`.pth`), INT8 dinamico en el encoder ONNX |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rwkvq` (W8A16), `.pth` (BF16), `.npz` (LoRA delta y export NumPy), `.pt` (proyector FP32), `.onnx` (encoder) |

## Arquitectura y entrenamiento

El backbone es RWKV-7 G1n de 2.9B parámetros con 32 capas, dimensión de modelo 2560 y vocabulario de 65536 tokens. Sobre él se añade una rama de audio: el encoder congelado `FunAudioLLM/SenseVoiceSmall` (SAN-M) se exporta a ONNX con cuantización dinámica INT8 y alimenta un `CausalAudioProjector` entrenado en FP32 que proyecta de 512 a 2560 dimensiones a una tasa de 8,33 Hz. El frontend de audio es Kaldi 80-mel con LFR(7,6) y CMVN, empaquetado en NumPy puro.

El entrenamiento de la fase 2 (L2 Full-Duplex) se realizó sobre 500 conversaciones dual-canal en chino de `qualialabsAI/SmoothConv` (39,32 h de doble perspectiva, 3435 ventanas de entrenamiento y 180 de validación), con lookback causal estricto de 1,80 s y protocolo de franjas de 360 ms. Se reservan seis tokens de control (65530–65535): `a_start`, `a_end`, `incomplete`, `ignore`, `response` e `interrupted`, además de EOT=0. La progresión fue en tres etapas: Stage 2.1 (300 pasos, backbone congelado, val_loss 2.3048, ctrl3 86,1 %), Stage 2.2 (600 pasos con LoRA r=32, val_loss 1.6078, ctrl3 90,4 %) y Stage 2.3 (300 pasos con regularización de identidad en silencio `L_PID`, val_loss 1.5580, ctrl3 90,3 %). El delta LoRA (`r=32`, 192 matrices) y las seis filas de tokens de control se distribuyen por separado en `l2_delta.npz` y se fusionan sin pérdida en el backbone base (`max_mean_err = 7,35e-10`).

## Capacidades

- Conversación de audio full-duplex con decisión por franja temporal de 360 ms.
- Clasificación de estado conversacional en tres vías: `incomplete`, `ignore` y `response`, más `interrupted`.
- Reconocimiento de voz offline en modo `L2-Hybrid` mediante la cabeza CTC de SenseVoiceSmall en NumPy puro (vocabulario BPE de 25 055 tokens).
- Generación de texto y razonamiento en chino e inglés heredados del backbone RWKV-7 G1n.
- Estabilidad en silencios largos: 100 % de recuerdo exacto de dígitos tras 10,8 s y 21,6 s de silencio (30 y 60 franjas).
- Inferencia sin PyTorch mediante bundle ONNX + NumPy para el frontend de audio.
- Capacidad de código y razonamiento en chino del backbone base, preservada tras la regularización `L_PID`.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Atención al cliente por voz en tiempo real: el modelo gestiona turnos con decisión de respuesta, ignorar o interrumpir en franjas de 360 ms, adecuado para telefonía o chat de voz donde el usuario puede interrumpir al bot.
- Asistentes de voz locales en GPU de consumo: con aproximadamente 5,3 GB de VRAM total y licencia Apache 2.0, puede desplegarse en un equipo con RTX 5070 Ti para aplicaciones de escritorio o domótica sin depender de la nube.
- Transcripción y diarización de conversaciones dual-canal: el modo `L2-Hybrid` con cabeza CTC permite ASR offline sobre audio estéreo, útil para actas de reuniones o análisis de llamadas.
- Sistemas de agentes de voz con barge-in: los tokens `interrupted` e `incomplete` permiten detectar cuándo el usuario corta al sistema y ajustar la respuesta, escenario típico en interfaces conversacionales de atención sanitaria o soporte técnico.
- Evaluación de modelos full-duplex en investigación: el repo expone métricas de validación (ctrl3_overall 90,3 %, incomplete 96,7 %, ignore 88,9 %, response 70,1 %, interrupted 82,7 %) y scripts de fusión de LoRA, lo que facilita reproducir y comparar protocolos de dúplex.
- Procesamiento de audio en entornos sin PyTorch: el bundle ONNX + NumPy permite integrar el frontend y el encoder en servicios ligeros o contenedores mínimos donde no se quiere instalar el stack de PyTorch.
- Prototipado de diálogo chino-inglés con contexto largo: el backbone soporta 65536 tokens de contexto, útil para conversaciones extensas o documentos de referencia inyectados en el prompt.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Stage 2.3 val_loss | 1.5580 |
| ctrl3_overall (validación) | 90,3 % |
| incomplete (validación) | 96,7 % |
| ignore (validación) | 88,9 % |
| response (validación) | 70,1 % |
| interrupted (validación) | 82,7 % |
| Precisión 3-vías en diálogo estéreo no visto (cuantizado) | 85,4 % (incomplete 99,0 %, ignore 78,8 %, response 69,0 %) |
| Latencia por franja de 360 ms | 100,2–102,8 ms (~84 ms CPU SenseVoice + 15–19 ms GPU RWKV-7) |
| Margen tiempo real | 3,5× |
| VRAM total | ~5,3 GB / 12 GB |
| Recuerdo de dígitos tras silencio | 100 % tras 10,8 s y 21,6 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,92 GB solo para los pesos W8A16; ~5,3 GB totales en el entorno verificado (RTX 5070 Ti, 12 GB) incluyendo encoder ONNX y frontend.
- GPU recomendadas: RTX 5070 Ti (verificada por el autor), GPUs consumer con 8 GB o más para W8A16; para BF16 sin cuantizar (5,49 GB de pesos) se recomienda al menos 12 GB.
- Cabe en GPU consumer: sí, con W8A16 en GPUs de 8 GB o superiores; el autor lo validó en una RTX 5070 Ti.
- Opciones de despliegue: `RWKV-Infer4CUDA` para el `.rwkvq` W8A16; `RWKV-Full-Duplex` (servidor WebRTC local, `scripts/run_server.sh`); `rwkv_quantize` y PyTorch para el `.pth` BF16; bundle ONNX + NumPy sin PyTorch para el frontend de audio.
- Latencia y throughput: 100,2–102,8 ms por franja de 360 ms (3,5× de margen en tiempo real); el autor no reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7-G1n-2.9B-L2-FullDuplex | 2.9B | 65536 | RWKV-7 recurrente + audio full-duplex | Apache 2.0 | Hugging Face, 44 descargas |
| Backbone `rwkv7-g1n-2.9b-20261212-ctx65536` | 2.9B | 65536 | RWKV-7 texto | No disponible | Referenciado como base |
| FunAudioLLM/SenseVoiceSmall | No disponible | No disponible | Encoder de audio SAN-M | No disponible | Hugging Face |
| Modelos full-duplex de audio chino-inglés | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El dataset de entrenamiento es exclusivamente chino (500 conversaciones de `qualialabsAI/SmoothConv`), por lo que el comportamiento full-duplex en inglés no está validado, aunque el backbone declara soporte de en y zh.
- La precisión de la clase `response` en validación es del 70,1 % (69,0 % en diálogo no visto cuantizado), la más baja de las cuatro clases: riesgo de falsos negativos al decidir responder.
- El modelo es un checkpoint de fase 2 (L2) con solo 1200 pasos de entrenamiento en tres etapas; no hay evidencia de robustez en dominios distintos a conversación dual-canal.
- La fusión del delta LoRA requiere ejecutar `scripts/merge_l2_delta_to_pth.py` sobre el backbone base; el repo no distribuye los pesos base fusionados completos en el `.pth` (solo el mergeado de 5,49 GB), lo que complica la reproducibilidad si el backbone base cambia.
- El encoder SenseVoiceSmall se exporta con cuantización dinámica INT8; no se documenta la degradación de precisión de ASR respecto al modelo original en FP32.
- La licencia Apache 2.0 del repo no cubre necesariamente los pesos del backbone base ni del encoder SenseVoiceSmall, cuyas licencias no se detallan en la información disponible.
- No se documentan sesgos conocidos, tasas de alucinación ni comportamiento en idiomas distintos de zh y en.
- El modelo no incluye soporte documentado de tool calling ni de agentes multi-paso, por lo que no es adecuado para pipelines de herramientas sin capas adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Nice0o0/RWKV7-G1n-2.9B-L2-FullDuplex
- Repositorio RWKV-Full-Duplex: https://github.com/Nice0o0/RWKV-Full-Duplex
- Motor de inferencia RWKV-Infer4CUDA: https://github.com/Nice0o0/RWKV-Infer4CUDA
- Encoder SenseVoiceSmall: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Dataset SmoothConv: https://huggingface.co/datasets/qualialabsAI/SmoothConv
