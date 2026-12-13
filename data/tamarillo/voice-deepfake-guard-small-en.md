# Tamarillo/voice-deepfake-guard-small-en

## Resumen

Tamarillo/voice-deepfake-guard-small-en es un clasificador de audio especializado en la deteccion de voz sintetica (audio deepfake) y anti-spoofing, desarrollado por Tamarillo. Se construye sobre el backbone facebook/hubert-base-ls960 y se presenta como sustituto directo de una linea en pipelines de `audio-classification` de Hugging Face, con `id2label = {0: "fake", 1: "real"}`. Resuelve el problema de verificar la autenticidad de una locucion en escenarios de seguridad de voz, forense de agentes y pasarelas de voz en tiempo real.

La version v2 incorpora un backbone HuBERT-Base con fusion de 13 estados (CNN mas 12 capas transformer) y `use_weighted_layer_sum=True`, sin `trust_remote_code`. El modelo tiene 94,6 millones de parametros y esta entrenado especificamente para ingles, con endurecimiento frente a codecs telefonicos y aumentacion RawBoost. Se distribuye en formato ONNX con paridad de argmax completa (INT8 y FP16) ademas de safetensors, lo que permite inferencia en CPU con latencias declaradas de 32,7 ms por segundo de audio en INT8.

Su relevancia actual radica en que ofrece un detector pequeno (3,3 veces menor que alternativas como Gustking) con mejor EER en ASVspoof5 que modelos mas grandes, bajo licencia Apache-2.0 y con despliegue en CPU economicamente viable. Esto lo situa como candidato para integrarse en pasarelas de agentes de voz y microservicios de verificacion sin depender de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT-Base (transformer) con fusion de 13 estados (CNN + 12 capas transformer) y `use_weighted_layer_sum=True` |
| Parametros totales | 94.569.103 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clasificador de audio; ventana de inferencia por fragmento, no contexto de texto) |
| Tipos de cuantizacion | ONNX INT8 (122,2 MB) y ONNX FP16 (189,4 MB); pesos safetensors en el repo |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de facebook/hubert-base-ls960, un transformer de HuBERT preentrenado de forma auto-supervisada sobre habla, y anade una cabeza de clasificacion binaria (fake/real). La innovacion declarada en la v2 es la fusion de los 13 estados ocultos (salida CNN mas las 12 capas transformer) mediante suma ponderada de capas, lo que aprovecha informacion acustica de baja y alta jerarquia simultaneamente. El cambio desde wav2vec2-base a HuBERT-Base se justifica porque el GroupNorm de wav2vec2 desbordaba en FP16 y fallaba en INT8, mientras que HuBERT permite cuantizacion INT8 con paridad de argmax del 100 % (max Δp = 0,00660) y FP16 (max Δp = 0,00020).

El entrenamiento combina varios corpus de deteccion de spoofing y habla: Tamarillo/voice-deepfake-codecs-2026 (3.770 clones y conversiones de voz de 2025-2026 mas 9 codecs limpios/PSTN/VoIP y 800 muestras OOD de Kokoro-82M), jungjee/asvspoof5, SpeechAntiSpoofingBenchmarks/CD-ADD, SpeechAntiSpoofingBenchmarks/CVoiceFake_small, edinburghcstr/ami, PolyAI/minds14 y openslr/librispeech_asr. Se aplica aumentacion RawBoost y endurecimiento frente a codecs telefonicos. La model card menciona un factor de temperatura opcional de calibracion T = 0,8897 guardado en `calibration.json`. No se detalla el numero exacto de tokens de audio ni si hubo RLHF/DPO (no aplicable a un clasificador).

## Capacidades

- Clasificacion binaria de audio como `fake` o `real` (voz sintetica frente a voz genuina).
- Deteccion de deepfakes de voz generados por TTS y conversion de voz de ultima generacion (clones 2025-2026).
- Robustez frente a codecs telefonicos y VoIP (PSTN, ffmpeg) y aumentacion RawBoost.
- Inferencia en CPU en tiempo real: 32,7 ms por segundo de audio en INT8.
- Compatibilidad con pipelines `transformers` `audio-classification` sin `trust_remote_code`.
- Exportacion ONNX con paridad de argmax completa (INT8 y FP16).
- Capacidades multilingues: no disponibles (solo ingles).
- Tool calling / function calling: no disponible (no es un modelo generativo).
- Modo thinking, vision o audio generativo: no disponible.

## Casos de uso

