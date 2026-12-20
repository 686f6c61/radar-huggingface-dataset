# RebhiFarraj/sawt-dialect-small

## Resumen

`sawt-dialect-small` es una conversión cuantizada a 8 bits en formato ONNX del modelo `oddadmix/whisper-small-arabic-dialectal-v2`, orientada a la transcripción automática de voz (ASR) en árabe dialectal. Lo publica el usuario RebhiFarraj y está pensado para ejecutarse directamente en el navegador mediante la librería Transformers.js, sin necesidad de servidor ni GPU dedicada.

El modelo resuelve el problema de llevar un sistema de reconocimiento de voz en árabe a entornos web y dispositivos con recursos limitados: al estar exportado a ONNX y cuantizado a 8 bits, reduce el peso del repositorio a unos 0.3 GB y permite inferencia local en cliente. Se apoya en la arquitectura Whisper small (familia encoder-decoder de OpenAI para ASR) afinada por el autor original para dialectos árabes.

Su relevancia radica en que facilita el despliegue de transcripción en árabe dialectal en aplicaciones web, extensiones o demos sin infraestructura de backend, aunque no se han publicado métricas de rendimiento ni detalles de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper small (encoder-decoder transformer para ASR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (ONNX) |
| Idiomas soportados | árabe (ar), con foco en dialectos árabes |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (transformers.js) |

## Arquitectura y entrenamiento

El modelo se basa en `oddadmix/whisper-small-arabic-dialectal-v2`, un Whisper small afinado para árabe dialectal. Whisper emplea una arquitectura transformer encoder-decoder entrenada originalmente por OpenAI para transcripción y traducción de voz, con un encoder que procesa espectrogramas de audio y un decoder autorregresivo que genera tokens de texto.

Esta versión concreta no ha sido reentrenada: es una conversión del modelo base a ONNX con cuantización de 8 bits, tomada del repositorio `onnx-community/whisper-small-arabic-dialectal-v2-ONNX`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste con RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automático de voz (ASR) en árabe, con orientación a dialectos árabes.
- Transcripción de audio a texto mediante el pipeline `automatic-speech-recognition`.
- Ejecución en navegador mediante Transformers.js sobre pesos ONNX cuantizados a 8 bits.
- Inferencia local en cliente, sin backend ni GPU obligatoria.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción en aplicaciones web: integrar el modelo con Transformers.js para convertir voz del usuario en texto dentro del navegador, sin exponer datos de audio a un servidor.
- Subtitulado de contenido en árabe dialectal: generar transcripciones de vídeos o grabaciones en dialectos árabes para posterior revisión o publicación.
- Asistentes de voz en cliente: alimentar interfaces de dictado o búsqueda por voz en aplicaciones web ligeras donde no se quiere depender de APIs externas.
- Herramientas de accesibilidad: ofrecer dictado por voz en árabe a usuarios con dificultades de escritura, ejecutándose localmente en el dispositivo.
- Prototipos de investigación en dialectología árabe: recoger y transcribir muestras de habla dialectal para estudios lingüísticos o anotación de corpus.
- Demos educativas de ASR en el navegador: mostrar el funcionamiento de Whisper y Transformers.js en talleres o documentación técnica sin infraestructura de servidor.
- Aplicaciones offline en dispositivos modestos: al pesar unos 0.3 GB y estar cuantizado a 8 bits, puede empaquetarse en PWA o apps de escritorio con Electron para uso sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un modelo Whisper small cuantizado a 8 bits en ONNX, el peso ronda los 0.3 GB, por lo que la inferencia en CPU o en GPU de gama baja es viable.
- GPU recomendadas: no se especifican; el modelo está orientado a ejecución en navegador y CPU, por lo que no requiere A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: sí, es apto para GPUs de consumo e incluso para ejecución íntegra en CPU o WASM en el navegador.
- Opciones de despliegue: Transformers.js en navegador (principal), y en general cualquier runtime compatible con ONNX (ONNX Runtime Web, ONNX Runtime, etc.).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sawt-dialect-small | no disponible (Whisper small, 8-bit ONNX) | no disponible | árabe | Apache 2.0 | Hugging Face, Transformers.js |
| oddadmix/whisper-small-arabic-dialectal-v2 | Whisper small (no disponible el detalle) | no disponible | árabe | no disponible en la información | Hugging Face |
| onnx-community/whisper-small-arabic-dialectal-v2-ONNX | Whisper small (ONNX) | no disponible | árabe | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Al estar cuantizado a 8 bits en ONNX, puede perder precisión frente al modelo original en float32/float16; no hay métricas publicadas que cuantifiquen esa pérdida.
- El modelo está especializado en árabe dialectal; no se documenta soporte para otros idiomas.
- Riesgo de alucinación y errores de transcripción propio de los modelos Whisper, especialmente con audio ruidoso o dialectos poco representados.
- No se han publicado datos de entrenamiento, sesgos ni evaluaciones; el uso en producción debería ir precedido de validación propia.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del repositorio ONNX de origen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso o mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RebhiFarraj/sawt-dialect-small
- Modelo base: https://huggingface.co/oddadmix/whisper-small-arabic-dialectal-v2
- Repositorio ONNX de origen: https://huggingface.co/onnx-community/whisper-small-arabic-dialectal-v2-ONNX
