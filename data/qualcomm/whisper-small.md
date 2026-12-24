# qualcomm/Whisper-Small

## Resumen
Whisper-Small optimizado por Qualcomm es una variante de Whisper-Small, el sistema de reconocimiento automatico del habla (ASR) de OpenAI basado en arquitectura transformer. Qualcomm ha reorganizado el modelo para inferencia en el borde (edge inference) sustituyendo la atencion multi-cabeza (MHA) por atencion de una sola cabeza (SHA) y las capas lineales por capas convolucionales, con el objetivo de ejecutarlo en aceleradores Hexagon NPU de Qualcomm.

El uso previsto es transcribir audio de hasta 30 segundos por ventana en dispositivos con chipset Snapdragon y Dragonwing, mediante los runtimes QNN ONNX y context binaries precompilados que el repositorio distribuye por chipset. El modelo se ofrece en precision float, con la licencia Apache 2.0 heredada de la variante original de Whisper-Small.

Es relevante porque demuestra el patron actual de despliegue de ASR en origen: modelos whisper recompilados y con capas ajustadas para NPU moviles, integrables en el SDK Qualcomm Voice AI y evaluables con Qualcomm AI Hub Workbench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper con atencion de una sola cabeza (SHA) y capas lineales reemplazadas por convolucionales para inferencia en NPU |
| Parametros totales | No disponible en la model card |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | Audio de hasta 30 segundos por ventana de transcripcion; longitud maxima de salida decodificada no disponible |
| Tipos de cuantizacion | Precompilado en float (PRECOMPILED_QNN_ONNX y QNN_CONTEXT_BINARY); exportacion con configuraciones personalizadas via Qualcomm AI Hub Models |
| Idiomas soportados | No disponible en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX precompilado para QNN, context binary QNN; libreria pytorch en el repositorio |

## Arquitectura y entrenamiento
El modelo parte de la implementacion de Whisper-Small en `transformers` (version v4.42.3). Qualcomm aplica modificaciones de arquitectura orientadas a la eficiencia en NPU: replaza Multi-Head Attention por Single-Head Attention y sustituye capas lineales por convoluciones. El modelo mantiene el esquema encoder-decoder de Whisper: el tiempo hasta el primer token corresponde a la latencia del encoder y el tiempo hasta cada token adicional, a la latencia del decoder, considerando una longitud maxima decodificada no especificada en la model card.

No se aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion (RLHF/DPO). El repositorio incluye artefactos preexportados compilados, perfilados y evaluados con Qualcomm AI Hub Workbench para distintos chipsets, con versiones QAIRT 2.51 y ONNX Runtime 1.30.0.

## Capacidades
- Reconocimiento automatico del habla: transcripcion de voz a texto para clips de hasta 30 segundos por ventana.
- Transcripcion de formato largo: encadenamiento de ventanas de audio, segun la model card, para clips mas extensos.
- Robustez en entornos ruidosos y realistas, segun el fabricante.
- Compatible con despliegue en dispositivos Qualcomm mediante Qualcomm Voice AI SDK.
- Sin capacidades de vision, tool calling, agentes ni razonamiento multi-paso (no son propias de un ASR).
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso
- Subtitulado y transcripcion en movil: integrar el modelo en un telefono Snapdragon para transcribir notas de voz o reuniones sin enviar audio a la nube, aprovechando los binarios QNN precompilados.
- Dictado por voz en aplicaciones Android: usar el modelo como motor ASR local en un IME o app de notas, con latencia limitada al encoder (tiempo hasta el primer token).
- Transcripcion offline en vehiculos o dispositivos industriales con chipset Dragonwing IQ-8275/IQ-9075, donde no hay conectividad fiable.
- Atencion al cliente en quioscos o auriculares: pretranscripcion local de consultas para reducir datos enviados a sistemas backend.
- Analisis de llamadas en borde: transcribir audio de hasta 30 segundos por segmento para clasificacion posterior en dispositivos con Snapdragon X Elite/X2 Elite.
- Evaluacion comparativa de chipsets: Qualcomm AI Hub Workbench permite perfilado y evaluacion reproducible del modelo en cada chipset, util para seleccionar hardware de despliegue.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la seccion de performance summary y a Qualcomm AI Hub Workbench, pero no incluye cifras numericas (WER ni latencias concretas) en los datos proporcionados.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card; un Whisper-Small estandar de aproximadamente 244 millones de parametros en float ocupa del orden de 1 GB, pero la cifra exacta para esta variante no se especifica.
- GPU recomendadas: no se recomienda GPU; el destino son NPU Hexagon en chipsets Qualcomm (Snapdragon 8 Elite Gen 5, 8 Elite, 8 Gen 1, X2 Elite, X Elite, X Plus 8-Core, Dragonwing IQ-8275, IQ-9075, QCS8550).
- Cabe en GPU consumer: la model card no indica compatibilidad con CUDA; las opciones son ONNX Runtime con QNN o despliegue en dispositivo Qualcomm.
- Opciones de despliegue: QNN ONNX precompilado, QNN context binary, Qualcomm Voice AI SDK, exportacion personalizada con Qualcomm AI Hub Models.
- Latencia y throughput: no se proporcionan cifras; la model card define el tiempo hasta el primer token como latencia del encoder y el tiempo por token adicional como latencia del decoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qualcomm/Whisper-Small | No disponible | Audio de 30 s por ventana | NPU Qualcomm | Apache 2.0 | Hugging Face, AI Hub Models |
| Whisper-Small (OpenAI) | No disponible en la informacion | Audio de 30 s por ventana | GPU/CPU | Apache 2.0 | Hugging Face y transformers |
| Whisper-Tiny (OpenAI) | No disponible en la informacion | Audio de 30 s por ventana | Dispositivos de menor capacidad | Apache 2.0 | Hugging Face y transformers |

La comparativa cuantitativa de parametros, contexto y rendimiento no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo esta optimizado para chipsets Qualcomm; no hay garantia de ejecucion en GPU o CPU convencionales mediante los artefactos precompilados.
- La longitud de audio por ventana es de 30 segundos; la transcripcion de audio largo requiere segmentacion o encadenamiento.
- No se especifican los idiomas soportados ni el rendimiento en castellano.
- No se publican metricas de calidad (WER) ni cifras de latencia en la model card; el rendimiento debe medirse en el dispositivo destino.
- Riesgo de alucinacion en transcripcion sobre audio silencioso o muy ruidoso, comun en modelos Whisper; no se documenta mitigacion especifica.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes siempre que se cumplan las condiciones de atribucion.
- El repositorio ocupa 50,1 GB por los multiples artefactos precompilados; el despliegue debe seleccionar solo el chipset objetivo.

## Enlaces
- Hugging Face: https://huggingface.co/qualcomm/Whisper-Small
- Qualcomm AI Hub Models (Whisper-Small): https://github.com/qualcomm/ai-hub-models/tree/v0.70.0/src/qai_hub_models/models/whisper_small
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementacion Whisper en transformers v4.42.3: https://github.com/huggingface/transformers/tree/v4.42.3/src/transformers/models/whisper
- Qualcomm Package Manager (Voice AI ASR): https://qpm.qualcomm.com/#/main/tools/details/VoiceAI_ASR
- Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
