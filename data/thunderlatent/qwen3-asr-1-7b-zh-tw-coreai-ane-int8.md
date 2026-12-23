# thunderlatent/Qwen3-ASR-1.7B-zh-TW-CoreAI-ANE-int8

## Resumen

`thunderlatent/Qwen3-ASR-1.7B-zh-TW-CoreAI-ANE-int8` es una conversión cuantizada a int8 de un modelo de reconocimiento automático de voz (ASR) de 1.700 millones de parámetros, derivado de la familia Qwen3-ASR y adaptado para ejecutarse en la Neural Engine (ANE) de Apple mediante Core AI. El identificador del repositorio indica que la variante está orientada al reconocimiento de voz en chino tradicional (`zh-TW`) y que el formato de despliegue es int8 para el acelerador neuronal de los chips de Apple.

El modelo está publicado por el usuario `thunderlatent` bajo licencia CC BY-SA 4.0 y no presenta descargas ni interacciones registradas en el momento de la consulta. La model card disponible es mínima: únicamente reproduce el bloque de metadatos de licencia, sin documentación técnica, datos de entrenamiento, benchmarks ni instrucciones de uso.

Su relevancia radica en el nicho concreto que ocupa: modelos ASR de tamaño medio (1,7B) cuantizados para inferencia local en hardware Apple, lo que permite transcripción de voz en dispositivo sin depender de servicios en la nube. No obstante, la ausencia de documentación y de métricas publicadas limita seriamente su evaluación objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen3-ASR; arquitectura concreta no documentada) |
| Parametros totales | 1,7 mil millones (según el identificador del repositorio) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | no disponible (el identificador sugiere chino tradicional, `zh-TW`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | no disponible (orientado a Core AI / ANE de Apple) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna en la model card. Por el identificador se infiere que parte de Qwen3-ASR, un modelo de reconocimiento de voz de la familia Qwen, y que ha sido convertido a un formato compatible con Core AI y la Neural Engine (ANE) de Apple con cuantización int8. Se desconoce si el modelo original emplea un codificador de audio acoplado a un decoder basado en transformer, el número de tokens de entrenamiento, la composición del dataset o si hubo etapas de ajuste fino supervisado o preferencias.

Tampoco se documentan innovaciones técnicas específicas de esta conversión, como técnicas de decodificación, optimizaciones de atención o estrategias de compresión más allá de la cuantización int8. El repositorio no incluye scripts de conversión, ficheros de configuración ni referencias al proceso seguido.

## Capacidades

- Reconocimiento automático de voz (transcripción de audio a texto), según se deduce del nombre del modelo.
- Orientación probable al chino tradicional (`zh-TW`), aunque no se documenta el conjunto exacto de idiomas soportados.
- Ejecución en la Neural Engine (ANE) de Apple mediante Core AI, lo que sugiere inferencia local en dispositivos con chips de la serie M o A.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales adicionales.
- No se documentan modos especiales como thinking mode, visión o audio bidireccional más allá de la propia tarea ASR.

## Casos de uso

- Transcripción local en macOS/iOS: el modelo puede integrarse en aplicaciones nativas que usen Core AI para transcribir audio en el dispositivo, evitando el envío de datos a servicios externos y reduciendo la latencia de red.
- Subtitulado de reuniones y notas de voz: con 1,7B parámetros y cuantización int8, es viable procesar grabaciones en un portátil con chip Apple sin GPU dedicada, generando transcripciones de forma offline.
- Accesibilidad: dictado por voz en aplicaciones de productividad para usuarios con dificultades motoras, aprovechando la ejecución en ANE para mantener la batería.
- Procesamiento por lotes de archivos de audio en pipelines locales: transcripción de archivos en un flujo automatizado en un Mac mini o Mac Studio, sin coste por API.
- Privacidad en entornos sanitarios o legales: transcripción de consultas o declaraciones que no pueden salir del dispositivo, gracias a la inferencia local.
- Prototipado de asistentes de voz en chino tradicional: base para experimentos con ASR en dispositivos Apple antes de escalar a modelos mayores o servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,7B parámetros en int8 el peso ronda los 1,7 GB, aunque el modelo está pensado para memoria unificada de Apple y no para VRAM de GPU dedicada.
- GPU recomendadas: no aplica en el sentido convencional; el destino es la Neural Engine (ANE) de chips Apple (series M y A compatibles con Core AI).
- Compatibilidad con GPU de consumo: no se documenta soporte para RTX 4090, A100, H100 ni otras GPU NVIDIA o AMD.
- Opciones de despliegue: Core AI / ANE de Apple; no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros motores estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thunderlatent/Qwen3-ASR-1.7B-zh-TW-CoreAI-ANE-int8 | 1,7B | no disponible | no disponible | CC BY-SA 4.0 | Hugging Face (0 descargas) |
| Qwen3-ASR (familia original) | ~1,7B (según variante) | no disponible | no disponible | no disponible | Hugging Face |
| Whisper large-v3 (OpenAI) | 1,55B | 30 s de audio por ventana | benchmarks públicos extensos | MIT | Hugging Face / múltiples motores |
| Whisper medium (OpenAI) | 769M | 30 s de audio por ventana | benchmarks públicos extensos | MIT | Hugging Face / múltiples motores |

La comparativa es aproximada: no hay datos de rendimiento del modelo evaluado ni de la variante Qwen3-ASR original en la información disponible. Whisper se incluye como referencia de categoría (ASR de tamaño similar), pero no se dispone de una comparación directa publicada.

## Limitaciones y advertencias

- La model card no contiene documentación técnica: no hay información sobre arquitectura, datos de entrenamiento, idiomas exactos ni métricas.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso ni validación por parte de la comunidad.
- La cuantización int8 puede degradar la precisión de transcripción respecto al modelo original, especialmente en audio ruidoso o con acentos marcados; no se han publicado evaluaciones al respecto.
- La licencia CC BY-SA 4.0 obliga a atribuir y a compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para uso comercial propietario.
- El despliegue está ligado a Core AI y a la Neural Engine de Apple; no se documenta portabilidad a otros entornos.
- Riesgo de alucinación en ASR: los modelos de transcripción pueden generar texto plausible en segmentos de silencio o ruido; no hay datos sobre el comportamiento en esos casos.
- No se documentan sesgos conocidos ni limitaciones específicas de idioma más allá de la orientación probable al chino tradicional.

## Enlaces

- Hugging Face: https://huggingface.co/thunderlatent/Qwen3-ASR-1.7B-zh-TW-CoreAI-ANE-int8
