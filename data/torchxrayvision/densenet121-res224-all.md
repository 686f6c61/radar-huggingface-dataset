# torchxrayvision/densenet121-res224-all

## Resumen

`torchxrayvision/densenet121-res224-all` es un clasificador de radiografías de tórax basado en DenseNet-121, desarrollado por el equipo de TorchXRayVision (Joseph Paul Cohen y colaboradores) y publicado en el Hub en junio de 2022. El modelo resuelve la tarea de clasificación multi-etiqueta de 18 patologías torácicas (atelectasia, cardiomegalia, efusión, neumotórax, consolidación, etc.) sobre imágenes de rayos X en vistas frontal y lateral.

La variante «all» se entrenó con la unión de los cinco conjuntos de datos principales del ecosistema TorchXRayVision: NIH ChestX-ray14, PC (PadChest), CheXpert (MIMIC-CXR), Google OpenI y RSNA Pneumonia. Frente a las variantes específicas por dataset, que solo tienen entrenadas las etiquetas presentes en su corpus, la variante «all» entrena las 18 salidas, lo que la convierte en la opción por defecto de la librería cuando no se conoce la procedencia del dato clínico.

Su relevancia radica en su uso como línea base reproducible y ampliamente citada para evaluación de generalización cruzada entre dominios en radiología automatizada, y en su integración directa con la librería `torchxrayvision`, que ofrece carga, preprocesado y métricas estandarizadas. La resolución de entrada es 224×224 píxeles y el modelo se distribuye bajo licencia CC-BY-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN DenseNet-121 (bloques densos con conexiones entre todas las capas de igual tamaño de mapa de características) |
| Parámetros totales | no disponible (DenseNet-121 estándar, aproximadamente 8 M, no confirmado en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224×224) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (clasificación de imagen; etiquetas en inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (cargable mediante `torchxrayvision` con `from_hf_hub=True`; el repo indica 0.0 GB, sin detalle de formato) |

## Arquitectura y entrenamiento

El modelo es una DenseNet-121 convolucional de visión. En una DenseNet cada capa recibe como entrada los mapas de características de todas las capas precedentes con tamaños compatibles y pasa sus propios mapas a todas las capas posteriores, manteniendo la naturaleza feed-forward y mejorando el flujo de gradientes y la reutilización de características. La salida es una capa densa con 18 salidas, una por patología, con activación sigmoidea implícita en el uso típico (clasificación multi-etiqueta).

El entrenamiento se realizó sobre la unión de cinco datasets citados en la model card: `nih-pc-chex-mimic_ch-google-openi-rsna`. La metodología y las limitaciones de generalización cruzada se describen en el artículo *On the limits of cross-domain generalization in automated X-ray prediction* (Cohen et al., MIDL 2020). No se detalla en la información disponible el número de tokens o imágenes efectivamente utilizadas, la composición exacta del muestreo, ni si se emplearon técnicas de ajuste por refuerzo o DPO (no aplicables a un clasificador de imagen). El preprocesado de referencia incluye normalización a un rango común (`xrv.datasets.normalize`) y recorte centrado (`XRayCenterCrop`).

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax en 18 patologías (lista `xrv.datasets.default_pathologies`).
- 18 salidas entrenadas en la variante «all», a diferencia de las variantes por dataset, donde solo son válidas las patologías del dataset correspondiente.
- Entrada de imagen en escala de grises normalizada a 224×224 y recorte centrado.
- Inferencia directa con PyTorch y la librería `torchxrayvision`, con carga desde el Hub (`from_hf_hub=True`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades de texto.
- No es multilingüe: las etiquetas de salida están en inglés y no procesa lenguaje natural.
- No dispone de modo de visión general, audio ni capacidades de generación.

## Casos de uso

- **Triage automatizado de estudios radiológicos**: pre-clasificación de estudios de tórax para priorizar casos con hallazgos como neumotórax o consolidación antes de la lectura del radiólogo, aprovechando que la salida cubre 18 etiquetas en una sola pasada.
- **Investigación en generalización de dominio**: uso como modelo de referencia entrenado sobre múltiples fuentes (`nih-pc-chex-mimic_ch-google-openi-rsna`) para medir el rendimiento de nuevas técnicas o modelos frente a una línea base multi-dataset.
- **Evaluación comparativa (benchmarking) clínica**: generación de puntuaciones sobre un conjunto propio para comparar contra las métricas publicadas en `BENCHMARKS.md` del repositorio de TorchXRayVision.
- **Filtrado y selección de datos (data curation)**: etiquetado preliminar de estudios sin metadatos para construir conjuntos de entrenamiento o de validación con etiquetas débiles.
- **Detección de hallazgos en pipelines de control de calidad**: integración como señal de alarma en un sistema que revise la coherencia entre el informe y el estudio, al producir predicciones por patología de forma determinista.
- **Docencia y formación**: demostración de clasificación multi-etiqueta de rayos X con el código de ejemplo de la model card, sin necesidad de reentrenar el modelo.
- **Punto de partida para ajuste fino (fine-tuning)**: extracción de características o inicialización del backbone para tareas más específicas, pues DenseNet-121 es un backbone ligero y ampliamente reutilizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al archivo `BENCHMARKS.md` del repositorio de TorchXRayVision (`https://github.com/mlmed/torchxrayvision/blob/master/BENCHMARKS.md`), pero sus cifras no se incluyen en los datos proporcionados.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada; por la envergadura de una DenseNet-121 y una entrada de 224×224, la inferencia de un único lote es factible en GPUs de gama de entrada, aunque este dato no se confirma en la ficha del autor.
- **GPU recomendadas**: no disponibles; no se especifican A100, H100 ni RTX en la información.
- **CPU**: el código de ejemplo usa `torch.no_grad()`, lo que permite inferencia en CPU, aunque no se publican tiempos.
- **Opciones de despliegue**: carga mediante la librería `torchxrayvision` (`xrv.models.get_model(model_name, from_hf_hub=True)`); despliegue estándar con PyTorch. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Naturaleza | Patologías de salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| `densenet121-res224-all` (este) | DenseNet-121 entrenado sobre los 5 datasets | 18 salidas entrenadas | cc-by-4.0 | Hugging Face + `torchxrayvision` |
| Variantes `densenet121-res224-nih`, `-pc`, `-mimic_ch`, `-chex`, `-rsna` | DenseNet-121 entrenado sobre un único dataset | 18 salidas, solo válidas las del dataset | no disponible en esta búsqueda | Mismo repositorio de `torchxrayvision` |
| Otros modelos de TorchXRayVision (no detallados) | Comparables de la misma librería | no disponible | no disponible | no disponible |

La diferencia operativa clave es que, en las variantes por dataset, las salidas ajenas al corpus de entrenamiento predicen de forma aleatoria, mientras que la variante «all» entrena las 18 salidas. Otras alternativas externas (por ejemplo, clasificadores de radiografía de otros proyectos) no están documentadas en la información proporcionada, por lo que se indica «no disponible».

## Limitaciones y advertencias

- **Uso clínico**: se trata de un modelo de investigación y no un dispositivo médico; no debe utilizarse para diagnóstico sin validación regulatoria y supervisión profesional.
- **Generalización entre dominios**: el propio artículo asociado (Cohen et al., MIDL 2020) advierte sobre las limitaciones de la generalización cruzada en predicción automática de rayos X; el rendimiento puede degradarse sustancialmente al cambiar de hospital, fabricante de equipo o protocolo de adquisición.
- **Riesgo de alucinación**: no aplica en sentido generativo, pero las predicciones son probabilísticas por etiqueta y pueden producir falsos positivos y falsos negativos; las salidas no deben interpretarse como certeza.
- **Etiquetas entrenadas por dataset**: en variantes distintas de «all», las salidas no presentes en el dataset de entrenamiento son aleatorias; la model card lo indica explícitamente.
- **Sesgos**: los datasets de origen (NIH, CheXpert/MIMIC-CXR, PadChest, OpenI, RSNA) presentan sesgos de población, prevalencia y calidad de etiquetado que se trasladan al modelo; no se documentan análisis específicos de sesgo en la información disponible.
- **Idioma y contexto**: las etiquetas están en inglés; no hay procesamiento de texto ni de idiomas.
- **Licencia**: CC-BY-4.0 permite uso comercial con atribución y compartición de la licencia; es necesario citar los trabajos originales.
- **Compatibilidad de integración**: la model card advierte de que la lista de patologías válidas depende de la variante de pesos; conviene comprobar `{dataset}.pathologies` antes de usar las salidas en producción.
- **Metadatos incompletos**: el tamaño del repo figura como 0.0 GB y no se detallan formatos de pesos ni cuantizaciones, lo que exige verificar el artefacto al desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torchxrayvision/densenet121-res224-all
- Paper principal (TorchXRayVision): https://arxiv.org/abs/2111.00595
- Paper de origen (generalización cruzada en rayos X): https://arxiv.org/abs/2002.02497
- Repositorio TorchXRayVision: https://github.com/mlmed/torchxrayvision
- Benchmarks: https://github.com/mlmed/torchxrayvision/blob/master/BENCHMARKS.md
- Scripts de ejemplo: https://github.com/kamalkraj/torchxrayvision/blob/master/scripts
- Demo (Space): https://huggingface.co/spaces/torchxrayvision/torchxrayvision-classifier
