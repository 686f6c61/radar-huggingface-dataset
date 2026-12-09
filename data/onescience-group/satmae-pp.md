# OneScience-Group/SatMAE-PP

## Resumen

SatMAE++ es un modelo de aprendizaje de representaciones por autoencoder enmascarado (masked autoencoder, MAE) diseñado específicamente para imágenes satelitales ópticas y multiespectrales. Lo propone un equipo de la Universidad Mohamed bin Zayed de Inteligencia Artificial (Abu Dabi), formado por Mubashir Noman, Muzammal Naseer, Hisham Cholakkal, Rao Muhammad Anwar, Salman Khan y Fahad Shahbaz Khan, y se publica con licencia Apache 2.0 en Hugging Face bajo la organización OneScience-Group.

El modelo resuelve un problema concreto del preentrenamiento en teledetección: los MAE convencionales reconstruyen parches a una única escala espacial y tratan las bandas espectrales como canales homogéneos, lo que desaprovecha la estructura multiescala y multiespectral del dato satelital. SatMAE++ introduce un decodificador convolucional multiescala que reconstruye objetivos nativos a escalas 1x, 2x y 4x, y agrupa las bandas Sentinel en grupos espectrales para que el encoder distinga información visible de información multiespectral.

La relevancia actual reside en que ofrece un backbone preentrenado (ViT-L) reutilizable para clasificación de escenas, clasificación multietiqueta de cobertura del suelo y otras tareas de teledetección, con pesos entrenados sobre FMoW-RGB y FMoW-Sentinel. El repositorio incluye pipeline completo de entrenamiento, inferencia y evaluación, con soporte para GPU y aceleradores DCU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Masked autoencoder (MAE) con encoder ViT y decodificador convolucional multiescala |
| Parametros totales | no disponible (configuración de referencia ViT-L; cifra exacta no publicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada RGB 224/16 y Sentinel 96/8 según configuración del paper) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones para este modelo) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`result/checkpoints/satmae_pp.pt`); pesos preentrenados en carpeta `weight/` pendientes de subida |

## Arquitectura y entrenamiento

SatMAE++ es un autoencoder enmascarado con dos componentes diferenciados. El encoder es un transformer de visión (ViT-L en la configuración del paper) que procesa únicamente los tokens visibles, es decir, aplica enmascaramiento y solo codifica los parches no ocultos. El decodificador es convolucional y multiescala: en lugar de reconstruir una única imagen objetivo, reconstruye objetivos nativos a varias resoluciones (1x, 2x y, en el caso Sentinel, también 4x). La función de pérdida combina MSE y L1 tanto para los parches enmascarados como para la reconstrucción multiescala.

El preentrenamiento se realiza sobre FMoW-RGB y FMoW-Sentinel. Para RGB se usa entrada de 224 píxeles con parches de 16 y 800 épocas. Para Sentinel se usa entrada de 96 píxeles con parches de 8, 50 épocas y una entrada de 10 canales organizada en tres grupos espectrales tras eliminar las bandas B1, B9 y B10. La innovación principal es el tratamiento agrupado de bandas: en lugar de mezclar todas las bandas en un único espacio de canales, se codifican por grupos espectrales, lo que permite al modelo aprender representaciones específicas de cada rango. Los objetivos de alta resolución son nativos y están registrados con la escena de entrada, no interpolados artificialmente.

## Capacidades

- Aprendizaje de representaciones (representation learning) sobre imágenes satelitales ópticas RGB y multiespectrales Sentinel.
- Reconstrucción multiescala de imágenes: genera objetivos a 1x, 2x y 4x de la resolución de entrada.
- Extracción de features transferibles para clasificación de escenas de teledetección (EuroSAT, UCMerced, RESISC-45).
- Clasificación multietiqueta de cobertura del suelo tras fine-tuning (por ejemplo, BigEarthNet).
- Manejo de entradas multiespectrales de 10 canales con agrupación espectral configurable.
- Entrenamiento distribuido multi-GPU mediante `torchrun` y DDP.
- Ejecución en GPU y en aceleradores DCU (requiere DTK 25.04.2 o superior).
- Flujo de validación rápida con datos sintéticos para verificar conectividad y pipeline.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales de lenguaje: es un modelo puramente visual.

## Casos de uso

