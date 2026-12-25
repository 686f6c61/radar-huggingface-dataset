# srivarsank/oralguard-efficientnet-v2-s

## Resumen
OralGuard EfficientNetV2-S es un clasificador de imagenes ONNX para fotografias clinicas de la cavidad oral, desarrollado por srivarsank. La tarea es binaria: distinguir `NON CANCER` (mucosa sana y lesiones OPMD no malignas) de `CANCER` (carcinoma oral de celulas escamosas). El modelo se exporta desde PyTorch a ONNX opset 17 con una arquitectura EfficientNetV2-S de 380x380, seleccionada frente a EfficientNet-B4 por una mejora de +0.0208 en AUROC de validacion. El repositorio ocupa 0,1 GB y contiene pesos ONNX, metricas y sumas SHA-256.

Es relevante como ejemplo de modelo de vision medica orientado a investigacion y benchmarking, con evaluacion sobre un conjunto de test aislado de fugas y calibracion de temperatura integrada. No es un dispositivo medico y el autor prohibe explicitamente su uso en diagnostico clinico o triaje de pacientes. No se dispone de informacion sobre parametros, cuantizacion o idiomas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2-S (imagen, 380x380) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada fija 380x380) |
| Tipos de cuantizacion | no disponible (exportacion ONNX en float32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), fichero oralguard_efficientnet_v2_s.onnx de 79,84 MB |

## Arquitectura y entrenamiento
El modelo es un EfficientNetV2-S de clasificacion de imagenes exportado a ONNX. La entrada es un tensor `float32` de forma `[batch, 3, 380, 380]` en NCHW; el preprocesado contractual incluye conversion a RGB, redimensionado a 380x380, CLAHE sobre el canal L de CIE LAB (clip_limit 2.0, tile_grid_size 8x8) y normalizacion ImageNet. Las salidas son `logits` de forma `[batch, 2]` (indice 0 = NON CANCER, 1 = CANCER) con escalado de temperatura T = 1.0818 integrado en la exportacion, y un `feature_map` de forma `[batch, 1280, 12, 12]` pensado para superposiciones explicativas Eigen-CAM.

El entrenamiento se realizo en Google Colab Pro con NVIDIA L4 (23,66 GB de VRAM), PyTorch 2.14.1+cu130 y AMP en bfloat16. El conjunto de datos se compone de 2.319 imagenes unicas limpias a partir de 3.179 originales, tras eliminar 787 duplicados exactos SHA-256, 13 grupos con conflicto de etiqueta y 60 casi duplicados o rotaciones/volteos. Las fuentes son tres datasets publicos (1.283 imagenes de un dataset de enfermedades de la mucosa oral con licencia Apache-2.0, 953 de un dataset de cancer oral de Kaggle tambien Apache-2.0 y 83 de imagenes de labios y lengua de hospitales ENT de Ahmedabad). No se usaron imagenes sinteticas. La particion es train = 1.616, val = 353 y test = 350, construida con StratifiedGroupKFold sobre grupos de similitud visual.

## Capacidades
- Clasificacion binaria de fotografias clinicas de cavidad oral en `NON CANCER` o `CANCER`.
- Salida de logits calibrados con temperatura (T = 1.0818) y probabilidades derivadas.
- Extraccion de mapa de caracteristicas final (1280x12x12) para explicabilidad con Eigen-CAM.
- Inferencia en CPU con latencia media de 47,02 ms por imagen en el entorno medido.
- Paridad con PyTorch: diferencia maxima absoluta de 3,16e-06 en logits y 100% de coincidencia de argmax en 16 imagenes de test.
- No dispone de tool calling, capacidades de agente, generacion de texto, vision general ni soporte multilingue: es exclusivamente un clasificador de imagen.

## Casos de uso
- Benchmarking de investigacion en clasificacion de cancer oral: el modelo sirve como linea base reproducible con AUROC de 0,9458 y PR-AUC de 0,9051 sobre un test aislado de fugas, util para comparar arquitecturas y tecnicas de calibracion.
- Educacion y docencia en procesamiento de imagenes medicas: el `feature_map` de 1280x12x12 permite generar mapas Eigen-CAM para ilustrar en que regiones se fija un clasificador convolucional.
- Prototipado de pipelines de preprocesado: el contrato de entrada (RGB, 380x380, CLAHE en LAB L, normalizacion ImageNet) puede usarse como referencia para evaluar el impacto del preprocesado en tareas de clasificacion oral.
- Investigacion sobre calibracion: los logits con temperature scaling integrado y metricas ECE (0,0491) y Brier (0,0907) permiten estudiar tecnicas de calibracion en modelos medicos.
- Validacion de exportacion ONNX: la paridad documentada y las sumas SHA-256 facilitan pruebas de integracion en servicios de inferencia ONNX Runtime.
- Analisis de sesgo y calidad de datos: el modelo documenta deduplicacion por SHA-256 y phash, y puede emplearse para estudiar el efecto de la calidad de imagen (iluminacion, balance de blancos, desenfoque) en el rendimiento.
- No debe usarse en diagnostico clinico, triaje de pacientes ni como dispositivo medico, segun la advertencia del autor.

