# Tatsuyato/ThaiVoice-Lite

## Resumen

ThaiVoice-Lite es la variante ligera de la suite ThaiVoice v4.1, un sistema de síntesis de voz (text-to-speech) bilingüe tailandés-inglés desarrollado por Tatsuyato. El modelo está diseñado para ejecutarse íntegramente en CPU mediante ONNX Runtime, sin dependencias de PyTorch, eSpeak ni WSOLA, lo que lo hace apto para dispositivos móviles y entornos con recursos limitados.

La versión lite sustituye el vocoder CompactHiFiGAN anterior (MOS 2.03) por un Studio HiFi-GAN entrenado durante 1 millón de pasos, con flujo en INT8 y decodificador en FP16 empaquetado con cómputo en FP32, reduciendo el tamaño total bilingüe a 69,52 MB. Según la model card, el MOS de naturalidad asciende a 3,636 en tailandés y 4,108 en inglés, con un CER tailandés del 12,75 % y un WER inglés del 7,22 %.

La relevancia actual reside en su enfoque de despliegue: clonación de voz zero-shot, streaming de baja latencia y síntesis emocional (en la variante expressive) sobre CPU, con un RTF de 0,8143 en 2 núcleos y aproximadamente 0,20 en móviles de 8 núcleos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS modular ONNX con vocoder Studio HiFi-GAN (flujo INT8 + decodificador FP16 empaquetado con cómputo FP32) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (flujo), FP16 empaquetado con cómputo FP32 (decodificador) |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,4 GB |
| Tamano de la variante lite | 69,52 MB (bilingüe) |
| Pipeline | text-to-speech |
| Descargas / likes | 0 descargas, 1 like |

## Arquitectura y entrenamiento

ThaiVoice-Lite v4.1 es un sistema TTS modular que combina un modelo acústico con un vocoder neuronal. La variante lite emplea un Studio HiFi-GAN entrenado durante 1 millón de pasos, con el flujo cuantizado a INT8 y el decodificador en FP16 empaquetado con cómputo en FP32, lo que permite inferencia pura en ONNX Runtime CPU sin PyTorch, eSpeak ni WSOLA.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí indica que la versión anterior empleaba un CompactHiFiGAN con MOS 2,03 y que el nuevo vocoder eleva la naturalidad a 3,636 en tailandés y 4,108 en inglés, con métricas de 5 tonos F0 de 0,8712. La suite incluye además variantes hq (HiFi-GAN completo de 40,81 MB, 63,14 MB totales) y expressive (HiFi-GAN congelado más adaptador emocional ThaiSER de 47,38 MB y enrutador automático de emoción, 69,96 MB totales) con seis emociones: neutral, happy, sad, angry, surprised y warm.

## Capacidades

- Síntesis de voz bilingüe tailandés-inglés con voz natural (MOS 3,636 en tailandés, 4,108 en inglés según la model card).
- Clonación de voz zero-shot mediante perfiles de voz en formato `.npy`.
- Streaming de síntesis con `synthesize_stream` y TTFA de 2,024 s en lite clonado (MOS 3,71, max_click 0,00000).
- Modo de emoción automática y selección explícita de seis emociones en la variante expressive.
- Cadencia expresiva con pausas de respiración y grupos de fraseo emocional (`split_emotional_phrases`) en la variante expressive.
- Ejecución en CPU pura con ONNX Runtime, sin dependencias de PyTorch, eSpeak ni WSOLA.
- Soporte de cuantización INT8 y decodificación en FP16/FP32 para despliegue en móvil.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; se trata de un modelo TTS.

## Casos de uso

- Asistentes de voz en aplicaciones móviles: el modelo ejecuta ONNX Runtime CPU con 69,52 MB y RTF de aproximadamente 0,20 en 8 núcleos móviles, lo que permite integrar TTS bilingüe tailandés-inglés sin GPU ni servicios en la nube.
- Clonación de voz para locuciones personalizadas: la API `synthesize` acepta un `target_voice` en `.npy` y genera audio con la voz clonada zero-shot, útil para doblaje y contenido personalizado.
- Atención al cliente automatizada en tailandés e inglés: la síntesis bilingüe con streaming y TTFA de 2,024 s en lite permite respuestas habladas de baja latencia en centros de contacto.
- Audiolibros y narración con emoción: la variante expressive aplica pausas de respiración y arcos de tempo y volumen por emoción (MOS 4,271 en sad, 4,366 en warm), adecuada para narración dramática.
- Sistemas de accesibilidad en dispositivos de bajo consumo: al no requerir PyTorch ni GPU, puede desplegarse en hardware embebido para lectura de texto en voz alta.
- Generación de avisos y locuciones dinámicas: la API streaming emite fragmentos con metadatos de emoción, rol, duración y TTFA, útil para avisos de transporte o sistemas de megafonía.
- Prototipado de voz en investigación: la licencia Apache 2.0 y la arquitectura ONNX facilitan la integración en pipelines de evaluación de TTS sin dependencias pesadas.

