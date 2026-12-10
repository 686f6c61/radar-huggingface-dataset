# whimsicalmuffin/inspectra-models

## Resumen

Inspectra es un sistema de visión por computador orientado a la detección y segmentación de anomalías en superficies industriales, desarrollado por el usuario whimsicalmuffin en el contexto de un proyecto académico (BSDA2001P Introduction to DL and GenAI Project) y asociado a la competición SurfaceGuard AI: Industrial Surface Anomaly Segmentation. El sistema localiza a nivel de píxel cuatro categorías de defectos superficiales, lo que lo sitúa en la intersección entre segmentación semántica y detección de anomalías aplicada a inspección industrial.

Técnicamente, el repositorio agrupa ocho checkpoints de PyTorch que cubren varias arquitecturas: una U-Net pequeña de diseño propio, una U-Net con backbone ResNet34, variantes ConvNeXt y ConvNeXt-V2 con decodificador FPN, y un ensemble final de cinco modelos. Según la model card, el ensemble alcanza una puntuación de competición local de 0,7755, frente a 0,5790 de la U-Net pequeña y 0,7621 del ConvNeXt-V2 Tiny con FPN.

Es relevante como referencia práctica para quien aborde tareas de segmentación de defectos con presupuesto computacional moderado, ya que documenta una progresión de baselines a ensemble y publica checkpoints intermedios. No obstante, se trata de un artefacto académico sin validación en producción, sin licencia declarada y con cero descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net pequeña custom, U-Net con ResNet34, ConvNeXt / ConvNeXt-V2 con decodificador FPN, ensemble de cinco modelos |
| Parametros totales | no disponible (no se especifican por checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch sin indicación de variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio contiene ocho checkpoints entrenados que combinan enfoques convolucionales clásicos y modernos. Por un lado, una U-Net pequeña de diseño propio y una U-Net con backbone ResNet34, habituales como baselines en segmentación biomédica e industrial. Por otro, variantes ConvNeXt y ConvNeXt-V2 (incluida la talla Tiny) acopladas a un decodificador FPN, que aportan representaciones jerárquicas propias de los backbones modernos preentrenados en ImageNet. El sistema final es un ensemble de cinco modelos, presumiblemente combinando predicciones de los checkpoints anteriores para mejorar la robustez de la segmentación.

No se detalla en la información disponible el volumen de datos de entrenamiento, la composición del dataset, el número de épocas, las funciones de pérdida ni si se aplicaron técnicas de aumento de datos o fine-tuning desde pesos preentrenados (aunque la mención a "pretrained models" en la lista de checkpoints sugiere que sí se partió de pesos preentrenados en algunos casos). Tampoco se documentan innovaciones como decodificación especulativa, atención lineal u otras técnicas de eficiencia; el enfoque es puramente convolucional y de segmentación densa.

## Capacidades

- Segmentación semántica a nivel de píxel de superficies industriales.
- Detección y localización de cuatro categorías de defectos superficiales.
- Detección de anomalías en imágenes de inspección industrial.
- Inferencia con múltiples arquitecturas alternativas (U-Net, ResNet34 U-Net, ConvNeXt/ConvNeXt-V2 con FPN).
- Modo ensemble de cinco modelos para mayor robustez.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la imagen de entrada.

## Casos de uso

- Inspección de superficies metálicas en línea de producción: el ensemble puede segmentar defectos píxel a píxel sobre imágenes capturadas por cámaras industriales, permitiendo generar máscaras de defecto para su clasificación posterior o para el rechazo automático de piezas.
- Control de calidad en fabricación de componentes: usar los checkpoints ConvNeXt-V2 Tiny + FPN como modelo único de bajo coste cuando el throughput prima sobre la precisión máxima, y el ensemble cuando se requiera la mayor exactitud disponible.
- Prototipado académico y docencia: los ocho checkpoints permiten reproducir la progresión de baselines a ensemble en un curso de deep learning aplicado a visión.
- Benchmarking interno de arquitecturas de segmentación: comparar U-Net pequeña, ResNet34 U-Net y ConvNeXt-V2 + FPN sobre el mismo dataset de defectos para decidir qué backbone adoptar en un pipeline propio.
- Generación de datasets anotados: usar las máscaras predichas por el ensemble como preanotación para revisión humana en la construcción de datasets de defectos.
- Investigación en detección de anomalías: servir como punto de partida para experimentos de segmentación de anomalías con aprendizaje supervisado o semi-supervisado, dado que el repositorio incluye tanto baselines como modelos afinados.
- Integración en sistemas de visión embebida: la U-Net pequeña y el ConvNeXt-V2 Tiny son candidatos razonables para despliegue en GPUs de gama media o edge, siempre que se valide su precisión en el dominio concreto.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son puntuaciones de competición local (no del leaderboard oficial de Kaggle):

| Modelo | Puntuación local de competición |
|---|---:|
| Small U-Net | 0,5790 |
| ResNet34 U-Net | 0,6799 |
| ConvNeXt-V2 Tiny + FPN | 0,7621 |
| Ensemble final de cinco modelos | 0,7755 |

No se han publicado resultados de benchmarks estándar (mIoU, Dice, etc.) ni comparaciones con modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repo (0,8 GB para ocho checkpoints) y las arquitecturas empleadas (U-Net pequeña, ResNet34, ConvNeXt-V2 Tiny), es razonable esperar un consumo moderado, pero no se aportan cifras oficiales.
- GPU recomendadas: no especificadas. Por las arquitecturas, una GPU consumer moderna (RTX 3060 o superior) debería bastar para inferencia por lotes; el ensemble de cinco modelos multiplica el coste.
- Cabe en GPU consumer: probablemente sí para los modelos individuales y el ensemble, aunque no se confirma en la información disponible.
- Opciones de despliegue: al ser checkpoints PyTorch, se puede usar PyTorch nativo, TorchScript o exportación a ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inspectra (ensemble) | Segmentación de defectos industriales | no disponible | no aplica | 0,7755 (score local) | no disponible | Hugging Face, 0 descargas |
| U-Net estándar (referencia) | Segmentación semántica | ~7-30 M según variante | no aplica | Depende del dataset | MIT / BSD (según implementación) | Amplia, múltiples repositorios |
| Segment Anything (SAM) | Segmentación promptable | 91 M (ViT-B) a 636 M (ViT-H) | no aplica | Excelente en segmentación general, no específico de defectos | Apache 2.0 | Hugging Face, ampliamente usado |
| Mask R-CNN (referencia) | Detección + segmentación de instancias | ~44 M (ResNet-50 FPN) | no aplica | Depende del dataset | MIT (implementaciones) | Amplia |

La comparación es orientativa: Inspectra está especializado en defectos industriales y no compite directamente con modelos generalistas como SAM, que no está entrenado para esta tarea concreta. No se dispone de datos de parámetros ni de benchmarks estandarizados para Inspectra que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- No validado para control de calidad industrial crítico en producción, según la propia model card.
- Sin licencia declarada: no se puede asumir uso comercial sin consultar al autor.
- Cero descargas y cero likes en el momento de la ficha: sin validación por parte de la comunidad.
- Proyecto académico vinculado a una competición: el conjunto de datos y el dominio de aplicación pueden no generalizar a otras fábricas o tipos de superficie.
- Las puntuaciones reportadas son de evaluación local, no del leaderboard oficial, por lo que no son directamente comparables con otros participantes.
- Sin información sobre sesgos del dataset (posibles desequilibrios de clase, condiciones de iluminación, tipos de material).
- Riesgo de alucinación entendido como falsos positivos o negativos en la segmentación: sin métricas de precisión/recall publicadas, no es posible cuantificarlo.
- Sin documentación sobre robustez ante cambios de dominio (iluminación, ángulo de cámara, textura del material).
- No apto para tareas de texto, razonamiento, código ni agentes: es exclusivamente un modelo de visión.

## Enlaces

- Hugging Face: https://huggingface.co/whimsicalmuffin/inspectra-models
- Model card del autor: incluida en el repositorio anterior.
- Competición asociada: SurfaceGuard AI: Industrial Surface Anomaly Segmentation (no se proporciona URL directa en la información disponible).
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
