# qualcomm/Whisper-Small

## Resumen

Whisper-Small (qualcomm/Whisper-Small) es una exportación optimizada del modelo Whisper Small de OpenAI, adaptada por Qualcomm para su despliegue en dispositivos con hardware Snapdragon y Dragonwing. El modelo original es un sistema de reconocimiento automático del habla (ASR) basado en arquitectura transformer encoder-decoder, diseñado para transcribir audio en texto. Qualcomm ha modificado la arquitectura para inferencia en el borde (edge inference), sustituyendo la atención multi-cabeza (MHA) por atención de una sola cabeza (SHA) y las capas lineales por capas convolucionales, con el objetivo de reducir el coste computacional y facilitar la compilación para la NPU Hexagon de sus chips.

El repositorio no contiene los pesos en formato estándar (safetensors o GGUF), sino artefactos precompilados para el runtime QNN de Qualcomm en formato ONNX precompilado y binarios de contexto QNN. Esto lo hace inutilizable directamente en frameworks como PyTorch, Transformers o llama.cpp sin un proceso de exportación previo mediante la librería Qualcomm AI Hub Models.

La relevancia de esta ficha radica en que ejemplifica el flujo de despliegue de modelos ASR en el borde para aplicaciones móviles, IoT y automoción, donde la latencia, la privacidad y el consumo energético son críticos. No obstante, su utilidad para desarrolladores fuera del ecosistema Qualcomm es muy limitada, y la información pública sobre el modelo es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) con atención de una sola cabeza (SHA) y capas convolucionales en lugar de lineales |
| Parametros totales | no disponible (el Whisper Small original tiene aproximadamente 244 millones, pero la model card no lo confirma para esta exportación) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de hasta 30 segundos por fragmento |
| Tipos de cuantizacion | float (precisión flotante); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX precompilado para QNN (PRECOMPILED_QNN_ONNX) y binarios de contexto QNN (QNN_CONTEXT_BINARY); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Whisper Small de OpenAI, un transformer encoder-decoder entrenado con datos de audio y texto multilingüe a gran escala para tareas de ASR, traducción de voz y detección de idioma. Qualcomm ha realizado una optimización estructural orientada a la inferencia en el borde: reemplaza la atención multi-cabeza por atención de una sola cabeza y sustituye las capas lineales por capas convolucionales. Estas modificaciones buscan mejorar la eficiencia en la NPU Hexagon y reducir el tiempo de primera token (latencia del encoder) y el tiempo por token adicional (latencia del decoder).

No se proporcionan en la model card detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La información sobre el proceso de entrenamiento original corresponde al modelo Whisper de OpenAI, no a esta exportación específica. La innovación técnica destacable es la reestructuración de la arquitectura para su compilación con Qualcomm AI Hub Workbench y su ejecución en el runtime QNN con QAIRT 2.51 y ONNX Runtime 1.30.0.

## Capacidades

- Transcripción de voz a texto en entornos ruidosos, con especial énfasis en transcripción de formato largo (hasta 30 segundos por clip).
- Reconocimiento automático del habla (ASR) como tarea principal del pipeline.
- Capacidad de traducción de voz y detección de idioma, heredadas del modelo Whisper original, aunque no se documentan explícitamente en esta exportación.
- Despliegue en dispositivos Qualcomm mediante el SDK Voice AI SDK y el runtime QNN.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales más allá del audio de entrada.

## Casos de uso

