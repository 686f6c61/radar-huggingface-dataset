# niels-c/resnet50_cpcv2_linhead

## Resumen

ResNet-50 CPC v2 con cabeza lineal de ImageNet-1k es un clasificador de imágenes construido por Niels Thiemann (usuario niels-c en Hugging Face) a partir del método CPC v2 (Contrastive Predictive Coding) de Hénaff et al. (2020). El backbone es un ResNet-50 con layer normalization en lugar de batch normalization, preentrenado de forma auto-supervisada sobre ImageNet-1k durante 200 épocas, y posteriormente congelado para entrenar una cabeza lineal de 1000 clases. El paquete se distribuye como plugin para Brain-Score, la plataforma de evaluación de modelos de visión artificial frente a datos neurales y conductuales del sistema visual de primates.

La particularidad arquitectónica es que la red no procesa la imagen completa, sino una rejilla de 5 × 5 parches solapados de 80 × 80 píxeles con stride de 36 píxeles. Cada parche se codifica por separado y la cabeza clasifica el promedio de sus características pooled (2048 dimensiones). Las capas intermedias se exponen como mosaicos de parches para permitir la comparación con registros neurales de V1, V2, V4 e IT.

El modelo es relevante para la comunidad de neurociencia computacional y visión artificial biológicamente inspirada, no para producción. Su interés radica en servir como referencia reproducible para Brain-Score y en ofrecer un backbone auto-supervisado con pesos abiertos bajo licencia MIT, aunque con varias salvedades metodológicas documentadas por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 con layer normalization (groupnorm1) y codificación por parches solapados |
| Parametros totales | no disponible (backbone ResNet-50, aproximadamente 25,6 M en la variante estándar; el autor no publica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 224 × 224 RGB) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa; no se documentan variantes GGUF u otras) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | MIT |
| Formato de pesos | safetensors (`resnet50_cpcv2_linhead.safetensors`) |

## Arquitectura y entrenamiento

El backbone es un ResNet-50 modificado: sustituye batch normalization por layer normalization y se preentrena con CPC v2 sobre ImageNet-1k durante 200 épocas. En CPC v2, la red codifica una rejilla de parches de imagen solapados y redes de contexto predicen las codificaciones de parches situados más adelante en la rejilla a partir de los anteriores. El backbone exportado es la media de Polyak del codificador entrenado. Posteriormente se congela y se entrena una cabeza lineal (linear probe) sobre ImageNet-1k para las 1000 clases.

En inferencia, cada imagen de 224 × 224 se corta en una rejilla de 5 × 5 parches de 80 × 80 con stride de 36 píxeles; los 25 parches se codifican de forma independiente y la cabeza clasifica el promedio de sus características pooled de 2048 dimensiones. El autor advierte que el entrenamiento no reproduce el paper: usa un ResNet-50 más pequeño que la red principal del artículo, predice solo la codificación a 3 filas de distancia de cada contexto, sustituye las aumentaciones elásticas, de cizalladura y de histograma de color por transformaciones de torchvision, y emplea un protocolo de linear probe distinto al del paper. Los resultados no son comparables con los publicados.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Extracción de activaciones de capas intermedias para comparación con datos neurales y conductuales de primates.
- Exposición de mapas de características por parche en formato mosaico (una imagen por etapa), útil para análisis de alineación con V1, V2, V4 e IT.
- Integración como plugin de Brain-Score (`resnet50_cpcv2_linhead`) para benchmarks neurales y conductuales.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales.

## Casos de uso

