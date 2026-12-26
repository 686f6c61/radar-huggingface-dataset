# Tatsuyato/ThaiVoice-Lite

## Resumen
ThaiVoice-Lite es un sistema de síntesis de voz (TTS) en tailandés y clonación de voz zero-shot desarrollado por Tatsuyato, diseñado para ejecutarse en CPUs móviles (Android, iOS y dispositivos edge) mediante ONNX Runtime Mobile, sin dependencia de PyTorch en inferencia. El modelo se publica bajo licencia Apache 2.0 y ocupa aproximadamente 0,1 GB en el repositorio de Hugging Face, con pesos cuantizados en INT8.

Su relevancia radica en la arquitectura desacoplada en tres módulos ultraligeros: un TTS base en tailandés con fonología explícita de cinco tonos (8,46 MB), un codificador de hablante que extrae un vector de timbre de 1 KB a partir de una referencia de 3 a 10 segundos (2,31 MB) y un conversor de tono adaptado al tailandés (23,84 MB en variante Lite o 40,81 MB en variante HQ). El sistema combina FastThaiG2P y MakHamTTS con una arquitectura iSTFTNet para la conversión, lo que permite clonación de voz preservando el tono en dispositivos con recursos muy limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sistema desacoplado en 3 módulos: TTS base (MakHamTTS Paradee 1.1, 24 kHz) + speaker encoder + conversor con `LightISTFTDecoderV2` (iSTFTNet-C8-V1, `ups=[8,8]`, iSTFT con `n_fft=16` y `hop=4`) en variante Lite, o HiFi-GAN en variante HQ |
| Parámetros totales | No disponible (el decoder `LightISTFTDecoderV2` tiene 3,60M parámetros; el tamaño del resto de módulos no se detalla en número de parámetros) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (referencia de voz de 3 a 10 s para clonación) |
| Tipos de cuantización | INT8 (backbone convolucional en INT8, capa de salida phase-sensitive en FP32; variante HQ en Phase-Safe INT8) |
| Idiomas soportados | Tailandés (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), cuantización INT8 |

## Arquitectura y entrenamiento
El sistema se estructura como tres módulos ONNX independientes: `base_tts_int8.onnx` (8,46 MB), que realiza la síntesis base con fonología explícita de cinco tonos tailandeses mediante FastThaiG2P + MakHamTTS Paradee 1.1 a 24 kHz y control directo de velocidad (`speed`); `speaker_encoder_int8.onnx` (2,31 MB), que extrae un vector de timbre de 1 KB (tensor `[1, 256, 1]` float32) por perfil de voz; y el conversor de tono, disponible en variante Lite (`converter_lite_int8.onnx`, 23,84 MB) con `LightISTFTDecoderV2` de 3,60M parámetros, y variante HQ (`converter_hq_int8.onnx`, 40,81 MB) con decoder HiFi-GAN.

El conversor Lite se entrenó en GPU de Google Colab con GAN multi-periodo y multi-resolución, destilación de teacher HiFi-GAN y una pérdida armónica específica en frecuencias bajas (43–1290 Hz) para preservar el tono. Todos los grafos ONNX emplean únicamente operadores estándar de opset 17 (`Conv`, `ConvTranspose`, `MatMul`, `GRU`, `Cos`, `Sin`, `Exp`), sin operadores personalizados de STFT ni PyTorch. El sistema se basa en OpenVoice con adaptación al tailandés ("Thai-adapted Pareto-optimal Flow Soup").

## Capacidades
- Síntesis de texto a voz en tailandés con fonología explícita de cinco tonos.
- Clonación de voz zero-shot a partir de 3 a 10 segundos de audio de referencia.
- Preservación de tono y frecuencia fundamental ($F_0$) mediante pérdida armónica dedicada.
- Control directo de velocidad del habla (`speed`) y parámetro `tau` para prosodia.
- Extracción de perfiles de voz de 1 KB reutilizables y cacheados.
- Inferencia puramente en CPU sin PyTorch mediante ONNX Runtime Mobile.
- Compatibilidad con Android (onnxruntime-android) e iOS (onnxruntime-objc).
- No incluye tool calling, capacidades de agente, visión ni audio multimodal.

## Casos de uso
- Asistentes de voz en aplicaciones móviles Android/iOS: permite integrar síntesis tailandesa con voz personalizada con un total de 34,62 MB (variante Lite) o 51,59 MB (variante HQ), sin depender de servicios en la nube.
- Clonación de voz para locuciones personalizadas: extrair un perfil de 1 KB de un clip de 3 a 10 segundos y generar locuciones en marketing, e-learning o audiolibros con esa misma voz.
- Aplicaciones de accesibilidad: lectura de texto en pantalla para usuarios invidentes en tailandés con control de velocidad (`speed`), mediante modelos que caben en dispositivos con CPU de gama media.
- Sistemas de navegación y kioscos embebidos: anuncios de voz en tiempo real con RTF de 0,2543 en CPU de 2 núcleos (variante Lite), apto para hardware limitado.
- Prototipado de productos de voz sin GPU: permite experimentar con un stack ONNX estándar (ops rt 17) sin infraestructura de inferencia pesada.
- Evaluación de clonación multilingüe en investigación: sirve como caso de referencia de clonación con preservación de tono en un idioma tonal como el tailandés, con métricas publicadas por el autor.

