# PaingLinHtike/nutrify-models

## Resumen

Nutrify Models es un conjunto de artefactos de visión por computador publicados por PaingLinHtike para Nutrify, una aplicación de seguimiento nutricional que identifica alimentos a partir de fotografías o de la cámara en directo. El repositorio reúne cuatro pesos: un detector binario EfficientNetV2S (alimento / no alimento), un clasificador EfficientNetV2B0 de 100 clases de alimentos, un clasificador YOLO11s-cls exportado a ONNX para inferencia en tiempo real y el checkpoint original en PyTorch del que deriva el ONNX.

El problema que resuelve es doble: primero filtra imágenes que no son comida y después clasifica la imagen en una de 100 clases, para consultar calorías y nutrientes en una tabla construida a partir de los CSV de USDA FoodData Central. Es relevante porque demuestra un patrón de despliegue ligero y de código abierto: modelos pequeños (25 MB el clasificador Keras, 21 MB el ONNX), inferencia en CPU o GPU modesta y datos nutricionales reproducibles incluidos junto a los pesos.

No se trata de un modelo generativo ni de un LLM: los modelos son clasificadores de imagen, sin longitud de contexto ni capacidades de lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientNetV2S (detector binario), EfficientNetV2B0 (clasificador 100 clases), YOLO11s-cls (clasificador en tiempo real) |
| Parámetros totales | No disponible (no se indica el número de parámetros; se publican tamaños de fichero) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de clasificación de imagen) |
| Tipos de cuantización | No disponible; se distribuyen pesos en Keras (`.keras`), PyTorch (`.pt`) y ONNX (`.onnx`) |
| Idiomas soportados | No aplica (visión por computador); etiquetas de clase en inglés |
| Licencia | Mixta (`license: other`, `license_name: mixed`): YOLO11s-cls bajo AGPL-3.0, modelos Keras bajo Apache-2.0, datos USDA bajo CC0 1.0 |
| Formato de pesos | `.keras` (80,5 MB y 25,0 MB), `.onnx` (21,3 MB), `.pt` (10,8 MB) y fichero de clases `.txt` |

## Arquitectura y entrenamiento

El inventario de modelos se compone de tres redes convolucionales independientes. El detector `food_or_not_food_detector_v2.keras` es una EfficientNetV2S binaria que decide si la imagen contiene comida; una puntuación por debajo de 0,5 detiene el flujo. El clasificador `food-100-version.keras` es una EfficientNetV2B0 ajustada para 100 clases de alimentos y se emplea en la subida de fotos. El modelo `realtime_food_recognition_100_foods.onnx` es una exportación a ONNX de un checkpoint YOLO11s-cls (`.pt`) pensada para clasificar fotogramas de cámara con ONNX Runtime.

La información disponible no detalla el número de tokens o imágenes de entrenamiento, la composición del dataset, las técnicas de aumento de datos ni si hubo entrenamiento con refuerzo humano. Sí se documenta que los modelos EfficientNet parten de modelos base Apache-2.0 y que fueron ajustados específicamente para Nutrify, y que el ONNX se exportó desde el checkpoint `.pt` (que no es reversible a un checkpoint entrenable). Los datos nutricionales asociados provienen de las publicaciones CSV de USDA FoodData Central (Survey/FNDDS 2020-10-30, Foundation Foods 2021-04-28 y Supporting Data 2021-04-28), incluidos para reproducibilidad.

## Capacidades

- Clasificación de imagen en 100 clases de alimentos, con nombres de clase en `realtime_food_recognition_100_foods_classes.txt`.
- Filtrado binario alimento / no alimento que evita predicciones espurias cuando la imagen no contiene comida.
- Clasificación en tiempo real de fotogramas de cámara mediante el modelo ONNX y ONNX Runtime.
- Clasificación de fotografías subidas mediante el modelo Keras.
- Asociación de la clase predicha con valores de referencia de calorías y nutrientes (EE. UU., USDA) y cálculo de una puntuación de salud en la aplicación.
- Sin capacidad de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo: no es un modelo de lenguajes.
- Sin capacidades de audio ni de visión general fuera de la clasificación de alimentos.

## Casos de uso

