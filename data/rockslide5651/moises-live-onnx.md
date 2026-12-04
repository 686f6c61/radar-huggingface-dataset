# Rockslide5651/moises-live-onnx

## Resumen

Moises Live Vocals — ONNX models es un conjunto de exportaciones en formato ONNX de los modelos de separación de voces de la aplicación Moises Live, distribuido por el usuario Rockslide5651 en Hugging Face. No se trata de un modelo de lenguaje ni de un modelo fundacional generativo, sino de una colección de pesos de redes neuronales especializadas en separación de fuentes de audio (source separation), concretamente orientadas a aislar la pista vocal de una mezcla musical. Los archivos se obtuvieron extrayéndolos de la aplicación Moises Live, según indica el propio autor en la model card.

El repositorio incluye cuatro variantes: dos para GPU en float32 (aproximadamente 95 MB cada una) y dos para NPU, cuantizadas y mapeadas a hardware específico (aproximadamente 47 MB cada una). A su vez, cada variante existe en dos configuraciones de entrada: una que procesa únicamente la mezcla vocal y otra que acepta voces y guitarras como entradas separadas. El tamaño total del repositorio es de 0,3 GB.

La relevancia de esta ficha es limitada en el contexto de evaluación de modelos de IA open source: se trata de un artefacto derivado de una aplicación propietaria, sin model card técnica detallada, sin benchmarks publicados y con una licencia "other" que remite a los derechos de Moises (Muse Group). No debe confundirse con un modelo de propósito general ni tratarse como tal en pipelines de generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de separación de fuentes de audio; detalles no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | float32 (variantes GPU); cuantización/mapeo hardware para NPU (variantes NPU, ~47 MB) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other (derechos de Moises / Muse Group; uso comercial vía API de Moises) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo. La model card únicamente describe los archivos exportados y su uso mediante ONNX Runtime, sin detallar el tipo de red (por ejemplo, si se trata de una U-Net, un transformer de audio o un modelo híbrido), el número de parámetros ni la composición del dataset de entrenamiento. Tampoco se indican detalles sobre el proceso de entrenamiento, funciones de pérdida ni técnicas de aumento de datos.

Lo que sí se puede afirmar es que existen dos familias de variantes: las de GPU, en float32 y de aproximadamente 95 MB, pensadas para ejecutarse con `CUDAExecutionProvider`; y las de NPU, de aproximadamente 47 MB, descritas como versiones cuantizadas y mapeadas a hardware para inferencia en dispositivo. Además, hay dos configuraciones de entrada: una que recibe solo la mezcla vocal y otra que recibe voces y guitarras. No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.), lo cual es esperable dado que no es un modelo de lenguaje.

## Capacidades

- Separación de la pista vocal a partir de una mezcla de audio musical.
- Variante con entrada de voces y guitarras para separación conjunta de ambas fuentes.
- Inferencia en GPU mediante ONNX Runtime con `CUDAExecutionProvider`.
- Inferencia en NPU mediante las variantes cuantizadas y mapeadas a hardware.
- Ejecución en dispositivo (on-device), dado el reducido tamaño de los archivos (47-95 MB).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión ni audio generativo; su única función es la separación de fuentes.

## Casos de uso

- Karaoke y eliminación de voz: se puede procesar una mezcla musical para atenuar o aislar la pista vocal, generando una versión instrumental utilizable en aplicaciones de karaoke o ensayo.
- Producción musical y remezclas: extraer la pista vocal para reutilizarla en una nueva mezcla o remezcla, aprovechando el tamaño reducido del modelo para integrarlo en herramientas de escritorio.
- Edición de audio en dispositivo: al existir variantes NPU de ~47 MB, el modelo puede desplegarse en aplicaciones móviles o dispositivos embebidos para separación de voz sin conexión a la nube.
- Limpieza de grabaciones: aislar la voz de una grabación con acompañamiento para mejorar la inteligibilidad en podcasts, entrevistas o demos.
- Procesamiento por lotes en servidores con GPU: usar la variante float32 con `CUDAExecutionProvider` para separar voces en lotes de archivos dentro de un pipeline de postproducción.
- Investigación en separación de fuentes: servir como referencia o baseline para comparar técnicas de source separation, dado que los pesos están en ONNX y son fáciles de cargar con ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; los archivos son pequeños (95 MB en float32), por lo que la VRAM necesaria para los pesos es mínima (del orden de cientos de MB incluyendo buffers de inferencia, estimación no confirmada).
- GPU recomendadas: cualquier GPU compatible con CUDA y ONNX Runtime; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: probablemente sí, dado el tamaño reducido de los pesos, aunque no se confirma en la información disponible.
- Opciones de despliegue: ONNX Runtime (con `CUDAExecutionProvider` para GPU); las variantes NPU requieren hardware NPU compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación con alternativas de separación de fuentes (por ejemplo, Demucs, Spleeter o MDX-Net).

## Limitaciones y advertencias

- Licencia "other": los derechos de los modelos originales pertenecen a Moises (Muse Group); el uso comercial requiere acudir a la oferta de API de Moises en https://developer.moises.ai.
- Los archivos se obtuvieron extrayéndolos de la aplicación Moises Live, lo que plantea dudas sobre la legitimidad de la redistribución y sobre las condiciones de uso.
- No hay model card técnica: se desconoce la arquitectura, el entrenamiento y el rendimiento real.
- No se han publicado benchmarks ni métricas de calidad de separación (SDR, SI-SDR, etc.).
- No es un modelo de lenguaje: no debe evaluarse con métricas de texto ni usarse para generación, razonamiento o código.
- Riesgo de resultados deficientes en mezclas no representativas del dominio de entrenamiento (no documentado).
- Las variantes NPU están mapeadas a hardware específico y pueden no ser portables a otras NPU.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Rockslide5651/moises-live-onnx
- API de Moises (uso comercial): https://developer.moises.ai
