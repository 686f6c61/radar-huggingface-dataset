# yennik16/2026-24679-switch-vs-switch2-finetuned

## Resumen

El modelo `yennik16/2026-24679-switch-vs-switch2-finetuned` es un clasificador binario de imágenes desarrollado por el usuario yennik16 como trabajo de curso (Homework 2 de la asignatura *Designing with AI*, CMU 24679). Distingue entre dos consolas portátiles de Nintendo: la Switch OLED (edición Tears of the Kingdom) y la Switch 2. El modelo se construyó con AutoGluon `MultiModalPredictor` sobre un backbone `timm` (ResNet-18, según la configuración ganadora de la búsqueda) afinado por transferencia sobre un conjunto de fotografías propio.

La relevancia del modelo es fundamentalmente didáctica: demuestra el flujo completo de transfer learning y AutoML sobre un dataset pequeño y autoconstruido, incluyendo búsqueda aleatoria de hiperparámetros, validación cruzada agrupada por fotografía original y control de fuga de datos entre particiones. El autor es explícito sobre las limitaciones: la métrica de 5/5 en el conjunto de test no debe interpretarse como capacidad real de identificación, ya que el test consta de solo cinco fotografías de las mismas dos consolas físicas en poses ya vistas.

Se trata de un artefacto de 0,1 GB, con entrada de 224 × 224 RGB, licencia CC-BY-4.0 y pipeline de `image-classification`. No es un modelo de lenguaje ni un modelo generativo: no procesa texto, no tiene ventana de contexto y no soporta tool calling.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN con backbone `timm` (ResNet-18 en la configuración seleccionada), afinado mediante AutoGluon `MultiModalPredictor` |
| Parámetros totales | no disponible (backbone ResNet-18, aproximadamente 11,7 M en su variante estándar; el autor no publica el recuento) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de visión; no procesa texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (artefacto AutoGluon; el repositorio ocupa 0,1 GB) |

Otros datos técnicos relevantes: resolución de entrada 224 × 224 RGB, tarea `image-classification` binaria (0 = Switch OLED, 1 = Switch 2), librería `autogluon.multimodal==1.6.1`, `problem_type="binary"`, `eval_metric="accuracy"`, `presets="medium_quality"`, semilla 24679, entrenado en Tesla T4 con torch 2.11.0+cu128.

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes construido con AutoGluon `MultiModalPredictor` usando únicamente la rama de imagen (`model.names=["timm_image"]`). El backbone se afina por completo, sin congelar pesos: todas las capas se actualizan contra las fotografías del dataset. La búsqueda de hiperparámetros fue una búsqueda aleatoria de 8 ensayos con semilla 24679 sobre tres arquitecturas candidatas (ResNet-18, EfficientNet-B0 y MobileNetV3-Small-100), dos optimizadores (AdamW y SGD) con rangos de learning rate condicionales al optimizador, weight decay logarítmico entre 1e-6 y 1e-2, decaimiento por capas (1.0, 0.9, 0.8), entre 20 y 40 épocas y tres conjuntos de aumentación (ninguno, fotométrico, completo). La configuración ganadora usa un learning rate de 6,8e-03.

Una innovación metodológica destacable es la separación de rangos de learning rate por optimizador: una ejecución previa con un rango único de 1e-5 a 1e-3 hizo que todos los ensayos con SGD produjeran predictores de clase constante, porque SGD sin escalado adaptativo necesita uno o dos órdenes de magnitud más para mover pesos preentrenados. La selección se hizo con validación cruzada de 3 folds sobre las 22 fotografías originales de entrenamiento, estratificada por etiqueta, eliminando todos los descendientes aumentados de cada fotografía retenida. El early stopping usó `optim.patience = 8` comprobaciones sin mejora, con un límite de 600 s y `optim.max_epochs` como tope. Los datos provienen del dataset `pakiino/2026-24679-switch-image-hw1` (CC-BY-4.0): 374 filas de entrenamiento (22 originales más 352 variantes offline), 5 de validación y 5 de test. Las aumentaciones offline incluidas en el entrenamiento seleccionado son `blur`, `brightness`, `contrast` y `rotation`, aplicadas de forma independiente (nunca apiladas) con parámetros concretos documentados en la model card.

## Capacidades

- Clasificación binaria de imágenes: distingue entre Switch OLED (etiqueta 0) y Switch 2 (etiqueta 1) en fotografías de 224 × 224 RGB preparadas con el pipeline exacto del dataset.
- Transfer learning sobre un backbone `timm` afinado, lo que permite reutilizar representaciones de ImageNet para una tarea de dominio muy específico con pocos datos.
- Robustez parcial a variaciones fotométricas y geométricas: el entrenamiento incluye aumentaciones de brillo, contraste, rotación y desenfoque gaussiano.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo de razonamiento (*thinking*), visión general, audio ni otras modalidades.
- Entrada exclusivamente de imagen; las columnas de procedencia (`source_id`, `parent_id`, `is_augmented`, etc.) nunca se pasan al modelo.

## Casos de uso

