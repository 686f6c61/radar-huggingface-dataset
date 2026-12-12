# onemira/pyannote-segmentation-3.0-onnx

## Resumen

pyannote-segmentation-3.0-onnx es un espejo sin modificaciones del modelo de segmentación de hablantes pyannote/segmentation-3.0, empaquetado en formato ONNX para su ejecución local con ONNX Runtime. Lo publica el usuario onemira como artefacto de infraestructura para su ecosistema de productos de grabación de voz con procesamiento en dispositivo (OneMira Desktop, OneMira for iOS y el grabador C1). No se trata de un modelo de lenguaje generativo, sino de un modelo acústico de segmentación neuronal que detecta turnos de habla y cambios de hablante en audio.

El modelo original lo desarrolló el equipo de pyannote (CNRS) y esta versión ONNX proviene del archivo público de releases de sherpa-onnx, no del checkpoint PyTorch original alojado en Hugging Face (que exige aceptar una puerta de contacto). El artefacto pesa 6.958.444 bytes (aproximadamente 6,6 MiB) y mantiene el nombre de fichero original del archivo de distribución.

Su relevancia es práctica: permite incorporar diarización y segmentación de hablantes en pipelines locales sin dependencia de la nube ni de frameworks de PyTorch, con una licencia MIT que facilita la integración comercial. El repositorio no incluye pesos en formato safetensors ni GGUF, y no se publican parámetros, contexto ni idiomas en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal de segmentación de hablantes (pyannote segmentation 3.0), exportada a ONNX; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible; se distribuye un único artefacto ONNX de 6.958.444 bytes |
| Idiomas soportados | no disponible en la model card; el ecosistema OneMira declara separación de hablantes en 99 idiomas, pero no se especifica por modelo |
| Licencia | MIT (pesos, Copyright 2022 CNRS); scripts de exportación/ejemplo de sherpa-onnx bajo Apache-2.0 |
| Formato de pesos | ONNX (archivo `sherpa-onnx-pyannote-segmentation-3-0.tar.bz2`); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original más allá de su función: segmentación neuronal de hablantes (neural speaker segmentation). Se trata de un modelo acústico que procesa audio y produce etiquetas de actividad de hablante por tramas, utilizado como etapa previa a la agrupación (clustering) en pipelines de diarización. Esta versión es una exportación a ONNX generada por el proyecto sherpa-onnx, pensada para inferencia con ONNX Runtime.

No se dispone de datos sobre el número de tokens o horas de audio de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste fino o RLHF (no aplicables a un modelo de segmentación). Tampoco se documentan innovaciones técnicas específicas en la model card del espejo. El espejo es byte a byte idéntico al archivo original, verificado con SHA-256 `24615ee884c897d9d2ba09bb4d30da6bb1b15e685065962db5b02e76e4996488`.

## Capacidades

- Segmentación de hablantes en audio: detección de turnos de habla y cambios de hablante por tramas.
- Diarización offline: sirve como etapa de segmentación en pipelines de separación multi-hablante para reuniones y entrevistas grabadas.
- Ejecución local en dispositivo mediante ONNX Runtime, sin subida obligatoria a la nube.
- Integración con el ecosistema sherpa-onnx para pipelines de reconocimiento y segmentación de voz.
- No es un modelo generativo: no produce texto, no razona, no genera código ni matemáticas.
- No dispone de tool calling, function calling ni capacidades de agente.
- No se documentan capacidades multilingües específicas del modelo ni modos especiales (thinking, visión, audio generativo).

## Casos de uso

