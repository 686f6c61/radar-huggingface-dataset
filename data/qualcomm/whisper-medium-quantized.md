# qualcomm/Whisper-Medium-Quantized

## Resumen

Whisper-Medium-Quantized es una versión optimizada para dispositivos Qualcomm del modelo Whisper Medium de OpenAI, un sistema de reconocimiento automático del habla (ASR) basado en arquitectura transformer. Qualcomm ha aplicado cuantización w8a16 (pesos de 8 bits, activaciones de 16 bits) y ha modificado la arquitectura sustituyendo la atención multi-cabeza (MHA) por atención de una sola cabeza (SHA) y las capas lineales por capas convolucionales, con el objetivo de reducir la latencia y el consumo energético en inferencia en el borde (edge).

El modelo está diseñado para transcribir audio de hasta 30 segundos por segmento y funciona de forma robusta en entornos ruidosos, lo que lo hace adecuado para aplicaciones de transcripción en tiempo real en smartphones, portátiles y plataformas IoT con SoC Snapdragon. Se distribuye como artefactos precompilados en formato QNN ONNX para chipsets concretos (Snapdragon 8 Elite Gen 5, 8 Elite, X2 Elite, X Elite, X Plus 8-Core, 8 Gen 3, 8 Gen 1, Dragonwing QCS6490, IQ-8275, QCS8550, Q-6690, entre otros).

