# niels-c/resnet50_ijepacnn_linhead

## Resumen

ResNet-50 preentrenado de forma autosupervisada con CNN-JEPA, una adaptación de I-JEPA a redes convolucionales, y equipado con una cabeza lineal para las 1000 clases de ImageNet-1k. Lo desarrolla Niels Thiemann dentro del proyecto neuro-jepas, a partir del método publicado por Kalapos y Gyires-Tóth (2024). El modelo no busca ser un clasificador de producción, sino una herramienta para comparar arquitecturas de aprendizaje autosupervisado con datos neuronales y conductuales del sistema visual de primates.

El backbone se entrenó durante 200 épocas sobre ImageNet-1k sin etiquetas en una única GPU (semilla 0). Posteriormente se exportó el codificador objetivo EMA, se congeló y se entrenó una sonda lineal sobre su salida de 2048 dimensiones tras el pooling global promedio de la última etapa. El paquete resultante se distribuye como plugin de Brain-Score, donde se evalúa en benchmarks neuronales (V1, V2, V4, IT) y conductuales.

Su relevancia es acotada pero específica: ofrece un punto de comparación reproducible entre JEPAs convolucionales y otros modelos autosupervisados dentro del ecosistema Brain-Score, con pesos en safetensors y código de carga mínimo. El repositorio ocupa 0,2 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 convolucional con backbone autosupervisado CNN-JEPA y cabeza lineal de clasificación |
| Parametros totales | no disponible (ResNet-50 estándar, aproximadamente 25,6 M en el backbone; no confirmado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 224 × 224 RGB) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa) |
| Idiomas soportados | no aplica (modelo de visión; etiquetas en inglés de ImageNet-1k) |
| Licencia | MIT |
| Formato de pesos | safetensors (`resnet50_ijepacnn_linhead.safetensors`) |

## Arquitectura y entrenamiento

El backbone es una ResNet-50 entrenada con CNN-JEPA, que traslada el esquema de predicción en el espacio latente de I-JEPA a redes convolucionales. Una copia dispersa del codificador ve únicamente el contexto visible de una imagen enmascarada, un predictor convolucional rellena las posiciones enmascaradas de su mapa de características y las predicciones se regresan contra las características de la imagen completa obtenidas de una media móvil exponencial (EMA) del codificador. Las máscaras se generan sobre la rejilla del mapa de características final: con probabilidad 0,75 se usan máscaras multibloque (4 bloques objetivo del 15–20 % de la rejilla cada uno, relación de aspecto 0,75–1,5) y, en caso contrario, máscaras aleatorias que ocultan el 60 % de las posiciones. El predictor son 3 convoluciones separables en profundidad con kernel 3.

El entrenamiento del backbone se realizó durante 200 épocas sobre el split de entrenamiento de ImageNet-1k (1.281.167 imágenes, 1000 clases) sin usar las etiquetas, en una sola GPU y con la configuración de ImageNet-1k del artículo de CNN-JEPA. Después se exportó y congeló el codificador objetivo EMA, y se entrenó una sonda lineal sobre su salida de 2048 dimensiones tras el pooling global promedio de la última etapa, usando ahora sí las etiquetas de ImageNet-1k. No se aplicó ajuste fino del backbone ni RLHF/DPO (no aplica a un clasificador de visión). Se trata de una única ejecución de preentrenamiento (semilla 0) que reproduce el método, no los resultados publicados.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k mediante la cabeza lineal.
- Extracción de activaciones de las capas intermedias del backbone para comparación con datos neuronales (V1, V2, V4, IT) en Brain-Score.
- Evaluación conductual dentro de Brain-Score a través del plugin `resnet50_ijepacnn_linhead`.
- Aprendizaje de representaciones autosupervisado: el backbone puede servir como extractor de características congelado para sondas lineales u otras tareas de visión.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de audio; es exclusivamente visual.
- No dispone de modo thinking ni de decodificación especulativa.

## Casos de uso

