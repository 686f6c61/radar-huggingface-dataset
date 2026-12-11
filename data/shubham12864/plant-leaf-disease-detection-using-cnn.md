# Shubham12864/plant-leaf-disease-detection-using-cnn

## Resumen

El modelo `plant-leaf-disease-detection-using-cnn` es una red neuronal convolucional pura de 2D desarrollada por Shubham Kumar (usuario `Shubham12864`) para la clasificación conjunta de especies de cultivo y patologías foliares a partir de imágenes de hojas. Se trata de un clasificador de imágenes end-to-end construido sobre una columna vertebral ConvNeXt-V2 con 28,25 millones de parámetros, que cubre 14 especies de cultivo, 8 familias botánicas y 38 clases de patología en un único pase de inferencia.

El modelo aborda un problema clásico en la visión artificial agrícola: la brecha entre el rendimiento en laboratorio (dataset PlantVillage, con fondos controlados) y el rendimiento en campo (dataset PlantDoc, con fondos no foliares, iluminación variable y oclusiones). Para ello incorpora un módulo de compuerta espacial diferenciable que aprende a atenuar el fondo no foliar sin necesidad de un detector de objetos externo, además de un esquema de condicionamiento taxonómico jerárquico entre la cabeza de especie y la de patología.

Es relevante ahora por su enfoque de despliegue en el borde (edge AI): se distribuye en formato ONNX en FP32, INT8 y una variante web híbrida INT8, con licencia MIT y métricas de calibración, cobertura conforme y detección fuera de distribución (OOD) declaradas por el autor. El repositorio ocupa 0,6 GB e incluye pesos PyTorch y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 2D pura con columna vertebral ConvNeXt-V2 (bloques con GRN), compuerta espacial diferenciable y doble cabeza jerárquica condicionada |
| Parametros totales | 28,25 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224x3) |
| Tipos de cuantizacion | FP32 (PyTorch y ONNX), INT8 (ONNX), INT8 híbrido web (ONNX) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), ONNX FP32, ONNX INT8, ONNX Web-Hybrid INT8 |

## Arquitectura y entrenamiento

La arquitectura es una CNN 2D pura basada en ConvNeXt-V2 con capas de normalización de respuesta de grupo (GRN). La imagen de entrada de 224x224x3 se procesa a través de cuatro etapas (96, 192, 384 y 768 dimensiones); tras la etapa 2 (384 dimensiones, 14x14) se inserta un módulo de compuerta espacial diferenciable que calcula una máscara M(x) en [0,1] mediante GroupNorm(1, C) y una convolución 2D, atenuando las características según F_gated = F * (0,1 + 0,9 * M). La máscara media declarada es de 0,3516 en PlantDoc/test y 0,3552 en PlantVillage/test, lo que equivale a una atenuación media de aproximadamente el 64,8 % y el 64,5 % respectivamente. La etapa 3 (768 dimensiones) alimenta una doble cabeza: una para especie de cultivo (14 clases) y otra para patología condicionada (38 clases), con escalado de temperatura (T_d = 1,1085, T_c = 1,4322).

El autor declara entrenamiento sobre los datasets PlantVillage y PlantDoc, con un conjunto de calibración PlantDoc-Calib (n=342) para el ajuste de la predicción conforme. No se especifican en la información disponible el número total de tokens ni la composición exacta del dataset de entrenamiento (al tratarse de un modelo de visión, no aplica el concepto de tokens). Se incorporan tres innovaciones técnicas: condicionamiento taxonómico jerárquico (que reduce las predicciones fuera de mapeo de PlantVillage sobre PlantDoc del 25,42 % al 0,42 %), predicción conforme dividida con APS (α = 0,05, q̂ = 0,9998) y una cabeza de seguridad basada en energía libre de Helmholtz para detección OOD (τ_E = -6,27). No se menciona en la información disponible el uso de RLHF ni DPO, lo cual es esperable en un modelo de clasificación de imágenes.

## Capacidades

- Clasificación de imágenes de hojas de plantas en 38 clases de patología y 14 especies de cultivo (8 familias botánicas).
- Diagnóstico conjunto de especie y patología en un único pase end-to-end, sin necesidad de recorte previo con detector de objetos.
- Atenuación autónoma de fondo no foliar (suelo, manos, macetas, cielo) mediante compuerta espacial aprendida.
- Predicción conforme con conjuntos de cobertura calibrada (APS y RAPS) para cuantificar la incertidumbre.
- Detección fuera de distribución (OOD) mediante puntuación de energía libre de Helmholtz.
- Calibración de probabilidades mediante escalado de temperatura (ECE adaptativo de 0,0928 en PlantDoc).
- Inferencia en el borde en CPU con ONNX Runtime (FP32 e INT8) y variante web híbrida INT8.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imágenes puro.

## Casos de uso