- Diarización de reuniones grabadas: el modelo segmenta los turnos de habla y permite separar intervinientes en actas automáticas, ejecutándose localmente con ONNX Runtime tras la descarga inicial.
- Entrevistas y notas de voz en escritorio: integrado en OneMira Desktop (macOS 12+ / Windows 10/11), identifica hablantes sin subir el audio a la nube, lo que reduce el coste por minuto a cero.
- Grabación en dispositivo dedicado: el grabador OneMira C1 usa este modelo para separar hablantes de forma offline en grabaciones de hasta 45 horas de batería y con almacenamiento local de 32/64 GB.
- Transcripción con etiquetas de hablante: combinado con un motor ASR de sherpa-onnx, permite generar transcripciones con marcas de quién habla en cada momento.
- Cumplimiento de privacidad: en entornos sanitarios o legales, el procesamiento local evita la transferencia de audio a servicios externos, requisito habitual en datos sensibles.
- Investigación en diarización: sirve como componente de segmentación reproducible en experimentos con ONNX Runtime, al ser un artefacto pequeño (6,6 MiB) y de licencia MIT.
- Prototipado en pipelines embebidos: su tamaño reducido y formato ONNX facilitan el despliegue en dispositivos con recursos limitados y sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de DER (diarization error rate), precisión de segmentación ni latencia, y no se aportan comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño del artefacto (6,6 MiB) es previsible que la inferencia quepa en memoria muy reducida, pero no se confirma en la documentación.
- GPU recomendadas: no disponibles; el modelo está pensado para ejecución con ONNX Runtime, lo que permite CPU y aceleración opcional.
- GPU de consumo: no se documenta compatibilidad específica con RTX 4090 u otras; el diseño apunta a ejecución en dispositivo (escritorio y móvil) sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime; integración con el ecosistema sherpa-onnx. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de audio de segmentación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| pyannote-segmentation-3.0-onnx (este) | Segmentación de hablantes | ONNX | MIT (pesos) / Apache-2.0 (scripts) | Espejo público en HF | Artefacto de 6,6 MiB, sin puerta de acceso |
| pyannote/segmentation-3.0 (original) | Segmentación de hablantes | PyTorch | MIT (pesos) | HF con puerta de contacto | Requiere aceptar condiciones de acceso |
| sherpa-onnx-pyannote-segmentation-3-0 | Segmentación de hablantes | ONNX | MIT / Apache-2.0 | Release público en GitHub | Origen del artefacto espejado |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas ni ejecuta instrucciones; su uso está limitado a segmentación de audio.
- El espejo no incluye el checkpoint PyTorch original ni la puerta de acceso de pyannote; quien necesite el modelo en PyTorch debe acudir a la fuente original.
- La licencia de los pesos es MIT, pero los scripts de exportación y ejemplo de sherpa-onnx son Apache-2.0; deben conservarse `LICENSE.sherpa-onnx` y sus avisos.
- No se documentan sesgos, tasas de error ni comportamiento en condiciones acústicas adversas (ruido, solapamiento de hablantes, acentos).
- No se especifican idiomas soportados por el modelo; la cifra de 99 idiomas del ecosistema OneMira corresponde al producto, no al modelo.
- El repositorio no incluye pipeline declarado en Hugging Face ni documentación de uso más allá de la model card.
- Al ser un espejo sin modificaciones, no hay garantía de mantenimiento ni de actualizaciones por parte del autor del espejo.

## Enlaces

- Repositorio del espejo: https://huggingface.co/onemira/pyannote-segmentation-3.0-onnx
- Modelo original: https://huggingface.co/pyannote/segmentation-3.0
- Archivo de distribución sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/releases/download/speaker-segmentation-models/sherpa-onnx-pyannote-segmentation-3-0.tar.bz2
- Producto OneMira C1: https://onemira.com/products/c1
- Comparativas OneMira: https://onemira.com/compare
- Guía de grabadora sin suscripción: https://onemira.com/ai-voice-recorder-without-subscription
- Dataset TCO: https://huggingface.co/datasets/onemira/ai-voice-recorder-without-subscription-2026
- Servidor MCP OKF Wiki: https://github.com/onemira-space/okf-wiki-mcp
- Registro MCP: https://registry.modelcontextprotocol.io/v0.1/servers?search=okf-wiki-mcp
- Validador OKF Markdown: https://www.npmjs.com/package/okf-markdown
- Tarjeta del servidor MCP: https://onemira.com/.well-known/mcp/server-card.json
- Plantillas de reuniones: https://onemira.com/meeting-minutes-templates
- Producto en Amazon US: https://www.amazon.com/dp/B0HM6YDLJ4
