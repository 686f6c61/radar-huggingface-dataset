# Tamarillo/voice-deepfake-guard-tiny-en

## Resumen

Tamarillo/voice-deepfake-guard-tiny-en es un modelo de clasificación de audio especializado en la detección de voz sintética (anti-spoofing) y deepfakes de audio. Lo desarrolla Tamarillo y se construye sobre el backbone ntu-spml/distilhubert, un transformer destilado de HuBERT, con un total de 23.689.349 parámetros. Su propósito es discriminar entre audio real y audio generado por TTS, clonación de voz o conversión de voz, incluso cuando la señal ha pasado por códecs telefónicos o de VoIP.

La versión v2 se orienta a despliegue en el borde (edge) y en navegador: se distribuye en tres variantes ONNX (FP32, FP16 e INT8) con pesos de 50,6 MB en INT8 y 47,5 MB en FP16, y alcanza 23,0 ms por segundo de audio en CPU con INT8 (RTF = 0,0230). Está pensado como reemplazo directo en una línea de los pipelines `audio-classification` de Hugging Face, con `id2label = {0: "fake", 1: "real"}`, y sin necesidad de `trust_remote_code`.

El modelo se publica bajo licencia Apache-2.0 y está entrenado y evaluado únicamente en inglés. Su relevancia actual reside en la combinación de tamaño reducido, latencia inferior a 25 ms y endurecimiento frente a códecs telefónicos, lo que lo hace apto para sidecars en agentes de voz en tiempo real y para inferencia WASM en el navegador con Transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (DistilHuBERT, 3 estados fusionados: CNN + 2 capas transformer, con `use_weighted_layer_sum=True`) |
| Parametros totales | 23.689.349 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de audio; ventana de inferencia no especificada en la información) |
| Tipos de cuantizacion | FP32, FP16, INT8 dinámica (ONNX) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32, FP16, INT8) |

## Arquitectura y entrenamiento

El modelo parte de ntu-spml/distilhubert, un backbone transformer destilado de HuBERT orientado a representaciones de habla. Sobre él se añade una cabeza de clasificación binaria (`fake`/`real`). La arquitectura descrita en la model card indica tres estados fusionados: una etapa CNN seguida de dos capas transformer, con agregación ponderada de capas (`use_weighted_layer_sum=True`) nativa. No requiere código remoto para cargarse en `transformers>=4.36`.

El entrenamiento combina varios conjuntos: el corpus propio Tamarillo/voice-deepfake-codecs-2026 (3.770 muestras emparejadas de clones y conversión de voz de 2025-2026, nueve códecs limpios/PSTN/VoIP vía ffmpeg y un split OOD balanceado de 800 muestras de Kokoro-82M), junto con jungjee/asvspoof5, SpeechAntiSpoofingBenchmarks/CD-ADD, SpeechAntiSpoofingBenchmarks/CVoiceFake_small, edinburghcstr/ami, PolyAI/minds14 y openslr/librispeech_asr. La model card menciona endurecimiento frente a RawBoost y códecs telefónicos. No se detalla el número total de tokens de audio ni si hubo RLHF o DPO (no aplicable habitualmente en clasificación). Se incluye una temperatura de calibración opcional T = 1,6584 guardada en `calibration.json`.

## Capacidades

- Clasificación binaria de audio en dos clases: `fake` (voz sintética) y `real` (voz genuina).
- Detección de deepfakes de audio generados por TTS, clonación de voz y conversión de voz.
- Robustez frente a códecs telefónicos y de VoIP (PSTN, ffmpeg) y frente a aumentos tipo RawBoost.
- Inferencia en tiempo real: menos de 25 ms por segundo de audio en CPU con INT8.
- Exportación ONNX con paridad de argmax del 100 % frente a PyTorch FP32 en una comprobación de 32 muestras de TTS comercial (Δp máximo de 0,00029 en FP16 y 0,00754 en INT8).
- Compatibilidad con Transformers.js para inferencia WASM en navegador (aproximadamente 47 MB en FP16).
- Integración como sidecar en agentes de voz y en pipelines de `audio-classification` de Hugging Face.
- Soporte de integraciones con NeMo y MCP a través del SDK Python `tamarillo-guardrails`.
- No soporta tool calling, agentes multi-paso, visión ni audio de entrada más allá de la clasificación; no es un modelo generativo.

