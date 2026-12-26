# NotSoCompany/notsosafety-omni-nano

## Resumen
NotSoSafety Omni Nano es un paquete de configuración y políticas del SDK NotSoSafety, orientado a moderación de contenido multimodal en local. El repositorio no contiene pesos: fija revisiones, tamaños y digests SHA-256 de tres componentes ONNX (Vision Nano, Text Small y Audio Small) que el SDK descarga bajo demanda. Lo desarrolla NotSoCompany y se publica bajo licencia Apache 2.0.

El paquete resuelve la detección combinada de contenido explícito, gore, contenido sugerente y estilo fotográfico en imágenes, texto, audio y fotogramas muestreados de vídeo, con ejecución en CPU (FP16 para visión, INT8 para texto y FP32 para audio) y un peso total de 496,8 MB en los tres componentes. Es relevante para desarrolladores que necesitan un pipeline de moderación desplegable en entornos sin GPU, con control de umbrales y ejecución offline mediante precarga de componentes.

La arquitectura concreta de los clasificadores no se detalla en la documentación disponible; el bundle expone grafos ONNX que devuelven probabilidades calibradas y el SDK añade reglas de contexto y seguridad por encima de esas puntuaciones.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (grafos ONNX; clasificadores visual, de texto y de eventos de audio) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (Vision Nano), INT8 (Text Small), FP32 (Audio Small); exportaciones FP16 alternativas listadas en el catálogo |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

Tamaños de los componentes fijados en el repositorio:

| Componente | Salidas | Precisión en CPU | Descarga |
|---|---:|---|---:|
| Vision Nano | 4 | FP16 | 10,2 MB |
| Text Small | 19 | INT8 | 471,8 MB |
| Audio Small | 8 | FP32 | 14,7 MB |
| Total (tres componentes) | 31 | - | 496,8 MB |

El total incluye metadatos y ficheros de tokenizador; excluye el paquete Python, las herramientas opcionales y los modelos OCR.

## Arquitectura y entrenamiento
El repositorio funciona como catálogo reproducible: `config.json` fija, para cada componente, una revisión, un tamaño de fichero y un digest SHA-256, y remite a los repositorios de pesos enlazados (NotSoCompany/notsosafety-vision-nano, notsosafety-text-small y notsosafety-audio-small) en revisiones concretas. El SDK resuelve los grafos ONNX y aplica posteriormente reglas de contexto y seguridad; los grafos ya devuelven probabilidades calibradas.

Los umbrales se almacenan en `thresholds.json`, indexados por componente y etiqueta, con tres perfiles: `standard` por defecto, `relaxed` para reducir falsos positivos y `strict` para mayor sensibilidad. No se han publicado en la información disponible datos sobre conjuntos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO; la model card remite a los repositorios de cada componente para datos de entrenamiento, evaluación y atribución.

## Capacidades
- Clasificación de imágenes en cuatro salidas: contenido explícito, gore, contenido sugerente y estilo fotográfico.
- Clasificación de texto en 19 etiquetas mediante el componente Text Small (INT8).
- Detección de eventos de audio en 8 categorías (sin transcripción).
- Análisis de vídeo mediante muestreo de fotogramas.
- Combinación de modalidades en una misma llamada de escaneo (imagen con pie de foto, texto, audio).
- Umbrales configurables por componente y etiqueta, con perfiles `standard`, `relaxed` y `strict`.
- Inspección de cobertura por modalidad en cada decisión (`result.coverage.text.status`) y planificación de componentes cargados (`scanner.plan()`).
- Uso offline: `scanner.prefetch()` con conexión y reapertura con `local_files_only=True`.
- Selección de variantes por tamaño mediante los parámetros `vision=`, `text=` y `audio_events=`; los valores `"large"` mapean a Base en Text y Audio.
- Integración como paquete Python `notsosafety[standard]`.

