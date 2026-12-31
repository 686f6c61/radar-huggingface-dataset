# torchxrayvision/densenet121-res224-mimic_nb

## Resumen

`densenet121-res224-mimic_nb` es un clasificador de radiografías de tórax basado en DenseNet-121, distribuido por el proyecto TorchXRayVision (liderado por Joseph Paul Cohen y colaboradores). El modelo recibe una radiografía de tórax en escala de grises y devuelve 18 puntuaciones correspondientes a patologías torácicas (atelectasia, cardiomegalia, efusión, neumonía, neumotórax, etc.), según el vocabulario estándar de la librería.

La variante `mimic_nb` ha sido entrenada con el subconjunto MIMIC-CXR en su versión "no bounding box" (`_nb`), es decir, sin emplear las cajas delimitadoras manuales que sí usa la variante `mimic_ch`. Res224 indica que las imágenes de entrada se procesan a resolución 224x224. Es relevante para desarrolladores e investigadores en imagen médica porque permite obtener un extractor multimodal entrenado con cerca de 377.000 imágenes de varios datasets públicos (NIH, PC, CheXpert, MIMIC-CXR, OpenI, RSNA) sin necesidad de reentrenar desde cero.

El modelo se integra en la librería `torchxrayvision`, que ofrece utilidades de normalización, carga directa desde Hugging Face Hub (`from_hf_hub=True`) y un conjunto estandarizado de patologías de salida. Su licencia CC-BY-4.0 permite uso comercial con atribución, algo poco habitual en modelos médicos publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN DenseNet-121 (conexiones densas entre bloques) |
| Parámetros totales | Aproximadamente 7-8 millones (arquitectura DenseNet-121 estándar; el dato exacto no está publicado en la ficha) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 224x224 en un canal) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de visión, no textual) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch / safetensors gestionados por `torchxrayvision` y Hugging Face Hub |

## Arquitectura y entrenamiento

El modelo emplea una DenseNet-121 con bloques densos donde cada capa recibe las activaciones de todas las capas previas con el mismo tamaño de mapa de características. La salida se compone de 18 logits correspondientes a las patologías definidas en `xrv.datasets.default_pathologies`.

El entrenamiento se realizó con el conjunto combinado de TorchXRayVision (NIH ChestX-ray14, PadChest, CheXpert, MIMIC-CXR, OpenI y RSNA), y en esta variante concreta se utiliza MIMIC-CXR sin cajas delimitadoras. Las imágenes se redimensionan a 224x224 y se normalizan con `xrv.datasets.normalize`. No se ha publicado en la información disponible información sobre número exacto de tokens (no aplica en visión) ni sobre fases de RLHF/DPO (no aplica).

## Capacidades

- Clasificación multi-etiqueta de patologías torácicas en radiografías de tórax (18 salidas estándar).
- Extracción de características de imagen médica para tareas posteriores (transfer learning, embeddings de radiografías).
- Integración directa con la librería `torchxrayvision` para pipelines de normalización y carga de pesos.
- Compatibilidad con `transformers` y con `torchvision.transforms` para preprocesado.
- No soporta generación de texto, tool calling, agentes, visión multimodal (VLM) ni capacidades multilingües.
- No dispone de modo "thinking" ni capacidades de audio.

## Casos de uso

- **Tamizado (screening) en investigación clínica**: usar el modelo para generar probabilidades preliminares de 18 patologías sobre grandes volúmenes de radiografías, sirviendo como filtro para priorizar revisiones humanas.
- **Extracción de embeddings para tareas aguas abajo**: congelar las capas convolucionales y entrenar cabezas ligeras para tareas específicas (por ejemplo, predicción de gravedad, clasificación de tuberculosis) sobre datasets propios de menor tamaño.
- **Prototipado de herramientas de diagnóstico asistido**: integrar el modelo en notebooks o scripts con `xrv.models.get_model("densenet121-res224-mimic_nb", from_hf_hub=True)` para validar pipelines antes de pasar a modelos de mayor tamaño o a modelos multimodales.
- **Aprendizaje y docencia**: utilizar el modelo como ejemplo reproducible de visión médica en cursos de machine learning, gracias a su licencia abierta y a la existencia de scripts de ejemplo en el repositorio de TorchXRayVision.
- **Comparación de variantes**: servir como baseline frente a `densenet121-res224-mimic_ch` (con bounding boxes) y a las variantes `all`, `nih`, `pc` para evaluar el impacto del dataset de entrenamiento en el rendimiento.
- **Análisis retrospectivo de cohorts**: aplicar el modelo a bases de datos históricas de radiografías con fines de investigación poblacional, aprovechando la licencia CC-BY-4.0 y la exposición de 18 clases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos de esta variante en la información disponible. La model card remite a la tabla general de resultados del repositorio TorchXRayVision (`BENCHMARKS.md`), que compara distintas variantes sobre métricas AUC por patología, pero los números concretos no figuran en el material proporcionado.

