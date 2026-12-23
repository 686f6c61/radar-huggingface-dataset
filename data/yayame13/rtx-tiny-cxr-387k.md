# YayaMe13/rtx-tiny-cxr-387k

## Resumen
RTX-Tiny es un clasificador multi-etiqueta de radiografías de tórax de código abierto desarrollado por YayaMe13, diseñado para funcionar en dispositivos de borde y CPU estándar con latencia inferior a 1 ms. Con 387.145 parámetros (frente a los 7,0 M de DenseNet-121), el modelo predice 21 hallazgos radiológicos y genera mapas de activación de clase (CAM) espaciales en una sola pasada. Emplea una arquitectura de red neuronal convolucional compacta con módulos guiados por física y radiología, y se entrena con optimización Turbo-Muon.

El modelo destaca por su eficiencia extrema: en formato OpenVINO INT8 ocupa 0,58 MB y alcanza 0,94 ms por inferencia en CPU x86 de escritorio (1.064 FPS). A pesar de su tamaño reducido, reporta un AUROC macro-9 de 0,8718 en el conjunto externo VinDr-CXR (15.000 radiografías vietnamitas nunca vistas durante el entrenamiento), superando a DenseNet-121 de TorchXRayVision (0,8323). Es relevante ahora porque demuestra que modelos de visión médica de menos de 400K parámetros pueden generalizar a cohortes externas y ejecutarse en hardware de borde sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional compacta con módulos guiados por física y radiología (detalles internos no disponibles) |
| Parametros totales | 387.145 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, entrada de imagen 384x384) |
| Tipos de cuantizacion | INT8, FP32 (exportaciones OpenVINO y ONNX) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch, ONNX, OpenVINO FP32/INT8 |

## Arquitectura y entrenamiento
RTX-Tiny es una red convolucional compacta de 387.145 parámetros que incorpora micro-módulos guiados por física y radiología (el nombre de la variante `p3_2_film_freq_bl` sugiere capas FiLM y componentes de frecuencia, aunque el detalle interno no está disponible). El modelo procesa imágenes de 384x384 y produce 21 salidas multi-etiqueta junto con 21 mapas CAM espaciales en una pasada forward. Se entrenó con el optimizador Turbo-Muon, orientado a preservar el rango espectral durante la optimización.

El entrenamiento se realizó exclusivamente con datasets públicos de radiografías de tórax desidentificadas: NIH ChestX-ray14, CheXpert y RSNA Pneumonia. El autor indica estricta higiene contra fugas de datos y una evaluación empírica que descartó más de 10 ideas populares. No se dispone de información sobre el número total de tokens o imágenes de entrenamiento, ni sobre el uso de RLHF o DPO (no aplica en clasificación supervisada).

## Capacidades
- Clasificación multi-etiqueta de 21 hallazgos radiológicos en radiografías de tórax.
- Generación de 21 mapas de activación de clase (CAM) espaciales en una sola pasada forward, útiles para interpretabilidad.
- Inferencia en CPU x86 en menos de 1 ms con OpenVINO INT8 (0,94 ms, 1.064 FPS).
- Exportación a ONNX y OpenVINO FP32/INT8 para despliegue en borde.
- Calibración de probabilidades: ECE de 0,0134 en test calibrado (15 bins).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador de imagen).

## Casos de uso
- Triaje preliminar en entornos con recursos limitados: el modelo puede ejecutarse en CPU de escritorio o dispositivos de borde para priorizar radiografías con hallazgos de alta gravedad (neumotórax, derrame pleural) antes de la revisión del radiólogo, gracias a su latencia inferior a 1 ms y huella de 0,58 MB.
- Investigación en visión médica de bajo coste: sirve como línea base reproducible para estudiar generalización zero-shot a cohortes externas (como VinDr-CXR) con hardware mínimo.
- Despliegue en sistemas de imagenología de borde: integrable en equipos de rayos X portátiles o estaciones sin GPU mediante OpenVINO INT8, con 0,58 MB de peso y 0,94 ms por imagen.
- Auditoría e interpretabilidad: los 21 mapas CAM permiten visualizar las regiones de la imagen que motivan cada predicción, facilitando la revisión por parte de investigadores.
- Filtrado y control de calidad de datasets: puede usarse para etiquetar automáticamente grandes volúmenes de radiografías públicas en pipelines de curación de datos.
- Educación y prototipado: su tamaño reducido permite ejecutarlo en portátiles y entornos de aula para demostrar conceptos de clasificación multi-etiqueta y calibración en imagen médica.

## Benchmarks y rendimiento