- Demostración docente de transfer learning: sirve como ejemplo reproducible de cómo afinar un backbone `timm` con AutoGluon sobre un dataset pequeño, incluyendo búsqueda de hiperparámetros y validación agrupada, para cursos de AutoML o visión por computador.
- Prototipo de clasificación de producto en catálogo: con un dataset propio de fotografías en condiciones controladas, el mismo pipeline podría adaptarse para distinguir variantes o ediciones de un producto (por ejemplo, ediciones especiales de consolas) en un catálogo interno.
- Verificación de inventario en condiciones controladas: si las fotografías se capturan con el mismo encuadre, iluminación y fondo que el dataset de entrenamiento, el modelo puede etiquetar imágenes en un flujo de inventario o control de stock.
- Estudio de fuga de datos en pipelines de aumentación: el repositorio documenta explícitamente la separación entre originales y variantes aumentadas, lo que lo convierte en un caso de referencia para enseñar por qué la aumentación debe hacerse después del split.
- Comparación de estrategias de búsqueda de hiperparámetros: el historial de la búsqueda (rangos condicionales por optimizador, colapso de SGD con learning rates bajos) es material útil para analizar cómo diseñar espacios de búsqueda en AutoML.
- Base para experimentos de robustez ante cambio de punto de vista: el autor documenta un experimento de *view-holdout* que muestra la caída a 0,500 de balanced accuracy al cambiar el ángulo de cámara, lo que sirve como caso de estudio de generalización fuera de distribución en clasificadores de objetos.
- Prueba de concepto de clasificación de dispositivos en aplicaciones de reciclaje o reparación: con un dataset mucho mayor y variado, el enfoque podría extenderse a la identificación de modelos de dispositivos electrónicos en tareas de triaje.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| Accuracy en test | 5/5 (1,000) | Conjunto de test de 5 fotografías de las mismas dos consolas, en poses ya vistas |
| Balanced accuracy en *view-holdout* (fold mayor) | 0,500 | Cambio de ángulo de cámara; rendimiento equivalente al azar |

El autor advierte explícitamente de que el 5/5 no debe leerse como evidencia de capacidad de identificación real. No se han publicado resultados comparativos con MMLU, HumanEval, GSM8K ni otros benchmarks estándar, ya que no aplican a este tipo de modelo. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB para un backbone ResNet-18 a 224 × 224 en precisión FP32; no se han publicado mediciones concretas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor entrenó en una Tesla T4.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (GTX 1050 Ti o superior, RTX 2060, RTX 3060, RTX 4090, etc.), e incluso en CPU para inferencia puntual.
- Opciones de despliegue: AutoGluon `MultiModalPredictor` (librería nativa), exportación a TorchScript u ONNX no documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El entrenamiento tuvo un límite de 600 s por ensayo en una T4, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `yennik16/2026-24679-switch-vs-switch2-finetuned` | Clasificador binario de imágenes (ResNet-18 afinado) | no disponible | 224 × 224 RGB | 5/5 en test; 0,500 en view-holdout | CC-BY-4.0 | Hugging Face (9 descargas) |
| ResNet-18 preentrenado en ImageNet (`timm`) | Clasificador de imágenes genérico | ~11,7 M | 224 × 224 RGB | Métricas ImageNet, no comparables directamente | BSD-3-Clause (según variante) | Ampliamente disponible |
| EfficientNet-B0 preentrenado (`timm`) | Clasificador de imágenes genérico | ~5,3 M | 224 × 224 RGB | Métricas ImageNet, no comparables directamente | Apache-2.0 (según variante) | Ampliamente disponible |
| MobileNetV3-Small-100 preentrenado (`timm`) | Clasificador de imágenes ligero | ~2,5 M | 224 × 224 RGB | Métricas ImageNet, no comparables directamente | Apache-2.0 (según variante) | Ampliamente disponible |

La comparación directa no es significativa: los tres backbones genéricos no están entrenados para esta tarea binaria concreta, y el modelo de yennik16 no publica métricas comparables en benchmarks estándar. Los tres backbones fueron candidatos en la búsqueda de hiperparámetros del propio modelo.

## Limitaciones y advertencias

- El resultado de 5/5 en test se obtuvo sobre solo cinco fotografías de las mismas dos consolas físicas, en poses ya vistas; no es evidencia de capacidad de identificación general.
- El experimento de *view-holdout* muestra una caída a 0,500 de balanced accuracy al cambiar el ángulo de cámara, es decir, rendimiento equivalente al azar fuera de las condiciones de entrenamiento.
- El dataset es extremadamente pequeño: 22 fotografías originales de entrenamiento, ampliadas a 374 filas mediante aumentación offline.
- Riesgo alto de sobreajuste y de fallo ante cambios de iluminación, fondo, distancia, ángulo o modelo de cámara no representados en el dataset.
- El modelo es sensible al preprocesado: exige aplicar orientación EXIF, conversión a RGB, redimensionado con preservación de aspecto y relleno a 224 × 224 con gris (128, 128, 128). Cualquier otra preparación queda fuera de distribución.
- Sesgos conocidos: no documentados explícitamente, pero al entrenarse sobre fotografías de dos consolas concretas, puede aprender características espurias del fondo o de la iluminación de esas sesiones fotográficas.
- No es un identificador general de modelos de Nintendo Switch; el autor lo desaconseja explícitamente para ese uso.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es un trabajo de curso sin garantías de calidad para producción.
- El modelo no procesa texto, no tiene capacidades de razonamiento ni de generación, y no debe evaluarse con benchmarks de lenguaje.
- La model card no documenta el formato exacto de los pesos ni instrucciones de carga independientes de AutoGluon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yennik16/2026-24679-switch-vs-switch2-finetuned
- Dataset de entrenamiento: https://huggingface.co/datasets/pakiino/2026-24679-switch-image-hw1
- Documentación de AutoGluon MultiModalPredictor: no disponible en la información proporcionada
- Repositorio del curso o material adicional: no disponible en la información proporcionada
