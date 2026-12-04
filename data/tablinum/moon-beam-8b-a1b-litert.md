# tablinum/Moon-Beam-8B-A1B-LiteRT

## Resumen

Moon-Beam-8B-A1B-LiteRT es una conversión del modelo Moon-Beam-8B-A1B (desarrollado por tablinum) al formato LiteRT-LM (`.litertlm`), empaquetado específicamente para su ejecución en dispositivos Android mediante la librería `com.google.ai.edge.litertlm`. El modelo original emplea una arquitectura híbrida denominada `bailing_hybrid`, que combina 18 capas de Kimi Delta Attention con 6 capas de Multi-head Latent Attention (MLA) y una estructura de mezcla de expertos (MoE) con 128 expertos, de los cuales 8 están activos más 1 experto compartido, resultando en aproximadamente 1.000 millones de parámetros activos por token sobre un total de 8.000 millones.

La conversión aplica cuantización dinámica `dynamic_wi4_afp32` sobre las capas `FULLY_CONNECTED` y `EMBEDDING_LOOKUP`, lo que reduce el bundle final a 3,80 GB. El contexto máximo se limita a 2048 tokens en esta versión LiteRT, un recorte significativo respecto al modelo base. El interés de esta ficha reside en que demuestra la viabilidad de desplegar un modelo MoE híbrido con atención lineal en hardware móvil, aunque con restricciones claras de memoria (8-12 GB de RAM recomendados) y contexto.

La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks publicados y el contexto reducido hacen que esta variante sea más adecuada para prototipado en dispositivo que para producción exigente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_hybrid` (18 capas Kimi Delta Attention + 6 capas MLA, MoE 128 expertos / 8 activos + 1 compartido) |
| Parametros totales | 8.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | ~1.000 millones por token |
| Longitud de contexto | 2048 tokens (en esta conversion LiteRT) |
| Tipos de cuantizacion | `dynamic_wi4_afp32` (pesos INT4, activaciones FP32) sobre `FULLY_CONNECTED` y `EMBEDDING_LOOKUP` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); tamano del bundle: 3,80 GB |

## Arquitectura y entrenamiento

La arquitectura `bailing_hybrid` combina dos mecanismos de atención: 18 capas de Kimi Delta Attention (una variante de atención lineal eficiente en cómputo y memoria, orientada a contextos largos) y 6 capas de Multi-head Latent Attention (MLA), técnica popularizada por DeepSeek que comprime las claves y valores en un espacio latente para reducir el coste de KV cache. La componente MoE cuenta con 128 expertos, de los cuales 8 se activan por token más un experto compartido, lo que mantiene el coste computacional cercano al de un modelo de ~1B de parámetros activos pese a tener 8B totales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La conversión a LiteRT-LM utiliza `Converter V1 (litert-converter)` con chunks de prefill estáticos de `[32]`, lo que fija el contexto máximo en 2048 tokens y optimiza el rendimiento en inferencia sobre CPU Android (con soporte opcional de GPU en Adreno/Mali compatibles).

## Capacidades

- Generación de texto autoregresiva en formato conversacional multi-turno mediante la API `ConversationConfig` de LiteRT-LM.
- Razonamiento y respuesta a preguntas generales, limitado por el contexto de 2048 tokens.
- Ejecución en dispositivo (on-device) sin conexión a red, con backend CPU o GPU según el hardware Android.
- Soporte de conversaciones con historial gestionado por el motor LiteRT (`createConversation`).
- Capacidades multilingües: no disponible (no se especifican idiomas en la model card).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Asistente conversacional offline en Android: integración mediante `Engine` y `ConversationConfig` para responder consultas del usuario sin conexión, aprovechando el bundle de 3,80 GB y el backend CPU.
- Prototipado de aplicaciones móviles con IA generativa: validar flujos de conversación multi-turno en dispositivo antes de migrar a un modelo mayor o a la nube.
- Demostración de arquitecturas híbridas MoE en móvil: útil para investigadores que quieran evaluar el comportamiento de Kimi Delta Attention + MLA en hardware limitado.
- Clasificación y resumen de textos cortos (menos de 2048 tokens): por ejemplo, resumir correos o notas en una app Android.
- Generación de respuestas en asistentes de productividad personal (recordatorios, borradores) donde la privacidad on-device es prioritaria.
- Evaluación comparativa de backends CPU vs GPU en Adreno/Mali: medir latencia y throughput en distintos dispositivos Android para decidir el despliegue.
- Educación y demos técnicas: ejemplo de conversión de un modelo MoE híbrido a LiteRT-LM para talleres o documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: ~3,80 GB para el bundle `model.litertlm`.
- RAM del dispositivo: 8-12 GB recomendados (según la model card), debido a las tablas de pesos INT4 de 128 expertos más estados KV y KDA en runtime.
- GPU: soporte de backend GPU en Adreno/Mali compatibles; el backend por defecto es CPU.
- No cabe en GPUs de consumo convencionales para escritorio en este formato; está diseñado para SoCs móviles Android.
- Opciones de despliegue: LiteRT-LM para Android (`com.google.ai.edge.litertlm:litertlm-android`); no se documentan opciones vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Moon-Beam-8B-A1B-LiteRT | 8B totales / ~1B activos | 2048 | Apache 2.0 | `.litertlm` (Android) |
| Moon-Beam-8B-A1B (base) | 8B totales / ~1B activos | no disponible | Apache 2.0 | safetensors (presumiblemente) |
| Modelos MoE on-device comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre benchmarks ni de modelos comparables on-device con arquitectura similar en la documentación proporcionada.

## Limitaciones y advertencias

- Contexto máximo reducido a 2048 tokens en esta conversión, lo que limita tareas que requieran ventanas largas.
- Cuantización INT4 dinámica: posible degradación de calidad frente al modelo base en FP16/BF16, no cuantificada por falta de benchmarks.
- Requiere 8-12 GB de RAM en el dispositivo; muchos móviles de gama media no podrán ejecutarlo.
- Sin información sobre idiomas soportados ni evaluación multilingüe.
- Riesgo de alucinación inherente a modelos generativos de este tamaño, no mitigado documentalmente.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia y condiciones del modelo base `tablinum/Moon-Beam-8B-A1B` antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema mínimo, sin validación comunitaria.
- El ID del repositorio en Hugging Face (`tablinum/...`) difiere del autor citado en el README (`chadstthomas/...`), lo que puede indicar una conversión reempaquetada; conviene verificar la procedencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-LiteRT
- Modelo base: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- LiteRT-LM (documentación de Google AI Edge): no disponible en la información proporcionada
- Paper de Kimi Delta Attention: no disponible en la información proporcionada
- Paper de Multi-head Latent Attention (DeepSeek): no disponible en la información proporcionada
- Repositorio o demo adicional: no disponible en la información proporcionada