## Requisitos de hardware

- **VRAM estimada para inferencia**: menos de 1 GB en FP32 dado el tamaño reducido de DenseNet-121 (aproximadamente 7-8 millones de parámetros). Inferencia en FP16 reduce aún más el consumo.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM es suficiente; se ha diseñado para GPUs de investigación como V100, A100 o RTX 3090, pero se ejecuta correctamente en GPUs de consumo como GTX 1060 o superiores.
- **Compatibilidad con GPU de consumo**: sí, cabe holgadamente en cualquier GPU consumer media.
- **CPU**: la inferencia en CPU es viable para lotes pequeños, con latencias del orden de decenas de milisegundos por imagen.
- **Opciones de despliegue**: `torchxrayvision` (recomendado), PyTorch nativo, exportación a TorchScript u ONNX (no documentada en la ficha), integración con `transformers` y con `torchvision`.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `densenet121-res224-mimic_nb` | DenseNet-121 | ~7-8 M | 224x224, 1 canal | CC-BY-4.0 | Hugging Face + torchxrayvision |
| `densenet121-res224-mimic_ch` | DenseNet-121 | ~7-8 M | 224x224, 1 canal (con cajas) | CC-BY-4.0 | Hugging Face + torchxrayvision |
| `densenet121-res224-all` | DenseNet-121 | ~7-8 M | 224x224, 1 canal | CC-BY-4.0 | Hugging Face + torchxrayvision |
| `densenet121-res224-nih` | DenseNet-121 | ~7-8 M | 224x224, 1 canal | CC-BY-4.0 | Hugging Face + torchxrayvision |

Las variantes comparten arquitectura y solo difieren en el dataset de entrenamiento (MIMIC-CXR sin cajas, MIMIC-CXR con cajas, conjunto completo, NIH). Los datos exactos de rendimiento comparado no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Cada uno de los 18 outputs solo es válido si esa patología está presente en el dataset específico con el que se entrenó la variante. Los demás outputs devolverán predicciones aleatorias. Es imprescindible consultar `{dataset}.pathologies` del dataset correspondiente.
- Es un modelo de clasificación de investigación, no un dispositivo médico certificado. No debe usarse para diagnóstico clínico sin validación regulatoria y supervisión profesional.
- Sesgos conocidos derivados de los datasets de entrenamiento (poblaciones, equipos y protocolos de adquisición concretos); la generalización fuera de dominio puede degradarse notablemente, como discute el paper de Cohen et al. (2020).
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas con confianza alta en imágenes fuera de distribución.
- El modelo espera imágenes 2D en un solo canal y en resolución 224x224 con normalización específica; no procesa texto ni otros tipos de imagen.
- No dispone de salida calibrada explícitamente; los logits deben post-procesarse (por ejemplo, con sigmoide) según el uso.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no exime del cumplimiento de normativas sanitarias aplicables al uso clínico.

## Enlaces

- Hugging Face: https://huggingface.co/torchxrayvision/densenet121-res224-mimic_nb
- Repositorio TorchXRayVision: https://github.com/mlmed/torchxrayvision
- Tabla de benchmarks: https://github.com/mlmed/torchxrayvision/blob/master/BENCHMARKS.md
- Scripts de ejemplo: https://github.com/kamalkraj/torchxrayvision/blob/master/scripts
- Paper TorchXRayVision: https://arxiv.org/abs/2111.00595
- Paper sobre generalización en rayos X: https://arxiv.org/abs/2002.02497
- Demo (Space): https://huggingface.co/spaces/torchxrayvision/torchxrayvision-classifier