## Casos de uso
- Moderación de texto en un backend de comunicaciones: el componente Text Small (471,8 MB, INT8) clasifica mensajes en 19 etiquetas ejecutándose en CPU, lo que permite desplegarlo en el mismo nodo de aplicación sin GPU y con un coste de memoria inferior a 0,5 GB.
- Cribado de imágenes subidas por usuarios: Vision Nano (10,2 MB) devuelve las cuatro salidas agregadas (explícito, gore, sugerente, estilo) y permite filtrar antes de almacenar o publicar, con la opción de cambiar a Small o Large si se necesitan categorías visuales individuales o un control de estilo más fino.
- Moderación de vídeo en ingesta: el SDK muestrea fotogramas y aplica el clasificador visual; conviene revisar la cobertura porque los eventos breves pueden no aparecer en los fotogramas muestreados.
- Detección de eventos de audio y voz en clips: Audio Small (14,7 MB, FP32) cubre 8 categorías de eventos; es adecuado para precribado de clips cortos y requiere validar las puntuaciones con clips con relleno, ya que pueden diferir de las usadas para fijar umbrales.
- Pipeline con reglas de negocio diferenciadas por producto: los perfiles `relaxed` y `strict` permiten aplicar mayor o menor sensibilidad sin cambiar de modelo, ajustando expectativas de falsos positivos por contexto (por ejemplo, foros infantiles frente a comentarios de una web técnica).
- Despliegue en entornos aislados o perimetrales: con `scanner.prefetch()` y `local_files_only=True` el escáner funciona sin conexión tras la descarga, lo que encaja en instalaciones on-premise o dispositivos con conectividad intermitente.
- Precribado combinado imagen + texto: `scanner.scan("photo.jpg", text="Train platform")` permite evaluar conjuntamente la imagen y su pie de foto, útil para moderar publicaciones con caption antes de la revisión humana.
- Automatización de revisión con revisión humana posterior: la decisión (`result.decision`) y la cobertura permiten encaminar solo los casos dudosos a moderadores, reduciendo el volumen de revisión manual.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Inferencia en CPU: los tres componentes suman 496,8 MB en disco (incluidos metadatos y tokenizador) y están pensados para ejecución en CPU; no se requiere GPU.
- Presión de memoria en ejecución: no disponible de forma explícita; orientativamente, el componente mayor (Text Small, 471,8 MB en INT8) domina la huella y Vision Nano (10,2 MB) y Audio Small (14,7 MB) son marginales.
- GPU recomendadas: no disponibles; el paquete está optimizado para `device="cpu"` según la documentación.
- Cabe en GPU de consumo: no aplica como requisito; la inferencia declarada es en CPU.
- Opciones de despliegue: SDK `notsosafety[standard]` de Python sobre grafos ONNX; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La documentación menciona que el SDK descarga cada componente en el primer uso, lo que conviene evitar en rutas críticas mediante `prefetch()`.
- Nota de selección: con `text="large"` o `audio_events="large"` se selecciona la variante Base, con un tamaño distinto al de este bundle.

## Comparativa con modelos similares
No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de modelos alternativos de moderación multimodal en la información proporcionada. Comparativa disponible solo a nivel de configuración:

| Aspecto | NotSoSafety Omni Nano (bundle) | Alternativas de la misma familia |
|---|---|---|
| Componentes | Vision Nano, Text Small, Audio Small | Small y Large (categorías visuales individuales, control de estilo más fino); Base como `"large"` en Text y Audio |
| Tamaño en disco | 496,8 MB (tres componentes) | No disponible para Small/Large en la información proporcionada |
| Salidas | 4 visión, 19 texto, 8 audio | No disponible |
| Precisión CPU | FP16 / INT8 / FP32 | Exportaciones FP16 alternativas listadas |
| Licencia | Apache 2.0 | No disponible |
| Contexto | No disponible | No disponible |

## Limitaciones y advertencias
- El repositorio no incluye pesos: contiene configuración y políticas; el SDK descarga los modelos de los repositorios enlazados en revisiones fijadas. Sin el paquete `notsosafety`, el bundle por sí solo no ejecuta inferencia.
- El muestreo de fotogramas en vídeo puede perder eventos breves; la decisión debe interpretarse junto a la cobertura por modalidad.
- Las puntuaciones de audio en clips con relleno pueden diferir de las empleadas para calibrar los umbrales.
- Las puntuaciones de audio no ofrecen transcripción.
- La puntuación individual no explica por sí sola la decisión: el SDK aplica reglas de contexto y seguridad adicionales.
- No hay información sobre sesgos, idiomas soportados, longitudes de contexto ni comportamiento en dominios específicos; es necesario probar los ajustes seleccionados con medios representativos del caso de uso y revisar los hallazgos inciertos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de la licencia (atribución y aviso de cambios); el SDK y las dependencias opcionales tienen sus propias condiciones.
- El paquete descarga componentes en el primer uso; en producción conviene precargarlos para evitar latencias imprevistas.
- El total de 496,8 MB excluye OCR, herramientas opcionales y el paquete Python; el despliegue real ocupa más espacio.

## Enlaces
- Repositorio Hugging Face del bundle: https://huggingface.co/NotSoCompany/notsosafety-omni-nano
- Vision Nano (revisión fijada): https://huggingface.co/NotSoCompany/notsosafety-vision-nano/tree/b18fef08e4c0de8ec87cf0e3e38a2af0a2799f76
- Text Small (revisión fijada): https://huggingface.co/NotSoCompany/notsosafety-text-small/tree/61a32a90eb5c8296c059de5dbc71fb0ead941b17
- Audio Small (revisión fijada): https://huggingface.co/NotSoCompany/notsosafety-audio-small/tree/7a0d2297ca83eb7fdebc466a2c4500b256b2d1e1
- Configuración del bundle: https://huggingface.co/NotSoCompany/notsosafety-omni-nano/blob/main/config.json
- Umbrales: https://huggingface.co/NotSoCompany/notsosafety-omni-nano/blob/main/thresholds.json
- Licencia: https://huggingface.co/NotSoCompany/notsosafety-omni-nano/blob/main/LICENSE
