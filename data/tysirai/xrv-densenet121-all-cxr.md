# tysirai/XRV-DenseNet121-All-CXR

## Resumen

XRV-DenseNet121-All-CXR v3 es un modelo de clasificación multilabel de radiografías de tórax basado en DenseNet-121, publicado por TysirAI (usuario `tysirai`) y derivado de los pesos de TorchXRayVision de Joseph Paul Cohen et al. El modelo toma una imagen de rayos X de tórax y devuelve, para cada una de K etiquetas patológicas, tanto probabilidades (`multilabel:probs`) como logits (`multilabel:logits`). Con 7.049.682 parámetros, es un modelo compacto pensado para inferencia en entornos clínicos o de investigación con recursos limitados.

La relevancia de esta ficha radica en que el modelo se entrenó sobre una mezcla de siete conjuntos de datos públicos de radiografía de tórax (NIH ChestX-ray14, PadChest, CheXpert, MIMIC-CXR, las etiquetas de Google sobre NIH, OpenI y RSNA Pneumonia), lo que lo convierte en un clasificador multi-dominio. Es una conversión a safetensors de los pesos originales de TorchXRayVision, con valores numéricos sin cambios y verificados mediante un conjunto de fidelidad.

El modelo se distribuye bajo licencia CC-BY-4.0 para los pesos y Apache-2.0 para el código, y se ofrece como modelo "hosted" a través de la librería `tysirai`, con una interfaz simple de entrada de imagen y salida tensorial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN con conexiones densas) |
| Parametros totales | 7.049.682 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | CC-BY-4.0 (pesos), Apache-2.0 (código) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es DenseNet-121, una red convolucional con conexiones densas entre capas, adaptada para clasificación multilabel de patologías torácicas. El modelo proviene de los pesos publicados por TorchXRayVision (`nih-pc-chex-mimic_ch-google-openi-kaggle-densenet121-d121-tw-lr001-rot45-tr15-sc15-seed0-best.pt`), que fueron entrenados con aumentos de datos rotacionales (rot45), traslaciones (tr15) y escalados (sc15), con una tasa de aprendizaje de 0.001 y semilla 0.

Los datos de entrenamiento incluyen NIH ChestX-ray14, PadChest, CheXpert, MIMIC-CXR-JPG, las etiquetas de Google sobre NIH, OpenI y RSNA Pneumonia. Un detalle crítico es que se usaron divisiones aleatorias por paciente de TorchXRayVision, no la división oficial de test de NIH, por lo que es probable que imágenes del test oficial de NIH estén presentes en los datos de entrenamiento. La conversión a safetensors renombró los nodos del grafo sin modificar los valores, y se verificó con un conjunto de fidelidad con tolerancias de atol 1e-05 para probabilidades y 1e-04 para logits.

## Capacidades

- Clasificación multilabel de radiografías de tórax: devuelve probabilidades y logits para K etiquetas patológicas por imagen.
- Procesamiento por lotes: la salida es un tensor `Tensor(B, K)`, lo que permite inferencia batched.
- Interfaz programática mediante la librería `tysirai` con carga desde Hugging Face (`hf://tysirai/XRV-DenseNet121-All-CXR@v3`).
- Diseñado para múltiples dominios de datos (NIH, PadChest, CheXpert, MIMIC-CXR, OpenI, RSNA), lo que favorece la generalización entre conjuntos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión).
- No dispone de modo de pensamiento ni capacidades de audio.

## Casos de uso

