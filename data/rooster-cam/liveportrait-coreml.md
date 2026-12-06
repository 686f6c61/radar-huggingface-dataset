# rooster-cam/liveportrait-coreml

## Resumen

LivePortrait for Core ML es una conversión a Core ML de los módulos del modelo LivePortrait, un sistema de animación facial y transferencia de expresiones basado en imágenes. El repositorio lo publica rooster-cam, el equipo detrás de Rooster, un editor de vídeo para macOS, que lo utiliza para su efecto Eye Contact: la aplicación redibuja los ojos del hablante en un vídeo para simular contacto visual con la cámara. No es un modelo de lenguaje ni un modelo generativo de propósito general, sino un conjunto de seis módulos compilados de un pipeline de animación facial.

El paquete contiene exclusivamente los artefactos de inferencia en formato `.mlmodelc` (Core ML compilado, precisión media), derivados de LivePortrait en el commit `9b294b3d0536135442ea73cb01e6cb3ca7029dd3` con los pesos de `KlingTeam/LivePortrait` en la revisión `82a4fa6735ca58432b6ce39301b4b9ee066dea47`. La conversión se realizó con torch 2.3.0, coremltools 9.0 y numpy 1.26.4, y los scripts de conversión viven en el repositorio de Rooster, no en este repositorio de Hugging Face.

Su relevancia es acotada pero concreta: ofrece una vía lista para producción de ejecutar LivePortrait de forma local en macOS 14 o superior mediante Core ML, con verificación de integridad SHA-256 por archivo y licencia MIT heredada del proyecto original. El tamaño total del repositorio es de aproximadamente 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline LivePortrait (extractor de apariencia, extractor de movimiento, stitching, módulo de warping y generador SPADE) convertido a Core ML |
| Parametros totales | no disponible (el repo publica pesos por módulo, no recuento de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión/animación facial, no de texto) |
| Tipos de cuantizacion | precisión media (half precision) en los `.mlmodelc`; no se documentan otras variantes |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `.mlmodelc` (Core ML compilado), con `model.mil` y `weights/weight.bin` por módulo |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: redistribuye la arquitectura LivePortrait ya entrenada, descompuesta en seis módulos Core ML. `F.mlmodelc` es el extractor de características de apariencia e incluye como segunda salida los primeros pasos del módulo de warping. `M.mlmodelc` es el extractor de movimiento. `S.mlmodelc` realiza el stitching. `Wcore.mlmodelc` implementa el módulo de warping con la red de movimiento (máscara y oclusión) y `Wtail.mlmodelc` contiene las dos últimas convoluciones 2D del warping. `G.mlmodelc` es el generador SPADE. Los dos muestreos 3D del módulo de warping no están incluidos en estos modelos: Rooster los ejecuta por su cuenta. Tampoco se incluyen ni se usan los modelos detector y de landmarks de InsightFace.

La conversión se hizo con torch 2.3.0, coremltools 9.0 y numpy 1.26.4, y después se compiló con `xcrun coremlcompiler compile`. Los scripts de conversión, sus versiones fijadas y las comprobaciones contra PyTorch están en el repositorio de Rooster, en `Packaging/EyeContactModels/`. No se documentan en esta información detalles sobre el dataset de entrenamiento original, el número de tokens (no aplica) ni si hubo RLHF o DPO (no aplica a este tipo de modelo).

## Capacidades

- Animación facial y transferencia de expresiones a partir de una imagen o vídeo de origen, mediante los módulos de apariencia, movimiento, warping y generador SPADE.
- Redibujado de ojos para el efecto Eye Contact de Rooster en macOS.
- Inferencia local en el dispositivo mediante Core ML, sin dependencia de servicios en la nube.
- Verificación de integridad de cada archivo mediante SHA-256 antes de cada carga.
- Ejecución en macOS 14 o superior con modelos compilados en precisión media.
- No incluye detección de rostro ni extracción de landmarks (InsightFace no está incluido); esas etapas deben aportarse externamente.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del pipeline de animación facial.

## Casos de uso

