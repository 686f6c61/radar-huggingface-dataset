# niketKorgaonkar/sarpa-raksha-models

## Resumen

Sarpa Raksha es un conjunto de modelos de visión por computador en formato ONNX desarrollados por niketKorgaonkar como proyecto de fin de estudios (capstone). Su objetivo es doble: identificar la especie de una serpiente entre 15 clases presentes en la India y clasificar una foto de mordedura como venenosa o no venenosa. Los modelos están pensados para ejecutarse íntegramente en el navegador mediante `onnxruntime-web` dentro de una aplicación web progresiva (PWA) de emergencia por mordedura de serpiente, sin enviar imágenes a ningún servidor.

El paquete incluye tres modelos: `species.onnx` (YOLO11n-cls de Ultralytics, ~6 MB, 15 clases), `venom.onnx` (backbone EfficientNetV2-S con cabeza lineal, ~81 MB, clasificación binaria) y `species_effnetv2s.onnx` (EfficientNetV2-S de timm, ~81 MB, retenido solo como referencia). El repositorio ocupa 0,2 GB y la licencia es AGPL-3.0.

Es relevante por su enfoque de despliegue en el dispositivo (privacidad, funcionamiento sin conectividad) en un contexto sanitario crítico como la India, donde la mordedura de serpiente es un problema de salud pública. No obstante, el propio autor advierte que no es un dispositivo médico y que los modelos proceden de un proyecto académico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n-cls (especies) y EfficientNetV2-S + cabeza lineal (veneno) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX float32) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`species.onnx`, `venom.onnx`, `species_effnetv2s.onnx`) + JSON de clases |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Entrada | float32 NCHW `[N, 3, 224, 224]` |
| Salida especies | softmax `[N, 15]` |
| Salida veneno | softmax `[N, 2]` = `[NonVenomous, Venomous]` |
| Tamano del repositorio | 0,2 GB |
| Libreria | onnx / onnxruntime-web |
| Pipeline | image-classification |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

`species.onnx` emplea YOLO11n-cls de Ultralytics, una red de clasificación ligera (~6 MB) con preprocesado específico de Ultralytics: redimensionar el lado corto a 224, recorte central 224×224 y escalado a [0, 1] sin normalización media/desviación. `venom.onnx` usa un backbone EfficientNetV2-S con cabeza lineal, con preprocesado tipo torchvision (lado corto a 232, recorte central 224×224, normalización ImageNet). `species_effnetv2s.onnx` (timm) tiene la normalización integrada en el grafo y se conserva solo como referencia.

No se detallan en la información disponible el número de tokens de entrenamiento (no aplica), la composición exacta del dataset ni si hubo ajuste fino con RLHF/DPO (no procede en clasificación). Sí se indica que las imágenes provienen mayoritariamente de internet y de bancos de fotos, con etiquetado de datasets públicos y del propio estudiante, parcialmente revisado por una profesional médica pero no verificado por herpetólogos ni clínicos. El modelo de especies EfficientNetV2-S con backbone congelado alcanzó 0,761 de accuracy en el mismo split, por debajo del YOLO11n-cls desplegado.

## Capacidades

- Clasificación de especies de serpiente en 15 clases cerradas, incluidas las "Big Four" indias (Common Krait, Indian Cobra, Russells Viper y Saw Scaled Viper).
- Clasificación binaria venenosa / no venenosa a partir de una foto de la mordedura.
- Inferencia totalmente en el dispositivo mediante `onnxruntime-web`, con caché en el navegador tras la primera descarga.
- Funcionamiento sin servidor y sin salida de imágenes del dispositivo (privacidad por diseño).
- Preprocesado documentado y reproducible para cada modelo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es exclusivamente un clasificador de imágenes.

## Casos de uso

- Triaje orientativo en una PWA de emergencia: la app puede ejecutar `species.onnx` sobre una foto tomada con el móvil para mostrar la especie probable y, con `venom.onnx`, una señal débil de venenosidad, siempre como apoyo informativo y nunca como base de decisión clínica.
- Educación y concienciación: identificación interactiva de serpientes comunes de la India en talleres o material divulgativo, aprovechando las 15 clases y el reducido tamaño del modelo.
- Demostración técnica de modelos ONNX en el navegador: ejemplo reproducible de despliegue offline con `onnxruntime-web` y caché de modelos para desarrolladores que quieran replicar el patrón.
- Investigación sobre clasificación de especies con datasets pequeños: el repositorio documenta métricas por clase, matriz de confusiones y comparativas con alternativas (EfficientNetV2-S con backbone congelado, LBP + SVM), útil como línea base.
- Prototipado de aplicaciones sanitarias offline en zonas con conectividad limitada, donde el procesamiento local evita subir imágenes sensibles.
- Evaluación de robustez y sesgos: el análisis con Grad-CAM sobre atajos (marcas de agua, bordes) sirve para estudiar fallos de generalización en modelos entrenados con fotos de stock.

## Benchmarks y rendimiento

Identificación de especies (`species.onnx`, YOLO11n-cls), validación de 590 imágenes y 15 clases:

| Metrica | Valor |
|---|---|
| Accuracy | 0,836 |
| Macro-F1 | 0,807 |
| Macro precision | 0,815 |
| Macro recall | 0,809 |

Comparativa en el mismo split: EfficientNetV2-S con backbone congelado, 0,761 de accuracy y 0,731 de macro-F1.