## Benchmarks y rendimiento

Datos publicados en la model card para la variante lite v4.1:

| Metrica | Valor |
|---|---|
| Naturalness MOS (TH) | 3,636 / 5,0 |
| Naturalness MOS (EN) | 4,108 / 5,0 |
| Thai CER | 12,75 % / 12,66 % |
| EN WER | 7,22 % |
| 5-Tone F0 | 0,8712 |
| RTF en 2 núcleos CPU | 0,8143 |
| RTF estimado en móvil de 8 núcleos | ~0,20 |
| Streaming lite clonado MOS | 3,71 |
| TTFA streaming lite clonado | 2,024 s |
| max_click streaming lite | 0,00000 |

Datos de la variante expressive v4.1:

| Emocion | Duracion v4.1 | Pausa de respiracion | MOS por defecto | MOS clonado masculino | Thai CER |
|---|---|---|---|---|---|
| neutral | 5,005 s (+7 %) | 16,0 % | 3,998 | 3,53 | 15,2 % |
| happy | 5,662 s (+20 %) | 24,0 % | 4,078 | 3,626 | 12,5 % |
| sad | 8,134 s (+53 %) | 31,2 % | 4,271 | 3,823 | 0,0 % |
| angry | 6,533 s (+49 %) | 29,0 % | 3,523 | 3,941 | 20,7 % |
| surprised | 5,826 s (+33 %) | 24,7 % | 3,992 | 3,522 | 9,1 % |
| warm | 7,504 s (+75 %) | 30,6 % | 4,366 | 3,678 | 6,8 % |

Streaming expressive clonado: MOS 3,747, TTFA 3,6733 s, max_click 0,00000.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo TTS.

## Requisitos de hardware

- Inferencia exclusivamente en CPU mediante ONNX Runtime; no requiere GPU.
- VRAM estimada: no aplica (ejecución en CPU); el paquete lite ocupa 69,52 MB.
- Rendimiento: RTF de 0,8143 en 2 núcleos CPU y aproximadamente 0,20 en móviles de 8 núcleos.
- Cabe en cualquier dispositivo con CPU moderna, incluidos móviles y hardware embebido.
- Opciones de despliegue: ONNX Runtime en Python (`thaivoice_mobile`), integrable en Android/iOS mediante runtime ONNX.
- Latencia de streaming: TTFA de 2,024 s en lite clonado y 3,6733 s en expressive clonado.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThaiVoice-Lite v4.1 | no disponible (69,52 MB) | no disponible | MOS 3,636 TH / 4,108 EN; CER 12,75 % | Apache 2.0 | ONNX CPU, móvil |
| ThaiVoice-HQ v4.1 | no disponible (63,14 MB) | no disponible | no disponible | Apache 2.0 | ONNX CPU |
| ThaiVoice-Expressive v4.1 | no disponible (69,96 MB) | no disponible | MOS hasta 4,366 (warm) | Apache 2.0 | ONNX CPU, streaming |
| Otros modelos TTS tailandeses | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos TTS externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta tailandés e inglés; el campo de idiomas de Hugging Face lista únicamente `th`, aunque la model card declara bilingüismo TH/EN.
- El CER tailandés del 12,75 % y el WER inglés del 7,22 % implican errores de pronunciación o transcripción en producción, especialmente en texto complejo.
- La variante lite no incluye el adaptador emocional; las emociones y la cadencia dramática solo están disponibles en la variante expressive.
- La clonación de voz zero-shot plantea riesgos de uso indebido (suplantación, deepfakes); la licencia Apache 2.0 no impone restricciones éticas adicionales, por lo que el cumplimiento normativo recae en el integrador.
- No se documentan sesgos lingüísticos ni demográficos del dataset de entrenamiento.
- El repositorio no tiene descargas registradas y solo 1 like, por lo que la validación externa es escasa.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican obligaciones adicionales sobre atribución en la model card.
- No se documenta la longitud máxima de texto de entrada ni límites de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/Tatsuyato/ThaiVoice-Lite
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
