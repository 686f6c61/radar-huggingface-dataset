# tysirai/RAD-DINO-NIH-CXR

## Resumen
RAD-DINO-NIH-CXR v3 es un modelo de clasificación multilabel de radiografías de tórax publicado por TysirAI sobre el encoder RAD-DINO de Microsoft. Clasifica cada imagen en los 14 hallazgos del conjunto NIH ChestX-ray14 mediante una cabeza lineal ajustada sobre características congeladas del encoder. No es un modelo nuevo de extremo a extremo: es una reconstrucción reproducible (categoría "rebuild") de un encoder médico preentrenado sin etiquetas con DINOv2 y de un cabezal de regresión logística por hallazgo.

La relevancia práctica está en que proporciona una interfaz simple (imagen de entrada, logits y probabilidades de salida) para prototipos de clasificación torácica, con una métrica publicada de AUROC medio de 0,809 en el split de test oficial de NIH ChestX-ray14. El encoder subyacente fue preentrenado con 882.775 radiografías de tórax procedentes de MIMIC-CXR, CheXpert, NIH ChestX-ray14, PadChest y BRAX.

El modelo se distribuye bajo licencia MIT para los pesos, pero el encoder original de Microsoft está declarado solo para fines de investigación, por lo que no es apto para uso clínico. El repositorio ocupa 0,3 GB y la librería de carga es propia de TysirAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de imágenes tipo ViT (RAD-DINO, preentrenado con DINOv2) con cabeza lineal de clasificación multilabel (una regresión logística por hallazgo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de imagen; etiquetas de hallazgos en inglés) |
| Licencia | MIT para los pesos; código Apache-2.0; datos de entrenamiento bajo NIH Clinical Center terms; encoder RAD-DINO solo para investigación |
| Formato de pesos | safetensors (model.safetensors original de RAD-DINO y head.safetensors con los tensores del cabezal) |

## Arquitectura y entrenamiento
El bloque encoder es RAD-DINO, un Vision Transformer entrenado con el objetivo auto-supervisado DINOv2 sobre 882.775 radiografías de tórax de MIMIC-CXR, CheXpert, NIH ChestX-ray14 (incluido su split de test oficial), PadChest y BRAX. Sobre ese encoder congelado se ajusta una cabeza de clasificación multilabel compuesta por una regresión logística de scikit-learn por cada uno de los 14 hallazgos de NIH ChestX-ray14, con estandarización de características plegada en el cabezal y regularización C = 0,0003. El entrenamiento del cabezal usa el split oficial train_val (86.524 imágenes) y el valor de C se selecciona por AUROC medio sobre el 10 % de los pacientes de ese split.

La versión v3 no es un reentrenamiento: elimina la copia local de los pesos del encoder y descarga en la primera carga el model.safetensors original de microsoft/rad-dino (mismo SHA-256), manteniendo en head.safetensors solo los tensores que no están en el archivo original. Requiere una versión de TysirAI posterior a la v0.1.6. El protocolo de evaluación es cxr/nih14@v1, con un AUROC medio de 0,809 (intervalo del 95 %: 0,805 a 0,813) en el test oficial.

