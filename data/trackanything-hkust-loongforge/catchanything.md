# trackanything-hkust-loongforge/CatchAnything

## Resumen

CatchAnything es un sistema de seguimiento de objetos en vídeo guiado por lenguaje natural (vision-language tracking) desarrollado por el grupo trackanything-hkust-loongforge. A diferencia de los trackers clásicos que requieren un bounding box inicial, CatchAnything localiza y sigue un objeto descrito con texto libre, por ejemplo "el ciclista con chaqueta amarilla que adelanta al autobús", frame a frame. El sistema combina un Local Tracker basado en DINOv2 ViT-L/14 con un Semantic Grounder derivado del modelo multimodal LocateAnything-3B de NVIDIA, que verifica la identidad del objetivo mediante una memoria jerárquica de observaciones pasadas.

La innovación principal es el mecanismo Catch-Up Replay: cuando el Semantic Grounder detecta baja confianza en la identidad del objetivo, las correcciones diferidas se trasladan al frame actual para que el tracker las adopte. El modelo se publica como pesos safetensors en un repositorio de 11,6 GB e incluye dos perfiles de despliegue: CatchAnything (una GPU) y CatchAnything-Accelerate (dos GPU con TensorRT). Es relevante porque aborda el problema del vision-language tracking sin necesidad de inicialización manual, un escenario habitual en vigilancia, análisis deportivo y edición de vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Local Tracker con DINOv2 ViT-L/14 (runtime LoRAT) + Semantic Grounder basado en LocateAnything-3B (MLLM) |
| Parametros totales | No disponible (el repo pesa 11,6 GB; el grounder deriva de un modelo de 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | catchanything-component-licenses (el grounder sujeto a licencia NVIDIA con restricción no comercial de investigación y evaluación) |
| Formato de pesos | safetensors (semantic_grounder/model.safetensors), local_tracker.bin, dinov2_vitl14_pretrain.pth |

## Arquitectura y entrenamiento

CatchAnything es un sistema de dos componentes que trabajan en paralelo. El Local Tracker utiliza DINOv2 ViT-L/14 como backbone y el runtime LoRAT, con cabezas de predicción entrenadas para seguir el objetivo frame a frame. El Semantic Grounder se deriva de nvidia/LocateAnything-3B, un modelo multimodal de visión-lenguaje, y se le aplican parámetros aprendidos (semantic_grounder/model.safetensors) sobre los tensores base. El grounder usa la descripción textual y una memoria jerárquica de observaciones pasadas para verificar la identidad del objetivo. El mecanismo Catch-Up Replay traslada candidatos diferidos al frame actual cuando la confianza es baja, permitiendo al tracker adoptar la corrección.

El entrenamiento del Local Tracker usa los datasets VastTrack, LaSOT, TNL2K y TNLLT. El Semantic Grounder se entrena adicionalmente con datos de la familia RefCOCO. Según la model card, los modelos se mejoran usando Qwen. No se incluyen datasets, estado del optimizador ni credenciales de entrenamiento en el repositorio.

## Capacidades

- Seguimiento de objetos en vídeo guiado por descripción textual libre, sin bounding box inicial.
- Localización inicial del objetivo a partir de una descripción en lenguaje natural ("visual grounding").
- Seguimiento frame a frame con verificación de identidad mediante memoria jerárquica.
- Corrección de deriva del tracker mediante Catch-Up Replay cuando la confianza es baja.
- Procesamiento de vídeo con dos perfiles de despliegue: una GPU (CatchAnything) y dos GPU con TensorRT (CatchAnything-Accelerate).
- Capacidad multimodal limitada al dominio de visión-lenguaje para tracking; no se documentan capacidades de generación de texto, código o matemáticas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Vigilancia y seguridad: seguimiento de una persona descrita por atributos ("hombre con mochila roja") a lo largo de grabaciones de cámaras, sin necesidad de marcar un bounding box inicial, lo que reduce la intervención manual en revisiones de vídeo.
- Análisis deportivo: seguimiento de un jugador concreto descrito por su equipación o posición a lo largo de un partido, útil para generar estadísticas de trayectoria y posesión.
- Edición y postproducción de vídeo: localización y seguimiento de un objeto descrito en lenguaje natural para aplicar efectos, máscaras o recortes sin rotoscopia manual.
- Videovigilancia de infraestructuras: seguimiento de vehículos o activos descritos por tipo y color en grabaciones largas, con verificación de identidad para evitar cambios de objetivo en escenas con objetos similares.
- Investigación en visión por computador: banco de pruebas para evaluar vision-language tracking sobre los datasets TNL2K, LaSOT, OTB99-Lang, TNLLT, LaSOT-ext, WebUOT y WebUAV.
- Robótica y sistemas autónomos: seguimiento de un objeto o persona descrita por el operador en vídeo de cámara a bordo, siempre que se disponga de GPU NVIDIA y se respete la restricción de licencia no comercial para el grounder.
- Análisis de vídeo de fauna o tráfico: seguimiento de animales o vehículos descritos por atributos en grabaciones de campo, con la ventaja de no requerir anotación inicial.

## Benchmarks y rendimiento

Resultados publicados en el paper (single-GPU, inicialización solo con lenguaje, valores en porcentaje):

| Metrica | TNL2K | LaSOT | OTB99-Lang | TNLLT | LaSOT-ext | WebUOT | WebUAV |
|---|---:|---:|---:|---:|---:|---:|---:|
| AUC | 58,80 | 63,71 | 65,87 | 56,74 | 43,73 | 46,09 | 37,32 |
| Precision | 63,19 | 68,46 | 87,17 | 67,50 | 47,38 | 44,83 | 46,90 |

No se han publicado en la información disponible resultados comparativos frente a otros trackers en la model card. Los valores corresponden a resultados del paper; las comprobaciones de la release cubren solo funcionalidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 11,6 GB y el grounder deriva de un modelo de 3B, por lo que se requiere una GPU NVIDIA con memoria suficiente para cargar ambos componentes (tracker DINOv2 ViT-L/14 y grounder de 3B).
- GPU recomendadas: NVIDIA con driver compatible; el perfil Accelerate requiere dos GPU y compilación local de motores TensorRT en el hardware objetivo.
- Cabe en consumer GPU: no confirmado en la información disponible; el perfil de una GPU está documentado, pero no se especifica el modelo mínimo.
- Opciones de despliegue: runtime propio del proyecto (https://github.com/Jeffry-wen/CatchAnything) con perfiles single_gpu y Accelerate (dos GPU con TensorRT). No se puede ejecutar como pipeline estándar de Transformers; requiere cargar la base y aplicar los parámetros aprendidos con el runtime del proyecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CatchAnything | Vision-language tracker (DINOv2 + MLLM 3B) | No disponible (repo 11,6 GB) | No disponible | catchanything-component-licenses (grounder con restricción no comercial) | Hugging Face + GitHub |
| LocateAnything-3B (NVIDIA) | MLLM de grounding | 3B | No disponible | Licencia NVIDIA (no comercial para investigación/evaluación) | Hugging Face |
| Trackers clásicos (p. ej. basados en Siamese) | Tracking visual | No disponible | No aplica | Variables | No disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- El Semantic Grounder está sujeto a la licencia NVIDIA, que incluye una restricción no comercial de investigación y evaluación; el uso comercial requiere revisar los términos de cada componente.
- Las descripciones ambiguas, la oclusión y la presencia de objetos similares pueden provocar cambios de identidad (identity switches).
- El modelo puede fallar en la inicialización del objetivo.
- La planificación del runtime afecta a las predicciones: el tracker usa la longitud del vídeo para programar el grounding, por lo que los resultados pueden variar según la configuración.
- Solo soporta inglés.
- No se puede ejecutar como pipeline estándar de Transformers; requiere el runtime del proyecto y compilación local de TensorRT para el perfil Accelerate.
- Riesgo de sesgo y alucinación no documentado en la información disponible, pero al tratarse de un sistema de grounding multimodal existe riesgo de localización incorrecta del objetivo.
- Uso restringido a vídeos para los que se tenga autorización de procesamiento.
- Los resultados de benchmarks son del paper; las comprobaciones de la release cubren solo funcionalidad.

## Enlaces

- Hugging Face: https://huggingface.co/trackanything-hkust-loongforge/CatchAnything
- Model files (autor): https://huggingface.co/jeffry77/CatchAnything/tree/main
- Project page y demos: https://jeffry-wen.github.io/CatchAnything/
- Código de inferencia: https://github.com/Jeffry-wen/CatchAnything
- Paper: https://arxiv.org/abs/2612.09833
- Modelo base: https://huggingface.co/nvidia/LocateAnything-3B
- Licencia del grounder: https://huggingface.co/jeffry77/CatchAnything/blob/main/semantic_grounder/LICENSE
- Avisos de componentes: https://huggingface.co/jeffry77/CatchAnything/blob/main/LICENSE
- Instalación: https://github.com/Jeffry-wen/CatchAnything/blob/main/docs/INSTALL.md
- Configuración de inferencia: https://github.com/Jeffry-wen/CatchAnything/blob/main/docs/INFERENCE.md
- Protocolos de evaluación: https://github.com/Jeffry-wen/CatchAnything/blob/main/docs/DATASETS.md