- Transcripción de reuniones y notas de voz en dispositivos móviles: el modelo puede ejecutarse en la NPU de un Snapdragon 8 Gen 3 o superior, transcribiendo clips de hasta 30 segundos sin enviar audio a la nube, lo que preserva la privacidad y reduce la latencia.
- Subtitulado en tiempo real en aplicaciones de vídeo y streaming: gracias a su baja latencia de encoder y decoder en hardware Qualcomm, puede integrarse en apps Android para generar subtítulos automáticos en directo.
- Asistentes de voz embebidos en automoción: los chips Dragonwing (QCS8550, QCS9075) están diseñados para entornos de vehículo, donde el modelo puede gestionar comandos de voz y transcripción de conversaciones sin conexión.
- Dictado por voz en aplicaciones de productividad: integración mediante el SDK Voice AI SDK para convertir voz en texto en editores, correos y mensajería en dispositivos Snapdragon X Elite (portátiles Windows).
- Transcripción de llamadas en centros de atención al cliente: despliegue en dispositivos de borde para procesar audio de llamadas y generar registros textuales sin depender de servicios cloud.
- Accesibilidad para personas con discapacidad auditiva: transcripción en vivo de conversaciones en smartphones y tablets con chip Snapdragon, mostrando el texto en pantalla con latencia reducida.
- Análisis de audio en IoT industrial: los chips Dragonwing IQ-8275 e IQ-9075 permiten ejecutar el modelo en gateways y dispositivos de campo para transcribir avisos y alarmas sonoras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una sección de "performance summary" con detalles de rendimiento en varios dispositivos, pero no se incluyen cifras concretas (WER, latencia, throughput) en el contenido proporcionado. No se inventan números.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo está pensado para ejecutarse en NPU Hexagon de Qualcomm, no en GPU convencional.
- GPU recomendadas: no aplica; el despliegue objetivo son chips Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, X Elite, X2 Elite, X Plus 8-Core, Dragonwing IQ-8275, IQ-9075 y QCS8550.
- ¿Cabe en consumer GPU? No es el objetivo; los artefactos son ONNX precompilados para QNN y no se pueden ejecutar en una GPU NVIDIA o AMD sin reexportación.
- Opciones de despliegue: Qualcomm AI Hub Workbench, Qualcomm Voice AI SDK, ONNX Runtime 1.30.0 con QAIRT 2.51, y la librería ai-hub-models para exportación personalizada.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La model card indica que el tiempo hasta el primer token corresponde a la latencia del encoder y el tiempo por token adicional a la del decoder, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qualcomm/Whisper-Small | no disponible (Whisper Small original ~244M) | audio de 30 s | Apache 2.0 | Solo artefactos QNN/ONNX precompilados | Optimizado para NPU Qualcomm |
| openai/whisper-small | ~244M | audio de 30 s | Apache 2.0 | Pesos PyTorch/safetensors en Hugging Face | Modelo original, ejecutable en GPU/CPU |
| openai/whisper-base | ~74M | audio de 30 s | Apache 2.0 | Pesos PyTorch/safetensors | Menor precisión, menor coste |
| openai/whisper-medium | ~769M | audio de 30 s | Apache 2.0 | Pesos PyTorch/safetensors | Mayor precisión, mayor coste |

La comparativa se limita a la familia Whisper porque no se dispone de datos de benchmarks de esta exportación que permitan comparar rendimiento con alternativas. La diferencia clave frente al Whisper Small original es el formato de despliegue y las modificaciones arquitectónicas para NPU Qualcomm.

## Limitaciones y advertencias

- Sesgos conocidos: heredados del modelo Whisper original de OpenAI; no se documentan sesgos específicos de esta exportación.
- Riesgo de alucinación: el modelo puede generar transcripciones plausibles pero incorrectas en audio con ruido extremo, acentos no representados en el entrenamiento o idiomas de bajos recursos.
- Limitaciones de contexto: solo procesa clips de hasta 30 segundos; para audio más largo es necesario segmentar y gestionar la continuidad entre fragmentos.
- Limitaciones de idioma: no se especifica la lista de idiomas soportados en esta exportación; se desconoce si se mantienen los 99 idiomas del Whisper original.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el despliegue está ligado al SDK y runtime de Qualcomm, cuyos términos pueden imponer condiciones adicionales.
- Caveat para producción: los pesos no están en formato estándar (safetensors/GGUF) y requieren hardware Qualcomm o un proceso de reexportación; no es posible ejecutarlo directamente en vLLM, llama.cpp, Ollama o TGI.
- El repositorio tiene 50.1 GB, lo que sugiere que contiene múltiples artefactos precompilados para distintos chipsets, no un único conjunto de pesos.
- No se documentan resultados de benchmarks ni métricas de calidad (WER) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Whisper-Small
- Repositorio ai-hub-models (Whisper Small): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/whisper_small
- Implementación de Whisper en Transformers: https://github.com/huggingface/transformers/tree/v4.42.3/src/transformers/models/whisper
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm Package Manager (Voice AI SDK): https://qpm.qualcomm.com/#/main/tools/details/VoiceAI_ASR
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
- Qualcomm (sitio corporativo): https://www.qualcomm.com/