- Preentrenamiento de backbones para teledetección: se parte de los pesos de SatMAE++ sobre FMoW-RGB o FMoW-Sentinel y se hace fine-tuning sobre el dataset objetivo, aprovechando que el encoder ya ha aprendido representaciones de escenas satelitales a múltiples escalas.
- Clasificación de escenas de uso del suelo: fine-tuning sobre EuroSAT, UCMerced o RESISC-45 para etiquetar imágenes satelitales en categorías como zona residencial, industrial, agrícola o masa de agua; el modelo es adecuado porque sus features se han entrenado con objetivos multiescala que capturan tanto textura fina como estructura global.
- Clasificación multietiqueta de cobertura del suelo: fine-tuning sobre BigEarthNet con entrada Sentinel de 10 canales para identificar simultáneamente varios tipos de cobertura en una misma región; la agrupación espectral permite separar información de visible, infrarrojo cercano y SWIR.
- Detección de cambios y monitorización ambiental: usar las representaciones del encoder como base para comparar escenas temporales de la misma zona, aprovechando la reconstrucción multiescala para alinear detalles finos entre fechas.
- Superresolución y reconstrucción de imágenes satelitales: el decodificador convolucional multiescala está diseñado explícitamente para reconstruir objetivos 2x y 4x, por lo que puede adaptarse a tareas de mejora de resolución con datos nativos registrados.
- Validación rápida de pipelines en entornos de investigación: el script `fake_data.py` genera datos sintéticos que permiten completar el ciclo de entrenamiento, inferencia, evaluación y visualización sin disponer del dataset real, útil para verificar instalaciones en clústeres GPU o DCU.
- Extracción de embeddings para búsqueda y recuperación de imágenes: congelar el encoder y generar vectores de representación para indexar catálogos de imágenes satelitales y recuperar escenas similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con encoder ViT-L y entrada 224/16 se requiere previsiblemente una GPU con al menos 16-24 GB para lotes pequeños en precisión FP32, y menos en FP16/BF16. Cifra exacta no publicada.
- GPU recomendadas: el repositorio recomienda GPU o DCU. Para entrenamiento con la configuración del paper (ViT-L, 800 épocas en RGB) se necesita un entorno multi-GPU; se documenta `torchrun --nproc_per_node=8`.
- Cabe en GPU de consumo: no confirmado; la validación de conectividad puede hacerse en CPU con configuración pequeña. Para ViT-L completo en entrenamiento no es viable en GPU de consumo de gama media.
- Aceleradores DCU: soportados con DTK 25.04.2 o superior.
- Opciones de despliegue: el repositorio usa scripts propios (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`) dentro del paquete `onescience[earth-gpu]` o `onescience[earth-dcu]`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SatMAE++ | ViT-L (cifra exacta no disponible) | RGB 224/16; Sentinel 96/8 | MAE multiescala para teledetección | Apache 2.0 | Hugging Face (OneScience-Group) |
| SatMAE (original) | ViT-L | Parches de imagen satelital | MAE para teledetección | no disponible en la informacion | no disponible en la informacion |
| Scale-MAE | no disponible | Multi-escala | MAE con reconstrucción multiescala | no disponible en la informacion | no disponible en la informacion |
| Prithvi (IBM/NASA) | ViT (varios tamanos) | HLS Sentinel-2 | Foundation model geoespacial | no disponible en la informacion | no disponible en la informacion |

La comparación cuantitativa con estas alternativas no está disponible en la información proporcionada; los modelos citados se incluyen como referencia de categoría.

## Limitaciones y advertencias

- Modelo puramente visual: no procesa texto ni soporta instrucciones en lenguaje natural, tool calling ni razonamiento multi-paso.
- Pesos preentrenados pendientes de publicación: la model card indica que los archivos de la carpeta `weight/` se subirán próximamente, por lo que la reproducibilidad inmediata de resultados no está garantizada.
- Los benchmarks de clasificación sobre EuroSAT, UCMerced, RESISC-45 y BigEarthNet requieren fine-tuning; no se publican métricas de rendimiento en la información disponible.
- La configuración por defecto del repositorio es un protocolo rápido con datos sintéticos; no equivale a la configuración del paper (ViT-L, 800 épocas RGB, 50 épocas Sentinel).
- Dependencia de datos nativos de alta resolución registrados con la escena: sustituir los objetivos 2x/4x por interpolación de la imagen de baja resolución invalida el objetivo de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias de los datasets de preentrenamiento (FMoW) y de los datasets de fine-tuning.
- Riesgo de sesgo geográfico y temporal heredado de FMoW: la distribución de escenas del dataset condiciona las representaciones aprendidas.
- No se documentan sesgos específicos ni tasas de alucinación (concepto no aplicable a un modelo de reconstrucción, pero sí el riesgo de reconstrucciones plausibles no fieles en zonas enmascaradas).
- El soporte de idiomas se limita a la etiqueta `en` del repositorio; no hay procesamiento lingüístico real.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/SatMAE-PP
- Paper: https://arxiv.org/abs/2403.05419
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