- Investigación en neurociencia computacional: cargar el modelo con `brainscore_vision.load_model("resnet50_ijepacnn_linhead")` y obtener puntuaciones en los benchmarks neuronales y conductuales de Brain-Score para comparar JEPAs convolucionales con otras arquitecturas.
- Comparación controlada de métodos autosupervisados: usar este checkpoint junto con el baseline no entrenado `resnet50_untrained_linhead` para aislar el efecto del preentrenamiento CNN-JEPA en las métricas de similitud cerebral.
- Extracción de características para sondas lineales: congelar el backbone y entrenar clasificadores lineales sobre las activaciones de 2048 dimensiones en conjuntos de imágenes distintos de ImageNet-1k, evaluando la transferibilidad de las representaciones.
- Clasificación rápida de imágenes de investigación: el script de carga de la model card permite obtener logits de ImageNet-1k en pocas líneas con torchvision, útil en cuadernos de experimentación.
- Reproducibilidad de experimentos: al estar el código de entrenamiento en el repositorio neuro-jepas y los pesos en safetensors, se puede replicar la ejecución `resnet50_ijepacnn_in1k200` o variar la semilla.
- Docencia y divulgación sobre JEPA: el paquete ilustra de forma autocontenida cómo se traslada la predicción en espacio latente de I-JEPA a una CNN y cómo se evalúa una sonda lineal sobre el codificador EMA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de precisión top-1 ni top-5 en ImageNet-1k, ni puntuaciones numéricas de Brain-Score, y advierte explícitamente que el modelo reproduce el método, no los resultados publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; una ResNet-50 en precisión completa ocupa del orden de cientos de MB, y el repositorio completo pesa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; cabe holgadamente en tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090, así como en A100 y H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch con torchvision (flujo documentado en la model card), exportación a TorchScript u ONNX no documentada pero viable; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Requisitos de software: `torch`, `torchvision`, `huggingface_hub` y `safetensors`; para Brain-Score, `brainscore_vision`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet50_ijepacnn_linhead | ResNet-50 (aprox. 25,6 M, no confirmado) | Imagen 224 × 224 RGB | CNN-JEPA autosupervisado 200 épocas + sonda lineal | MIT | Hugging Face y plugin Brain-Score |
| resnet50_untrained_linhead | ResNet-50 | Imagen 224 × 224 RGB | Backbone sin entrenar + sonda lineal | no disponible en la información | Hugging Face (referenciado en la model card) |
| ResNet-50 supervisado (torchvision) | ResNet-50 | Imagen 224 × 224 RGB | Entrenamiento supervisado en ImageNet-1k | BSD-3-Clause (torchvision) | torchvision |
| CNN-JEPA original (kaland313) | ResNet-50 | Imagen 224 × 224 RGB | CNN-JEPA según el artículo | no disponible en la información | GitHub |

La comparación de rendimiento numérico entre estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo hereda los sesgos de ImageNet-1k: selección de clases, sesgo geográfico y demográfico de las fotos y ruido en las etiquetas.
- Solo se entrenó la cabeza lineal sobre etiquetas; el backbone no se adaptó a la clasificación, por lo que la precisión es inferior a la de un modelo ajustado finamente.
- El backbone corresponde a una única ejecución de preentrenamiento (semilla 0, 200 épocas, una GPU); reproduce el método, no los resultados publicados.
- El modelo espera imágenes RGB de 224 × 224. La sonda se evaluó con redimensionado a 256 píxeles y recorte central a 224, mientras que Brain-Score redimensiona la imagen completa a 224 × 224, lo que altera la relación de aspecto.
- Uso fuera de alcance: clasificación de producción o en entornos críticos para la seguridad, imágenes alejadas de la distribución de ImageNet-1k (médicas, satelitales, sintéticas), etiquetas fuera de las 1000 clases y cualquier decisión sobre personas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de predicciones erróneas con alta confianza por falta de calibración de la sonda lineal.
- Licencia MIT: permite uso comercial, pero el autor desaconseja explícitamente el uso en producción o en aplicaciones críticas para la seguridad.
- Al comparar en Brain-Score, se recomienda hacerlo también contra el baseline no entrenado de la misma arquitectura para contextualizar las puntuaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niels-c/resnet50_ijepacnn_linhead
- Baseline no entrenado: https://huggingface.co/niels-c/resnet50_untrained_linhead
- Paper de CNN-JEPA: https://arxiv.org/abs/2408.07514
- Repositorio del plugin Brain-Score: https://github.com/niels-c/neuro-jepas-submissions
- Código de entrenamiento: https://github.com/niels-c/neuro-jepas
- Implementación original de CNN-JEPA: https://github.com/kaland313/CNN-JEPA
- Brain-Score: https://www.brain-score.org/vision/
- Dataset ImageNet-1k: https://huggingface.co/datasets/ILSVRC/imagenet-1k