## Casos de uso

- Detección de fraude en llamadas telefónicas: el modelo clasifica segmentos de audio de 1 segundo con RTF de 0,0230 en CPU, lo que permite analizar llamadas en curso y marcar posibles voces sintéticas en tiempo real dentro de centralitas o pasarelas VoIP.
- Sidecar de seguridad en agentes de voz: integrado junto a un agente conversacional, analiza cada turno del usuario (ventana de audio corta) y activa alertas cuando la voz entrante parece sintética, con latencia inferior a 25 ms que no rompe la conversación.
- Moderación de contenido en plataformas de audio: procesa cargas de podcasts, notas de voz o mensajes de usuarios para etiquetar posibles deepfakes antes de su publicación, aprovechando la resistencia a códecs y a la recompresión.
- Verificación en el navegador: mediante Transformers.js y el export ONNX de 47,5 MB, se puede ejecutar la detección en el cliente (WASM) sin enviar el audio a un servidor, útil para herramientas de periodismo o verificación de filtraciones.
- Forense de medios y análisis de cadena de custodia: el modelo forma parte de una suite multimodal de forense (Multimodal Forensics Suite) para triaje inicial de evidencias de audio antes de un análisis más profundo con modelos mayores (`small-en` o `base`).
- Filtrado previo en pipelines de ASR y biometría: descartar o marcar audio sintético antes de alimentar sistemas de reconocimiento de habla o de verificación de hablante, reduciendo ataques de spoofing en autenticación por voz.
- Control de calidad en generación de voz: detectar si un TTS propio produce salidas demasiado reconocibles como sintéticas en dominios concretos, usando el modelo como discriminador de referencia en pruebas de regresión.

## Benchmarks y rendimiento

Resultados reportados en la model card para la versión v2 (PyTorch FP32; EER menor es mejor, AUC mayor es mejor):

| Suite / conjunto | EER v2 | AUC v2 | EER v1 (referencia) |
|---|---|---|---|
| 4-Suite Strict Zero-Touch OOD [Z4] | 14,61 % | 0,9216 | 16,80 % |
| 5-Suite Public Mean [5S] | 14,74 % | 0,9228 | 16,70 % |
| In-The-Wild | 8,65 % | No disponible | 15,80 % |
| ASVspoof2021_LA (telefonía) | 23,45 % | No disponible | 26,35 % |
| DFADD | 6,49 % | No disponible | 8,32 % |
| ASVspoof5 | 15,25 % | No disponible | 16,30 % |
| Kokoro-82M (held-out) | 32,27 % | No disponible | 34,86 % |
| Commercial TTS (estudio limpio) | 19,83 % | No disponible | 16,72 % |

Rendimiento de inferencia en CPU (ONNX, audio de 1,0 s):

| Variante | Tamaño | Latencia | RTF |
|---|---|---|---|
| FP32 ONNX | No disponible | 26,2 ms | No disponible |
| FP16 ONNX | 47,5 MB | No disponible | No disponible |
| INT8 ONNX | 50,6 MB | 23,0 ms | 0,0230 |

Comparación de latencia FP32 frente a otros detectores: 1,96× más rápido que mo-thecreator (51,3 ms) y 5,48× más rápido que Gustking (143,4 ms).

