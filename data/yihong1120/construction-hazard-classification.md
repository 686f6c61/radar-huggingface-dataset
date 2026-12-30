# yihong1120/Construction-Hazard-Classification

## Resumen

Construction Hazard Classification es un modelo de clasificación de imágenes basado en YOLO26 Classify, desarrollado por yihong1120 con la colaboración del socio industrial CHANG-DAR. Su tarea concreta es asignar una de 31 etiquetas a un recorte (crop) extraído de escenas de construcción o tráfico rodado, cubriendo personas, equipos de protección individual, maquinaria, vehículos e infraestructura viaria. No detecta cajas delimitadoras: clasifica un crop ya recortado, por lo que normalmente se combina con un detector previo (por ejemplo, un modelo YOLO de detección) que localice los objetos.

La relevancia práctica reside en el binomio modelo más dataset: la releases incluye cinco checkpoints de PyTorch y diez motores de TensorRT con cuantización INT8 por post-entrenamiento (PTQ), evaluados sobre 8.574 crops de validación y entrenados sobre una partición original de 37.658 crops. El paquete está orientado a despliegues de inspección de seguridad laboral en obra: detección de uso de casco, mascarilla y chaleco, y clasificación de maquinaria y vehículos.

La ficha se limita a lo publicado en la model card y en el repositorio asociado; los datos no presentes se marcan como no disponibles. El idioma declarado del modelo es únicamente inglés y la licencia es AGPL-3.0, con implicaciones importantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 Classify (clasificación de imágenes, librería Ultralytics) |
| Parametros totales | No disponible (variantes n y s entre las variantes reportadas; conteo exacto no publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada 224 × 224 px) |
| Tipos de cuantizacion | FP32 (PyTorch), INT8 PTQ (TensorRT), parcial PTQ (TensorRT) |
| Idiomas soportados | Inglés (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch checkpoints (.pt) y motores TensorRT |

Datos adicionales del repositorio: tamaño del repo 0,3 GB, biblioteca `ultralytics`, pipeline `image-classification`, 31 clases, 8.574 crops de validación y 37.658 crops en la partición original de entrenamiento. DOI del modelo: 10.57967/hf/12876.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de clasificación de la familia YOLO26 de Ultralytics, entrenada con la librería `ultralytics`. Se dispone de checkpoints para al menos las variantes YOLO26n y YOLO26s (la model card reporta resultados para ambas en la tabla de validación; el resto de variantes no se detalla en el extracto). Cada checkpoint se entrenó de forma independiente con 100 épocas base sobre un directorio de entrenamiento aumentado. La entrada de inferencia es 224 × 224 píxeles en las configuraciones evaluadas.

El dataset es personalizado (CHD Classify, publicado en GitHub) y se estructura en 31 clases; no se describe en la información disponible la composición interna del dataset ni si hubo fases de RLHF/DPO (no aplicable a un clasificador de visión). La selección de checkpoint se guió por validación sobre 8.574 crops y el autor advierte explícitamente de que no existe un split de test independiente. La cuantización se realizó con post-training quantization (PTQ) en TensorRT, con dos variantes evaluadas (INT8 completo y parcial).

## Capacidades

- Clasificación multiclase de crops en 31 etiquetas agrupadas en cinco bloques: personas y EPI (helmet, mask, no_helmet, no_mask, no_safety_vest, person, safety_cone, safety_vest), maquinaria (aerial_work_platform, asphalt_paver, bulldozer, crane, excavator, forklift, loader, piling_rig, road_roller), camiones y bomberos (box_truck, concrete_mixer_truck, concrete_pump_truck, dump_truck, fire_truck, flatbed_truck, semi_trailer), otros vehículos (bicycle, bus, car, motorcycle, pickup_truck, van) e infraestructura (utility_pole).
- Clasificación a nivel de imagen (Top-1), sin predicción de cajas delimitadoras.
- Inferencia en PyTorch (FP32) y en TensorRT (INT8 PTQ y parcial PTQ).
- No soporta tool calling, function calling ni agentes: no es un modelo de lenguaje.
- No se declaran capacidades multilingües; el único idioma declarado es inglés y las etiquetas están en inglés.

## Casos de uso

- Inspección de uso de casco en obra: el modelo clasifica crops de cabezas como `helmet` o `no_helmet`, de modo que un detector previo localiza personas y el clasificador determina si llevan protección; el aviso del autor de que la ausencia de `helmet` no implica por sí sola `no_helmet` obliga a emparejar ambos modelos por etiqueta.
- Control de EPI en accesos: clasificación de crops de torso y cara en `safety_vest`, `no_safety_vest`, `mask`, `no_mask`, útil en cámaras de entrada a la zona de obra.
- Inventario de maquinaria en obra: clasificación de crops de vehículos y máquinas pesadas (excavator, bulldozer, crane, loader, road_roller, forklift) para seguimiento logístico o control de presencia de equipos.
- Gestión de tráfico rodado en vías en obras: clasificación de crops de vehículos (car, bus, van, pickup_truck, semi_trailer, box_truck) para conteo o categorización en proyectos de señalización y seguridad vial.
- Seguridad perimetral en escenas de obra: clasificación de `person` y vehículos para detectar intrusión en zonas de riesgo según el plan de obra.
- Despliegue en borde (edge) con TensorRT INT8: los motores cuantizados permiten llevar la clasificación a dispositivos con restricciones de cómputo en cámaras y pasarelas, con pérdida de precisión reportada de décimas de punto porcentual.
- Anotación asistida y control de calidad de datasets de seguridad: uso del clasificador para pre-etiquetar crops de un dataset propio antes de revisión humana.

## Benchmarks y rendimiento

Precisión Top-1 (%) a 224 × 224 sobre 8.574 crops de validación de CHD Classify, en 31 clases. Cada fila corresponde a un checkpoint entrenado por separado. FP32 en PyTorch; las variantes PTQ en TensorRT. La información proporcionada solo incluye los dos primeros modelos completos (n y s); el resto de filas de la tabla está truncado.

| Modelo | Entrada | Epocas base | FP32 | INT8 PTQ | Partial PTQ |
|---|---:|---:|---:|---:|---:|
| YOLO26n | 224 | 100 | 82,34 | 81,97 | 82,16 |
| YOLO26s | 224 | 100 | 83,22 | 83,51 | no disponible |

Observaciones: en YOLO26n la cuantización INT8 reduce la precisión en 0,37 puntos frente a FP32, mientras que la cuantización parcial queda en 82,16; en YOLO26s el INT8 PTQ (83,51) supera ligeramente el FP32 (83,22). No hay split de test independiente, por lo que estos números son de validación y pueden estar sesgados por la selección de checkpoint. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, por tratarse de un modelo de visión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Por las variantes YOLO26n y YOLO26s de clasificación a 224 × 224, el consumo es muy reducido y cabe en GPUs de gama baja, pero no se publica cifra de VRAM.
- GPUs recomendadas: no disponibles. Un despliegue en borde con TensorRT INT8 es viable en hardware modesto; el autor no indica modelos concretos.
- Cabida en GPU de consumo: el tamaño del repo (0,3 GB) incluye cinco checkpoints PyTorch y diez motores TensorRT, no un solo checkpoint; con toda probabilidad cabe en GPUs de consumo, aunque no se confirma en la model card.
- Opciones de despliegue: PyTorch con la librería `ultralytics` y motores TensorRT precompilados (FP32/INT8). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a clasificación de visión).
- Latencia y throughput: no disponibles. La model card anuncia una sección "Selected downloads and timings" pero el extracto no contiene cifras.