| Benchmark / Metrica | RTX-Tiny Single (p3_2) | RTX-Tiny 4x Ensemble | XRV DenseNet-121 "all" | XRV DenseNet-121 "nih" |
|---|---:|---:|---:|---:|
| Parametros | 387.145 | 1.551.630 | 6.966.034 | 6.966.034 |
| Entrada y salidas | 384x384 + 21 CAM | 384x384 + 21 CAM | 224x224 (sin CAM) | 224x224 (sin CAM) |
| Huella OpenVINO x86 | 0,58 MB INT8 / 0,73 MB FP32 | ~2,30 MB INT8 | 13,19 MB FP32 | 13,19 MB FP32 |
| Latencia CPU x86 | 0,94 ms (1.064 FPS) / 1,20 ms FP32 | ~3,76 ms (~265 FPS) | 11,38 ms (88 FPS) | 11,38 ms (88 FPS) |
| VinDr-CXR zero-shot (consenso >= 2/3, n=15.000) | 0,8718 Macro-9 | 0,8790 Macro-9 | 0,8323 Macro-9 | 0,7543 Macro-9 |
| VinDr-CXR zero-shot (cualquier rad >= 1/3, n=15.000) | 0,8425 Macro-9 | 0,8536 Macro-9 | 0,8155 Macro-9 | 0,7471 Macro-9 |
| NIH14 test oficial (25.703 imagenes, 14 clases) | 0,7978 (0,8023 sin RSNA) | 0,8069 | 0,7216* | 0,6720* |
| CheXpert valid oficial (202 frontal, Comp-5) | 0,8761 (0,8807 p3_3) | 0,8861 | 0,8354* | 0,7721* |
| RSNA test Lung Opacity | 0,8309 (0,8365 p3_1) | 0,8401 | 0,8337* | no disponible |
| ECE calibrado (15 bins) | 0,0134 (0,0119 p3_3) | 0,0137 | no disponible | no disponible |

\*El autor advierte que en los conjuntos in-domain NIH14/CheXpert el padding letterbox está incrustado en los shards de 384px, lo que penaliza a TorchXRayVision (entrenado con recortes 224px). En VinDr-CXR externo ambos modelos se evaluaron con su preprocesado nativo.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 MB en INT8 (0,58 MB de pesos); no requiere GPU.
- GPU recomendadas: no necesarias; el modelo está optimizado para CPU x86.
- Cabe en cualquier CPU de escritorio moderna; latencia de 0,94 ms en INT8 y 1,20 ms en FP32.
- Opciones de despliegue: OpenVINO (INT8/FP32), ONNX Runtime, PyTorch.
- Throughput estimado: 1.064 FPS en CPU x86 con OpenVINO INT8; ~265 FPS para el ensemble 4x.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto/salidas | Licencia | Rendimiento clave |
|---|---:|---|---|---|---|
| RTX-Tiny (p3_2) | 387.145 | 384x384 | 21 CAM | MIT | VinDr-CXR Macro-9 0,8718; 0,94 ms CPU |
| TorchXRayVision DenseNet-121 "all" | 6.966.034 | 224x224 | sin CAM | no disponible en la informacion | VinDr-CXR Macro-9 0,8323; 11,38 ms CPU |
| TorchXRayVision DenseNet-121 "nih" | 6.966.034 | 224x224 | sin CAM | no disponible en la informacion | VinDr-CXR Macro-9 0,7543; 11,38 ms CPU |

RTX-Tiny supera a DenseNet-121 "all" en +3,95 pp (single) y +4,67 pp (ensemble 4x) en VinDr-CXR zero-shot, con 18x menos parámetros y 12x menor latencia en CPU.

## Limitaciones y advertencias
- No es un dispositivo médico certificado (ni FDA ni CE); no debe usarse para diagnóstico clínico, triaje ni decisiones sobre pacientes.
- Entrenado solo con datasets públicos desidentificados (NIH ChestX-ray14, CheXpert, RSNA Pneumonia); puede presentar sesgos de población y de adquisición.
- Riesgo de alucinación y falsos positivos/negativos inherente a la clasificación médica; requiere validación externa antes de cualquier uso.
- Limitaciones de idioma no aplicables (modelo de imagen), pero no se documenta robustez ante distintos equipos o protocolos de imagen.
- Licencia MIT permite uso comercial, pero el disclaimer clínico restringe el uso a investigación y prototipado.
- El rendimiento en dominios muy distintos al de entrenamiento (otras poblaciones, modalidades) no está garantizado.
- La variante single tiene menor rendimiento que el ensemble 4x; para máxima precisión se recomienda el ensemble.

## Enlaces
- Hugging Face: https://huggingface.co/YayaMe13/rtx-tiny-cxr-387k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
