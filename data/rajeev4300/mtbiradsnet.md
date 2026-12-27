# rajeev4300/mtbiradsnet

## Resumen
MTBIRADSNet es un modelo de aprendizaje multitarea para mamografía desarrollado por Rajeev Ranjan Yadav (bajo la dirección de Anil Kumar Soni, Universidad Guru Ghasidas Vishwavidyalaya, Bilaspur). A partir de una imagen de mamografía, el modelo realiza simultáneamente dos tareas: clasifica la imagen para detectar hallazgos sospechosos (BI-RADS 4 o superior) y segmenta la región de la lesión. No genera texto ni razona: es un modelo de imagen especializado.

La arquitectura combina una U-Net con backbone EfficientNet-B4 y un transformer de cuatro capas, con un mecanismo que incorpora la densidad mamaria ACR (categorías 1 a 4) como entrada para modular las características de la imagen. El modelo tiene 32,1 millones de parámetros y procesa entradas de 512 x 512 píxeles en tres canales (imagen con recorte por percentiles, CLAHE y realce de bordes).

Es relevante ahora porque propone un enfoque ligero y multimodal de fusión de metadatos clínicos (densidad, proyección CC/MLO) en una sola red multitarea, con pesos publicados en Hugging Face. No obstante, sus resultados caen cerca del azar en datos de otra fuente (AUC 0,576 en CBIS-DDSM sin ajuste fino), por lo que debe considerarse una contribución de investigación y no una herramienta clínica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net con backbone EfficientNet-B4 más transformer de 4 capas (híbrida CNN-transformer multitarea) |
| Parámetros totales | 32.250.143 (32,1 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; entrada 512 x 512) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors en precisión original) |
| Idiomas soportados | Inglés (etiquetas y documentación; la tarea es visual) |
| Licencia | research-use-only ("other", enlace a LICENSE.md) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo empareja una U-Net construida sobre EfficientNet-B4 con un transformer de cuatro capas que actúa como módulo de atención sobre las representaciones visuales. La densidad mamaria ACR (1 a 4) se introduce como entrada y ajusta las características de la imagen mediante modulación condicional. La proyección (`CC` o `MLO`) también forma parte de la interfaz de inferencia. La entrada se normaliza en tres canales: imagen con recorte por percentiles, ecualización CLAHE y versión realzada.

El entrenamiento se realizó sobre mamografías de campo completo de INbreast (412 casos, 101 positivos según el cuaderno de entrenamiento), con división 80/20 estratificada por etiqueta. Se combinaron varias funciones de pérdida: Tversky, entropía cruzada binaria (BCE) y pérdida de contorno para la máscara; entropía cruzada con suavizado de etiquetas para la puntuación; y pérdidas auxiliares para densidad y descriptores. Se fijaron umbrales de 0,5391 para la puntuación y 0,80 para la máscara. No se informa de RLHF, DPO ni ajuste por retroalimentación humana.

## Capacidades
- Clasificación binaria de hallazgos sospechosos (BI-RADS 4 o superior) sobre mamografía, devolviendo una probabilidad entre 0 y 1 (no calibrada).
- Segmentación de lesión mediante máscara booleana de 512 x 512 píxeles.
- Condicionamiento por densidad mamaria ACR (1 a 4) como entrada explícita.
- Soporte de dos proyecciones mamográficas: `CC` y `MLO`.
- Carga de imágenes DICOM, PNG y JPEG con preprocesamiento integrado (`load_image`).
- Salidas auxiliares de densidad y descriptores, aunque el autor advierte de que no deben usarse.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, agentes ni capacidades multilingües.

## Casos de uso
- Apoyo a la lectura de mamografías en investigación: el modelo marca la región de la lesión y aporta una puntuación de riesgo, útil para priorizar casos en estudios retrospectivos con INbreast o con datos similares.
- Validación metodológica de arquitecturas híbridas CNN-transformer: sirve como línea base reproducible (pesos safetensors y código en GitHub) para comparar con otras U-Net o modelos con atención.
- Estudio de fusión de metadatos clínicos: permite experimentar con la incorporación de la densidad mamaria como condicionante de las características visuales.
- Pipelines de segmentación en investigación radiológica: la máscara 512 x 512 puede integrarse en flujos de cuantificación de área lesional en conjuntos de datos de estudio.
- Docencia sobre evaluación crítica de métricas: el modelo y su documentación ilustran problemas como la selección de umbrales en el conjunto de test o el uso de Dice con predicciones vacías.
- Prototipado en entornos de bajo consumo: con 32,1 M de parámetros, el modelo puede ejecutarse en GPU de consumo para prototipos de inferencia académica, siempre fuera de uso clínico.

## Benchmarks y rendimiento

