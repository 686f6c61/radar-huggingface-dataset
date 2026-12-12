# niels-c/resnet50_supervised_linhead

## Resumen

ResNet-50 supervisado con una cabeza lineal para las 1000 clases de ImageNet-1k, empaquetado específicamente para Brain-Score. Lo desarrolla Niels Thiemann (usuario `niels-c`) como control supervisado de sus envíos de ResNet-50 al benchmark de neurociencia computacional Brain-Score. El backbone es `timm/resnet50.a1_in1k`, congelado, y la cabeza de clasificación original se sustituye por una sonda lineal entrenada sobre la salida del promedio global del último stage (2048 dimensiones).

El modelo no es un clasificador de propósito general: su función principal es servir de referencia supervisada frente a los ResNet-50 auto-supervisados del proyecto neuro-jepas, de modo que todas las variantes difieran únicamente en el backbone y puedan compararse en benchmarks neuronales (V1, V2, V4, IT) y conductuales de Brain-Score. La relevancia es metodológica: proporciona los logits de ImageNet-1k que esos benchmarks requieren y permite aislar el efecto del régimen de entrenamiento (supervisado frente a auto-supervisado) sobre la alineación con datos del sistema visual de primates.

Arquitectura convolucional clásica ResNet-50 (He et al., 2015), con aproximadamente 25,6 millones de parámetros, entrada de 224 × 224 RGB y licencia MIT. El repositorio ocupa 0,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con conexiones residuales), backbone `timm/resnet50.a1_in1k` congelado + cabeza lineal de 1000 clases |
| Parametros totales | aproximadamente 25,6 millones (ResNet-50 estándar; no confirmado explícitamente en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224 × 224 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes en 1000 clases de ImageNet-1k) |
| Licencia | MIT (los pesos del backbone están además sujetos a la licencia de su repositorio de origen) |
| Formato de pesos | safetensors (`resnet50_supervised_linhead.safetensors`), cargable en `torchvision.models.resnet50` |

## Arquitectura y entrenamiento

El backbone es una ResNet-50 entrenada de forma supervisada sobre ImageNet-1k con el procedimiento A1 de "ResNet strikes back": 600 épocas, optimizador LAMB, entropía cruzada binaria, RandAugment, Mixup y CutMix. Sus pesos, incluidas las estadísticas de batch normalization, se mantienen congelados y se descarta la cabeza de clasificación original. Sobre la salida del promedio global del último stage (2048 dimensiones) se entrena una nueva cabeza lineal con pérdida de entropía cruzada para las 1000 clases de ImageNet-1k, usando exactamente la misma receta que las cabezas de los ResNet-50 auto-supervisados del proyecto, de modo que todas las variantes difieran solo en el backbone.

El entrenamiento de la cabeza usa el split de entrenamiento de ImageNet-1k (ILSVRC 2012; 1.281.167 imágenes, 1000 clases) del dataset `ILSVRC/imagenet-1k`, mediante el trainer del repositorio `neuro-jepas`. No se emplean RLHF, DPO ni técnicas de alineación; tampoco hay innovaciones de inferencia como decodificación especulativa, al tratarse de un clasificador convolucional. El preprocesado de evaluación de la sonda es redimensionado a 256 píxeles y recorte central a 224, con normalización estándar de ImageNet.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k, devolviendo logits por clase.
- Extracción de activaciones de las capas intermedias como referencia supervisada para comparación con datos neuronales y conductuales del sistema visual de primates.
- Evaluación en Brain-Score sobre benchmarks neuronales (V1, V2, V4, IT) y conductuales mediante el plugin `resnet50_supervised_linhead`.
- Integración con `torchvision` y carga directa de pesos en safetensors.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües, de visión-lenguaje, audio ni modo de razonamiento extendido.

## Casos de uso