- Triaje automatizado en servicios de radiología: el modelo puede clasificar lotes de radiografías de tórax y priorizar estudios con alta probabilidad de hallazgos patológicos, gracias a su salida multilabel con probabilidades por etiqueta.
- Investigación en salud pública: permite analizar grandes cohortes de radiografías de distintos orígenes (NIH, PadChest, CheXpert, MIMIC-CXR) de forma homogénea, aprovechando que fue entrenado sobre múltiples dominios.
- Herramientas de anotación asistida: los logits y probabilidades por etiqueta pueden usarse para pre-etiquetar estudios y reducir el tiempo de revisión manual en proyectos de construcción de datasets.
- Detección de neumonía y otras patologías en entornos con recursos limitados: con 7 millones de parámetros, el modelo puede ejecutarse en GPU consumer o incluso CPU, lo que lo hace viable en clínicas pequeñas o despliegues en el borde.
- Validación de pipelines de visión médica: al ser una conversión verificada con conjunto de fidelidad (atol 1e-05 en probabilidades), sirve como referencia para comprobar la corrección de implementaciones propias.
- Educación y formación: permite ilustrar el funcionamiento de clasificadores multilabel en imagen médica con un modelo pequeño, reproducible y de licencia permisiva.
- Integración en sistemas de soporte a la decisión: la salida estructurada `Tensor(B, K)` facilita su incorporación en pipelines que combinen las predicciones con reglas clínicas o modelos adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 7,05 millones de parámetros en precisión de 32 bits, los pesos ocupan aproximadamente 28 MB; en fp16 alrededor de 14 MB. La memoria adicional depende del tamaño del lote y de la resolución de entrada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como NVIDIA T4, RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas, aunque las GPU de gama alta están sobredimensionadas para este modelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (GTX 1050 en adelante), y también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la librería `tysirai` (carga desde Hugging Face); al estar en safetensors, puede cargarse con PyTorch o con frameworks compatibles. No se especifican integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XRV-DenseNet121-All-CXR (este) | 7.049.682 | no aplica | Clasificación multilabel de radiografía de tórax | CC-BY-4.0 (pesos) | Hugging Face (`tysirai`) |
| TorchXRayVision DenseNet-121 (original) | ~7 M | no aplica | Clasificación multilabel de radiografía de tórax | CC-BY-4.0 | GitHub (mlmed/torchxrayvision) |
| Otros modelos de TorchXRayVision (p. ej. ResNet, DenseNet variantes) | no disponible | no aplica | Clasificación de radiografía de tórax | CC-BY-4.0 | GitHub releases |

La comparativa se limita a los modelos de la familia TorchXRayVision, ya que no se dispone de datos de otros clasificadores comparables en la información proporcionada. Este modelo es esencialmente una conversión a safetensors del DenseNet-121 multi-dominio de TorchXRayVision, con la misma arquitectura y valores numéricos.

## Limitaciones y advertencias

- Fuga de datos potencial: el entrenamiento usó divisiones aleatorias por paciente de TorchXRayVision, no la división oficial de test de NIH; es probable que imágenes del test oficial de NIH estén en los datos de entrenamiento, por lo que las métricas sobre ese test no serían válidas.
- Sesgos de datos: los conjuntos de entrenamiento (NIH, PadChest, CheXpert, MIMIC-CXR, OpenI, RSNA) tienen sesgos demográficos y de adquisición propios; el modelo puede comportarse peor en poblaciones o equipos no representados.
- Riesgo de alucinación: como clasificador, no genera texto, pero puede producir falsos positivos o falsos negativos en etiquetas patológicas; no debe usarse como diagnóstico autónomo.
- Limitaciones de idioma: no aplica, es un modelo de imagen; no procesa texto.
- Restricciones de licencia: los pesos son CC-BY-4.0 (requiere atribución a Joseph Paul Cohen et al. y a TorchXRayVision); el código es Apache-2.0. Los datos de entrenamiento tienen licencias mixtas, lo que puede condicionar usos comerciales según el conjunto de origen.
- Caveat para producción: es un modelo "hosted" que depende de la librería `tysirai`; la interfaz espera imágenes en el formato definido por esa librería. No se especifican cuantizaciones ni optimizaciones de despliegue.
- Uso clínico: no está validado como dispositivo médico; cualquier uso en entornos clínicos requiere validación regulatoria y supervisión profesional.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/XRV-DenseNet121-All-CXR
- Paper TorchXRayVision (MIDL 2022): https://arxiv.org/abs/2111.00595
- Paper sobre generalización cross-domain (MIDL 2020): https://arxiv.org/abs/2002.02497
- Código original: https://github.com/mlmed/torchxrayvision
- Pesos originales: https://github.com/mlmed/torchxrayvision/releases/download/v1/nih-pc-chex-mimic_ch-google-openi-kaggle-densenet121-d121-tw-lr001-rot45-tr15-sc15-seed0-best.pt
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
