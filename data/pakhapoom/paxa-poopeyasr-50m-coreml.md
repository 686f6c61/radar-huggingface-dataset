# pakhapoom/paxa-poopeyasr-50m-coreml

## Resumen

Paxa PoopeyASR 50M Core ML es una conversión no oficial del modelo de reconocimiento automático del habla Paxa PoopeyASR 50M, desarrollado originalmente por Paxa Labs. La conversión, publicada por el usuario pakhapoom, transforma los pesos originales a formato Core ML para permitir su ejecución en dispositivos iOS (iPhone), con un enfoque específico en transcripción en directo por streaming. El modelo original es un ASR ligero de aproximadamente 50 millones de parámetros especializado en tailandés e inglés.

La relevancia de esta adaptación radica en que permite desplegar un sistema de reconocimiento de voz en tiempo real directamente en hardware de consumo Apple, sin necesidad de servidores externos. El flujo de streaming se divide en dos redes Core ML independientes: una que procesa pasos de 640 ms con formas fijas y otra que lee las sílabas que han quedado finalizadas. Los pesos int8 originales se conservan sin cambios y no se ha reentrenado ni ajustado el modelo.

Se trata de una conversión técnica orientada a desarrolladores que necesiten integrar ASR en aplicaciones iOS nativas. La licencia CC BY-SA 4.0 del modelo original se mantiene en esta adaptación, lo que impone obligaciones de atribución y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR original; conversión a Core ML ML Program) |
| Parametros totales | ~50M (según nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa pasos de streaming de 640 ms) |
| Tipos de cuantizacion | Int8 (cuantización lineal per-channel en pesos); cabeza de predicción en float32 |
| Idiomas soportados | Tailandés (th), inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Core ML (.mlpackage); redes `stream.mlpackage` y `read.mlpackage` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original Paxa PoopeyASR 50M más allá de su naturaleza como sistema de reconocimiento automático del habla. La conversión a Core ML divide el flujo de streaming en dos redes ML Program compatibles con iOS 17: `stream.mlpackage`, que procesa un paso de 640 ms con formas fijas, y `read.mlpackage`, que lee las sílabas finalizadas. Los pesos int8 liberados por el autor original se conservan tal cual, con cuantización lineal per-channel, mientras que la cabeza de predicción que marca los límites de sílaba permanece en float32.

No se ha realizado reentrenamiento ni fine-tuning durante la conversión. Según la model card, en clips de prueba los tokens generados coinciden exactamente con el flujo de `infer.py` del modelo original. La lógica de gestión de estado (features, cachés, cortes de sílabas) no está incluida en los archivos Core ML y debe implementarse por separado, siguiendo la referencia del `infer.py` original. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en modo streaming, con pasos de 640 ms.
- Transcripción en tailandés e inglés.
- Segmentación por sílabas mediante una cabeza de predicción dedicada que marca dónde terminan las sílabas.
- Ejecución en dispositivo (on-device) en iOS 17 o superior mediante Core ML.
- Inferencia de baja latencia orientada a transcripción en directo.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción en directo en aplicaciones iOS: el modelo procesa audio en pasos de 640 ms y permite mostrar texto conforme se habla, sin enviar audio a servidores externos.
- Asistentes de voz offline: integración en apps que necesiten dictado o comandos por voz sin conexión, aprovechando la ejecución on-device en iPhone.
- Subtitulado en tiempo real de reuniones o clases: la segmentación por sílabas facilita la emisión incremental de texto en tailandés e inglés.
- Aplicaciones de accesibilidad: dictado por voz para usuarios con dificultades de escritura, con privacidad garantizada al no salir el audio del dispositivo.
- Notas de voz transcritas: conversión de grabaciones a texto en aplicaciones de productividad, con soporte bilingüe tailandés-inglés.
- Prototipado de ASR en el ecosistema Apple: base para desarrolladores que quieran experimentar con reconocimiento de voz Core ML antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica directamente; el modelo se ejecuta en el Neural Engine o GPU de dispositivos Apple.
- Tamaño del repositorio: 0,1 GB, lo que sugiere un modelo muy ligero (~50M parámetros en int8).
- Dispositivos recomendados: iPhone con chip A12 Bionic o superior y iOS 17 o posterior (requisito de ML Program).
- No está pensado para GPU de escritorio (A100, H100, RTX 4090); su despliegue objetivo es Core ML en Apple Silicon.
- Opciones de despliegue: Core ML en apps iOS nativas; la lógica de streaming debe portarse desde el `infer.py` original.
- Latencia y throughput: no disponibles; depende del dispositivo y de la implementación del bucle de streaming.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paxa PoopeyASR 50M Core ML (esta ficha) | ~50M | th, en | Core ML | CC BY-SA 4.0 | Hugging Face |
| Paxa PoopeyASR 50M (original) | ~50M | th, en | No disponible | CC BY-SA 4.0 | Hugging Face |
| Whisper (variantes pequeñas) | 39M–244M | Multilingüe | PyTorch, GGUF, Core ML (comunidad) | MIT | Hugging Face, OpenAI |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está respaldada por Paxa Labs; posibles divergencias con futuras versiones del modelo original.
- Solo cubre tailandés e inglés; no se documenta soporte para otras lenguas.
- La lógica de streaming (features, cachés, cortes de sílabas) no está incluida y debe implementarse manualmente.
- Requiere iOS 17 o superior por el formato ML Program.
- Licencia CC BY-SA 4.0: obliga a atribución y a compartir las obras derivadas bajo la misma licencia; revisar implicaciones para uso comercial.
- Riesgo de alucinación y errores de transcripción inherente a modelos ASR pequeños; no se han publicado métricas de WER.
- Sin datos sobre sesgos específicos del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/pakhapoom/paxa-poopeyasr-50m-coreml
- Modelo original: https://huggingface.co/paxalabs/paxa-poopeyasr-50m
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Código de referencia de la conversión: carpeta `tools/asr` del repositorio de la app Money Trekker (referenciada en la model card; URL no disponible)