Puntos de operación con umbral por defecto de 0,50 (argmax): 1,9 % de FPR en hablantes reales y 40,0 % de recall de fake en TTS comercial limpio; 34,0 % de FPR real y 99,4 % de recall de fake en DFADD; 1,6 % de FPR real y 57,5 % de recall de fake en In-The-Wild.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; el modelo cabe holgadamente en cualquier GPU consumer. En CPU, el ONNX INT8 requiere muy poca memoria (decenas de MB).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100 para inferencia.
- Cabe en GPU consumer: sí, en todas las gamas; también en dispositivos de borde y en navegador vía WASM.
- Opciones de despliegue: `transformers` (pipeline `audio-classification`), ONNX Runtime (FP32, FP16, INT8), Transformers.js para navegador, SDK `tamarillo-guardrails` (ONNX) e integraciones NeMo/MCP. Compatible con endpoints de Hugging Face.
- Latencia y throughput: 23,0 ms por segundo de audio en CPU con INT8 (RTF = 0,0230); 26,2 ms en FP32; menos de 25 ms para sidecars en tiempo real.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Contexto | [Z4] EER / AUC | [5S] EER / AUC | CPU INT8 @ 1,0 s | Licencia |
|---|---|---|---|---|---|---|---|
| voice-deepfake-guard-tiny-en (este) | distilhubert | 23,7 M | No disponible | 14,61 % / 0,9216 | 14,74 % / 0,9228 | 23,0 ms | Apache-2.0 |
| voice-deepfake-guard-small-en | hubert-base-ls960 | 94,6 M | No disponible | 11,07 % / 0,9461 | 10,79 % / 0,9488 | 32,7 ms | Apache-2.0 |
| voice-deepfake-guard-base | wav2vec2-xls-r-300m | 315,7 M | No disponible | 7,05 % / 0,9659 | 8,36 % / 0,9576 | 77,1 ms | Apache-2.0 |
| mo-thecreator/Deepfake-audio-detection | No disponible | No disponible | No disponible | No disponible | No disponible | 51,3 ms (FP32) | No disponible |
| Gustking (detector de referencia) | No disponible | No disponible | No disponible | No disponible | No disponible | 143,4 ms (FP32) | No disponible |

## Limitaciones y advertencias

- Solo admite inglés; el rendimiento en otros idiomas no está validado y probablemente degrade.
- El umbral por defecto de 0,50 produce un recall de fake bajo (40,0 %) en TTS comercial limpio, con un FPR de 1,9 %; es necesario calibrar el umbral sobre el canal objetivo si se prioriza el recall.
- Las puntuaciones softmax no están calibradas; se ofrece una temperatura opcional T = 1,6584 en `calibration.json`.
- La versión v1 del mismo modelo obtiene mejor EER en TTS comercial limpio (16,72 % frente a 19,83 % en v2); los modelos `small-en` y `base` de la misma familia logran EER sustancialmente menores en [Z4] (11,07 % y 7,05 %).
- El EER en ASVspoof2021_LA es relativamente alto (23,45 %), lo que limita su uso como única defensa en entornos telefónicos ruidosos.
- Riesgo de falsos positivos con voces procesadas, códecs agresivos o audio de baja calidad; conviene combinar con otras señales.
- No es un modelo generativo: no razona, no genera texto ni admite tool calling; su única salida es la clasificación binaria.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el autor no ofrece garantías sobre el rendimiento en dominios no cubiertos por el entrenamiento.
- El corpus de entrenamiento incluye generadores de 2025-2026; la generalización a generadores futuros no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/voice-deepfake-guard-tiny-en
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/voice-deepfake-guard-demo
- Suite de forense multimodal: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset propio: https://huggingface.co/datasets/Tamarillo/voice-deepfake-codecs-2026
- Modelo base: https://huggingface.co/ntu-spml/distilhubert
- Modelo comparable small-en: https://huggingface.co/Tamarillo/voice-deepfake-guard-small-en
- Modelo comparable base: https://huggingface.co/Tamarillo/voice-deepfake-guard-base
- Detector de referencia para drop-in: https://huggingface.co/mo-thecreator/Deepfake-audio-detection
- Detector de referencia V2: https://huggingface.co/MelodyMachine/Deepfake-audio-detection-V2