Clasificación venenosa / no venenosa (`venom.onnx`), test de 58 imágenes (43 venenosas, 15 no venenosas):

| Metrica | Valor |
|---|---|
| Accuracy | 0,897 |
| Macro-F1 | 0,865 |
| Precision (Venomous) | 0,930 |
| Recall (Venomous) | 0,930 |
| F1 (Venomous) | 0,930 |
| Precision (NonVenomous) | 0,800 |
| Recall (NonVenomous) | 0,800 |
| F1 (NonVenomous) | 0,800 |

Comparativa en el mismo test: YOLO11n-cls, 0,845 de accuracy y 0,783 de macro-F1; LBP + SVM, 0,741 de accuracy y 0,426 de macro-F1 (colapsa a la clase mayoritaria).

Resultados por clase de `species.onnx` (precisión / recall / F1 / soporte): Black Headed Royal Snake 0,923 / 0,571 / 0,706 / 21; Common Krait 0,800 / 0,727 / 0,762 / 22; Common Trinket 0,722 / 0,684 / 0,703 / 19; Common Wolf Snake 0,750 / 0,818 / 0,783 / 22; Indian Cat Snake 0,833 / 0,800 / 0,816 / 25; Indian Cobra 0,815 / 0,880 / 0,846 / 25; Indian Python 0,921 / 0,906 / 0,913 / 64; Indian Rat Snake 0,835 / 0,874 / 0,854 / 87; Indian Sand Boa 0,690 / 0,833 / 0,755 / 24; Keelback 0,789 / 0,789 / 0,789 / 19; Kukri Snake 0,773 / 0,773 / 0,773 / 22; Pit Viper 0,778 / 0,903 / 0,836 / 31; Racer Snake 0,935 / 0,809 / 0,867 / 89; Russells Viper 0,900 / 0,887 / 0,894 / 71; Saw Scaled Viper 0,754 / 0,878 / 0,811 / 49.

## Requisitos de hardware

- Inferencia pensada para CPU de móvil mediante `onnxruntime-web`; no se publican requisitos de VRAM ni de GPU.
- `species.onnx` pesa ~6 MB, por lo que es apto para cualquier dispositivo con navegador moderno; `venom.onnx` y `species_effnetv2s.onnx` pesan ~81 MB cada uno y requieren más memoria y tiempo de carga inicial.
- No se especifican GPU recomendadas (A100, H100, RTX 4090) ni si cabe en GPU de consumo; al ser modelos ONNX pequeños, la inferencia en GPU no es el escenario previsto.
- Opciones de despliegue: `onnxruntime-web` en navegador (escenario principal) y `onnxruntime` en Python para servidor o escritorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a clasificación de imágenes).
- No se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sarpa Raksha `species.onnx` (YOLO11n-cls) | no disponible | no aplica | 0,836 accuracy / 0,807 macro-F1 (590 imágenes) | AGPL-3.0 | Hugging Face |
| Sarpa Raksha `venom.onnx` (EfficientNetV2-S) | no disponible | no aplica | 0,897 accuracy / 0,865 macro-F1 (58 imágenes) | AGPL-3.0 | Hugging Face |
| EfficientNetV2-S con backbone congelado (mismo split de especies) | no disponible | no aplica | 0,761 accuracy / 0,731 macro-F1 | no disponible | referencia interna del autor |
| YOLO11n-cls aplicado a veneno (mismo test) | no disponible | no aplica | 0,845 accuracy / 0,783 macro-F1 | AGPL-3.0 (Ultralytics) | referencia interna del autor |
| LBP + SVM (mismo test de veneno) | no disponible | no aplica | 0,741 accuracy / 0,426 macro-F1 | no disponible | referencia interna del autor |

No se dispone de comparación con otros modelos públicos de identificación de serpientes en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: el autor prohíbe explícitamente su uso para diagnóstico, tratamiento o decisiones sobre antiveneno, y cualquier uso que retrase el traslado al hospital.
- Conjunto de test de veneno muy pequeño y desequilibrado (58 imágenes, proporción ~3:1), con intervalos de confianza amplios.
- Aprendizaje de atajos: Grad-CAM muestra que los modelos de veneno a veces atienden a marcas de agua de fotos de stock y bordes de imagen en lugar de a las marcas de colmillos.
- Sesgo de dataset: imágenes mayoritariamente de internet y bancos de fotos, no fotos reales de campo; se espera menor precisión con fotos nocturnas, borrosas, parciales o de ejemplares juveniles.
- Conjunto cerrado: `species.onnx` siempre asigna una de las 15 clases, incluso ante una serpiente u objeto fuera de ellas.
- Confusiones conocidas: Indian Rat Snake ↔ Racer Snake y Common Trinket ↔ Indian Cobra / Rat Snake; Black Headed Royal Snake tiene recall bajo (0,571).
- Etiquetas de datasets públicos y del estudiante, parcialmente revisadas por una profesional médica pero no verificadas de forma independiente por herpetólogos ni clínicos.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código que integre el modelo y su distribución en red; conviene revisar su compatibilidad con el producto antes de uso comercial.
- `species_effnetv2s.onnx` se conserva solo como referencia: el paper reporta 90,4 % de top-1, pero sus salidas de evaluación no están disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/niketKorgaonkar/sarpa-raksha-models
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
