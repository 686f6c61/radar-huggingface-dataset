# qualcomm/Whisper-Medium-Quantized

## Resumen

Whisper-Medium-Quantized es una versión optimizada para dispositivos Qualcomm del modelo Whisper-Medium de reconocimiento automático del habla (ASR), desarrollado originalmente por OpenAI y redistribuido aquí por Qualcomm. El modelo transcribe audio en texto y ha sido adaptado para inferencia en el borde (edge inference) mediante cuantización w8a16 y la sustitución de capas de atención multi-cabeza (MHA) por atención de cabeza única (SHA) y de capas lineales por capas convolucionales.

Está pensado para ejecutarse en chipsets Snapdragon y Dragonwing de Qualcomm mediante el runtime QNN y ONNX Runtime, con assets precompilados para múltiples SoCs. Su relevancia radica en que permite transcripción de audio de hasta 30 segundos por ventana directamente en dispositivo, sin depender de la nube, con una licencia Apache 2.0 permisiva.

La información disponible no detalla el número exacto de parámetros ni la longitud de contexto en tokens, aunque por el nombre del modelo se corresponde con la variante Medium de la familia Whisper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), con MHA sustituida por SHA y capas lineales por convolucionales |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de hasta 30 segundos por ventana) |
| Tipos de cuantizacion | w8a16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch; assets precompilados en PRECOMPILED_QNN_ONNX |

## Arquitectura y entrenamiento

El modelo parte de Whisper-Medium, un sistema ASR basado en arquitectura transformer encoder-decoder. Qualcomm ha aplicado modificaciones estructurales para reducir el coste computacional en dispositivos móviles: reemplazo de la atención multi-cabeza (MHA) por atención de cabeza única (SHA) y sustitución de capas lineales por capas convolucionales, además de cuantización w8a16 (pesos de 8 bits, activaciones de 16 bits).

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el modelo mantiene un rendimiento robusto en entornos ruidosos realistas y destaca su capacidad para transcripción de formato largo, con clips de hasta 30 segundos. La latencia se desglosa en tiempo hasta el primer token (latencia del encoder) y tiempo por token adicional (latencia del decoder), con una longitud máxima de decodificación configurable.

## Capacidades

- Reconocimiento automático del habla (ASR): transcripción de audio a texto.
- Transcripción de formato largo: clips de audio de hasta 30 segundos por ventana.
- Rendimiento robusto en entornos ruidosos realistas.
- Ejecución en dispositivo (on-device) en chipsets Qualcomm Snapdragon y Dragonwing.
- Compatible con el Qualcomm Voice AI SDK para despliegue en dispositivo.
- Exportación con configuraciones personalizadas mediante la librería Qualcomm AI Hub Models.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción en tiempo real en smartphones: el modelo puede ejecutarse en chipsets Snapdragon 8 Elite, 8 Gen 1 o 7 Gen 4 para dictado y notas de voz sin conexión a la red, gracias a los assets QNN precompilados.
- Asistentes de voz en el borde: integración con el Qualcomm Voice AI SDK para comandos de voz y transcripción continua en dispositivos móviles con latencia baja al evitar la nube.
- Subtitulado de vídeo en dispositivo: transcripción de clips de hasta 30 segundos por ventana para generar subtítulos en aplicaciones de grabación o edición móvil.
- Atención al cliente con transcripción local: procesamiento de llamadas o mensajes de voz en dispositivos de punto de venta o terminales industriales basados en QCS6490 o QCS8550, manteniendo los datos en el dispositivo.
- Aplicaciones de accesibilidad: conversión de voz a texto para personas con discapacidad auditiva en dispositivos móviles, aprovechando la cuantización w8a16 para reducir el consumo energético.
- Automatización industrial y logística: transcripción de informes de voz en terminales Dragonwing IQ-8275 o IQ-9075 en entornos ruidosos, donde el modelo muestra buen rendimiento según la model card.
- Grabación y actas de reuniones en portátiles con Snapdragon X Elite o X Plus: transcripción local de audio sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que hay detalles de rendimiento por dispositivo en la sección "performance summary" del repositorio de Qualcomm AI Hub Models, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al ser un modelo cuantizado w8a16 orientado a NPU de Qualcomm, no se especifican requisitos de VRAM.
- GPU recomendadas: el modelo está orientado a NPU de chipsets Qualcomm, no a GPU de escritorio. Los chipsets soportados incluyen Snapdragon 8 Elite Gen 5 for Galaxy, Snapdragon 8 Elite for Galaxy, Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon X Plus 8-Core, Snapdragon 8 Gen 1, Snapdragon 7 Gen 4, Qualcomm Dragonwing QCS6490, IQ-8275, QCS8550 (Proxy), Q-6690 e IQ-9075.
- Cabe en consumer GPU: no aplica; el despliegue previsto es en NPU de dispositivos Qualcomm.
- Opciones de despliegue: Qualcomm Voice AI SDK (desde Qualcomm Package Manager), Qualcomm AI Hub Workbench para compilar, perfilar y evaluar, y la librería Qualcomm AI Hub Models para exportar con configuraciones personalizadas. Runtime: PRECOMPILED_QNN_ONNX con QAIRT 2.51 y ONNX Runtime 1.30.0.
- Latencia y throughput estimados: no disponible. La model card define la latencia como tiempo hasta el primer token (encoder) más tiempo por token adicional (decoder), pero no proporciona cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-Medium-Quantized (Qualcomm) | no disponible | audio de hasta 30 s por ventana | no disponible | Apache 2.0 | Hugging Face, assets QNN precompilados |
| Whisper-Medium (OpenAI original) | no disponible en la información | audio de hasta 30 s por ventana | no disponible | Apache 2.0 (según la licencia del repositorio) | Hugging Face, PyTorch |
| Whisper-Large (OpenAI) | no disponible en la información | audio de hasta 30 s por ventana | no disponible | no disponible en la información | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas. La principal diferencia de esta variante frente al Whisper-Medium original es la optimización para NPU de Qualcomm mediante cuantización w8a16 y modificaciones arquitectónicas (SHA y capas convolucionales).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al derivar de Whisper, hereda los sesgos del modelo original, aunque no se detallan.
- Riesgo de alucinación: no se documenta explícitamente; los modelos ASR pueden generar transcripciones plausibles pero incorrectas en audio de baja calidad o silencios.
- Limitaciones de contexto o idioma: la model card no lista los idiomas soportados; la transcripción está limitada a clips de hasta 30 segundos por ventana.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial con atribución y aviso de licencia.
- Caveats para producción: el modelo está optimizado específicamente para chipsets Qualcomm y requiere el runtime QNN/ONNX Runtime con versiones concretas (QAIRT 2.51, ONNX Runtime 1.30.0); los assets precompilados son específicos por chipset, por lo que el despliegue en hardware no Qualcomm no está cubierto por esta distribución. Las modificaciones arquitectónicas (SHA, capas convolucionales) pueden alterar el comportamiento respecto al Whisper-Medium original.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Whisper-Medium-Quantized
- Repositorio Qualcomm AI Hub Models (whisper_medium_quantized): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/whisper_medium_quantized
- Implementación de referencia en transformers: https://github.com/huggingface/transformers/tree/v4.42.3/src/transformers/models/whisper
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm Package Manager (Voice AI SDK): https://qpm.qualcomm.com/#/main/tools/details/VoiceAI_ASR
- Registro en Qualcomm: https://myaccount.qualcomm.com/signup
- Web de Qualcomm: https://www.qualcomm.com/
