# qualcomm/NAFSSR

## Resumen

NAFSSR es un modelo de visión por computador para superresolución de imágenes en estéreo (image-to-image), implementado en PyTorch y empaquetado por Qualcomm para su despliegue optimizado en dispositivos con aceleradores Qualcomm (Snapdragon y Dragonwing). La model card describe la familia como NAFNet, "diseñada para upscaling ligero y en tiempo real de imágenes", y esta ficha corresponde concretamente a la variante NAFSSR, basada en la implementación de referencia del repositorio `megvii-research/NAFNet`.

El repositorio no distribuye pesos en formato estándar de Hugging Face, sino artefactos precompilados y precompilados para el motor QNN de Qualcomm (formato `PRECOMPILED_QNN_ONNX`), generados con Qualcomm AI Hub Workbench y destinados a chipsets concretos como Snapdragon 8 Elite Gen 5, Snapdragon X Elite o Dragonwing IQ-8275. Es relevante ahora porque permite ejecutar una tarea de restauración y superresolución de imagen en el dispositivo (on-device) sin GPU de servidor, con variantes en precisión `float` y `w8a16`.

La información pública disponible es escasa: el repositorio no detalla número de parámetros, longitud de contexto ni rendimiento numérico en benchmarks. Esta ficha recoge únicamente lo verificado en la model card y los enlaces de la búsqueda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional tipo NAFNet (variante estéreo NAFSSR), no disponible el detalle de capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | `float` y `w8a16` (QNN) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | Precompilado QNN ONNX; exportación mediante Qualcomm AI Hub Models; PyTorch en origen |

## Arquitectura y entrenamiento

NAFSSR se basa en la arquitectura NAFNet, una red convolucional sin funciones de activación no lineales complejas (diseño "no activation function" con bloques NAF-Block y atención simplificada), orientada a tareas de restauración de imagen. En conformidad con el nombre del modelo, la variante NAFSSR extiende el esquema para superresolución estéreo, es decir, procesa un par de imágenes (izquierda y derecha) para generar una imagen de mayor resolución. La model card la presenta como una solución "ligera y de tiempo real" para upscaling.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento (no aplica), composición del dataset, uso de RLHF o DPO ni innovaciones de decodificación. Tampoco se detalla el tamaño de entrada/salida esperado ni el factor de escala exacto. El entrenamiento y la implementación de referencia proceden del proyecto NAFNet de Megvii Research, y Qualcomm ha realizado la compilación, perfilado y exportación para el runtime QNN.

## Capacidades

- Superresolución de imágenes a partir de entrada estéreo (image-to-image).
- Restauración y mejora de nitidez en imágenes de baja resolución.
- Procesamiento de imagen on-device en chipsets Qualcomm mediante QNN y ONNX Runtime.
- Exportación con configuraciones personalizadas a través de la librería Qualcomm AI Hub Models.
- No es un modelo de texto: no genera lenguaje, ni soporta tool calling, ni razonamiento multi-step, ni capacidades multilingües.
- No se documentan capacidades de visión superior (detección, segmentación) fuera de la tarea de superresolución.

## Casos de uso

- Upscaling en cámara de smartphone: el modelo procesa el par estéreo capturado por dos sensores para generar una imagen de mayor resolución directamente en el dispositivo, aprovechando la NPU del Snapdragon.
- Mejora de imágenes en apps de edición móvil: se usa como etapa previa al guardado o la compresión para recuperar detalle en fotos de baja resolución sin enviar datos a servidor.
- Preprocesado para pipelines de visión en dispositivos de borde: en cámaras de vigilancia o robótica con chipset Qualcomm, aplicar superresolución antes de la inferencia de un detector mejora la resolución efectiva sin cambiar el sensor.
- Restauración en dispositivos portátiles con Dragonwing (por ejemplo, equipos industriales o IoT) donde no existe GPU de servidor y la latencia debe mantenerse baja.
- Procesamiento offline en móvil: al ser un modelo precompilado que corre en NPU, permite la mejora de galerías o reconversión de capturas sin conexión.
- Integración en herramientas OCR o análisis de documentos en móvil: la superresolución previa al OCR aumenta la legibilidad de texto capturado con poca luz o baja resolución.
- Prototipado y benchmarking en Qualcomm AI Hub Workbench: sirve para perfilar el modelo en dispositivos hospedados y validar la viabilidad antes de integrarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección de "performance summary" con métricas por dispositivo, pero los valores numéricos no aparecen en la información proporcionada.

## Requisitos de hardware

- Entrada: artefactos precompilados para chipsets Qualcomm concretos (Snapdragon 8 Elite Gen 5/Gen 6, Snapdragon X2 Elite, X Elite, X Plus 8-Core, 8 Gen 1, Dragonwing IQ-8275, IQ-9075, QCS8550 proxy).
- Runtimes: QAIRT 2.51 y ONNX Runtime 1.30.0 según las tablas de la model card.
- Precisión: versiones `float` y `w8a16`.
- No está documentado el requisito de VRAM ni el tamaño en disco de los ficheros de pesos.
- No se indica si el modelo puede ejecutarse en GPUs de consumidor como RTX 4090: los artefactos disponibles están orientados a QNN, aunque el código PyTorch de origen podría ejecutarse en GPU, sin datos de latencia.
- Opciones de despliegue documentadas: Android con QNN, exportación mediante Qualcomm AI Hub Models v0.70.0 y compilación con Qualcomm AI Hub Workbench.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto | Licencia | Estado en la información |
|---|---|---|---|---|---|
| NAFSSR (este) | Superresolución estéreo imagen | no disponible | no aplica | MIT | Precompilados QNN disponibles |
| NAFNet (referencia Megvii) | Restauración de imagen | no disponible | no aplica | no disponible | Repositorio de implementación citado |
| NAFSSR (repositorio Megvii) | Superresolución estéreo | no disponible | no aplica | no disponible | Implementación de referencia |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos ni cobertura de dominios de imagen; se desconoce su comportamiento fuera de las condiciones de entrenamiento.
- Riesgo de artefactos de alucinación de detalle en regiones de baja información tras la superresolución.
- Los artefactos distribuidos están restringidos a hardware Qualcomm concreto y a versiones de SDK concretas (QAIRT 2.51, ONNX Runtime 1.30.0); la portabilidad a otros aceleradores no está documentada.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones de licencia de los pesos originales de NAFNet y de los artefactos precompilados.
- El tamaño de entrada y de salida no está especificado en la información disponible, lo que obliga a consultar la librería Qualcomm AI Hub Models para la configuración exacta.
- No hay datos de rendimiento ni de precisión (PSNR/SSIM) en el material disponible; se recuerda no usar el modelo en producción sin una evaluación local.
- El modelo requiere pares de imágenes estéreo; no está documentado su desempeño con entrada monocula.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/NAFSSR
- Implementación de referencia NAFNet (Megvii): https://github.com/megvii-research/NAFNet
- Librería Qualcomm AI Hub Models (v0.70.0): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/nafssr
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper citado en los tags (arXiv:2204.08714): https://arxiv.org/abs/2204.08714
- Qualcomm (web corporativa): https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