## Benchmarks y rendimiento
Evaluacion sobre conjunto de test retenido (n = 350; 125 cancer, 225 no cancer), con dos umbrales: calibrado a 0,50 y Youden a 0,4927.

| Metrica | Calibrado @ 0,50 | Calibrado @ Youden (0,4927) |
|---|---:|---:|
| AUROC | 0,9458 (IC 95%: 0,9195-0,9677) | 0,9458 |
| PR-AUC | 0,9051 | 0,9051 |
| Accuracy | 0,8743 | 0,8771 |
| Sensibilidad | 0,7840 | 0,7920 |
| Especificidad | 0,9244 | 0,9244 |
| Precision | 0,8522 | 0,8534 |
| Macro F1 | 0,8605 | 0,8639 |
| Cancer F1 | 0,8167 | 0,8216 |
| ECE (15 bins) | 0,0491 | 0,0491 |
| Brier Score | 0,0907 | 0,0907 |
| Matriz de confusion (TN/FP/FN/TP) | 208/17/27/98 | 208/17/26/99 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible; solo se indica que EfficientNetV2-S supero a EfficientNet-B4 en AUROC de validacion en +0,0208.

## Requisitos de hardware
- Inferencia en CPU: latencia media de 47,02 ms (p50 46,87 ms, p95 48,94 ms) segun la medicion del autor.
- VRAM estimada para GPU: no disponible en la informacion proporcionada. El peso ONNX ocupa 79,84 MB, por lo que es compatible con GPU de consumo, aunque no se especifica uso de memoria.
- GPU de entrenamiento empleada: NVIDIA L4 con 23,66 GB de VRAM.
- Opciones de despliegue: ONNX Runtime, dado que el unico artefacto de pesos es ONNX opset 17; no se documentan soporte para vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de lenguaje.
- Throughput en GPU: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OralGuard EfficientNetV2-S | EfficientNetV2-S | 380x380 | n = 350, AUROC 0,9458 | Apache-2.0 | ONNX en Hugging Face |
| EfficientNet-B4 (comparador citado en la model card) | EfficientNet-B4 | no disponible | inferior en AUROC de validacion en 0,0208 | no disponible | no disponible en esta informacion |
| Otros clasificadores de cancer oral | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparaciones con otros modelos de clasificacion de cancer oral en la informacion proporcionada.

## Limitaciones y advertencias
- No es un dispositivo medico: no ha sido aprobado por CDSCO, FDA ni CE; el uso permitido es solo investigacion y benchmark educativo, y queda prohibido el diagnostico clinico o el triaje de pacientes.
- La clase `NON CANCER` agrupa mucosa sana y trastornos orales potencialmente malignos (OLK, OLP, OSF), que siguen requiriendo examen especializado aunque el modelo los clasifique como no cancer.
- Entrenado con datasets publicos retrospectivos y multisource; no existe validacion prospectiva multicentrica.
- La sensibilidad (0,7840 a umbral 0,50; 0,7920 a umbral Youden) es inferior a la especificidad (0,9244), lo que implica mas falsos negativos que falsos positivos.
- El rendimiento puede degradarse con variaciones de iluminacion, balance de blancos de telefono, desenfoque de movimiento y cambios de pigmentacion de la mucosa.
- Sesgos conocidos: no documentados de forma explicita en la informacion disponible; la procedencia de los datos (datasets publicos y hospitales ENT de Ahmedabad) puede introducir sesgo de poblacion y de dominio.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo relevante es la clasificacion erronea en imagenes fuera de la distribucion de entrenamiento.
- Restricciones de licencia: Apache-2.0, sin restricciones comerciales en la licencia, pero la clausula del autor prohibe el uso clinico.
- No se documentan optimizaciones de cuantizacion ni requisitos de CPU, y la latencia medida corresponde al entorno del autor.

## Enlaces
- Hugging Face: https://huggingface.co/srivarsank/oralguard-efficientnet-v2-s
- Dataset fuente: https://huggingface.co/datasets/HRruiH/Dataset-of-oral-mucosal-diseases
- Referencia Yu et al., BMC Oral Health 26, 169 (2026), DOI: 10.1186/s12903-025-07582-y
- Dataset Kaggle: https://www.kaggle.com/datasets/zaidpy/oral-cancer-dataset
- Dataset Kaggle: https://www.kaggle.com/datasets/shivam17299/oral-cancer-lips-and-tongue-images