- Diagnóstico de enfermedades en campo desde dispositivos móviles: el modelo acepta imágenes de 224x224 y está cuantizado a INT8 para ONNX, lo que permite ejecución en el navegador o en teléfonos de gama media; la compuerta espacial atenúa fondos no foliares típicos de fotos tomadas por agricultores.
- Triaje automatizado en aplicaciones de asistencia agrícola: la predicción conforme devuelve conjuntos de clases con cobertura calibrada (98,73 % en PlantDoc/test), lo que permite al sistema derivar los casos ambiguos (conjuntos grandes) a un agrónomo humano.
- Monitorización de cultivos con drones o cámaras fijas: la inferencia en CPU a 12-13 FPS en multihilo (ONNX Runtime) permite procesar lotes de imágenes en un servidor de borde sin GPU dedicada.
- Filtrado de imágenes fuera de distribución en pipelines de campo: la cabeza de energía libre de Helmholtz (AUROC macro de 0,9860 frente a PlantDoc/test) descarta imágenes que no corresponden a hojas de cultivo antes de enviarlas a un clasificador o a un sistema de alertas.
- Investigación agronómica y docencia: el repositorio incluye pesos PyTorch y scripts de benchmark, lo que facilita la reproducción de los experimentos de calibración, cobertura conforme y consistencia taxonómica.
- Despliegue web sin servidor: la variante ONNX Web-Hybrid INT8 permite clasificación en el navegador del usuario, reduciendo la latencia de red y la exposición de imágenes a servidores externos.
- Control de calidad en invernadero: la doble cabeza especie/patología permite registrar simultáneamente el cultivo y la enfermedad, con una consistencia taxonómica conjunta del 98,73 % en PlantDoc/test.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Diagnóstico de patología en campo | PlantDoc Zero-Leakage Blind Test (n=236, 27 clases) | Exactitud conjunta de patología | 68,22 % |
| Diagnóstico de patología en campo | PlantDoc Zero-Leakage Blind Test | Macro-F1 conjunto | 67,95 % |
| Especie de cultivo en campo | PlantDoc Zero-Leakage Blind Test | Exactitud de especie | 85,17 % |
| Consistencia taxonómica | PlantDoc Zero-Leakage Blind Test | Consistencia conjunta | 98,73 % |
| Diagnóstico de patología en laboratorio | PlantVillage Blind Test (n=10.709, 38 clases) | Exactitud conjunta de patología | 99,37 % |
| Diagnóstico de patología en laboratorio | PlantVillage Blind Test | Macro-F1 conjunto | 99,19 % |
| Consistencia taxonómica | PlantVillage Blind Test | Consistencia conjunta | 99,95 % |

Benchmarks de despliegue en CPU declarados por el autor (25 ejecuciones de calentamiento y 200 iteraciones cronometradas, paridad verificada sobre 616 imágenes):

| Motor | Precisión | Tamano | Latencia multihilo | Latencia 1 hilo | FPS multihilo | Paridad PlantDoc/test |
|---|---|---|---|---|---|---|
| PyTorch (base) | FP32 | 107,83 MB | 74,90 ms | 237,15 ms | 13,35 | Referencia (67,37 % live-PIL) |
| ONNX Runtime | FP32 | 107,89 MB | 81,68 ms | 213,51 ms | 12,24 | 100,00 % |
| ONNX Runtime (edge) | INT8 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso de ejecución en CPU; en GPU, el modelo FP32 de 107,83 MB requiere menos de 1 GB de VRAM incluyendo activaciones para un lote pequeño.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo es lo suficientemente pequeño para ejecutarse en tarjetas de gama baja. No se especifican requisitos mínimos en la información disponible.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (RTX 3050 o superior), aunque el despliegue declarado se centra en CPU.
- Opciones de despliegue: ONNX Runtime (FP32 e INT8), PyTorch nativo, y la variante ONNX Web-Hybrid INT8 para navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput: 74,90 ms por imagen en multihilo con PyTorch FP32 (13,35 FPS) y 81,68 ms con ONNX Runtime FP32 (12,24 FPS) en CPU; 237,15 ms y 213,51 ms respectivamente en un solo hilo. No se proporcionan cifras para la variante INT8 ni para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Exactitud PlantDoc | Licencia | Formatos |
|---|---|---|---|---|---|
| plant-leaf-disease-detection-using-cnn | 28,25 M | 224x224 | 68,22 % (conjunta) | MIT | PyTorch, ONNX FP32/INT8 |
| EfficientNet-B0 (línea base citada por el autor) | no disponible | no disponible | no disponible (ECE marginal 0,5784 frente a 0,1089 del modelo) | no disponible | no disponible |
| Otros clasificadores de patología foliar | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar con la línea base EfficientNet-B0 en términos de calibración (ECE marginal de 0,5784 frente a 0,1089). No se dispone de datos de parámetros, contexto ni rendimiento de modelos alternativos comparables en la información disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- La exactitud en campo (68,22 % en PlantDoc/test) es notablemente inferior a la de laboratorio (99,37 % en PlantVillage/test), lo que refleja la brecha de dominio y limita el uso en producción sin supervisión humana.
- El conjunto de test de PlantDoc es pequeño (n=236), lo que reduce la robustez estadística de las métricas de campo.
- Riesgo de alucinación en sentido clasificatorio: el modelo siempre asigna una de las 38 clases, aunque la imagen no corresponda a una hoja de cultivo; la cabeza OOD mitiga pero no elimina este riesgo.
- No se especifican sesgos conocidos ni la composición demográfica o geográfica de los datasets de entrenamiento.
- El modelo no procesa texto ni lenguaje, por lo que no soporta instrucciones en lenguaje natural ni conversación.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos de los datasets de entrenamiento.
- No se dispone de información sobre latencia en GPU ni sobre el rendimiento de la variante INT8 en el momento de redactar esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Shubham12864/plant-leaf-disease-detection-using-cnn
- Dataset PlantVillage (referenciado): no disponible en la información proporcionada
- Dataset PlantDoc (referenciado): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
