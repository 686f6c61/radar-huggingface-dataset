# shayan4li/final_dfu_model

## Resumen

El modelo `shayan4li/final_dfu_model` es un modelo de segmentación de imágenes entrenado para la detección binaria de úlceras de pie diabético (diabetic foot ulcers, DFU). Lo desarrolla el usuario de Hugging Face shayan4li y se publica bajo la librería PyTorch con el pipeline `image-segmentation`. Se trata de una red U-Net con encoder EfficientNet-B3, una combinación habitual en segmentación médica por su buen equilibrio entre precisión y coste computacional.

El problema que resuelve es la delimitación automática de la región de la úlcera en fotografías clínicas del pie, una tarea relevante para el seguimiento de la cicatrización y la medición objetiva del área de la herida. El modelo se ha entrenado sobre el conjunto de datos DFUC2022 y reporta en validación un Dice de 0,8688 y un IoU de 0,7680, métricas propias de un sistema de segmentación médica funcional.

Es relevante por su especialización: frente a modelos de segmentación generalistas, este se ajusta a un dominio clínico concreto. No obstante, la información publicada es escasa (sin licencia, sin idiomas, sin detalles de entrenamiento más allá de la época y las métricas), lo que limita su adopción en producción sin una validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder EfficientNet-B3 (segmentation_models_pytorch) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en fp32) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pth) |

## Arquitectura y entrenamiento

La arquitectura es una U-Net con backbone EfficientNet-B3, construida con la librería `segmentation_models_pytorch` (identificador `tu-efficientnet_b3`). La entrada es una imagen RGB redimensionada con relleno (padding) a 256x256 píxeles y normalizada con la media y desviación típica de ImageNet. La salida es un único canal de logits al que se aplica una sigmoide y un umbral de 0,5 para obtener la máscara binaria de la úlcera.

El entrenamiento se realizó sobre el conjunto DFUC2022 (Diabetic Foot Ulcer Challenge 2022). La model card indica que la mejor época fue la 36, pero no detalla el número de tokens, la composición exacta del dataset, la función de pérdida ni si hubo aumentos de datos o ajuste fino adicional. Tampoco se especifica si se aplicaron técnicas de regularización o validación cruzada. La información sobre el proceso de entrenamiento es, por tanto, mínima.

## Capacidades

- Segmentación binaria de imágenes: genera una máscara de la región de la úlcera a partir de una fotografía RGB del pie.
- Especialización en un dominio clínico concreto: úlceras de pie diabético del conjunto DFUC2022.
- Entrada de imagen RGB a 256x256 con normalización ImageNet.
- Salida de logits de un canal con umbralización a 0,5 para obtener la máscara.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio o vídeo.

## Casos de uso

- Seguimiento de la cicatrización de úlceras: el modelo segmenta la úlcera en fotografías seriadas y permite calcular el área afectada en cada visita, lo que facilita medir la evolución objetiva de la herida.
- Triaje asistido en consulta: a partir de una foto del pie, el sistema genera una máscara que ayuda al personal sanitario a delimitar la lesión y priorizar casos.
- Documentación clínica automatizada: la máscara generada puede almacenarse junto con la imagen para auditoría y comparación entre revisiones.
- Investigación en DFU: sirve como línea base o componente de un pipeline de análisis de imágenes del challenge DFUC2022 para reproducir o comparar resultados.
- Telemedicina: en entornos con recursos limitados, el modelo puede ejecutarse en CPU o GPU modesta para preprocesar imágenes enviadas por el paciente antes de la revisión médica.
- Preetiquetado para anotación: las máscaras predichas pueden usarse como propuesta inicial que un especialista corrige, acelerando la creación de nuevos datasets.

## Benchmarks y rendimiento

| Metrica | Valor (validacion) |
|---|---|
| Dice | 0,8688 |
| IoU | 0,7680 |
| Precision | 0,8735 |
| Recall | 0,8641 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con exactitud; por el tamaño del repositorio (0,2 GB) y la arquitectura U-Net + EfficientNet-B3, cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; una RTX 3060 o superior es suficiente. También puede ejecutarse en CPU para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 4 GB o más.
- Opciones de despliegue: PyTorch nativo, TorchScript, ONNX Runtime o un servicio REST con FastAPI. No se proporcionan pesos en formatos como GGUF u Ollama, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shayan4li/final_dfu_model | U-Net + EfficientNet-B3 | Segmentación DFU | Imagen 256x256 | no disponible | Hugging Face |
| Alternativas de segmentación médica (p. ej. nnU-Net) | U-Net adaptativa | Segmentación médica general | Variable | generalmente open source | Repositorios públicos |
| SAM (Segment Anything) | Transformer | Segmentación general | Imagen de alta resolución | Apache 2.0 (versión base) | Meta AI |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial ni la redistribución; es imprescindible contactar con el autor antes de usarlo en producción.
- Entrenado exclusivamente sobre DFUC2022: puede generalizar mal a imágenes de otras cámaras, condiciones de iluminación o poblaciones distintas.
- Riesgo de falsos positivos y negativos en lesiones atípicas o de bajo contraste; el umbral fijo de 0,5 no está calibrado para todos los escenarios.
- No es un dispositivo médico: no debe usarse para diagnóstico autónomo sin validación clínica y supervisión profesional.
- Información de entrenamiento incompleta: sin detalles sobre aumentos de datos, partición train/val/test ni posible fuga de datos, lo que dificulta evaluar su robustez real.
- Sin soporte de texto, tool calling ni agentes: no es adecuado para tareas de lenguaje.
- Sesgos conocidos: no documentados; al tratarse de un dataset clínico concreto, puede reflejar sesgos demográficos o de adquisición de imágenes del conjunto DFUC2022.

## Enlaces

- Hugging Face: https://huggingface.co/shayan4li/final_dfu_model
- Repositorio de segmentation_models_pytorch: https://github.com/qubvel/segmentation_models.pytorch
- DFUC2022 Challenge: https://dfuc2022.grand-challenge.org/
