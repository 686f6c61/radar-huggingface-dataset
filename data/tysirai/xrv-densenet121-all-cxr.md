# tysirai/XRV-DenseNet121-All-CXR

## Resumen

XRV-DenseNet121-All-CXR es un modelo de clasificación multietiqueta de radiografías de tórax basado en DenseNet-121, publicado por TysirAI como modelo alojado (hosted) y derivado de los pesos de TorchXRayVision de Joseph Paul Cohen et al. El modelo predice 18 hallazgos clínicos (atelectasia, cardiomegalia, derrame, infiltración, masa, nódulo, neumonía, neumotórax, consolidación, edema, enfisema, fibrosis, engrosamiento pleural, hernia, entre otros) a partir de una imagen de rayos X de tórax, devolviendo probabilidades y logits por clase.

Con 7.049.682 parámetros y un formato de pesos safetensors, es un modelo compacto pensado para inferencia rápida en entornos clínicos y de investigación. Su relevancia radica en que agrupa en un único checkpoint el entrenamiento conjunto sobre múltiples corpus públicos (NIH ChestX-ray14, PadChest, CheXpert, MIMIC-CXR, OpenI, RSNA Pneumonia y las etiquetas de Google sobre NIH), lo que facilita la evaluación comparativa frente a otros modelos de la misma familia.

La licencia de los pesos es CC-BY-4.0 y el código asociado Apache-2.0, lo que permite uso comercial con atribución. No obstante, el propio autor advierte de que el entrenamiento emplea particiones aleatorias por paciente de TorchXRayVision y no el split oficial de NIH, por lo que imágenes del test oficial de NIH pueden estar presentes en los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (red convolucional densa) |
| Parametros totales | 7.049.682 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | CC-BY-4.0 (pesos); Apache-2.0 (codigo) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una DenseNet-121, una red convolucional con conexiones densas entre capas que concatena las características de todas las capas anteriores. Es la arquitectura de referencia en TorchXRayVision para clasificación de patologías torácicas y se ha convertido en un estándar de facto en la literatura de rayos X de tórax.

El entrenamiento se realizó sobre NIH ChestX-ray14, PadChest, CheXpert, MIMIC-CXR, las etiquetas de Google sobre NIH, OpenI y RSNA Pneumonia, usando particiones aleatorias por paciente de TorchXRayVision en lugar del split oficial de NIH. Los pesos originales provienen de TorchXRayVision (Cohen et al., MIDL 2022 y MIDL 2020); TysirAI únicamente los ha convertido a safetensors y renombrado bajo el nodo de red del grafo, sin modificar los valores. La interfaz expone `images` como entrada y `multilabel:probs` y `multilabel:logits` como salidas, con tolerancias de fidelidad de 1e-05 y 1e-4 respectivamente.

## Capacidades

- Clasificación multietiqueta de radiografías de tórax en 18 hallazgos clínicos.
- Salida de probabilidades y logits por clase para umbralización configurable.
- Inferencia por lotes (`Tensor(B, K)`) sobre imágenes de entrada.
- Integración mediante la librería `tysirai` con carga desde el Hub (`hf://tysirai/XRV-DenseNet121-All-CXR@v3`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión puro).
- No dispone de modo thinking ni de capacidades de audio o vídeo.

## Casos de uso

- Triaje automatizado en urgencias: el modelo prioriza radiografías con alta probabilidad de neumotórax o derrame pleural para revisión inmediata del radiólogo, aprovechando su inferencia rápida con 7 millones de parámetros.
- Segunda lectura en radiología: se usa como sistema de apoyo que marca hallazgos sospechosos (cardiomegalia, consolidación, edema) para reducir falsos negativos en lecturas de alto volumen.
- Investigación epidemiológica: permite etiquetar retrospectivamente grandes cohortes de radiografías de tórax para estudios poblacionales sobre prevalencia de patologías respiratorias.
- Control de calidad de datasets: se emplea para detectar etiquetas inconsistentes en corpus públicos comparando las predicciones del modelo con las anotaciones originales.
- Selección de casos para ensayos clínicos: filtra radiografías que cumplen criterios de inclusión basados en hallazgos concretos (por ejemplo, fibrosis o enfisema) antes de la revisión manual.
- Benchmarking de modelos médicos: sirve como línea base reproducible en la leaderboard de TysirAI (CXR board 2026.2) para comparar arquitecturas y estrategias de entrenamiento.
- Despliegue en entornos con recursos limitados: al ser un modelo compacto en safetensors, puede ejecutarse en CPU o en GPU de gama media para pruebas de concepto hospitalarias.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de NIH14 (dataset `tysirai/NIH-ChestXray14-Cls`, revisión v1) y en la media del leaderboard `cxr/nih14@v1` (revisión 2026.2). Ninguno de los valores está verificado (`verified: false`).