## Benchmarks y rendimiento
Evaluado según la documentación del autor sobre 26 frases en tailandés de `typhoon-ai/thai-tts-intelligiblity-eval`, pares mínimos de cinco tonos y frases tipo asistente.

| Sistema | Tamaño total (MB) | RTF CPU (2 núcleos) ↓ | CER tailandés (clon masculino) ↓ | CER tailandés (clon Porjai) ↓ | SECS (masculino) ↑ | SECS (Porjai) ↑ | Correlación F0 (masculino) ↑ | Correlación F0 (Porjai) ↑ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Base TTS Only (MakHamTTS INT8) | 8,46 | 0,0471 | 10,06% | — | 0,1351 (sin clonar) | — | 1,0000 | 1,0000 |
| Baseline (Raw OpenVoiceV2 FP32) | 139,78 | 0,8623 | 8,49% | 10,64% | 0,4995 | 0,6003 | 0,9309 | 0,9055 |
| ThaiVoice-Lite v2 (ONNX INT8, iSTFTNet) | 34,62 | 0,2543 | 16,94% | 14,05% | 0,3147 | 0,5104 | 0,7682 | 0,6848 |
| ThaiVoice-HQ v2 (ONNX INT8, HiFi-GAN) | 51,59 | 0,8919 | 11,33% | 12,38% | 0,5335 | 0,6161 | 0,8717 | 0,8757 |

## Requisitos de hardware
- Variante Lite completa: 34,62 MB en disco (8,46 + 2,31 + 23,84 MB); cabe en cualquier dispositivo móvil actual y en CPUs consumer sin GPU.
- Variante HQ completa: 51,59 MB en disco (8,46 + 2,31 + 40,81 MB).
- RTF medido en CPU de 2 núcleos (Xeon): 0,2543 para Lite y 0,8919 para HQ, lo que implica síntesis más rápida que tiempo real en Lite.
- Compatible con ONNX Runtime Mobile (Android/iOS) y ONNX Runtime estándar (CPU).
- No requiere GPU; el autor no documenta requisitos de VRAM al tratarse de inferencia en CPU.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI al ser un modelo TTS en ONNX.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto / referencia | Rendimiento (según autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThaiVoice-Lite v2 | 34,62 MB | Referencia 3–10 s | CER 16,94%/14,05%; RTF 0,2543 | Apache 2.0 | Hugging Face (ONNX INT8) |
| ThaiVoice-HQ v2 | 51,59 MB | Referencia 3–10 s | CER 11,33%/12,38%; RTF 0,8919 | Apache 2.0 | Incluido en mismo repo |
| Base TTS Only (MakHamTTS INT8) | 8,46 MB | Sin clonación | CER 10,06%; RTF 0,0471 | No especificada | Incluido en mismo repo |
| Raw OpenVoiceV2 FP32 (baseline) | 139,78 MB | Referencia (no especificada) | CER 8,49%/10,64%; RTF 0,8623 | No especificada | Baseline de comparación |

## Limitaciones y advertencias
- Ámbito exclusivamente tailandés (th); no hay evidencia de soporte multilingüe.
- El CER de la variante Lite (16,94% en clon masculino) es sensiblemente superior al de la variante HQ (11,33%) y al baseline OpenVoice FP32 (8,49%), por lo que Lite prioriza tamaño y velocidad sobre fidelidad.
- La similitud de hablante (SECS) en Lite es inferior a HQ y al baseline (0,3147 frente a 0,5335 y 0,4995 en clon masculino).
- La clonación de voz conlleva riesgos de uso malicioso (suplantación de identidad, deepfakes); la licencia Apache 2.0 no restringe este uso, por lo que el operador debe aplicar sus propias salvaguardas.
- La documentación del autor no detalla la composición del dataset de entrenamiento ni el volumen total de tokens, lo que limita la evaluación de sesgos.
- El modelo se publica con 0 descargas y 0 likes en el momento de la ficha, sin validación independiente de terceros.
- No se especifica el impacto de la cuantización INT8 en fase en todos los despliegues más allá de la capa phase-sensitive.
- No hay soporte de tool calling, agentes ni capacidades multimodales; no es un modelo de propósito general.

## Enlaces
- Hugging Face: https://huggingface.co/Tatsuyato/ThaiVoice-Lite
- Repositorio FastThaiG2P (dependencia): https://github.com/awslabs/FastThaiG2P
- Conjunto de evaluación: `typhoon-ai/thai-tts-intelligiblity-eval`
- No se han proporcionado papers, blogs, repositorios propios ni demos adicionales en la información disponible.
