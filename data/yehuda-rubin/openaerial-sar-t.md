# Yehuda-Rubin/OpenAerial-SAR-T

## Resumen

OpenAerial-SAR-T es un codificador de imágenes pequeno (4,83 millones de parámetros) especializado en imágenes de radar de apertura sintética (SAR) del satélite Sentinel-1. Lo desarrolla el usuario Yehuda-Rubin y se publica en Hugging Face bajo licencia CC BY 4.0. Su función es convertir un parche de retrodispersión VV/VH en un vector de características de 576 dimensiones utilizable por un clasificador lineal o una búsqueda por vecinos más cercanos.

El modelo parte de una arquitectura `convnext_femto` de la librería timm y se ha entrenado mediante destilación desde el profesor SoftCon ViT-B/14 (orientado también a Sentinel-1) sobre aproximadamente 24.600 localizaciones no etiquetadas de SSL4EO-S12 v1.1, con unas 4 millones de recortes aumentados. No se empleó ninguna imagen ni etiqueta de EuroSAT durante el entrenamiento.

Su relevancia radica en que ofrece un codificador compacto y destilado con resultados competitivos frente a `thor_tiny` en el protocolo de evaluación de torchgeo (`geo-eval-harness`), pensado para tareas de teledetección y observación de la Tierra en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt femto (`convnext_femto`, timm), pooling de características de las dos últimas etapas |
| Parametros totales | 4.832.404 (4,83 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada 224x224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea un backbone ConvNeXt en su variante femto, con salida de características globales (pooled) extraídas de las dos últimas etapas y proyectadas a un embedding de 576 dimensiones. La entrada es un tensor de `(1, 2, 224, 224)` donde el canal 0 corresponde a la polarización VV y el canal 1 a VH, ambos en retrodispersión calibrada en decibelios (dB) y con píxeles de 10 m. Las estadísticas de los canales están almacenadas en los propios pesos, por lo que no debe normalizarse la entrada manualmente.

El entrenamiento partió de inicialización aleatoria y se realizó por destilación desde el profesor SoftCon ViT-B/14 para Sentinel-1 sobre unas 24.600 localizaciones sin etiquetar de SSL4EO-S12 v1.1 (aproximadamente 4 millones de recortes aumentados). No se usaron imágenes ni etiquetas de EuroSAT. El checkpoint se seleccionó entre tres instantáneas de entrenamiento usando imágenes de validación que no pertenecen a ninguno de los conjuntos de test. El coste computacional es de 1,55 GFLOPs a 224x224 (contando cada multiplicación-suma como 2).

## Capacidades

- Extracción de características de imágenes SAR de Sentinel-1 (polarizaciones VV y VH, retrodispersión en dB).
- Generación de embeddings globales de 576 dimensiones compatibles con clasificadores lineales y búsqueda por vecinos más cercanos.
- Evaluado en clasificación de 10 clases con EuroSAT-SAR mediante linear probe con el encoder congelado.
- Evaluado en clasificación multietiqueta de especies de árboles en TreeSatAI (micro mAP).
- Uso en el protocolo de evaluación de torchgeo (`geo-eval-harness`).
- No soporta tool calling ni function calling (es un encoder de imagen, no un modelo generativo).
- No tiene capacidades de generación de texto, razonamiento, código, matemáticas, visión general ni audio.

## Casos de uso

- Clasificación de cobertura del suelo en Sentinel-1: con el encoder congelado se entrena un clasificador lineal sobre los embeddings de 576 dimensiones, lo que permite obtener etiquetas de cobertura (10 clases EuroSAT-SAR) sin reentrenar el backbone.
- Búsqueda de similitud entre parches SAR: encodear un catálogo de imágenes de Sentinel-1 y recuperar las más parecidas por distancia en el espacio de embeddings para tareas de recuperación y agrupamiento.
- Clasificación multietiqueta de vegetación en TreeSatAI: las etiquetas múltiples de especies arbóreas se predicen con una cabeza lineal sobre los embeddings, con un rendimiento de 38,8 micro mAP.
- Monitoreo costero o de cambios en entornos con pocos recursos: al ser un modelo de 4,83 M de parámetros y 1,55 GFLOPs, puede ejecutarse en CPU para precomputar embeddings de grandes colecciones de escenas.
- Detección de patrones de retrodispersión anómala como paso de preprocesado: codificar parches VV/VH y usar sus embeddings como entrada de un detector supervisado posterior.
- Extracción de características para benchmarking de teledetección: integrarse en el protocolo `geo-eval-harness` de torchgeo para comparar codificadores SAR en las particiones estándar.
- Clasificación de escenas SAR a gran escala en pipelines offline: el bajo coste en FLOPs permite procesar mosaicos completos de Sentinel-1 en lotes sin requerir GPU de alta gama.

## Benchmarks y rendimiento

Resultados del modelo con encoder congelado y sonda lineal, usando el protocolo y el código de `torchgeo geo-eval-harness` (ejecución en CPU):

| Dataset | OpenAerial-SAR-T | thor_tiny (7,61 M params) | Profesor SoftCon ViT-B/14 |
|---|---|---|---|
| EuroSAT-SAR (test accuracy) | 85,56 (IC 95 %: 84,59-86,41) | 82,26 | 91,11 |
| EuroSAT-SAR, partición espacial | 80,93 (IC 95 %: 79,83-81,95) | 76,87 | 87,09 |
| TreeSatAI (micro mAP) | 38,8 | 38,3 | 39,5 |

Notas de la model card: los valores de `thor_tiny` provienen del repositorio del harness en el commit `8eba26a`; estas filas son ejecuciones propias y no forman parte de la tabla clasificatoria oficial. `report.json` recoge una evaluación anterior con el mismo protocolo que dio 80,78 en la partición espacial. La ventaja frente a `thor_tiny` se reclama únicamente para estas dos particiones de un benchmark de 10 clases.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; por el tamaño de 4,83 M de parámetros y 1,55 GFLOPs a 224x224 cabe holgadamente en cualquier GPU de consumo (por debajo de 1 GB de VRAM para inferencia en fp32).
- GPU recomendadas: cualquier GPU moderna (RTX 3090, RTX 4090, A100, H100) y también ejecución en CPU; el harness se corrió en CPU según la model card.
- Cabe en GPU de consumo: sí, en práctica totalidad de GPUs consumer e incluso en CPU.
- Opciones de despliegue: carga manual con safetensors + `model.py` del repositorio; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (es un encoder de visión, no un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Tipo | EuroSAT-SAR (test) | EuroSAT-SAR (espacial) | TreeSatAI (micro mAP) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| OpenAerial-SAR-T | 4,83 M | ConvNeXt femto | 85,56 | 80,93 | 38,8 | CC BY 4.0 | Hugging Face |
| thor_tiny | 7,61 M | no disponible | 82,26 | 76,87 | 38,3 | no disponible | no disponible |
| SoftCon ViT-B/14 (profesor) | no disponible | ViT-B/14 | 91,11 | 87,09 | 39,5 | CC BY 4.0 | no disponible |

## Limitaciones y advertencias

- Entrenado solo con Sentinel-1 GRD a 10 m; otros sensores SAR, resoluciones o niveles de procesado no han sido probados.
- El embedding es global; no se ha evaluado predicción densa (segmentación, detección).
- La ventaja frente a `thor_tiny` se reclama únicamente en dos particiones de un benchmark de 10 clases (EuroSAT-SAR) y en TreeSatAI el rendimiento es aproximadamente equivalente.
- Las estadísticas de canal están en los pesos: no normalizar la entrada por cuenta propia ni introducir potencia lineal en lugar de dB.
- Licencia CC BY 4.0: permite uso comercial con atribución; hay que revisar `ATTRIBUTION.md` para créditos de SSL4EO-S12 v1.1, SoftCon y timm ConvNeXt.
- Al ser un encoder de imagen no tiene capacidades de razonamiento ni generación; los sesgos y riesgo de alucinación en el sentido habitual de los modelos de lenguaje no aplican, pero sí puede heredar sesgos de los datos geográficos de SSL4EO-S12.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yehuda-Rubin/OpenAerial-SAR-T
- Repositorio torchgeo geo-eval-harness: https://github.com/torchgeo/geo-eval-harness
- Dataset SSL4EO-S12 v1.1 (paper): https://arxiv.org/abs/2503.00168
- Referencia a SoftCon (Wang, Albrecht, Zhu, IEEE TGRS 2024): no disponible
- Referencia a EuroSAT (Helber et al., IEEE JSTARS 2019): no disponible