- Control supervisado en estudios de alineación cerebro-modelo: se usa como referencia frente a ResNet-50 auto-supervisados en Brain-Score para aislar el efecto del régimen de entrenamiento sobre la similitud con respuestas neuronales de V1, V2, V4 e IT.
- Extracción de características para experimentos de neurociencia computacional: las activaciones de sus capas sirven como banco de comparación frente a grabaciones de primates, gracias a que el backbone está congelado y es reproducible.
- Clasificación rápida de imágenes dentro de la distribución ImageNet-1k en entornos de investigación, con la ventaja de que la carga en `torchvision` es directa y el checkpoint pesa solo 0,2 GB.
- Baseline en proyectos de representación visual: al compartir receta de cabeza con las variantes auto-supervisadas, permite comparaciones controladas en estudios de JEPA y modelos auto-supervisados.
- Validación de pipelines de evaluación de Brain-Score: el plugin asociado permite comprobar que la infraestructura de scoring funciona antes de evaluar modelos propios.
- Docencia y experimentación con sondas lineales: ilustra el procedimiento de congelar un backbone y entrenar solo una cabeza lineal sobre características preentrenadas, con un ejemplo de código completo en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de exactitud top-1 ni top-5 para la sonda lineal, ni resultados numéricos de Brain-Score; solo advierte de que la exactitud difiere ligeramente de la publicada para `resnet50.a1_in1k` porque la cabeza original fue sustituida.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 para un único lote de una imagen de 224 × 224; el checkpoint ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; funciona en CPU para inferencia puntual.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090 y superiores.
- Opciones de despliegue: PyTorch y torchvision nativos (carga con `load_file` de safetensors), exportación a TorchScript u ONNX no documentada en la model card; el plugin de Brain-Score se carga con `brainscore_vision.load_model("resnet50_supervised_linhead")`.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser una ResNet-50 estándar, el coste por imagen es bajo en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Régimen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `niels-c/resnet50_supervised_linhead` | aproximadamente 25,6 M | imagen 224 × 224 | supervisado (A1) + sonda lineal | MIT | Hugging Face, 0 descargas |
| `niels-c/resnet50_untrained_linhead` | aproximadamente 25,6 M | imagen 224 × 224 | backbone sin entrenar + sonda lineal | no disponible en la información | Hugging Face (citado en la model card) |
| ResNet-50 auto-supervisados de neuro-jepas | aproximadamente 25,6 M | imagen 224 × 224 | auto-supervisado + sonda lineal | no disponible en la información | envíos de Brain-Score del mismo autor |
| `timm/resnet50.a1_in1k` | aproximadamente 25,6 M | imagen 224 × 224 | supervisado (A1), cabeza original | licencia del repositorio de origen | Hugging Face |

La comparación relevante es interna al proyecto neuro-jepas: mismo backbone, misma receta de cabeza y distinto régimen de entrenamiento. Frente a `timm/resnet50.a1_in1k`, la diferencia es que aquí la cabeza original se reemplaza por una sonda lineal, lo que altera ligeramente la exactitud.

## Limitaciones y advertencias

- Hereda los sesgos de ImageNet-1k: selección de clases, sesgo geográfico y demográfico de las fotografías y ruido en las etiquetas.
- El backbone se entrenó con etiquetas y con una receta moderna y muy aumentada (A1: 600 épocas, LAMB, entropía cruzada binaria, RandAugment, Mixup, CutMix), no con la receta original de ResNet-50; las comparaciones con literatura antigua deben tenerlo en cuenta.
- La cabeza original se descartó y sustituyó por la sonda lineal, por lo que la exactitud difiere de la publicada para `resnet50.a1_in1k`.
- No está pensado para producción ni para clasificación crítica en seguridad: la cabeza es una sonda lineal sobre un backbone congelado y no se ajustó para robustez ni calibración.
- Rendimiento degradado fuera de la distribución de ImageNet-1k (imágenes médicas, satelitales o sintéticas) y para etiquetas fuera de las 1000 clases.
- No debe usarse para tomar decisiones sobre personas: las clases de ImageNet-1k no están diseñadas para describirlas.
- Discrepancia de preprocesado: la sonda se evaluó con redimensionado a 256 y recorte central a 224, mientras que Brain-Score redimensiona la imagen completa a 224 × 224, lo que cambia la relación de aspecto.
- Licencia MIT, pero los pesos del backbone están además sujetos a la licencia de su repositorio de origen; conviene verificarla para uso comercial.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niels-c/resnet50_supervised_linhead
- Backbone de origen: https://huggingface.co/timm/resnet50.a1_in1k
- Baseline sin entrenar: https://huggingface.co/niels-c/resnet50_untrained_linhead
- Repositorio del plugin de Brain-Score: https://github.com/niels-c/neuro-jepas-submissions
- Código de entrenamiento: https://github.com/niels-c/neuro-jepas
- Paper de ResNet: https://arxiv.org/abs/1512.03385
- Paper del procedimiento de entrenamiento: https://arxiv.org/abs/2110.00476
- Brain-Score: https://www.brain-score.org/vision/
- Dataset ImageNet-1k: https://huggingface.co/datasets/ILSVRC/imagenet-1k