La relevancia actual radica en la creciente demanda de ASR on-device con privacidad y baja latencia, sin depender de la nube. La licencia Apache 2.0 facilita su integración comercial, aunque el despliegue está fuertemente ligado al ecosistema Qualcomm AI Hub y al SDK Voice AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Medium) con MHA sustituida por SHA y capas lineales por convolucionales |
| Parametros totales | no disponible (Whisper Medium original: ~769 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de hasta 30 segundos por segmento |
| Tipos de cuantizacion | w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible en la informacion proporcionada (Whisper original: multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | QNN ONNX precompilado (PRECOMPILED_QNN_ONNX); exportable via Qualcomm AI Hub Models |

## Arquitectura y entrenamiento

El modelo parte de Whisper Medium, un transformer encoder-decoder con atención multi-cabeza entrenado por OpenAI para ASR multitarea (transcripción, traducción, detección de idioma). Qualcomm ha aplicado dos transformaciones principales para inferencia en el borde: la sustitución de la atención multi-cabeza por atención de una sola cabeza (SHA) y la conversión de capas lineales en capas convolucionales, lo que reduce el coste computacional y mejora la eficiencia en aceleradores NPU/GPU de Qualcomm. Sobre esta arquitectura modificada se aplica cuantización w8a16.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; se heredan las características del Whisper Medium original. La innovación técnica destacable es la exportación y compilación mediante Qualcomm AI Hub Workbench para chipsets concretos, con artefactos listos para despliegue en el SDK Voice AI.

## Capacidades

- Transcripción de voz a texto en audio de hasta 30 segundos por segmento.
- Robusto en entornos ruidosos y realistas, según la model card.
- Transcripción de formato largo (long-form) mediante segmentación.
- Detección de idioma y traducción al inglés (heredadas del Whisper original; no confirmado explícitamente en la información disponible).
- Inferencia on-device en chipsets Qualcomm Snapdragon y Dragonwing.
- Compatible con el SDK Qualcomm Voice AI para despliegue en dispositivo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio más allá de ASR: no disponible.

## Casos de uso

- Transcripción en tiempo real en smartphones: integración en apps de notas de voz o mensajería que convierten audio en texto sin enviar datos a la nube, aprovechando la inferencia en NPU del Snapdragon.
- Subtitulado automático en dispositivos móviles: generación de subtítulos para vídeos grabados o en directo en apps de edición, con latencia reducida gracias a la cuantización w8a16.
- Asistentes de voz embebidos: dictado y comandos de voz en asistentes personales que requieren baja latencia y privacidad, desplegados mediante el SDK Voice AI.
- Transcripción de reuniones en portátiles con Snapdragon X Elite: aplicaciones de productividad que procesan audio de reuniones localmente, sin coste de API y con cumplimiento de privacidad.
- Accesibilidad: conversión de voz a texto para personas con discapacidad auditiva en dispositivos IoT y wearables con SoC Dragonwing.
- Automoción y sistemas embebidos: transcripción de comandos de voz en cabina o en dispositivos industriales con QCS6490 o QCS8550, donde el consumo energético es crítico.
- Traducción de voz en viajes: transcripción y traducción local de conversaciones en dispositivos móviles, manteniendo los datos en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona métricas de latencia (tiempo al primer token = latencia del encoder; tiempo por token adicional = latencia del decoder) y remite a la sección de rendimiento por dispositivo, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para NPU/GPU integradas en SoC Qualcomm, no para GPU discretas.
- GPU recomendadas: no aplica; el despliegue objetivo son chipsets Snapdragon 8 Elite Gen 5, 8 Elite, X2 Elite, X Elite, X Plus 8-Core, 8 Gen 3, 8 Gen 1, Dragonwing QCS6490, IQ-8275, QCS8550 y Q-6690.
- Cabe en consumer GPU: no es el objetivo; los artefactos son QNN ONNX precompilados para hardware Qualcomm.
- Opciones de despliegue: Qualcomm AI Hub Models (exportación con configuraciones personalizadas), Qualcomm AI Hub Workbench (compilación, perfilado y evaluación), SDK Qualcomm Voice AI (descarga vía Qualcomm Package Manager), ONNX Runtime 1.30.0 con QAIRT 2.50/2.51.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del chipset y de la longitud de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Whisper-Medium-Quantized (Qualcomm) | no disponible (~769 M original) | audio 30 s | w8a16 | Apache 2.0 | QNN ONNX en SoC Qualcomm |
| Whisper Medium (OpenAI) | ~769 M | audio 30 s | fp16/fp32 | MIT | GPU/CPU, transformers |
| Whisper Small (OpenAI) | ~244 M | audio 30 s | fp16/fp32 | MIT | GPU/CPU, transformers |
| Whisper Large-v3 (OpenAI) | ~1550 M | audio 30 s | fp16/fp32 | MIT | GPU/CPU, transformers |

La comparativa se limita a la familia Whisper porque no se dispone de datos de benchmarks ni de otros modelos ASR cuantizados para Qualcomm en la información proporcionada. La ventaja diferencial de esta variante es la optimización para NPU Qualcomm y el formato precompilado; la desventaja es la dependencia del ecosistema Qualcomm y la ausencia de métricas públicas de precisión.

## Limitaciones y advertencias

- Sesgos conocidos: heredados del Whisper original (posibles sesgos de género, acento y dialecto); no se detallan en la información disponible.
- Riesgo de alucinación: Whisper puede generar texto plausible en segmentos con silencio o ruido extremo; no se documenta mitigación específica.
- Limitaciones de contexto: audio de hasta 30 segundos por segmento; el audio más largo requiere segmentación.
- Limitaciones de idioma: no se especifican los idiomas soportados en esta variante; depende del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el despliegue está ligado a hardware y SDK de Qualcomm, lo que puede imponer términos adicionales.
- Caveat para producción: los artefactos son precompilados para chipsets concretos; cambiar de chipset requiere reexportar y recompilar con AI Hub Models.
- Dependencia de la versión de QAIRT y ONNX Runtime indicada en cada artefacto.
- No se proporcionan métricas de precisión (WER) ni de latencia en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Whisper-Medium-Quantized
- Repositorio AI Hub Models (whisper_medium_quantized): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/whisper_medium_quantized
- Implementación de referencia Whisper en transformers v4.42.3: https://github.com/huggingface/transformers/tree/v4.42.3/src/transformers/models/whisper
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm Package Manager (SDK Voice AI ASR): https://qpm.qualcomm.com/#/main/tools/details/VoiceAI_ASR
- Qualcomm (sitio corporativo): https://www.qualcomm.com/
- Qualcomm en Wikipedia: https://en.wikipedia.org/wiki/Qualcomm
