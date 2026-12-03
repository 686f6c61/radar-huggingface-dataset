# thetemirbolatov/kora-v2

## Resumen

Kora v2 es un modelo de clasificación de audio especializado en la detección de voz sintética y deepfakes de audio en ruso. Lo desarrolla Muhammad Temirbolatov (@thetemirbolatov) como evolución de su predecesor Kora v1, y resuelve un problema concreto de seguridad: distinguir una voz humana auténtica de una voz clonada o generada por síntesis neuronal en canales de telecomunicaciones. Se apoya en el backbone WavLM (`microsoft/wavlm-base`) adaptado a clasificación de secuencias, con 94,7 millones de parámetros y una ventana de entrada de 4 segundos (64.000 muestras a 16 kHz).

La relevancia de esta versión está en la generalización frente a generadores que no vio durante el entrenamiento: cubre clonación de voz zero-shot con Coqui XTTS-v2, sintetizadores ultracompactos tipo KittenTTS-2 y habla humana emocional del corpus RESD. El entrenamiento aplica degradaciones realistas de canal (Opus a 8-16 kbps, filtrado GSM de banda estrecha, ruido de micrófono), lo que lo orienta a despliegue en llamadas telefónicas y entornos de baja latencia.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors (unos 378 MB de pesos, 6,8 GB de repositorio completo) y es compatible con la librería `transformers`. Está pensado para inferencia en dispositivo, sin enviar flujos de voz a APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLMForSequenceClassification (linaje `microsoft/wavlm-base`) |
| Parametros totales | 94.579.314 (~94,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4,0 segundos de audio (64.000 muestras a 16 kHz) |
| Tipos de cuantizacion | no disponible (pesos safetensors en FP16/FP32; no se documentan GGUF ni otras) |
| Idiomas soportados | ruso (`ru`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

Kora v2 es un clasificador binario de audio construido sobre WavLM, un transformer preentrenado para representaciones de habla que opera directamente sobre la forma de onda. La cabeza de clasificación produce dos clases: `0` para humano auténtico y `1` para sintético o clonado. La entrada es PCM mono a 16 kHz con truncado y padding a 4 segundos.

El ajuste fino se hizo de forma continua sobre Kora v1 con un corpus balanceado de 12.000 muestras: 8.000 nuevas de la generación v2 y 4.000 de replay del dataset de Kora v1 para evitar olvido catastrófico. Las muestras nuevas incluyen 2.000 utterances clonadas en ruso con Coqui XTTS-v2 condicionadas a referencias de hablantes reales, 2.000 generadas por KittenTTS-2 (sintetizadores ONNX de menos de 25 M de parámetros) y habla humana expresiva del corpus `Aniemore/resd`. Todas las señales se degradaron con Opus (8-16 kbps), filtrado GSM de banda estrecha (300-3.400 Hz) y ruido aditivo de micrófono. El entrenamiento duró 2 épocas (1.350 pasos) con AdamW, `lr=1e-5`, batch size 16 y precisión mixta FP16.

## Capacidades

- Clasificación binaria de audio: distingue voz humana auténtica de voz sintética o clonada.
- Detección de clonación de voz zero-shot (Coqui XTTS-v2) en ruso.
- Detección de sintetizadores neuronales ultracompactos (KittenTTS-2).
- Robustez ante códecs de telefonía: Opus a 8-16 kbps y filtrado GSM de banda estrecha.
- Tolerancia a prosodia emocional y conversacional humana (corpus RESD) para reducir falsos positivos.
- Inferencia en dispositivo sin dependencia de APIs externas.
- No soporta tool calling, agentes, visión, audio generativo ni razonamiento multi-paso: es un clasificador, no un modelo generativo.

## Casos de uso

- Filtrado antifraude en centralitas telefónicas: el modelo analiza ventanas de 4 segundos de audio telefónico degradado con Opus o GSM y devuelve una probabilidad de voz sintética, adecuado para bloquear intentos de suplantación en tiempo real.
- Verificación en atención al cliente bancaria: antes de validar una operación por voz, se ejecuta Kora v2 sobre el audio del cliente para detectar clonación zero-shot, un vector habitual de fraude con XTTS-v2.
- Moderación de contenido en plataformas de audio en ruso: clasificación por lotes de clips subidos para marcar voces generadas por sintetizadores ligeros, donde v1 fallaba con frecuencia.
- Protección de verificaciones KYC por voz: integración como capa previa a la biometría de hablante, con inferencia local para no transmitir muestras sensibles a la nube.
- Monitorización de medios y desinformación: análisis de fragmentos de audio de boletines o redes sociales para señalar posibles deepfakes de voz en ruso, con preprocesado VAD recomendado.
- Investigación en seguridad del habla: evaluación comparativa de nuevos generadores TTS o de técnicas de clonación contra un detector entrenado con degradaciones de canal realistas.
- Despliegue en dispositivos de borde: con 94,7 M de parámetros y pesos de ~378 MB, puede ejecutarse en equipos sin GPU dedicada dentro de flujos de telefonía IP.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Modelo | Tarea / dataset | Métrica | Valor |
|---|---|---|---|
| Kora v2 | Multi-Generator Audio Anti-Spoofing (Russian), Kora-v2-MultiGenerator-Eval | Validation Accuracy | 0,9917 |
| Kora v2 | Multi-Generator Audio Anti-Spoofing (Russian), Kora-v2-MultiGenerator-Eval | Validation F1 | 0,9924 |
| Kora v1 | Blind test sobre KittenTTS-2 | Accuracy | 75,0% |
| Kora v2 | Blind test sobre KittenTTS-2 | Accuracy | 100,0% |

Evolución de la validación durante el ajuste (extracto de la model card):

| Paso | Época | Training loss | Validation loss | Validation accuracy | Validation F1 |
|---|---|---|---|---|---|
| 250 | 0,37 | 0,121798 | 0,172174 | 96,08% | 0,9652 |
| 500 | 0,74 | 0,052085 | 0,102731 | 98,08% | 0,9827 |
| 750 | 1,11 | 0,021344 | 0,052427 | 99,00% | 0,9909 |
| 1000 | 1,48 | 0,022522 | 0,050182 | 99,17% | 0,9924 |
| 1250 | 1,85 | 0,053970 | 0,050306 | 99,17% | 0,9924 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP16 (94,7 M de parámetros, ~378 MB de pesos); en FP32, alrededor de 400-500 MB adicionales por el feature extractor y buffers.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en A100, H100, RTX 4090, RTX 3090, RTX 3060 y GPUs integradas modestas.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX moderna con 2 GB o más; también en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con PyTorch (uso documentado), exportación a ONNX (no documentada por el autor), TorchScript o integración en servicios propios. No se documentan soportes específicos de vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo indica que está diseñado para despliegue de baja latencia en dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kora v2 | 94,7 M | 4 s de audio a 16 kHz | Detección de voz sintética en ruso | Apache 2.0 | Hugging Face |
| Kora v1 | no disponible | no disponible | Detección de voz sintética en ruso | no disponible | Hugging Face |
| AASIST (referencia académica) | no disponible | no disponible | Anti-spoofing de habla | no disponible | Repositorios académicos |
| WavLM-base (backbone) | ~94,7 M | no disponible | Representaciones de habla (preentrenamiento) | no disponible | Hugging Face (Microsoft) |

La comparación con AASIST y otros detectores académicos no puede cuantificarse porque la información proporcionada no incluye sus resultados sobre el mismo dataset. Kora v1 es el único comparable directo con datos: mejora del 75,0% al 100,0% de accuracy en el test ciego de KittenTTS-2, según el autor.

## Limitaciones y advertencias

- Solo ruso: no se ha entrenado ni evaluado en otros idiomas.
- Sensibilidad a música de fondo y bandas sonoras: al entrenarse con habla aislada, los vídeos con música y efectos Foley pueden reducir la confianza de detección; se recomienda aplicar un VAD o separador de fuente vocal antes de clasificar.
- Ventana fija de 4 segundos: clips más largos se truncan; no hay mecanismo documentado de agregación por segmentos.
- Riesgo de falsos positivos con habla emocional no vista o con acentos y condiciones de canal no representados en el corpus de entrenamiento.
- Métricas declaradas por el autor y no verificadas de forma independiente; el dataset de evaluación es propio (Kora-v2-MultiGenerator-Eval).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios no cubiertos.
- Al ser un clasificador binario, no genera explicaciones ni probabilidades calibradas más allá del softmax de las dos clases.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en dominios fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thetemirbolatov/kora-v2
- Modelo predecesor: https://huggingface.co/thetemirbolatov/kora-v1
- Perfil del autor: https://huggingface.co/thetemirbolatov
- Backbone de referencia: https://huggingface.co/microsoft/wavlm-base
- Corpus de habla emocional: https://huggingface.co/datasets/Aniemore/resd
- Coqui XTTS-v2 (generador de clonación usado en entrenamiento): https://huggingface.co/coqui/XTTS-v2
- Repositorio de KittenTTS: https://github.com/KittenML/KittenTTS