| Ajuste | AUC-ROC | Sensibilidad | Especificidad | Dice |
|---|---|---|---|---|
| INbreast, 83 imágenes de desarrollo | 0,9040 | 0,9500 | 0,7619 | 0,3628 |
| INbreast, validación cruzada 5 pliegues (media ± DE) | 0,8234 ± 0,0338 | 0,7614 ± 0,1258 | 0,6429 ± 0,1570 | 0,2007 ± 0,0431 |
| CBIS-DDSM, 704 imágenes, sin ajuste fino | 0,5760 | 0,5109 | 0,6449 | 0,0507 |
| CBIS-DDSM, 704 imágenes, tras ajuste fino | 0,7449 | 0,7029 | 0,6542 | 0,3674 |

Las filas 1 y 2 corresponden al checkpoint publicado; las filas 3 y 4 son de checkpoints separados no liberados. El autor señala que 0,9040 es una cifra optimista porque las 83 imágenes se usaron para seleccionar el checkpoint y los umbrales, y porque la partición se hizo por imagen y no por paciente. En datos de otra procedencia (CBIS-DDSM sin ajuste fino), el AUC es de 0,576, cercano al azar.

## Requisitos de hardware
- No se dispone de estimaciones oficiales de VRAM en la model card; con 32,1 M de parámetros en FP32, el peso ocupa aproximadamente 129 MB, y la memoria total dependerá del tamaño de lote y del tamaño de entrada (512 x 512).
- GPU recomendadas: no disponibles en la información publicada; por tamaño, el modelo es apto para GPU de consumo (por ejemplo, RTX 3090 o RTX 4090) y para GPU de centro de datos (A100, H100) sin necesidad de particionado por parámetros.
- Cabe en GPU de consumo; modelos de 8 GB de VRAM o superiores deberían ser suficientes para inferencia individual, aunque no se confirma en la documentación.
- Opciones de despliegue: inferencia directa con PyTorch mediante el paquete `mtbiradsnet` (clases `MTBIRADSNet`, `load_image`, `predict`); existe una demo en Hugging Face Spaces. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de imagen segmentación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MTBIRADSNet | 32,1 M | Imagen 512 x 512 | AUC 0,9040 en INbreast (optimista); 0,576 en CBIS-DDSM sin ajuste | research-use-only | Pesos en Hugging Face, código en GitHub, demo en Spaces |
| U-Net con EfficientNet-B4 estándar | No disponible | No disponible | No disponible | No disponible | No disponible |
| Transformer de visión médico (por ejemplo, Swin-based) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de resultados de modelos comparables de la misma categoría. Las alternativas genéricas de segmentación médica no se han evaluado aquí.

## Limitaciones y advertencias
- Uso exclusivamente de investigación: el modelo no es un dispositivo médico y no debe usarse para diagnóstico, cribado ni decisiones de tratamiento.
- Las 83 imágenes de INbreast usadas para reportar el AUC también se emplearon para seleccionar el checkpoint y los dos umbrales; no constituyen un conjunto de test independiente.
- La partición de INbreast se hizo por imagen y no por paciente, por lo que imágenes de un mismo paciente pueden aparecer en entrenamiento y desarrollo e inflar las métricas.
- La validación cruzada seleccionó cada checkpoint en el pliegue que reporta.
- Los umbrales para CBIS-DDSM se eligieron sobre sus imágenes de test; solo el AUC es independiente del umbral.
- El Dice medio cuenta como 1,0 una predicción vacía en imágenes sin lesión, lo que incrementa la métrica.
- Los positivos de INbreast son BI-RADS 4 o superior, no resultados de biopsia.
- INbreast es pequeño: según el cuaderno de entrenamiento se usaron 412 casos, 101 positivos.
- Las salidas auxiliares de densidad y descriptores no deben usarse: la precisión de densidad fue de 0,31 en las imágenes de desarrollo y los descriptores no se evaluaron.
- Sobre datos de otra fuente el rendimiento cae cerca del azar (AUC 0,576 en CBIS-DDSM sin ajuste fino), lo que desaconseja su uso fuera del dominio de entrenamiento sin validación.
- La probabilidad devuelta no está calibrada.
- La licencia `research-use-only` restringe el uso comercial; cualquier uso en producción queda fuera de sus términos.

## Enlaces
- Hugging Face: https://huggingface.co/rajeev4300/mtbiradsnet
- Repositorio de código: https://github.com/rajeev883/BI-RADS-Aware-Hybrid-Multi-Task-Network-for-Breast-Cancer-Detection-and-Segmentation
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/rajeev4300/mtbiradsnet-demo
- Conjunto de datos de entrenamiento citado: Moreira et al., "INbreast: toward a full-field digital mammographic database", Academic Radiology, 2012 (el dataset no se incluye y tiene sus propios términos).
- Cita del autor: Yadav, R. R., "BI-RADS-Aware Hybrid Multi-Task Network for Breast Cancer Detection and Segmentation", 2026 (bajo la dirección de Anil Kumar Soni, GGU Bilaspur).
