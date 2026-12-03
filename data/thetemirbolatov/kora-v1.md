# thetemirbolatov/kora-v1

## Resumen

Kora v1 es un modelo de detección de deepfakes de audio y anti-spoofing acústico especializado en ruso, desarrollado por Muhammad Temirbolatov (@thetemirbolatov) y publicado en Hugging Face bajo licencia Apache 2.0. Se construye mediante fine-tuning de `microsoft/wavlm-base` (94,7 millones de parámetros) al que se añade una cabeza de clasificación binaria de secuencia que distingue entre voz humana real (`REAL_HUMAN`, etiqueta 0) y voz sintética generada por IA (`DEEPFAKE_AI`, etiqueta 1). Su rasgo diferencial frente a otros sistemas de anti-spoofing es que está entrenado para operar en condiciones de telecomunicación degradadas: códecs de mensajería de bajo bitrate (Opus), canales celulares de banda estrecha y ruido ambiente de micrófono.

El modelo aborda un problema concreto de seguridad: la detección de fraude por voz clonada en llamadas telefónicas y mensajes de voz en ruso, un vector de ataque en auge en el ámbito de la banca y la atención al cliente. Al estar basado en WavLM-base, mantiene un tamaño contenido (~378 MB en safetensors, 1,1 GB de repositorio completo) que permite inferencia de baja latencia en dispositivo sin transmitir audio sensible a servidores externos.

