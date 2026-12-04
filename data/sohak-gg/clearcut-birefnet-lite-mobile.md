# sohak-gg/clearcut-birefnet-lite-mobile

## Resumen

clearcut-birefnet-lite-mobile es una reexportación en ONNX del modelo BiRefNet_lite de ZhengPeng7, publicada por el usuario sohak-gg para la aplicación ClearCut AI. No es un modelo nuevo ni reentrenado: los pesos son idénticos a los del BiRefNet_lite original y los cambios se limitan a reescrituras de grafo y cuantización que reducen drásticamente el pico de memoria en inferencia sobre CPU de teléfono. Su tarea es la segmentación dicotómica de imagen de alta resolución, en la práctica, la separación de primer plano y fondo (background removal) a 1024×1024 píxeles.

La relevancia de esta ficha es doble. Por un lado, demuestra una técnica de optimización de despliegue reproducible: convoluciones deformables calculadas tap a tap mediante GridSample más convolución 1×1, concatenaciones ASPP reescritas como sumas y proyecciones equivalentes, y pesos convolucionales en int8 por canal de salida. El resultado es un binario ONNX de 80,3 MB con un pico de memoria de aproximadamente 1 GB frente a los 9 GB de la exportación ONNX publicada del modelo original.

Por otro lado, ilustra un patrón de distribución habitual en el ecosistema: derivados móviles de modelos de segmentación con licencia permisiva (MIT) que se integran en aplicaciones de consumo. El propio autor reconoce la autoría original de Peng Zheng et al. y reproduce la licencia MIT. No hay datos publicados sobre idiomas, benchmarks propios ni parámetros totales del modelo en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BiRefNet (segmentación dicotómica de imagen con referencia bilateral), exportada a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantización | Pesos de convolución en int8 por canal de salida; pesos de MatMul en fp16; constantes plegadas offline; entrada y salida en float32 |
| Idiomas soportados | no disponible (no aplica: modelo de imagen) |
| Licencia | MIT (heredada de BiRefNet, copyright 2024 ZhengPeng) |
| Formato de pesos | ONNX (opset 17), fichero `birefnet_lite_mobile.onnx` de 80.353.891 bytes |

## Arquitectura y entrenamiento

La arquitectura subyacente es BiRefNet, presentada en el artículo "Bilateral Reference for High-Resolution Dichotomous Image Segmentation" (Zheng et al., CAAI Artificial Intelligence Research, 2024). Se trata de una red de segmentación que produce una máscara de primer plano a resolución completa a partir de una imagen RGB de 1024×1024, con normalización ImageNet (media [0.485, 0.456, 0.406], desviación [0.229, 0.224, 0.225]) y salida de un canal con sigmoide ya aplicada. El autor de esta reexportación no aporta detalles sobre el dataset de entrenamiento original, el número de tokens o imágenes vistas, ni sobre si hubo ajuste fino; esa información corresponde al trabajo de BiRefNet y no se reproduce en la model card.

La innovación de esta versión es exclusivamente de despliegue. Las convoluciones deformables se calculan tap a tap (GridSample más convolución 1×1) en lugar de materializar las K×K muestras simultáneamente; la concatenación ASPP y la cabeza a resolución completa se reescriben como sumas y proyecciones equivalentes. El autor afirma equivalencia matemática con el modelo PyTorch original (diferencia máxima de aproximadamente 1e-9 sobre entrada aleatoria) y una diferencia absoluta media de 0,0003 frente a la exportación fp32. El runtime objetivo es ONNX Runtime 1.28 en CPU con opset 17, con la advertencia de desactivar el optimizador ConstantFolding de ORT, ya que su plegado reordena la ejecución y eleva el pico de memoria.

## Capacidades

- Segmentación de primer plano a 1024×1024 con salida de probabilidad por píxel.
- Eliminación de fondo (background removal) de imágenes fijas.
- Generación de máscaras de alta resolución aptas para composición y recorte.
- Inferencia íntegra en dispositivo (on-device), sin subida de imágenes a servidores.
- Ejecución en CPU mediante ONNX Runtime, sin requisito de GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente visual de segmentación.
- No dispone de modo thinking, visión descriptiva, audio ni capacidades multilingües.

## Casos de uso