| Metrica | AUROC |
|---|---|
| auroc_mean | 71.66 |
| auroc_atelectasis | 71.75 |
| auroc_cardiomegaly | 84.69 |
| auroc_effusion | 78.04 |
| auroc_infiltration | 66.19 |
| auroc_mass | 73.60 |
| auroc_nodule | 65.71 |
| auroc_pneumonia | 65.31 |
| auroc_pneumothorax | 66.03 |
| auroc_consolidation | 69.52 |
| auroc_edema | 77.40 |
| auroc_emphysema | 59.73 |
| auroc_fibrosis | 68.77 |
| auroc_pleural_thickening | 69.09 |
| auroc_hernia | 87.36 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (7 millones de parámetros, aproximadamente 28 MB de pesos) más el coste de las activaciones de imagen; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 3060, RTX 4090, A100, H100 o incluso CPU; el modelo no requiere aceleradores de gama alta.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, etc.) y en CPU con latencias de decenas de milisegundos por imagen.
- Opciones de despliegue: la librería `tysirai` (carga desde el Hub), exportación a ONNX o TorchScript, y servicio mediante FastAPI o TorchServe. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUROC medio NIH14 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XRV-DenseNet121-All-CXR (este) | 7,05 M | no aplica | 71,66 | CC-BY-4.0 | Hugging Face (tysirai) |
| DenseNet-121 TorchXRayVision (original) | ~7 M | no aplica | no disponible en la ficha | CC-BY-4.0 | GitHub mlmed/torchxrayvision |
| Otros modelos TorchXRayVision (ResNet, DenseNet) | variable | no aplica | no disponible en la ficha | CC-BY-4.0 | GitHub mlmed/torchxrayvision |

No se dispone de datos comparativos adicionales en la información proporcionada para modelos como CheXzero, BiomedCLIP o MedKLIP.

## Limitaciones y advertencias

- Riesgo de fuga de datos: el entrenamiento usa particiones aleatorias por paciente de TorchXRayVision y no el split oficial de NIH, por lo que imágenes del test oficial pueden estar en el conjunto de entrenamiento. Los AUROC reportados pueden estar sobreestimados respecto a una evaluación estrictamente fuera de distribución.
- Sesgos conocidos: los corpus de entrenamiento (NIH, MIMIC-CXR, CheXpert, PadChest, OpenI, RSNA) tienen sesgos demográficos y de adquisición propios de cada hospital; el modelo puede degradarse en poblaciones o equipos no representados.
- Alucinación y falsos positivos: al ser un clasificador multietiqueta, puede asignar probabilidad alta a hallazgos ausentes, especialmente en clases con AUROC bajo (emphysema 59,73; pneumonia 65,31; nodule 65,71).
- Limitaciones de idioma: no aplica (modelo de imagen); no procesa texto ni informes.
- Restricciones de licencia: pesos CC-BY-4.0 (uso comercial permitido con atribución a Cohen et al. y a TysirAI); código Apache-2.0; datos de entrenamiento con licencias mixtas, lo que puede condicionar la redistribución del modelo en productos derivados.
- Caveat para producción: no es un dispositivo médico certificado; cualquier uso clínico real requiere validación local, supervisión profesional y cumplimiento normativo (MDR/FDA). La model card no documenta calibración ni umbrales clínicos recomendados.
- Los resultados del model-index están marcados como no verificados (`verified: false`), por lo que conviene reproducirlos antes de citarlos.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/XRV-DenseNet121-All-CXR
- Paper TorchXRayVision (MIDL 2022): https://arxiv.org/abs/2111.00595
- Paper generalización cross-domain (MIDL 2020): https://arxiv.org/abs/2002.02497
- Código original TorchXRayVision: https://github.com/mlmed/torchxrayvision
- Pesos originales: https://github.com/mlmed/torchxrayvision/releases/download/v1/nih-pc-chex-mimic_ch-google-openi-kaggle-densenet121-d121-tw-lr001-rot45-tr15-sc15-seed0-best.pt
- Leaderboard de resultados: https://huggingface.co/datasets/tysirai/Chest-X-ray-Leaderboard-results/tree/2026.2
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
