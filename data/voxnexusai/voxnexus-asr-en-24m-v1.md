# voxnexusai/VoxNexus-ASR-en-24M-v1

## Resumen

VoxNexus-ASR-en-24M-v1 es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por voxnexusai. Se trata de un modelo compacto de aproximadamente 24 millones de parámetros construido sobre la arquitectura Zipformer, optimizado para inferencia en streaming y desplegado en formatos ONNX y MNN a través del ecosistema sherpa-onnx. Su reducido tamaño lo orienta a escenarios de baja latencia y ejecución en dispositivos con recursos limitados, como CPUs de servidor, sistemas embebidos o hardware de borde.

El modelo aparece referenciado con el identificador arXiv 2612.14803 en sus metadatos, lo que sugiere un artículo técnico asociado, aunque no se dispone del contenido del mismo en la información proporcionada. Está publicado bajo la licencia propietaria voxnexus-asr-community-1.0 y su acceso es restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de poder descargarlo.

Con 112 descargas y 121 likes en el momento de la consulta, el modelo se posiciona como una opción de nicho dentro del ecosistema sherpa-onnx para transcripción en tiempo real en inglés. Su relevancia actual radica en la combinación de un tamaño muy reducido con soporte de streaming nativo, un perfil poco común entre los modelos ASR publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer (streaming) |
| Parámetros totales | aproximadamente 24 M (según el nombre del modelo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (formatos ONNX y MNN; cuantizaciones concretas no especificadas) |
| Idiomas soportados | inglés (en) |
| Licencia | voxnexus-asr-community-1.0 (propietaria, acceso restringido) |
| Formato de pesos | ONNX, MNN |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Zipformer, un diseño de transformer eficiente orientado a ASR que combina codificadores de múltiples resoluciones temporales para reducir el coste computacional manteniendo la precisión. La variante publicada está optimizada para streaming, lo que implica atención causal y procesamiento por chunks de audio, adecuada para transcripción en tiempo real.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de técnicas de alineación como RLHF o DPO, ni detalles sobre aumentación de datos o estrategias de destilación. El identificador arXiv 2612.14803 podría contener estos detalles, pero su contenido no está incluido en la información proporcionada. Los formatos de exportación ONNX y MNN, junto con la integración en sherpa-onnx, indican un enfoque claro hacia el despliegue en producción sobre CPU y dispositivos de borde.

## Capacidades

- Reconocimiento automático del habla en inglés con soporte de streaming (procesamiento incremental de audio).
- Transcripción de audio por chunks, apta para aplicaciones de tiempo real.
- Exportación a ONNX y MNN para inferencia en CPU y dispositivos de borde mediante sherpa-onnx.
- Modelo exclusivamente de ASR: no se documentan capacidades de generación de texto, razonamiento, código, matemáticas o visión.
- No se documenta soporte de tool calling ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.
- No se documentan modos especiales como thinking mode, audio generation o diálogo.

## Casos de uso

- Subtitulado en tiempo real: el modo streaming permite transcribir audio conforme llega, adecuado para subtítulos en directo en inglés con baja latencia.
- Asistentes de voz en dispositivos de borde: su tamaño de 24 M y los formatos ONNX/MNN permiten ejecutarlo en hardware con recursos limitados sin depender de la nube.
- Transcripción de reuniones y notas de voz: integrable en aplicaciones de escritorio o móviles mediante sherpa-onnx para convertir audio en texto en inglés.
- Dictado por voz en aplicaciones: la inferencia en CPU y el bajo consumo de memoria facilitan su integración en editores de texto o herramientas de productividad.
- Análisis de llamadas y atención al cliente: transcripción por lotes de grabaciones en inglés para extracción de métricas y búsqueda sobre el texto generado.
- Sistemas de accesibilidad: conversión de voz a texto en aplicaciones de apoyo a personas con discapacidad auditiva, con despliegue local que evita enviar audio a servidores externos.
- Preprocesado en pipelines de voz: primer paso de transcripción antes de etapas de NLP (clasificación, extracción de entidades) en sistemas de análisis de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Con 24 M de parámetros, el modelo es muy ligero; en FP32 ocuparía del orden de decenas de MB, aunque no se confirman cifras exactas.
- GPU recomendadas: no se especifican. Por tamaño, cualquier GPU consumer moderna podría ejecutarlo, pero el modelo está orientado a CPU.
- Compatibilidad con GPU consumer: previsiblemente sí por su tamaño, aunque no se documenta.
- Opciones de despliegue: sherpa-onnx (soporte nativo), runtime ONNX y runtime MNN.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni especificaciones de modelos comparables en la información recibida.

## Limitaciones y advertencias

- Solo admite inglés; no es adecuado para otros idiomas sin un modelo específico.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de la descarga.
- Licencia propietaria voxnexus-asr-community-1.0: deben revisarse las restricciones de uso comercial antes de integrarlo en producción.
- Al ser un modelo de 24 M de parámetros, es esperable una precisión inferior a la de modelos ASR de mayor tamaño en condiciones de ruido o acentos marcados, aunque no se dispone de datos que lo cuantifiquen.
- No se documentan sesgos específicos ni tasas de error por dominio.
- Riesgo de errores de transcripción en audio con ruido, solapamiento de hablantes o vocabulario técnico; no se dispone de métricas WER publicadas.
- No se especifican limitaciones de longitud de audio ni de contexto; conviene validar el comportamiento en streaming con chunks largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voxnexusai/VoxNexus-ASR-en-24M-v1
- Referencia arXiv (identificador en metadatos, contenido no verificado): arXiv 2612.14803
- sherpa-onnx (ecosistema de despliegue referenciado en las etiquetas): no se proporciona URL en la información disponible.