- Registro dietético desde foto: el usuario sube una imagen, el detector binario confirma que es comida y el clasificador EfficientNetV2B0 devuelve una de las 100 clases, que se cruza con la tabla nutricional derivada de USDA para mostrar calorías y nutrientes.
- Seguimiento en tiempo real con cámara: el modelo ONNX de 21,3 MB permite clasificar fotogramas en dispositivos con CPU o GPU modesta mediante ONNX Runtime, suficiente para una app móvil o de escritorio.
- Control de calidad del catálogo de alimentos: el detector binario sirve como puerta previa para descartar imágenes de usuario que no son comida antes de almacenarlas o etiquetarlas.
- Educación nutricional interactiva: la puntuación de salud calculada a partir del cruce clase–nutrientes puede usarse en una interfaz educativa, siempre con la advertencia de que los valores son referencias del USDA y no mediciones de la porción fotografiada.
- Reentrenamiento del clasificador en tiempo real: el checkpoint `.pt` se conserva para volver a entrenar o reexportar la red YOLO11s-cls cuando se añadan clases o se cambie el dataset de fotogramas.
- Construcción de un pipeline reproducible de datos nutricionales: los CSV de USDA incluidos permiten regenerar `target_hundred_whole_food_nutrition_info.csv` con el notebook del repositorio de GitHub.
- Prototipado de reconocimiento de alimentos en laboratorio: los modelos ligeros permiten validar una cadena completa (detección binaria + clasificación + tabla nutricional) sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación; por tamaño de pesos, el clasificador Keras de 25 MB y el ONNX de 21,3 MB son aptos para inferencia en CPU, GPU integradas o GPUs de consumo con varios GB de VRAM; el detector de 80,5 MB es el componente más exigente.
- GPU recomendadas: no se indica ninguna; por tamaño, cualquier GPU de consumo reciente (por ejemplo, series RTX 30/40) es más que suficiente, y las GPUs de datacenter (A100, H100) son innecesarias para este tipo de clasificadores.
- Cabe en GPU de consumo: sí, con alta probabilidad, aunque la documentación no aporta cifras de VRAM.
- Opciones de despliegue: Keras/TensorFlow para los `.keras`, ONNX Runtime para el `.onnx` (usado por la propia aplicación en `/predict-yolo` y `/predict`), y la aplicación Flask/servidor incluida en el repositorio de GitHub; no se documentan vLLM, llama.cpp ni TGI porque no aplican.
- Latencia y throughput: no disponibles; no se publican mediciones ni FPS para la cámara.
- Almacenamiento: aproximadamente 138 MB de pesos y unos 84 MB de CSV de USDA en el repositorio.

## Comparativa con modelos similares

No se ha identificado en la información disponible una comparativa con otros modelos de reconocimiento de alimentos, ni datos cuantitativos para establecerla.

| Modelo | Arquitectura | Tamaño | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nutrify Models (este repositorio) | EfficientNetV2S + EfficientNetV2B0 + YOLO11s-cls (ONNX) | 80,5 MB + 25,0 MB + 21,3 MB | 100 clases de alimentos + clase no-comida | Mixta (AGPL-3.0 para YOLO, Apache-2.0 para Keras, CC0 para USDA) | Hugging Face + GitHub |
| Alternativas de referencia | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sólo se reconocen las 100 clases de `realtime_food_recognition_100_foods_classes.txt`; cualquier otro alimento se asignará a la clase más próxima o será rechazado por el detector binario.
- Los valores nutricionales son referencias por clase de alimento, no mediciones de la porción exacta fotografiada; no constituyen consejo médico.
- Licencia mixta con implicaciones legales: los pesos YOLO11s-cls (`.pt` y el ONNX derivado) están bajo AGPL-3.0 de Ultralytics; el uso en productos cerrados o comerciales exige una licencia empresarial de Ultralytics, y la exportación a ONNX no cambia la licencia.
- Los modelos EfficientNet `.keras` proceden de modelos base Apache-2.0 ajustados para Nutrify; conviene revisar el fichero `LICENSE` del repositorio para el desglose completo de la licencia.
- No hay información sobre sesgos del dataset, composición demográfica ni precisión por clase; en consecuencia, la fiabilidad puede variar según cocina, iluminación y ángulo de cámara.
- Riesgo de predicción incorrecta de la clase cuando la imagen es ambigua (alimentos parecidos), lo que se traslada a errores en calorías y nutrientes.
- El checkpoint `.pt` no se carga en tiempo de ejecución si se elimina la comprobación de existencia en el código; se conserva únicamente para reentrenamiento o reexportación.
- No se proporcionan benchmarks ni métricas de precisión, recall o F1, por lo que no puede verificarse el rendimiento real antes de desplegar.
- El repositorio no aporta información sobre idiomas de etiquetas, contexto o capacidades conversacionales, ya que no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/PaingLinHtike/nutrify-models
- Repositorio de código en GitHub: https://github.com/PaingLinHtike/Nutrify
- USDA FoodData Central: https://fdc.nal.usda.gov
- Licencia en el repositorio: fichero `LICENSE` de https://huggingface.co/PaingLinHtike/nutrify-models
- Descarga de modelos: `scripts/download_models.py` del repositorio de GitHub (`--include-source` para el `.pt`, `--include-raw` para los CSV de USDA)
