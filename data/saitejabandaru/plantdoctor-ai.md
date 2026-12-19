# saitejabandaru/plantdoctor-ai

## Resumen

PlantDoctor-AI es un modelo de clasificación de imágenes desarrollado por Sai Teja Bandaru (publicado originalmente en Kaggle y replicado en Hugging Face) para la detección automática de enfermedades en hojas de plantas. Clasifica 38 clases correspondientes a enfermedades y estados sanos en 14 especies de cultivo, partiendo de una única imagen de hoja.

El repositorio ofrece dos variantes de arquitectura: un Vision Transformer ViT-Base/16 de aproximadamente 86 millones de parámetros, orientado a pipelines de diagnóstico de alta precisión, y un EfficientNet-B0 de unos 5,3 millones de parámetros, pensado para dispositivos móviles y edge. Ambas se entrenaron sobre el dataset PlantVillage, con más de 54.000 imágenes etiquetadas.

Su relevancia práctica reside en la disponibilidad de exportaciones a ONNX y TorchScript, que permiten integrar el modelo en C++, ONNXRuntime, WebAssembly y aplicaciones móviles sin dependencias de PyTorch, lo que facilita su despliegue en escenarios agrícolas con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-Base/16 y EfficientNet-B0 (dos variantes) |
| Parametros totales | ~86 M (ViT-Base/16); ~5,3 M (EfficientNet-B0) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state_dict (.pt), TorchScript (.ptc) y ONNX (.onnx y .onnx.data) |

## Arquitectura y entrenamiento

PlantDoctor-AI ofrece dos backbones de visión por computador. La variante principal es un ViT-Base/16 con parche de 16x16 y una cabeza de clasificación lineal de 768 entradas a 38 salidas, sustituyendo la cabeza original de ImageNet. La segunda variante es un EfficientNet-B0 con cabeza clasificadora de 1280 a 38 salidas. Ambas procesan imágenes de entrada de 224x224 píxeles en tres canales RGB y devuelven logits de 38 clases.

El entrenamiento se realizó mediante fine-tuning sobre el dataset PlantVillage, compuesto por más de 54.000 imágenes de hojas sanas y enfermas etiquetadas por expertos. La model card no detalla el número exacto de tokens o épocas, la composición precisa del conjunto de entrenamiento, ni si se aplicaron técnicas de aumento de datos, regularización o ajuste fino con datos adicionales. Tampoco se documenta el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un modelo de clasificación de imágenes.

## Capacidades

- Clasificación de imágenes de hojas en 38 clases que cubren enfermedades y estados sanos de 14 especies de cultivo.
- Detección de enfermedades vegetales a partir de una única imagen de hoja.
- Inferencia en PyTorch, TorchScript (API de C++) y ONNXRuntime.
- Exportación compatible con WebAssembly para ejecución en navegador.
- Ejecución en dispositivos móviles y edge mediante la variante EfficientNet-B0.
- Salida en forma de logits de 38 clases, apta para pipelines de clasificación con softmax posterior.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente de visión).

## Casos de uso

- Diagnóstico agrícola en campo: una aplicación móvil que capture una foto de hoja y ejecute la variante EfficientNet-B0 en el dispositivo puede identificar la enfermedad sin conexión a internet, gracias a sus 5,3 millones de parámetros y a la exportación ONNX.
- Sistemas de monitorización en invernadero: cámaras fijas que envían imágenes a un servicio con ONNXRuntime o TorchScript pueden clasificar hojas de forma continua y alertar de brotes, aprovechando la variante ViT-Base/16 para mayor precisión.
- Asistencia a agricultores mediante aplicaciones web: la exportación a WebAssembly permite ejecutar el modelo en el navegador del usuario sin subir imágenes a un servidor, lo que reduce latencia y mejora la privacidad.
- Integración en drones agrícolas: la variante EfficientNet-B0 puede desplegarse en hardware embebido con recursos limitados para inspeccionar cultivos durante vuelos de reconocimiento.
- Investigación agronómica: el modelo sirve como línea base reproducible (con DOI de Kaggle y licencia Apache 2.0) para comparar clasificadores de enfermedades en el dataset PlantVillage.
- Pipelines de control de calidad en viveros: clasificación automática de lotes de plantas para detectar ejemplares enfermos antes de su distribución, usando la variante ViT-Base/16 en servidores con GPU.
- Educación y divulgación: aplicación de demostración que explica al usuario la enfermedad detectada a partir de una imagen, ejecutándose íntegramente en el navegador vía ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, exactitud, F1 ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, un ViT-Base/16 de ~86 M de parámetros en FP32 ocupa aproximadamente 344 MB de pesos, y un EfficientNet-B0 de ~5,3 M ocupa unos 21 MB; el pico de memoria durante la inferencia depende del tamaño de lote y del runtime.
- GPU recomendadas: no especificadas por el autor. La variante ViT-Base/16 es adecuada para GPU de servidor (A100, H100, L4) o GPU de consumo (RTX 4090, RTX 3090) en pipelines de alta precisión; la variante EfficientNet-B0 está pensada para CPU, móviles y edge.
- Cabe en GPU de consumo: sí, ambas variantes caben en cualquier GPU de consumo moderna; la EfficientNet-B0 puede ejecutarse incluso en CPU.
- Opciones de despliegue: PyTorch, TorchScript (API de C++), ONNXRuntime y WebAssembly. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlantDoctor-AI (ViT-Base/16) | ~86 M | Imagen 224x224, 38 clases | No disponible | Apache 2.0 | Hugging Face y Kaggle |
| PlantDoctor-AI (EfficientNet-B0) | ~5,3 M | Imagen 224x224, 38 clases | No disponible | Apache 2.0 | Hugging Face y Kaggle |
| Otros clasificadores de PlantVillage | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparativas con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo se entrenó exclusivamente sobre PlantVillage, un dataset con condiciones de iluminación y fondo controlados; su rendimiento en imágenes de campo con fondos complejos, oclusiones o iluminación variable no está documentado.
- No se han publicado métricas de precisión, sensibilidad ni especificidad, por lo que no es posible evaluar su fiabilidad clínica o agronómica sin validación propia.
- El riesgo de alucinación se manifiesta como clasificaciones erróneas: el modelo siempre devuelve una de las 38 clases, incluso ante imágenes que no correspondan a ninguna de ellas.
- La cobertura se limita a 14 especies de cultivo y 38 clases; enfermedades o cultivos fuera de ese conjunto no serán reconocidos correctamente.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan cláusulas adicionales ni garantías del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no incluye información sobre sesgos, validación externa ni limitaciones conocidas.
- No se documenta el preprocesamiento exacto (normalización, redimensionado) esperado por el modelo; el código de ejemplo usa tensores aleatorios de 224x224, pero conviene verificar la normalización empleada durante el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/saitejabandaru/plantdoctor-ai
- Kaggle (publicación original): https://www.kaggle.com/models/saitejabandaruin/plantdoctor-ai
- DOI de Kaggle: https://doi.org/10.34740/kaggle/m/743865
- ORCID del autor: https://orcid.org/0009-0006-7797-2635
