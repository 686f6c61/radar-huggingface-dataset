# shadow-cann/hispark-modelzoo-squeezenet1-1

## Resumen

SqueezeNet1_1 es un modelo de clasificación de imágenes convolucional ligero, incluido en el catálogo oficial de modelos (model zoo) de HiSpark para plataformas HiSilicon. Lo distribuye el usuario shadow-cann como espejo del portal de desarrolladores de HiSilicon, y deriva de la arquitectura SqueezeNet v1.1 de la que existe una referencia de licencia en el repositorio de PyTorch Vision. El modelo está pensado para ejecutarse en NPU/SVP de chips Hi3403V100 y Hi3516CV610 bajo OpenHarmony y Linux.

La arquitectura SqueezeNet se basa en tres estrategias para reducir coste computacional sin degradar severamente la precisión: sustituir filtros 3x3 por filtros 1x1, reducir el número de canales de entrada a los filtros 3x3 y posponer las operaciones de downsampling. En esta variante, la model card indica 1.235M parámetros y 0.715 GFLOPs con entrada de 224x224, lo que la sitúa como opción muy compacta para clasificación en dispositivos con recursos limitados.

Es relevante porque el repositorio ofrece ficheros `.om` ya compilados para los NPU objetivo en lugar de pesos PyTorch, lo que facilita el despliegue en placas con Hi3403V100 o Hi3516CV610. La model card aclara explícitamente que el modelo es solo para aprendizaje y evaluación, no para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN SqueezeNet v1.1 (fire modules con filtros 1x1 y 3x3) |
| Parametros totales | 1.235M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada 224x224) |
| Tipos de cuantizacion | A8W8 (INT8) y FP16 según fichero compilado |
| Idiomas soportados | zh (campo de la model card); no aplica a la tarea de clasificación |
| Licencia | no disponible (referencia a licencia de PyTorch Vision v0.14.0 en upstream) |
| Formato de pesos | .om (modelo compilado para NPU HiSilicon); framework fuente PyTorch |

## Arquitectura y entrenamiento

SqueezeNet1_1 emplea la arquitectura SqueezeNet v1.1, una red convolucional de tamaño reducido organizada en módulos *fire* que combinan una capa *squeeze* de convolución 1x1 con una capa *expand* que concatena convoluciones 1x1 y 3x3. El objetivo declarado en la model card es maximizar la velocidad de inferencia sin reducir drásticamente la precisión, mediante el reemplazo de convoluciones 3x3 por 1x1, la reducción de canales en las mismas y el retraso de las operaciones de downsampling.

La información proporcionada no detalla el conjunto de datos de entrenamiento, el número de tokens o imágenes vistas, ni si se aplicó ajuste fino, destilación o cuantización posterior. Los ficheros distribuidos son modelos compilados (`.om`) generados para los NPU Hi3403V100 (variantes SVP_NNN y NNN) y Hi3516CV610 (variante SVPNNN), en cuantización A8W8 en los dos primeros y FP16 en la variante NNN. No se especifica si existieron procesos de calibración de cuantización.

## Capacidades

- Clasificación de imágenes (categoría declarada: "分类") con entrada 224x224.
- Inferencia sobre NPU HiSilicon: Hi3403V100 (SVP_NNN y NNN) y Hi3516CV610 (SVPNNN).
- Ejecución en OpenHarmony y Linux.
- Distribución en formato compilado `.om`, listo para el runtime correspondiente de HiSilicon.
- No dispone de capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso, matemáticas, código ni multimodalidad texto-imagen.

## Casos de uso

- Clasificación en dispositivos con NPU Hi3403V100: se puede integrar el `.om` con cuantización A8W8 en la variante SVP_NNN para inferencia de baja latencia en placas embebidas con memoria restringida, aprovechando los 1.235M de parámetros.
- Prototipado en OpenHarmony: usar el modelo compilado como ejemplo de pipeline de clasificación en aplicaciones OpenHarmony con Hi3516CV610, para validar el flujo de carga y ejecución de `.om`.
- Estudio de arquitecturas eficientes: usar SqueezeNet1_1 como referencia docente para comparar coste computacional (0.715 GFLOPs) frente a redes más grandes en ejercicios de ingeniería de modelos.
- Validación de cuantización A8W8 frente a FP16: comparar la variante `squeezenet_3403_svp_nnn` (A8W8) con `squeezenet_3403_nnn` (FP16) para medir pérdida de precisión y ganancia en rendimiento.
- Clasificación embebida de bajo consumo en Hi3516CV610: desplegar la variante SVPNNN en dispositivos de visión sometidos a estrictas restricciones de memoria y potencia.
- Evaluación de runners de NPU: emplear los tres ficheros `.om` como batería de pruebas para certificar el soporte de modelos clasificados por HiSilicon en el entorno de destino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Computación objetivo: NPU Hi3403V100 (SVP_NNN y NNN) y Hi3516CV610 (SVPNNN); no se indican otros aceleradores.
- VRAM/memoria: no disponible cifra explícita; el tamaño del modelo (1.235M parámetros) y los formatos A8W8/FP16 implican un consumo reducido, pero la memoria efectiva depende del NPU y del runtime.
- GPU de consumo: no aplica; el repositorio contiene modelos compilados `.om` orientados a NPU HiSilicon, no pesos para GPU.
- Opciones de despliegue: runtime de NPU HiSilicon bajo OpenHarmony o Linux; no hay ficheros GGUF, safetensors ni ONNX en el repositorio (el tag `onnx` aparece en metadatos pero no se listan archivos con esa extensión).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| SqueezeNet1_1 (este repo) | 1.235M | 224x224 | A8W8, FP16 | no disponible (ref. PyTorch Vision) | `.om` |
| SqueezeNet v1.1 (PyTorch Vision) | no disponible en la información | no disponible | FP32/FP16 típicos en PyTorch | BSD (referencia upstream) | pesos PyTorch |
| Alternativas CNN ligeras (p.ej., MobileNet) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de benchmarks ni de especificaciones detalladas de modelos comparables para una comparativa cuantitativa.

## Limitaciones y advertencias

- La model card aclara que el modelo es solo para aprendizaje y evaluación ("仅供学习", "仅供学习评估"); no se declara apto para producción.
- Licencia no disponible en el repositorio; la referencia upstream apunta a la licencia de PyTorch Vision v0.14.0, pero se desconoce si cubre los ficheros `.om` derivados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y mantenimiento no verificables.
- Sin resultados de benchmarks publicados; la precisión de clasificación real no está cuantificada en la información.
- Específico para NPU HiSilicon y entornos OpenHarmony/Linux; no es portable a GPU estándar sin recompilación.
- Directorio con tamaño 0.0 GB en Hugging Face según la información, a pesar de listar ficheros `.om` en la model card; conviene comprobar la integridad de los ficheros.
- Riesgo de alucinación: no aplica (modelo de visión), pero sí existe riesgo de clasificación errónea fuera de la distribución de entrenamiento, que no está documentada.
- Restricciones de idioma: el campo `language: zh` no describe la tarea; las etiquetas de clase no están documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-squeezenet1-1
- Portal card (espejo): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=loj8pbd0v000
- Repositorio upstream: https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/classification/SqueezeNet1_1
- Referencia de licencia: https://github.com/pytorch/vision/blob/v0.14.0/LICENSE