- Efecto Eye Contact en editores de vídeo para macOS: integración directa en Rooster para redibujar los ojos del hablante y simular contacto visual con la cámara, usando los seis módulos Core ML tal cual.
- Corrección de mirada en grabaciones de videollamadas o entrevistas: el pipeline permite reorientar la mirada de un sujeto sin rehacer la grabación, ejecutándose en local en el Mac del usuario.
- Postproducción de contenido para creadores: aplicar el efecto sobre clips de forma local, evitando subir material facial sensible a servicios externos.
- Prototipado de animación facial en macOS: reutilizar los módulos convertidos como base para experimentos de transferencia de expresiones en aplicaciones nativas con Core ML.
- Investigación en animación facial reproducible: el repositorio fija commits y revisiones de pesos, y publica hashes SHA-256, lo que facilita la reproducibilidad de experimentos.
- Integración en aplicaciones macOS con descarga bajo demanda: el patrón de Rooster (descarga en el primer uso, fijada a una revisión, con verificación de hash por archivo) sirve como referencia para distribuir modelos Core ML de forma segura.
- Automatización de pipelines de vídeo en macOS: encadenar los módulos con las etapas de detección y landmarks propias para generar variantes de un clip de forma por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido de GPU dedicada; el consumo es de memoria unificada en macOS. Los pesos publicados suman aproximadamente 260 MB (los mayores son `G` con 110,7 MB, `Wcore` con 88,6 MB y `M` con 56,3 MB), más el overhead de Core ML y de las etapas no incluidas (detección, landmarks y muestreos 3D).
- GPU recomendadas: cualquier Mac con Apple Silicon o GPU compatible con Core ML en macOS 14 o superior; no se documentan requisitos para A100, H100 o RTX 4090 porque el formato `.mlmodelc` está orientado a Apple.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada suficiente; el tamaño del repo es de 0,3 GB.
- Opciones de despliegue: Core ML en macOS 14 o superior mediante `xcrun coremlcompiler compile` y carga de los `.mlmodelc`; no se documentan opciones para vLLM, llama.cpp, Ollama o TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| LivePortrait for Core ML (este repo) | Módulos de animación facial convertidos a Core ML | `.mlmodelc` (half precision) | MIT | no aplica | Hugging Face, repo de 0,3 GB |
| LivePortrait original (`KlingTeam/LivePortrait`) | Pipeline completo de animación facial en PyTorch | Pesos PyTorch | MIT | no aplica | Hugging Face, revisión `82a4fa6...` |
| InsightFace | Detección y landmarks faciales | Pesos propios | no disponible en esta información | no aplica | No incluido en este repo |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no hace código ni matemáticas, y no soporta tool calling ni agentes.
- Solo funciona en macOS 14 o superior: los `.mlmodelc` están compilados para Core ML y no son portables a otras plataformas sin reconversión.
- Faltan componentes del pipeline: los dos muestreos 3D del módulo de warping y los modelos de detección y landmarks de InsightFace no están incluidos; sin ellos el pipeline no es autónomo.
- No se documentan sesgos, tasas de alucinación ni comportamiento en dominios fuera de la animación facial; cualquier evaluación de calidad visual deberá hacerse por separado.
- La licencia MIT permite uso comercial, pero se debe conservar el texto de `LICENSE` y la atribución de `NOTICE` que nombra la fuente y los cambios realizados.
- Los pesos están en precisión media, lo que puede introducir diferencias numéricas respecto a la versión PyTorch original; el autor indica que hay comprobaciones contra PyTorch en su repositorio, pero no se publican métricas en esta información.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-06; no hay evidencia de adopción ni de mantenimiento a largo plazo.
- No se especifican restricciones de uso sobre imágenes de personas: el uso responsable (consentimiento, deepfakes) queda bajo responsabilidad de quien despliega el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rooster-cam/liveportrait-coreml
- LivePortrait original en Hugging Face: https://huggingface.co/KlingTeam/LivePortrait
- Repositorio de Rooster (scripts de conversión en `Packaging/EyeContactModels/`): no disponible en la información proporcionada
- Paper de LivePortrait: no disponible en la información proporcionada
- Demo de LivePortrait: no disponible en la información proporcionada