- Verificacion de autenticidad en pasarelas de agentes de voz: el modelo se inserta como filtro previo en un gateway de voz para etiquetar cada fragmento de audio entrante como real o sintetico, con 32,7 ms por segundo de audio en CPU, lo que permite operar en tiempo real sin GPU.
- Forense de audio en investigaciones: analisis de grabaciones telefonicas o mensajes de voz para determinar si la locucion es sintetica, apoyandose en el rendimiento declarado en ASVspoof5 (EER 9,65 %) y ASVspoof2021_LA (EER 14,40 %).
- Moderacion de contenido en plataformas de mensajeria: clasificacion automatica de notas de voz subidas por usuarios para detectar campañas de suplantacion o fraude, con umbral calibrado segun el canal.
- Deteccion de fraude en atencion al cliente telefonica: verificacion de llamadas entrantes en centros de contacto para identificar voces clonadas antes de procesar operaciones sensibles.
- Microservicio de seguridad en produccion: despliegue como contenedor ONNX INT8 (122,2 MB) detras de una API, con throughput alto en CPU y sin dependencia de aceleradores.
- Validacion en pipelines de datos de habla: filtrado de corpus de entrenamiento para eliminar muestras sinteticas antes de usarlas en el entrenamiento de modelos ASR o TTS.
- Integracion en SDK de guardrails: uso a traves de `tamarillo-guardrails` (SDK Python ONNX) con integraciones NeMo/MCP para anadir comprobaciones de autenticidad de voz en flujos de agentes.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor. EER menor es mejor; AUC mayor es mejor.

| Benchmark | EER | AUC | Notas |
|---|---|---|---|
| Strict Zero-Touch [Z4] (4 suites) | 11,07 % | 0,9461 | v1: 12,40 % / 0,9386 |
| Public Mean [5S] (5 suites) | 10,79 % | 0,9488 | v1: 12,05 %; Gustking: 13,96 % |
| ASVspoof5 Eval | 9,65 % | 0,959 | Gustking: 21,75 % |
| ASVspoof2021_LA (telefonia) | 14,40 % | no disponible | mejora de -5,95 pp frente a v1 (20,35 %) |
| DFADD | 1,99 % | no disponible | v1: 3,47 % |
| Kokoro-82M OOD (held-out) | 35,35 % | no disponible | v1: 45,70 % |

Puntos de operacion declarados con umbral por defecto 0,50: 2,1 % FPR de hablante real / 32,3 % recall de fake en TTS comercial limpio; 0,4 % FPR / 93,1 % recall en DFADD; 0,9 % FPR / 61,2 % recall en In-The-Wild.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo es pequeno (94,6 M de parametros) y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB libres (RTX 4090, A100, H100); no requiere acelerador para el modo CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: `transformers` (pipeline `audio-classification`), ONNX Runtime (INT8/FP16), SDK `tamarillo-guardrails`, integraciones NeMo/MCP. No se mencionan vLLM, llama.cpp ni Ollama (no aplicables a un clasificador de audio).
- Latencia y throughput: 32,7 ms por segundo de audio en CPU INT8 (1,56 veces mas rapido que la v1 small-en de 50,9 ms y 1,57 veces mas rapido que mo-thecreator); 23,0 ms en el tier tiny-en.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Ambito | EER [Z4] | EER [5S] | CPU INT8 @ 1 s | Licencia |
|---|---|---|---|---|---|---|---|
| Tamarillo/voice-deepfake-guard-small-en (este) | hubert-base-ls960 | 94,6 M | Ingles | 11,07 % | 10,79 % | 32,7 ms | apache-2.0 |
| Tamarillo/voice-deepfake-guard-tiny-en | distilhubert | 23,7 M | Ingles | 14,61 % | 14,74 % | 23,0 ms | apache-2.0 (segun familia) |
| Tamarillo/voice-deepfake-guard-base | wav2vec2-xls-r-300m | 315,7 M | Multilingue | 7,05 % | 8,36 % | 77,1 ms | apache-2.0 (segun familia) |
| Gustking (referencia citada) | no disponible | ~3,3x mayor | no disponible | 12,01 % | 13,96 % | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta validado.
- El umbral por defecto de 0,50 produce bajo recall (32,3 %) en TTS comercial limpio; es necesario calibrar el umbral con audio del canal objetivo.
- Las puntuaciones softmax del pipeline no estan calibradas; se ofrece temperatura opcional T = 0,8897.
- Riesgo de falsos positivos en audio con ruido, codecs agresivos o condiciones acusticas no representadas en el entrenamiento.
- El rendimiento OOD en generadores no vistos (por ejemplo, Kokoro-82M, EER 35,35 %) es notablemente peor que en distribuciones de entrenamiento.
- Es un clasificador binario, no un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso por si mismo.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento subyacentes para usos derivados.
- Las cifras de benchmarks proceden de la model card del autor y no se han verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/voice-deepfake-guard-small-en
- Demo interactiva en navegador (WASM): https://huggingface.co/spaces/Tamarillo/voice-deepfake-guard-demo
- Suite forense multimodal: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK Python ONNX `tamarillo-guardrails`: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset companero: https://huggingface.co/datasets/Tamarillo/voice-deepfake-codecs-2026
- Modelo base: https://huggingface.co/facebook/hubert-base-ls960
- Tier tiny: https://huggingface.co/Tamarillo/voice-deepfake-guard-tiny-en
- Tier base multilingue: https://huggingface.co/Tamarillo/voice-deepfake-guard-base