## Comparativa con modelos similares

No se han publicado en la información disponible datos de modelos comparables de la misma tarea (clasificación de seguridad en obra) ni cifras de referencia frente a alternativas como CLIP, EfficientNet o ResNet entrenadas con datasets propios. La comparativa no está disponible.

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Construction Hazard Classification (YOLO26n/s) | no disponible | 224 × 224 px | Top-1 82,34 / 83,22 (FP32, validación) | AGPL-3.0 | Hugging Face + repositorio GitHub |
| Alternativas de clasificación de seguridad en obra | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso comercial o despliegue en red obliga a cumplir las obligaciones de copyleft de AGPL; conviene revisar esta restricción con el departamento legal antes de producción.
- Sin split de test independiente: las métricas proceden de validación y la selección de checkpoint se guió por esa misma validación, lo que introduce un sesgo optimista.
- Riesgo de alucinación y falsos negativos: el autor advierte de que la ausencia de predicción de `helmet` no equivale a `no_helmet`; el modelo clasifica un único crop, no una escena, y no debe usarse como sistema de seguridad autónomo.
- Desajuste de índices entre modelos: los IDs de clasificación siguen orden alfabético de carpetas y difieren de los IDs de detección; al combinar este clasificador con un detector hay que emparejar por etiqueta, no por ID.
- Contexto visual limitado: el crop de entrada es el centro de la imagen y se usa a 224 × 224, por lo que objetos parciales o de gran tamaño pueden clasificarse mal; el propio modelo documenta que `person` incluye personas parcialmente visibles o transeúntes.
- Idioma: solo inglés; etiquetas y documentación en inglés, sin soporte multiidioma declarado.
- Sesgos: no se publica análisis de sesgos ni de variabilidad por condiciones de iluminación, ángulos u obras.
- Datos no disponibles: no se publican cifras de latencia, throughput, VRAM ni composición detallada del conjunto de entrenamiento; las 100 épocas base no implican convergencia garantizada en todos los dominios.

## Enlaces

- Hugging Face: https://huggingface.co/yihong1120/Construction-Hazard-Classification
- DOI del modelo: https://doi.org/10.57967/hf/12876
- Dataset CHD Classify (GitHub): https://github.com/yihong1120/CHD-Classify-Dataset
- Código fuente (GitHub): https://github.com/yihong1120/Construction-Hazard-Detection
- Descarga del dataset (OneDrive): https://1drv.ms/u/c/fe8347250d266d29/IQBhF-LTyKpLTZLfaRiCAx79AbXC_SSnKI6Qzs3AUbaR2Xk?e=tRtaAX
- Socio industrial: https://www.changdar.com.tw/
