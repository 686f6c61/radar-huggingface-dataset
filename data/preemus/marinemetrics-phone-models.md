# Preemus/marinemetrics-phone-models

## Resumen
MarineMetrics phone models es un repositorio de modelos convertidos a ONNX desarrollado por el usuario Preemus, pensado exclusivamente para que las aplicaciones móviles de MarineMetrics los descarguen. No es un modelo entrenado desde cero, sino una conversión derivada de `imageomics/bioclip-2.5-vith14`, un modelo de clasificación de imágenes en contexto cero (zero-shot) basado en CLIP, orientado originalmente a organismos y ecosistemas marinos. Se publicó el 26 de diciembre de 2026 bajo licencia MIT y ocupa 0,6 GB en el repositorio.

Su relevancia es limitada fuera del contexto de la aplicación: tiene 0 descargas y 0 likes, y el propio autor indica que no está pensado para uso general. Los tags indican el pipeline `zero-shot-image-classification`, la librería `onnx` y la región `us`. No hay información sobre parámetros, contexto, idiomas ni datos de entrenamiento en la información disponible.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: imageomics/bioclip-2.5-vith14, convertido a ONNX) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (formato ONNX; no se detalla cuantización) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
El repositorio contiene pesos ONNX convertidos de `imageomics/bioclip-2.5-vith14`, un modelo de la familia BioCLIP 2.5 de Imageomics con backbone ViT-H/14 y arquitectura CLIP (codificador de imagen y codificador de texto entrenados de forma contrastiva). No se ha entrenado ningún modelo nuevo en este repositorio: el autor declara explícitamente que está "convertido de otro modelo, no entrenado por nosotros".

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni de innovaciones técnicas específicas de esta conversión. El tamaño del repositorio es de 0,6 GB.

## Capacidades
- Clasificación de imágenes en contexto cero (zero-shot image classification), según el pipeline declarado.
- Compatibilidad con el formato ONNX, orientado a inferencia en aplicaciones móviles.
- No hay información sobre generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, capacidades multilingües ni modos especiales como thinking mode.

## Casos de uso
- Clasificación de imágenes en aplicaciones móviles de MarineMetrics: el modelo se descarga desde la app para clasificar imágenes de organismos marinos en el dispositivo sin necesidad de conexión, gracias a su formato ONNX y su tamaño de 0,6 GB.
- Identificación de especies marinas en contexto cero: al derivar de BioCLIP 2.5, puede asignar etiquetas textuales a imágenes sin reentrenamiento, lo que encaja en aplicaciones de campo con taxonomía variable.
- Procesamiento en el borde (edge): el formato ONNX permite ejecutarlo en dispositivos móviles con runtimes como ONNX Runtime, reduciendo la dependencia de servidores.
- Filtrado previo de imágenes en la app: puede descartar o etiquetar imágenes antes de enviarlas a un backend más pesado.
- Integración en pipelines de análisis de biodiversidad: serviría como paso de clasificación rápida en flujos que procesan conjuntos de imágenes marinas.
- Uso educativo o de divulgación: en una app de identificación de fauna marina, el modelo puede ofrecer sugerencias de etiqueta a partir de una foto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; el repositorio ONNX ocupa 0,6 GB, lo que sugiere que puede ejecutarse en memoria de dispositivos con ese orden de magnitud, pero no hay cifras oficiales.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (el formato ONNX y el tamaño apuntan a ejecución en dispositivos móviles o equipos modestos, sin confirmación).
- Opciones de despliegue: ONNX Runtime (formato declarado); no hay información sobre vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Tipo | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MarineMetrics phone models | Conversión ONNX de BioCLIP 2.5 ViT-H/14 | ONNX | MIT | Hugging Face, 0 descargas | No pensado para uso general |
| imageomics/bioclip-2.5-vith14 | Modelo base BioCLIP 2.5 ViT-H/14 | No disponible | No disponible | Hugging Face | Origen de la conversión |
| Otros modelos CLIP de clasificación zero-shot | No disponible | No disponible | No disponible | No disponible | No hay datos para comparar |

## Limitaciones y advertencias
- El autor indica explícitamente que no está pensado para uso general; su propósito es ser descargado por las apps móviles de MarineMetrics.
- Es una conversión de otro modelo y no se ha entrenado por el autor; la calidad y el comportamiento dependen del modelo base.
- No hay información sobre sesgos, riesgo de alucinación, cobertura de idiomas ni limitaciones de contexto.
- La licencia MIT de la conversión no implica necesariamente las mismas condiciones que la del modelo base; no se detalla la licencia original en la información disponible.
- En producción, conviene verificar compatibilidad del ONNX con el runtime móvil objetivo y validar el comportamiento en el dominio concreto de la aplicación.
- Sin descargas ni validación comunitaria (0 descargas, 0 likes), el soporte y la estabilidad están sin contrastar.

## Enlaces
- Hugging Face: https://huggingface.co/Preemus/marinemetrics-phone-models
- Modelo base: https://huggingface.co/imageomics/bioclip-2.5-vith14
