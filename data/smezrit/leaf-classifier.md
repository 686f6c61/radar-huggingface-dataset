# smezrit/leaf-classifier

## Resumen

Leaf classifier es un modelo de clasificacion de imagenes basado en MobileNetV2, desarrollado por el usuario smezrit y publicado en Hugging Face. Se trata de un ajuste fino (transfer learning) de google/mobilenet_v2_1.0_224 sobre el conjunto de datos AI-Lab-Makerere/beans, orientado a distinguir tres clases de hojas de judia: angular_leaf_spot, bean_rust y healthy.

El modelo esta pensado como material docente para el curso MK:U "AI for Strategic Impact", no como herramienta de diagnostico agricola real. Con 2.261.827 parametros y una precision de validacion de 0.977 en un entrenamiento de solo 3 epocas, es un ejemplo compacto y reproducible de clasificacion de imagenes con transfer learning.

Su relevancia es principalmente educativa y de referencia: demuestra el flujo completo de fine-tuning de un backbone ligero, exportacion a ONNX y safetensors, y publicacion en el Hub con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (google/mobilenet_v2_1.0_224, ajustado) |
| Parametros totales | 2.261.827 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y ONNX) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo emplea MobileNetV2, una red convolucional disenada para inferencia eficiente en dispositivos con recursos limitados, con bloques residuales invertidos y convoluciones separables en profundidad. El backbone google/mobilenet_v2_1.0_224 se ha ajustado mediante transfer learning anadiendo una cabeza de clasificacion de 3 clases.

El entrenamiento se realizo sobre el dataset AI-Lab-Makerere/beans durante 3 epocas con una tasa de aprendizaje de 0.0003 (run "baseline"), alcanzando una precision de validacion de 0.977. No se documenta el numero de tokens ni la composicion completa del dataset, ni el uso de tecnicas como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Clasificacion de imagenes de hojas de judia en tres categorias: angular_leaf_spot, bean_rust y healthy.
- Inferencia ligera apta para entornos con recursos limitados gracias al backbone MobileNetV2.
- Exportacion a ONNX y safetensors para despliegue en distintos runtimes.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de capacidades de vision mas alla de la clasificacion de la imagen de entrada.

## Casos de uso

- Docencia en cursos de IA aplicada: el modelo sirve como ejemplo reproducible de transfer learning con un backbone ligero, permitiendo a estudiantes inspeccionar el flujo completo desde el dataset hasta el despliegue en ONNX.
- Prototipos de clasificacion de imagenes en el aula: permite ilustrar el ciclo de entrenamiento, validacion y publicacion en el Hub con una precision de 0.977 en 3 epocas.
- Pruebas de integracion de modelos ONNX en pipelines de inferencia: al estar exportado a ONNX, puede usarse para validar runtimes como ONNX Runtime en entornos de laboratorio.
- Demostracion de despliegue en dispositivos de bajo consumo: sus 2,26 millones de parametros permiten ejecutarlo en CPU o dispositivos embebidos como ejercicio practico.
- Evaluacion comparativa de tecnicas de aumento de datos o ajuste fino: el run "baseline" documentado sirve como referencia para experimentos posteriores.
- Ejemplo de publicacion de modelos con licencia MIT y metadatos completos en Hugging Face para ensenar buenas practicas de documentacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de validacion (dataset beans) | 0.977 |
| Epocas de entrenamiento | 3 |
| Tasa de aprendizaje | 0.0003 |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, no aplicables a este tipo de modelo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa; el modelo ocupa unos pocos megabytes en disco (tamano del repo 0.0 GB).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090 o inferiores) es mas que suficiente.
- Cabe en cualquier GPU consumer y en dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime, PyTorch, y cualquier runtime compatible con safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smezrit/leaf-classifier | 2.261.827 | no aplica | 0.977 val acc (beans) | MIT | Hugging Face |
| google/mobilenet_v2_1.0_224 | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros clasificadores de hojas | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa detallada con alternativas de la misma categoria.

## Limitaciones y advertencias

- Entrenado con fotos bien iluminadas de un unico dataset; no probado con fotos oscuras, borrosas, de otros cultivos ni de otras regiones.
- No debe usarse para decisiones reales sobre cultivos, segun advierte el propio autor.
- Riesgo de alucinacion o clasificacion erronea fuera de la distribucion del dataset de entrenamiento.
- Restricciones de licencia: MIT, permite uso comercial con atribucion, aunque el proposito declarado es docente.
- Caveat para produccion: la precision de 0.977 corresponde a validacion sobre el mismo dataset; el rendimiento en campo puede degradarse notablemente.
- No incluye informacion sobre sesgos ni sobre el numero de imagenes por clase.

## Enlaces

- Hugging Face: https://huggingface.co/smezrit/leaf-classifier
- Dataset: https://huggingface.co/datasets/AI-Lab-Makerere/beans
- Modelo base: https://huggingface.co/google/mobilenet_v2_1.0_224