- Eliminación de fondo en aplicaciones móviles de fotografía: el modelo procesa la imagen localmente con un pico de aproximadamente 1 GB, adecuado para un teléfono de gama media-alta, y evita enviar fotos personales a la nube.
- Generación de avatares y fotos de perfil: la máscara de primer plano a 1024×1024 permite recortar al sujeto y componerlo sobre fondos nuevos con bordes de calidad suficiente para redes sociales.
- Catálogos de producto en comercio electrónico: separar el producto del fondo para uniformizar imágenes de tienda; la resolución nativa de 1024×1024 cubre la mayoría de fichas de producto sin reescalado.
- Edición fotográfica de escritorio o web: integrar el ONNX en un pipeline de posprocesado (recorte, sustitución de fondo, sombras) usando ONNX Runtime en CPU, sin dependencia de GPU.
- Preprocesado para otros modelos de visión: usar la máscara como paso previo para aislar el sujeto antes de clasificación, detección o reconocimiento, reduciendo ruido de fondo.
- Aplicaciones de privacidad por diseño: procesamiento en dispositivo en herramientas de documentos o videollamadas donde no se permite exfiltrar imágenes a servidores externos.
- Prototipado rápido en entornos sin GPU: al ser un único fichero ONNX de 80 MB con runtime CPU, se puede desplegar en contenedores ligeros o en el navegador mediante ONNX Runtime Web (sujeto a validación del autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de fidelidad de la reexportación: diferencia máxima de aproximadamente 1e-9 frente a PyTorch sobre entrada aleatoria y diferencia absoluta media de 0,0003 frente a la exportación fp32. No hay datos de IoU, mIoU, F-measure ni latencia medidos sobre datasets públicos.

## Requisitos de hardware

- VRAM: no aplica en el caso de uso previsto; el modelo está pensado para CPU. El pico de memoria declarado es de aproximadamente 1 GB con ONNX Runtime en CPU a 1024×1024.
- GPU recomendadas: no disponibles. Cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT) podría ejecutarlo, pero el autor no publica cifras.
- GPU de consumo: el modelo cabe en memoria de cualquier GPU de consumo moderna por tamaño (80 MB de pesos), aunque no se han publicado cifras de latencia ni compatibilidad probada.
- Despliegue: ONNX Runtime 1.28 en CPU, opset 17, con la configuración `optimization.disable_specified_optimizers=ConstantFolding`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clearcut-birefnet-lite-mobile | Segmentación (BiRefNet_lite reexportado) | 1024×1024 | ONNX, CPU, ~1 GB pico | MIT | Hugging Face (sohak-gg) |
| BiRefNet_lite (original) | Segmentación | 1024×1024 | PyTorch y ONNX publicado, ~9 GB pico en ONNX | MIT | Hugging Face (ZhengPeng7) |
| BiRefNet (completo) | Segmentación | Alta resolución | PyTorch | MIT | Hugging Face (ZhengPeng7) |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada. La diferencia principal entre el derivado y el original es el consumo de memoria y el formato de despliegue, no la calidad de segmentación, ya que los pesos son los mismos.

## Limitaciones y advertencias

- Es un derivado, no un modelo nuevo: cualquier limitación del BiRefNet_lite original se hereda sin cambios.
- La cuantización int8 en pesos de convolución y fp16 en MatMul introduce una diferencia media de 0,0003 frente a fp32; en casos límite puede afectar a bordes finos o detalles de bajo contraste.
- El modelo está especializado en segmentación dicotómica de primer plano; no sirve para segmentación semántica multi-clase ni para tareas de lenguaje.
- No hay información sobre sesgos del dataset de entrenamiento original ni sobre su comportamiento en distintos grupos demográficos, tipos de piel, iluminación o fondos complejos.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí de falsos positivos o negativos en la máscara (por ejemplo, confundir sombras o reflejos con primer plano).
- La licencia MIT permite uso comercial y modificación, siempre que se conserve el aviso de copyright original; el autor reproduce dicho aviso en la model card.
- El modelo no ha sido validado de forma independiente según la información disponible; las cifras de memoria y fidelidad son declaraciones del autor.
- La configuración de ONNX Runtime es sensible: desactivar ConstantFolding es obligatorio para no disparar el pico de memoria, lo que puede sorprender a quien despliegue con la configuración por defecto.
- No se especifican requisitos de versión mínima de sistema operativo móvil ni pruebas en dispositivos concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sohak-gg/clearcut-birefnet-lite-mobile
- Modelo base BiRefNet_lite: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Repositorio de código de BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- Artículo: Zheng, P., Gao, D., Fan, D.-P., Liu, L., Laaksonen, J., Ouyang, W., Sebe, N. "Bilateral Reference for High-Resolution Dichotomous Image Segmentation", CAAI Artificial Intelligence Research, vol. 3, 9150038, 2024.
