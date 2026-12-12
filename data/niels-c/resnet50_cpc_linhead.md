# niels-c/resnet50_cpc_linhead

## Resumen

ResNet-50 CPC con cabeza lineal de ImageNet-1k es un clasificador de imágenes desarrollado por Niels Thiemann (usuario niels-c) en el marco del proyecto neuro-jepas. Se trata de un backbone ResNet-50 preentrenado de forma auto-supervisada mediante Contrastive Predictive Coding versión 2 (CPC v2) sobre ImageNet-1k, al que se le ha congelado el backbone y se le ha añadido una cabeza lineal de 1000 clases entrenada mediante sonda lineal sobre la salida de la última etapa (2048 dimensiones) tras el pooling promedio global.

El modelo no está pensado como clasificador de propósito general: su función principal es servir como modelo de visión artificial para comparar sus activaciones internas con datos neuronales y conductuales del sistema visual de primates dentro de la plataforma Brain-Score. El autor lo describe explícitamente como una reproducción del método CPC v2, no de los resultados publicados por Hénaff et al. (2019), y advierte que su precisión top-1 del 27,5 % en ImageNet-1k lo inhabilita como clasificador utilizable en producción.

La relevancia del modelo es, por tanto, metodológica y de investigación: permite evaluar arquitecturas auto-supervisadas (y en particular las JEPA) frente a modelos entrenados con etiquetas en términos de similitud con la corteza visual, y ofrece un punto de comparación reproducible con licencia MIT y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 convolucional con normalización de capa (GroupNorm de un grupo) en lugar de batch normalization, más cabeza lineal de 1000 clases |
| Parametros totales | no disponible (ResNet-50 estándar: aproximadamente 25,6 M en el backbone; la cabeza lineal añade 2048 × 1000 + 1000) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 224 × 224 píxeles RGB) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors en precisión nativa) |
| Idiomas soportados | no aplica (modelo de visión; etiquetas de ImageNet-1k en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (`resnet50_cpc_linhead.safetensors`) |

## Arquitectura y entrenamiento

El backbone es un ResNet-50 en el que todas las capas de batch normalization se sustituyen por layer normalization (implementada como GroupNorm con un único grupo en `timm`). Este cambio es consustancial al método CPC v2: las estadísticas de batch permitirían que los distintos parches de una misma imagen compartieran información, lo que invalidaría el objetivo contrastivo de predecir representaciones de parches vecinos. El backbone se preentrenó de forma auto-supervisada con CPC v2 sobre el split de entrenamiento de ImageNet-1k (ILSVRC 2012; 1.281.167 imágenes, 1000 clases), con parches de 56 × 56 extraídos de una rejilla de 7 × 7 parches con solapamiento del 50 % sobre recortes de 224 × 224.

Posteriormente el backbone se congeló y se entrenó únicamente una cabeza lineal sobre la salida de 2048 dimensiones de la última etapa tras el pooling promedio global, en lo que constituye una sonda lineal estándar sobre ImageNet-1k. El autor señala que el setup de entrenamiento es mucho más pequeño que el de Hénaff et al. (2019), cuyo ResNet-50 CPC v2 alcanzaba un 63,8 % top-1 con sonda lineal; este modelo reproduce el método, no los resultados. El código de entrenamiento está en el repositorio neuro-jepas y el método se adaptó de la implementación rschwarz15/CPCV2-PyTorch. No se documentan fases de RLHF, DPO ni ajuste fino supervisado del backbone.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k, con precisión top-1 del 27,5 % (nivel de línea base aproximada, no de clasificador útil).
- Extracción de activaciones de capas intermedias y finales para su comparación con datos neuronales (V1, V2, V4, IT) y conductuales del sistema visual de primates.
- Evaluación en la plataforma Brain-Score como plugin `resnet50_cpc_linhead`, con puntuaciones en benchmarks neuronales y de comportamiento.
- Representaciones auto-supervisadas sin sesgo de etiquetas en el backbone, útiles como features genéricas para experimentos de representación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües, de visión-lenguaje, de audio ni de modo de razonamiento extendido.
- Entrada restringida a imágenes RGB de 224 × 224 píxeles.

## Casos de uso

- Investigación en neurociencia computacional: el modelo se carga como plugin en Brain-Score para puntuar su similitud con respuestas neuronales de V1, V2, V4 e IT y con datos conductuales de primates, permitiendo comparar arquitecturas auto-supervisadas frente a modelos supervisados.
- Estudio comparativo de métodos de aprendizaje auto-supervisado: al compartir arquitectura y dataset con otras variantes del proyecto neuro-jepas (incluido el baseline sin entrenar `resnet50_untrained_linhead`), sirve para aislar el efecto del preentrenamiento CPC v2 en la alineación con el cerebro.
- Extracción de features para experimentos de representación: las activaciones del backbone congelado pueden alimentar sondas lineales sobre otros datasets pequeños, aunque con la advertencia de que el backbone no fue adaptado a clasificación.
- Reproducción de resultados metodológicos: investigadores que quieran replicar el pipeline CPC v2 con un presupuesto de cómputo reducido pueden usar este checkpoint y el código de neuro-jepas como referencia funcional.
- Docencia y divulgación sobre aprendizaje auto-supervisado: el modelo ilustra de forma concreta la diferencia entre preentrenamiento contrastivo y ajuste supervisado, con una brecha de precisión cuantificada frente a Hénaff et al. (2019).
- Evaluación de robustez y calibración de sondas lineales: al ser una sonda lineal sobre backbone congelado, sirve como caso de estudio de las limitaciones de este protocolo frente al fine-tuning completo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| ImageNet-1k top-1 (sonda lineal) | 27,5 % | Precisión declarada por el autor en la model card |
| ImageNet-1k top-1 (Hénaff et al. 2019, CPC v2 ResNet-50) | 63,8 % | Referencia publicada; el modelo actual no la reproduce |
| Brain-Score (benchmarks neuronales V1, V2, V4, IT) | no disponible | Puntuaciones publicadas en brain-score.org, no incluidas en la información proporcionada |
| Brain-Score (benchmarks conductuales) | no disponible | Puntuaciones publicadas en brain-score.org, no incluidas en la información proporcionada |

No se han publicado en la información disponible resultados numéricos de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el conjunto backbone más cabeza (aproximadamente 25,6 M de parámetros, en torno a 100 MB de pesos); el repositorio ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; una NVIDIA RTX 4090, A100 o H100 es sobredimensionada para este modelo, pero funciona sin problema.
- Cabe holgadamente en GPU de consumo: GTX 1050 Ti, GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: PyTorch con `timm` (versión 1.0.30 o superior), `torchvision`, `huggingface_hub` y `safetensors`; también es posible exportar a ONNX o TorchScript para servir con Triton u otros runtimes. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, la inferencia en GPU moderna debería situarse en el orden de milisegundos por imagen en batch, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| niels-c/resnet50_cpc_linhead | ResNet-50 (aprox. 25,6 M en backbone) | Imagen 224 × 224 | 27,5 % top-1 en ImageNet-1k (sonda lineal) | MIT | Hugging Face |
| Hénaff et al. (2019) ResNet-50 CPC v2 | ResNet-50 | Imagen 224 × 224 | 63,8 % top-1 en ImageNet-1k (sonda lineal) | no disponible | Pesos no publicados en la información disponible |
| niels-c/resnet50_untrained_linhead | ResNet-50 con batch normalization | Imagen 224 × 224 | no disponible (baseline sin entrenar del proyecto neuro-jepas) | MIT | Hugging Face |

La comparación con otros modelos de la misma categoría (por ejemplo, ResNet-50 supervisado de torchvision o variantes SimCLR, MoCo o BYOL) no está disponible en la información proporcionada, y además la normalización de capa impide cargar estos pesos en `torchvision.models.resnet50`, lo que limita la comparación directa con implementaciones estándar.

## Limitaciones y advertencias

- Precisión top-1 de solo el 27,5 % en ImageNet-1k: el modelo no es un clasificador utilizable, ni siquiera como línea base robusta.
- El backbone está congelado y la cabeza es una sonda lineal; las features no se adaptaron a la tarea de clasificación, por lo que el rendimiento es inferior al de un modelo con fine-tuning.
- El backbone se preentrenó sobre parches de 56 × 56 (rejilla 7 × 7 con solapamiento del 50 %), pero la cabeza y Brain-Score lo aplican a imágenes completas de 224 × 224, lo que introduce un desajuste entre preentrenamiento y evaluación.
- El modelo es mucho más débil que el CPC v2 de Hénaff et al. (2019): reproduce el método, no los resultados publicados.
- La normalización de capa impide cargarlo en `torchvision.models.resnet50` y lo hace arquitectónicamente distinto de otros envíos de ResNet-50 del proyecto neuro-jepas, incluido el baseline sin entrenar, que usa batch normalization.
- El probe se evaluó con redimensionado a 256 píxeles y recorte central de 224, mientras que Brain-Score redimensiona la imagen completa a 224 × 224, alterando la relación de aspecto.
- Hereda los sesgos de ImageNet-1k: selección de clases, sesgo geográfico y demográfico de las fotos y ruido en las etiquetas.
- No debe usarse para decisiones sobre personas: las clases de ImageNet-1k no están diseñadas para describir personas.
- Uso fuera de distribución (imágenes médicas, satelitales o sintéticas) no está soportado ni validado.
- No fue ajustado para robustez ni calibración, por lo que no es apto para producción ni para sistemas de seguridad crítica.
- Licencia MIT: permite uso comercial, pero el autor recomienda que los usuarios conozcan los riesgos, sesgos y limitaciones antes de cualquier uso derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niels-c/resnet50_cpc_linhead
- Baseline sin entrenar: https://huggingface.co/niels-c/resnet50_untrained_linhead
- Repositorio del plugin de Brain-Score: https://github.com/niels-c/neuro-jepas-submissions
- Código de entrenamiento: https://github.com/niels-c/neuro-jepas
- Implementación de referencia de CPC v2: https://github.com/rschwarz15/CPCV2-PyTorch
- Paper CPC (van den Oord et al., 2018): https://arxiv.org/abs/1807.03748
- Paper CPC v2 (Hénaff et al., 2019): https://arxiv.org/abs/1905.09272
- Plataforma Brain-Score: https://www.brain-score.org/vision/