La ventana de contexto acústica es de 4,0 segundos (64.000 muestras a 16 kHz), por lo que para grabaciones más largas se recomienda ventaneo deslizante con promediado de probabilidades. Es relevante ahora porque la clonación de voz accesible (TTS neuronales y conversión de voz) ha democratizado el fraude telefónico, y las soluciones de detección específicas por idioma y canal son escasas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM-base (transformer de representación de voz auto-supervisado) con cabeza de clasificación binaria de secuencia |
| Parametros totales | 94.579.314 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4,0 segundos de audio (64.000 muestras a 16 kHz) |
| Tipos de cuantizacion | no disponible (entrenado y publicado en FP32, admite FP16) |
| Idiomas soportados | ruso (`ru`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Frecuencia de muestreo de entrada | 16.000 Hz, mono PCM |
| Tarea | Clasificación binaria de audio (0: humano, 1: sintético) |
| Modelo base | microsoft/wavlm-base |
| Tamaño del modelo | ~378 MB (safetensors); repositorio de 1,1 GB |
| Precisión | FP32 / FP16 |

## Arquitectura y entrenamiento

Kora v1 reutiliza el backbone WavLM-base, un transformer de representación de voz preentrenado de forma auto-supervisada que procesa formas de onda crudas a 16 kHz y produce representaciones robustas frente a ruido y variabilidad de hablante. Sobre él se añade una cabeza de clasificación de secuencia binaria que se fine-tunea para la tarea de anti-spoofing. No es un modelo generativo: no produce texto ni audio, sino una probabilidad por clase (`REAL_HUMAN` / `DEEPFAKE_AI`).

El corpus de entrenamiento consta de 16.706 segmentos de audio balanceados (8.353 humanos auténticos y 8.353 sintéticos), divididos 90/10 en entrenamiento (15.035) y validación (1.671). Las voces auténticas provienen de corpus rusos abiertos (RuLibriSpeech, SberDevices Golos) con diversidad de hablantes, dispositivos y prosodia. Las sintéticas se generaron con Silero TTS v4 y Microsoft Neural TTS con perturbaciones aleatorias de tono y velocidad. Ambos clases pasaron por un pipeline estocástico de degradación acústica antes del entrenamiento: compresión de mensajería vía libopus a 8, 12 y 16 kbps (35 %), filtrado de banda telefónica 300–3.400 Hz con ruido de línea (30 %), ruido gaussiano aditivo y variaciones de ganancia de −6 a +6 dB (20 %), y referencia limpia sin comprimir (15 %). El entrenamiento se realizó durante 3 épocas (2.820 pasos) con AdamW (lr=3e-5, batch 16, precisión mixta FP16).

## Capacidades

- Detección binaria de voz sintética frente a voz humana real en audio en ruso.
- Robustez ante compresión de códecs de mensajería (Opus a 8, 12 y 16 kbps).
- Funcionamiento en canales telefónicos de banda estrecha (300–3.400 Hz) con ruido de línea.
- Tolerancia a ruido de micrófono y variaciones de ganancia (−6 a +6 dB).
- Inferencia de baja latencia en dispositivo (sin envío de audio a servidores externos).
- Procesamiento de grabaciones largas mediante ventaneo deslizante de 4 segundos con promediado de probabilidades.
- Generalización zero-shot limitada a sintetizadores no vistos (evaluada con KittenTTS-2).
- No soporta tool calling, agentes, visión, audio generativo ni capacidades multilingües más allá del ruso.

## Casos de uso

- **Detección de fraude telefónico en banca:** integrado en la pasarela de voz del call center, el modelo analiza en tiempo real los primeros 4 segundos de cada llamada y marca como sospechosa la voz sintética antes de autorizar operaciones sensibles, aprovechando su entrenamiento específico en canales celulares y códecs de telefonía.
- **Verificación de mensajes de voz en mensajería:** al recibir una nota de voz de Telegram o WhatsApp, el sistema decodifica el Opus, remuestrea a 16 kHz y aplica ventanas de 4 segundos con promediado; el modelo está entrenado precisamente con compresión libopus de 8–16 kbps, que es el escenario real de estos mensajes.
- **Moderación de contenido en plataformas de audio en ruso:** filtrado automático de audios generados por TTS en foros, podcasts o redes sociales, usando ventaneo deslizante para grabaciones largas y umbral de probabilidad configurable según la política de la plataforma.
- **Autenticación de voz en atención al cliente:** capa adicional de seguridad en sistemas de verificación biométrica, detectando intentos de suplantación con voz clonada antes de contrastar la huella vocal legítima del usuario.
- **Análisis forense de grabaciones:** peritaje de audios aportados como prueba, aplicando el modelo por segmentos de 4 segundos y agregando las probabilidades para emitir un veredicto sobre la autenticidad de la grabación.
- **Protección de personas mayores frente a estafas:** integrado en aplicaciones móviles de filtrado de llamadas, el modelo se ejecuta en el dispositivo (378 MB en safetensors, FP16) y alerta al usuario cuando detecta voz sintética en una llamada entrante, sin que el audio salga del teléfono.
- **Monitorización de campañas de desinformación:** procesamiento por lotes de grandes volúmenes de audio ruso procedente de redes sociales para identificar locuciones sintéticas y priorizar la revisión humana.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Audio anti-spoofing | Kora-RU-Telecom-Eval (custom) | Validation Accuracy | 1,00 (100 %) |
| Audio anti-spoofing | Kora-RU-Telecom-Eval (custom) | Validation F1 | 1,0000 |
| Detección zero-shot | KittenTTS-2 (sintetizador no visto) | Zero-shot accuracy | 75,0 % |

Evolución del entrenamiento declarada por el autor:

| Época | Paso | Training loss | Validation loss | Validation accuracy | Validation F1 |
|---|---|---|---|---|---|
| 1 | 940 | 0,011800 | 0,000328 | 100,00 % | 1,0000 |
| 2 | 1880 | 0,002200 | 0,000119 | 100,00 % | 1,0000 |
| 3 | 2820 | 0,000100 | 0,000074 | 100,00 % | 1,0000 |

No se han publicado resultados en benchmarks estándar de la literatura (ASVspoof, MMLU, HumanEval, GSM8K u otros) en la información disponible. El 100 % de accuracy y F1 en validación debe interpretarse con cautela: el conjunto de validación procede de la misma distribución de degradación y sintetizadores que el entrenamiento, y el resultado perfecto sugiere posible sobreajuste o fuga de información entre splits.

## Requisitos de hardware

- **VRAM estimada:** el modelo tiene 94,7 M de parámetros; en FP32 ocupa ~378 MB y en FP16 ~189 MB. La inferencia en FP16 requiere menos de 1 GB de VRAM incluyendo activaciones y buffers.
- **GPU recomendadas:** cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU para inferencia por lotes pequeños.
- **Consumer GPU:** sí, cabe holgadamente en cualquier GPU con 2 GB o más de VRAM, e incluso en CPU con latencia aceptable para ventanas de 4 segundos.
- **Despliegue:** compatible con `transformers` (AutoModelForAudioClassification), y desplegable con TGI, vLLM (soporte de audio según versión), ONNX Runtime o TorchScript. No se documenta soporte GGUF ni llama.cpp en la información disponible.
- **Latencia y throughput:** no se han publicado mediciones de latencia ni throughput en la información disponible. El autor afirma inferencia de baja latencia en dispositivo, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Tarea |
|---|---|---|---|---|---|
| Kora v1 | 94,7 M | 4 s de audio | Ruso | Apache 2.0 | Anti-spoofing binario |
| AASIST (referencia académica) | ~0,3 M | variable | Multilingüe | MIT (código) | Anti-spoofing binario |
| WavLM-base (base) | 94,7 M | variable | Multilingüe | MIT | Representación de voz |
| RawNet2 (referencia académica) | ~20 M | variable | Multilingüe | no disponible | Anti-spoofing binario |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer una comparación cuantitativa con AASIST o RawNet2 sobre ASVspoof. La comparativa se limita a parámetros, contexto y licencia. Kora v1 se distingue por su especialización en ruso y en canales de telecomunicación degradados, frente a los sistemas académicos que se evalúan mayoritariamente en condiciones limpias.

## Limitaciones y advertencias

- **Sobreajuste probable:** el 100 % de accuracy y F1 en validación con solo 3 épocas y un conjunto de validación de la misma distribución que el entrenamiento es una señal de alarma; el rendimiento en producción probablemente será inferior.
- **Sintetizadores fuera de distribución:** el propio autor advierte que la detección puede degradarse frente a conversión de voz en tiempo real (RVC) y clonadores zero-shot por difusión o flow-matching (F5-TTS, XTTS-v2), no representados en el entrenamiento. La accuracy zero-shot del 75 % con KittenTTS-2 confirma esta caída.
- **Solo ruso:** el modelo está entrenado exclusivamente con habla rusa; no se ha evaluado su comportamiento en otros idiomas y probablemente falle en ellos.
- **Ventana de 4 segundos:** grabaciones más largas requieren ventaneo manual con promediado; no hay gestión automática de contexto largo.
- **Riesgo de falsos positivos:** voces con prosodia atípica, patologías del habla, acentos marcados o audio muy degradado podrían clasificarse erróneamente como sintéticas.
- **Sin benchmarks estándar:** no hay resultados en ASVspoof ni en conjuntos públicos de referencia, lo que impide comparar de forma rigurosa con el estado del arte.
- **Licencia Apache 2.0:** permite uso comercial, pero el autor no ofrece garantías ni asume responsabilidad sobre el rendimiento en producción.
- **Datos de entrenamiento:** las voces sintéticas se generaron con Silero TTS v4 y Microsoft Neural TTS; el modelo puede tener sesgo hacia los artefactos acústicos de estos motores concretos y no detectar otros.
- **Fecha de creación:** la model card figura creada en 2026-11-27, lo que puede indicar metadatos inconsistentes o una fecha futura respecto a la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thetemirbolatov/kora-v1
- Perfil del autor: https://huggingface.co/thetemirbolatov
- Modelo base WavLM-base: https://huggingface.co/microsoft/wavlm-base
- Repositorio de WavLM (Microsoft): https://github.com/microsoft/unilm/tree/master/wavlm
- Paper de WavLM: https://arxiv.org/abs/2110.13900
- Dataset RuLibriSpeech: no disponible en la información proporcionada
- Dataset SberDevices Golos: https://huggingface.co/datasets/sberdevices/golos
- Silero TTS: https://github.com/snakers4/silero-models
- libopus (códec Opus): https://opus-codec.org/
- Documentación de transformers para clasificación de audio: https://huggingface.co/docs/transformers/tasks/audio_classification