- Evaluación en Brain-Score: el modelo se usa como submission para obtener puntuaciones en benchmarks neurales (V1, V2, V4, IT) y conductuales, comparando sus representaciones con las del sistema visual de primates. Es su propósito principal declarado.
- Investigación en representaciones auto-supervisadas: sirve como backbone congelado para estudiar qué información codifica CPC v2 en cada etapa, extrayendo los mosaicos de características por parche.
- Baseline en neurociencia computacional: permite comparar arquitecturas convolucionales frente a modelos más recientes en tareas de predicción de respuestas neuronales, con la ventaja de una licencia permisiva y pesos abiertos.
- Clasificación de imágenes de investigación: para experimentos académicos sobre ImageNet-1k donde se requiera un clasificador con backbone auto-supervisado y trazabilidad metodológica documentada.
- Docencia y reproducibilidad: el código de inferencia incluido en la model card permite reproducir el pipeline completo (parcheado, codificación, promedio y cabeza lineal) en pocas líneas con timm y torchvision.
- Análisis de sesgos de ImageNet-1k: al heredar los sesgos del dataset, el modelo puede emplearse en estudios sobre ruido de etiquetas y desequilibrios geográficos y demográficos en clasificadores entrenados con ImageNet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el entrenamiento no reproduce el paper y que sus resultados no son comparables con los publicados. No se proporcionan cifras de precisión top-1, top-5 ni puntuaciones de Brain-Score.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 0,1 GB, lo que sugiere que los pesos caben holgadamente en cualquier GPU consumer. Una estimación razonable para un ResNet-50 en fp32 ronda los 100-200 MB de pesos más activaciones de los 25 parches por imagen.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una RTX 3060 o superior es suficiente. Para lotes grandes, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con más de 2 GB de VRAM, incluidas GTX 1650, RTX 3050, RTX 4090, etc.
- Opciones de despliegue: PyTorch con timm y torchvision (el código de la model card usa `timm>=1.0.30`, `huggingface_hub` y `safetensors`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El procesamiento por parches multiplica por 25 el coste computacional respecto a una pasada única sobre la imagen completa, lo que conviene tener en cuenta en el dimensionado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet-50 CPC v2 linear head (este) | ResNet-50 (~25,6 M en variante estándar) | 224 × 224 RGB, 25 parches de 80 × 80 | No publicado; no comparable con el paper | MIT | Hugging Face, plugin Brain-Score |
| ResNet-50 supervisado (torchvision/timm) | ~25,6 M | 224 × 224 RGB | Top-1 ImageNet-1k en torno al 76 % (referencia estándar) | BSD-3 / Apache-2.0 según implementación | Ampliamente disponible |
| ResNet-50 CPC v2 original (Hénaff et al.) | Red principal mayor que ResNet-50 | Parches solapados | Resultados publicados en el paper, no reproducidos aquí | Según paper | Pesos no necesariamente públicos |
| Otros backbones auto-supervisados (p. ej. SimCLR, MoCo, DINO) | Variable (ResNet-50 o ViT) | 224 × 224 | Top-1 variable según método y épocas | Variable | Hugging Face, torch.hub |

La comparación directa con alternativas es limitada porque el autor no publica métricas propias y advierte que su implementación diverge del protocolo original. Para selección de backbone en producción, un ResNet-50 supervisado o un ViT auto-supervisado con métricas publicadas sería más adecuado; este modelo está pensado para evaluación neurocientífica.

## Limitaciones y advertencias

- El modelo hereda los sesgos de ImageNet-1k: selección de clases, sesgo geográfico y demográfico de las fotos y ruido de etiquetas.
- El backbone proviene de una única ejecución de entrenamiento (semilla 0), sin variabilidad entre semillas documentada.
- El entrenamiento no reproduce el paper: backbone más pequeño, predicción a solo 3 filas de distancia, aumentaciones sustituidas por transformaciones de torchvision y protocolo de linear probe distinto. Los resultados no son comparables con los publicados.
- La red ve parches de 80 × 80 uno a uno; ninguna unidad antes del promedio final tiene campo receptivo sobre la imagen completa.
- Las capas registradas son mosaicos de parches solapados: el contenido en los solapes aparece varias veces y los mosaicos tienen muchas más características que las salidas de etapa de un ResNet-50 sobre la imagen completa.
- El modelo espera imágenes de 224 × 224 RGB. El probe se evaluó con resize a 256 y center crop de 224, mientras que Brain-Score redimensiona la imagen completa a 224 × 224, lo que cambia la relación de aspecto.
- Uso fuera de alcance: producción, sistemas de seguridad crítica, imágenes fuera de la distribución de ImageNet-1k (médicas, satelitales, sintéticas), etiquetas fuera de las 1000 clases y cualquier decisión sobre personas.
- La cabeza es un linear probe sobre un backbone congelado, no ajustada para robustez ni calibración.
- Licencia MIT: permisiva para uso comercial, pero las advertencias del autor sobre idoneidad siguen aplicando.

## Enlaces

- Hugging Face: https://huggingface.co/niels-c/resnet50_cpcv2_linhead
- Repositorio del plugin Brain-Score: https://github.com/niels-c/neuro-jepas-submissions
- Paper CPC v2: https://arxiv.org/abs/1905.09272
- Paper CPC original: https://arxiv.org/abs/1807.03748
- Brain-Score (visión): https://www.brain-score.org/vision/
- Perfil del autor en Hugging Face: https://huggingface.co/niels-c
