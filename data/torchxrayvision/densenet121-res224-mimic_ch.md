# torchxrayvision/densenet121-res224-mimic_ch

## Resumen

densenet121-res224-mimic_ch es un modelo de clasificación de imágenes de radiografía de tórax basado en DenseNet-121, desarrollado por el proyecto TorchXRayVision (liderado por Joseph Paul Cohen y colaboradores). Resuelve la tarea de predicción multi-etiqueta de 18 patologías torácicas a partir de una radiografía de tórax en escala de grises. Los pesos están entrenados específicamente sobre el conjunto de datos MIMIC-CXR, por lo que solo las patologías presentes en ese dataset tienen predicciones válidas.

La arquitectura es una red convolucional DenseNet-121 con bloques densos, en la que cada capa recibe como entrada los mapas de características de todas las capas precedentes. El modelo se distribuye a través de la librería torchxrayvision con soporte para Hugging Face Hub, y se enmarca en la línea de trabajo sobre generalización entre dominios en predicción automática de radiografías publicada en MIDL 2020 y en el artículo principal de TorchXRayVision.

Es relevante para desarrolladores e investigadores de imagen médica que necesitan un baseline reproducible y de código abierto (licencia CC BY 4.0) para clasificación de patologías en radiografía de tórax, con pesos pre-entrenados listos para inferencia y comparables con otros checkpoints del mismo proyecto entrenados sobre datasets distintos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (red convolucional con bloques densos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible en la información proporcionada (integrado en la librería torchxrayvision; el repositorio indica un tamaño de 0.0 GB) |

## Arquitectura y entrenamiento

El modelo es una DenseNet-121, una red convolucional profunda en la que se utilizan Dense Blocks: cada capa obtiene como entrada las características de todas las capas anteriores con mapas de características del mismo tamaño y pasa sus propios mapas a todas las capas posteriores. Para preservar la naturaleza feed-forward de la red, las conexiones densas se organizan de modo que cada capa recibe las salidas concatenadas de las capas previas. La salida sigue el esquema multi-etiqueta de TorchXRayVision, con 18 salidas correspondientes a las patologías por defecto (`xrv.datasets.default_pathologies`).

Los pesos de esta variante concreta (`mimic_ch`) están entrenados sobre el conjunto MIMIC-CXR, uno de los cuatro datasets contemplados por la librería junto con NIH ChestX-ray14, CheXpert, Google y OpenI/RSNA. La model card advierte explícitamente de que las 18 salidas existen en todos los checkpoints, pero solo las patologías presentes en el dataset de entrenamiento correspondiente (consultables en `{dataset}.pathologies`) generan predicciones válidas; el resto puede producir valores aleatorios. No se proporciona en la información disponible el número de tokens o imágenes de entrenamiento, la composición exhaustiva del dataset ni si hubo etapas de RLHF o DPO (procedimientos propios de modelos de lenguaje y no aplicables a un clasificador de imagen).

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax en 18 patologías mediante 18 salidas.
- Inferencia sobre imágenes 2D en escala de grises; el pipeline de preprocesado normaliza a [0, 1] y aplica recorte central (`XRayCenterCrop`).
- Predicciones probabilísticas por patología (valores flotantes por clase).
- Integración con la librería torchxrayvision (`xrv.models.get_model(model_name, from_hf_hub=True)`).
- Compatible con el pipeline `image-classification` de transformers y con endpoints.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, visión general ni audio.
- No soporta diálogo ni conversación multi-turno.

## Casos de uso

- **Clasificación automática de patologías torácicas en MIMIC-CXR**: dado que los pesos están entrenados específicamente sobre MIMIC-CXR, el modelo es adecuado para reproducir experimentos de clasificación sobre ese dataset o para servir como baseline en evaluación retrospectiva de informes de radiología.
- **Pretratamiento de datasets de imagen médica**: etiquetado preliminar masivo de radiografías en escala de grises para construir conjuntos de entrenamiento o filtrar imágenes por patologías de interés antes de revisiones expertas.
- **Comparación de checkpoints y estudio de generalización entre dominios**: el modelo forma parte de una familia (`nih-pc-chex-mimic_ch-google-openi-rsna`) que permite comparar el rendimiento de pesos entrenados en distintos datasets fuente, util para investigar transferencia y sesgo de dominio.
- **Investigación en modelos de interpretabilidad**: al ser una DenseNet-121 con salidas multi-etiqueta, puede usarse como base para estudios de mapas de activación o de atribución de características en imágenes de tórax.
- **Prototipado de asistentes de triaje**: como componente de un sistema más amplio que priorice estudios radiográficos con puntuaciones elevadas en patologías relevantes, siempre con validación supervisada por personal clínico.
- **Evaluación de pipelines de preprocesado de radiografía**: el código de ejemplo permite integrar el modelo en pipelines de normalización y recorte probados sobre una imagen de muestra; sirve para verificar que las transformaciones (`XRayCenterCrop`, normalización a 0-1) producen predicciones coherentes.
- **Educación y demostraciones**: el modelo se puede invocar desde un notebook o script de Python para ilustrar el flujo completo de carga, preprocesado y predicción con torchxrayvision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a [BENCHMARKS.md](https://github.com/mlmed/torchxrayvision/blob/master/BENCHMARKS.md) en el repositorio de torchxrayvision, pero no se proporcionan cifras concretas en los datos suministrados.

## Requisitos de hardware

- **VRAM para inferencia**: no disponible en la información proporcionada; al tratarse de una DenseNet-121, el requisito típico es inferior al de modelos de lenguaje del mismo orden de parámetros, pero no se ha facilitado una cifra.
- **GPU recomendadas**: no disponible en la información proporcionada; puede ejecutarse en CPU o GPU estándar (CUDA) a través de PyTorch, dado que torchxrayvision usa Torch.
- **Cabe en GPU de consumo**: previsiblemente sí (modelo convolucional DenseNet-121), pero no se indica una VRAM concreta en la información disponible.
- **Opciones de despliegue**: librería torchxrayvision, PyTorch, y compatible con el pipeline `image-classification` de `transformers` y con endpoints (según los tags del repositorio).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Dataset de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| densenet121-res224-mimic_ch | DenseNet-121 | MIMIC-CXR | CC BY 4.0 | Hugging Face (torchxrayvision/densenet121-res224-mimic_ch) |
| densenet121-res224-nih | DenseNet-121 | NIH ChestX-ray14 | CC BY 4.0 (según la familia TorchXRayVision) | Hugging Face (familia torchxrayvision) |
| densenet121-res224-chex | DenseNet-121 | CheXpert | CC BY 4.0 (según la familia TorchXRayVision) | Hugging Face (familia torchxrayvision) |
| densenet121-res224-all | DenseNet-121 | Todos los datasets disponibles | CC BY 4.0 (según la familia TorchXRayVision) | Hugging Face (familia torchxrayvision) |

Nota: los tres modelos comparables pertenecen a la misma familia de checkpoints de TorchXRayVision; los datos de licencia de los checkpoints hermanos se infieren de la familia y no de una ficha individual proporcionada. No se dispone de una comparativa de rendimiento numérico en los datos suministrados.

## Limitaciones y advertencias

- **Salidas no entrenadas**: la model card advierte de que las 18 salidas existen en todos los checkpoints, pero solo las patologías presentes en `{dataset}.pathologies` del dataset correspondiente están entrenadas; el resto puede predecir valores aleatorios y no deben interpretarse como predicciones válidas.
- **Dominio restringido**: los pesos están entrenados sobre MIMIC-CXR; su rendimiento sobre otras fuentes de radiografías puede degradarse, como se analiza en el trabajo sobre límites de la generalización entre dominios (arXiv:2002.02497).
- **Riesgo de falsos positivos y negativos**: al ser un clasificador probabilístico sin calibración documentada en la información disponible, las puntuaciones no deben usarse para diagnóstico clínico sin validación.
- **Uso clínico**: no es una herramienta de diagnóstico médico aprobada; no se debe emplear en decisiones clínicas reales sin supervisión profesional.
- **Sesgos de dataset**: los sesgos de MIMIC-CXR (población, equipo, protocolos de imagen) pueden trasladarse al modelo; no se documentan análisis de subgrupos en la información disponible.
- **Idiomas**: no aplica; el modelo no procesa texto.
- **Licencia**: CC BY 4.0 permite uso comercial con atribución; se recomienda verificar los términos del dataset MIMIC-CXR (con requisitos de acceso y uso propios) antes de redistribuir datos o modelos derivados.
- **Formato y cuantización**: no disponibles en la información proporcionada, por lo que el despliegue debe hacerse a través de la librería oficial o del repositorio de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torchxrayvision/densenet121-res224-mimic_ch
- Artículo TorchXRayVision (arXiv:2111.00595): https://arxiv.org/abs/2111.00595
- Artículo On the limits of cross-domain generalization in automated X-ray prediction (arXiv:2002.02497): https://arxiv.org/abs/2002.02497
- Repositorio torchxrayvision: https://github.com/mlmed/torchxrayvision
- Benchmarks de la librería: https://github.com/mlmed/torchxrayvision/blob/master/BENCHMARKS.md
- Scripts de ejemplo: https://github.com/kamalkraj/torchxrayvision/blob/master/scripts
- Space de demostración: https://huggingface.co/spaces/torchxrayvision/torchxrayvision-classifier