## Capacidades
- Clasificación multilabel de 14 hallazgos torácicos de NIH ChestX-ray14 a partir de una radiografía de tórax en formato de imagen.
- Salida de logits (Tensor B x K) y probabilidades opcionales por clase (Tensor B x K).
- Procesamiento por lotes (dimensión B en la salida).
- Inferencia con el encoder congelado, por lo que el coste de cómputo se concentra en una pasada de encoder más una multiplicación lineal.
- Interfaz programática mediante el paquete tysirai (carga con hf://tysirai/RAD-DINO-NIH-CXR@v3).
- No dispone de generación de texto, tool calling, agentes, capacidades multimodales adicionales ni modo de razonamiento.

## Casos de uso
- Triaje experimental de estudios de tórax: exponer un lote de radiografías al modelo y ordenar los estudios por probabilidad de hallazgos como derrame pleural o cardiomegalia para priorizar revisión en un flujo de investigación.
- Etiquetado asistido de conjuntos internos: usar las probabilidades de las 14 etiquetas como preanotación y revisión humana posterior en un pipeline de curación de datos.
- Prototipado de sistemas de cribado académico: integrar el modelo en notebooks o scripts de investigación que comparan estrategias de clasificación sobre NIH ChestX-ray14 con una línea base reproducible de AUROC 0,809.
- Evaluación de encoders médicos: emplear el cabezal congelado como sonda lineal para medir la calidad de representaciones RAD-DINO en nuevos conjuntos, sustituyendo el cabezal por un clasificador propio.
- Extracción de características para búsqueda de casos similares: ejecutar el encoder sobre una base de imágenes y usar los embeddings resultantes para recuperar estudios parecidos en un sistema de análisis retrospectivo.
- Validación de pipelines de despliegue: servir el modelo con la librería tysirai sobre una GPU de gama media para medir latencia y throughput por imagen antes de decidir si se escala a un servicio interno.
- Docencia y reproducción científica: replicar los resultados del artículo de Perez-Garcia et al. (Nature Machine Intelligence, 2025) sobre datos públicos y contrastar la reproducibilidad de las métricas publicadas.

## Benchmarks y rendimiento

| Conjunto / protocolo | Metrica | Valor | Intervalo 95 % |
|---|---|---|---|
| NIH ChestX-ray14 test oficial (cxr/nih14@v1) | AUROC medio de los 14 hallazgos | 0,809 | 0,805 a 0,813 |

No se han publicado resultados desglosados por hallazgo ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma desglosada; el repo ocupa 0,3 GB, por lo que el peso de los pesos del encoder y del cabezal es reducido y cabe con holgura en tarjetas de consumo de 8 GB.
- GPU recomendadas: no especificadas por el autor; por tamaño de artefacto, cualquier GPU con al menos 8 GB es suficiente para inferencia por lotes moderados, incluyendo RTX 3060, RTX 3080, RTX 4070, RTX 4090, A100 y H100.
- Compatibilidad con GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más, dado el tamaño del repositorio (0,3 GB).
- Opciones de despliegue: librería tysirai (versión posterior a v0.1.6) con carga desde Hugging Face; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI porque es un encoder de imagen.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Requiere descarga en la primera carga del model.safetensors desde microsoft/rad-dino en Hugging Face, más head.safetensors del propio repositorio.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | AUROC medio (NIH14) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/RAD-DINO-NIH-CXR v3 | Clasificador multilabel sobre RAD-DINO congelado | Imagen de radiografía de tórax | 0,809 | MIT (pesos), encoder solo investigación | Hugging Face |
| microsoft/rad-dino | Encoder auto-supervisado sin cabezal | Imagen de radiografía de tórax | no disponible | Research only | Hugging Face |
| Otros clasificadores NIH14 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Contaminación del test: el encoder se preentrenó sobre las 112.120 imágenes de NIH ChestX-ray14, incluido el split de test oficial, por lo que el AUROC de 0,809 no equivale al de un modelo que nunca vio esas imágenes.
- No apto para uso clínico: la model card indica explícitamente que RAD-DINO se comparte solo para fines de investigación.
- Licencia del encoder restringida a investigación aunque los pesos del cabezal sean MIT; la licencia de los datos de entrenamiento es NIH Clinical Center terms.
- Modelo limitado a las 14 etiquetas de NIH ChestX-ray14; no cubre otros hallazgos ni otras modalidades.
- Sesgos desconocidos: no se documentan análisis de sesgo por subgrupo demográfico ni por origen del estudio.
- Riesgo de alucinación y falsos positivos en clasificación: las probabilidades deben interpretarse con umbrales validados externamente; no se ofrecen umbrales recomendados.
- Idiomas: no se reporta información; las etiquetas están en inglés.
- Dependencia de la librería tysirai: la versión v3 necesita una release posterior a v0.1.6; versiones antiguas solo cargan v2.
- Requiere conexión a Hugging Face en la primera carga para descargar model.safetensors desde microsoft/rad-dino.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/tysirai/RAD-DINO-NIH-CXR
- Encoder original: https://huggingface.co/microsoft/rad-dino
- Pesos originales: https://huggingface.co/microsoft/rad-dino/resolve/110cbc18d5133582e320b43d53bf5c44e410c936/model.safetensors
- Articulo: Perez-Garcia et al., Exploring scalable medical image encoders beyond text supervision, Nature Machine Intelligence, 2025, doi:10.1038/s42256-024-00965-w (https://doi.org/10.1038/s42256-024-00965-w)
- Dataset de clasificacion: https://huggingface.co/datasets/tysirai/NIH-ChestXray14-Cls
