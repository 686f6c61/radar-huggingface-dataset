# openmirlab/beat-this-onnx

## Resumen

Beat This! ONNX es una exportación a formato ONNX de las redes de inferencia `small0` y `final0` del modelo original Beat This!, desarrollado por Francesco Foscarin, Jan Schlüter y Gerhard Widmer en el Institute of Computational Perception de la JKU Linz. Estas exportaciones están mantenidas por OpenMIRLab y su propósito es ofrecer artefactos verificados en FP32 que puedan ejecutarse en navegador mediante onnxruntime-web, sin necesidad de reentrenamiento ni de modificar los pesos originales. El modelo resuelve dos tareas clásicas de recuperación de información musical: detección de pulsos (beat tracking) y detección de tiempos fuertes (downbeat tracking).

La relevancia de esta ficha radica en que se trata de una conversión de formato con verificación criptográfica y paridad numérica comprobada frente a PyTorch sin parchear, lo que la convierte en una opción fiable para integrar análisis rítmico en aplicaciones web o pipelines ligeros. El repositorio ocupa 0,1 GB y contiene dos ficheros ONNX: `beat_this_small0.onnx` (10,5 MB) y `beat_this_final0.onnx` (83,2 MB), ambos en FP32 y opset 17.

No se trata de un modelo de lenguaje ni de un transformer generativo: es un modelo de extracción de características acústicas especializado, con una arquitectura de tipo transformer con atención parcial (PartialFTTransformer) según se desprende de la model card. La entrada es un espectrograma mel y la salida son logits de beat y downbeat, no probabilidades ni tiempos de evento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PartialFTTransformer (transformer con atención parcial), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada dinámica `[batch, frames, 128]` con frames variable |
| Tipos de cuantizacion | solo FP32 en esta exportación |
| Idiomas soportados | no aplica (modelo de audio, no lingüístico) |
| Licencia | MIT (copyright 2024 JKU Linz) |
| Formato de pesos | ONNX (opset 17, exportador Torch legacy con `dynamo=False`) |

## Arquitectura y entrenamiento

El modelo subyacente es un `PartialFTTransformer`, una variante de transformer con atención parcial que procesa secuencias de tramas espectrales. La entrada es un espectrograma mel de magnitud con 128 bandas Slaney, ventana de 1024 muestras, hop de 441 muestras a 22050 Hz (50 fps) y transformación `log1p(1000*x)`. La salida son dos tensores de logits por trama: uno para beat y otro para downbeat. El frontend de preprocesado, el selector de picos y el decodificador DBN no están embebidos en el ONNX; deben aplicarse en el consumidor.

No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición exacta del dataset en la información proporcionada. La model card indica que los checkpoints originales `small0` y `final0` están verificados por SHA-256 y que la exportación se validó contra PyTorch sin parchear con una diferencia máxima de logits de 2,77e-05 (`small0`) y 4,39e-05 (`final0`). La única modificación introducida en la copia de exportación es un cambio en tres instancias de `PartialFTTransformer` para que usen `b = x.shape[0]` en lugar de `b = len(x)`, reparando así el batch dinámico que el trazado legacy congelaba; se demuestra identidad aritmética y que la clase nativa no se modifica.

## Capacidades

- Detección de pulsos (beat tracking) sobre audio musical monofónico a 22050 Hz.
- Detección de tiempos fuertes (downbeat tracking) de forma conjunta con los pulsos.
- Extracción de características rítmicas a 50 fps (una predicción cada 20 ms).
- Procesamiento por lotes con batch y número de tramas dinámicos.
- Ejecución en navegador mediante onnxruntime-web (WASM), verificada en Chromium 150.
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo thinking, visión ni audio generativo; es exclusivamente un extractor de características rítmicas.

## Casos de uso

- Sincronización de visualizaciones musicales en web: el modelo puede ejecutarse en el navegador vía WASM y producir marcas de beat y downbeat para animar gráficos o iluminación en tiempo real, sin enviar el audio a un servidor.
- Análisis rítmico en herramientas DAW ligeras: integración del ONNX en un plugin o aplicación de escritorio para generar rejillas de tempo y compás sobre pistas de audio, usando `small0` para previsualización rápida y `final0` para análisis final.
- Etiquetado automático de bibliotecas musicales: procesamiento por lotes de ficheros para extraer posiciones de pulso y downbeat que alimenten índices de búsqueda por tempo o por estructura rítmica.
- Educación musical interactiva: aplicaciones que muestran al estudiante dónde caen los pulsos y tiempos fuertes de una grabación, con la ventaja de que el modelo cabe en 10,5 MB (`small0`) y puede servirse como asset estático.
- Investigación en MIR reproducible: uso de los hashes SHA-256 publicados y del `verification.json` para reproducir exactamente los resultados en experimentos de beat tracking sin depender de PyTorch.
- Sincronización de vídeo y audio en pipelines de edición: cálculo de beats para alinear cortes o transiciones con la música, aprovechando la salida a 50 fps y el decodificador minimal del paquete `beat-this-infer`.
- Sistemas de recomendación musical basados en tempo: extracción de tempo global derivado de los intervalos entre beats detectados para agrupar pistas por energía rítmica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta verificaciones de paridad numérica frente a PyTorch sin parchear (diferencia máxima de logits ≤ 1e-3, en la práctica 2,77e-05 y 4,39e-05) y coincidencia exacta de las marcas de beat y downbeat en el fixture de prueba. No se aportan métricas de accuracy, F-measure ni comparaciones con otros sistemas de beat tracking.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño, `small0` (10,5 MB) y `final0` (83,2 MB) en FP32 caben holgadamente en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (CUDA o TensorRT) es suficiente. No se certifica GPU ni WebGPU según la model card.
- Cabe en GPU consumer: sí, en todas las GPU modernas; también en CPU y en navegador vía WASM.
- Opciones de despliegue: onnxruntime-web (WASM, verificado en Chromium 150 con onnxruntime-web 1.23.2), ONNX Runtime nativo (Python 3.10–3.13 probados), integración en el paquete `beat-this-infer`.
- Latencia y throughput: no disponibles. La model card solo indica que se probó con 2 hilos en la exportación y que el fixture de 6 segundos produce errores de logits del orden de 2,3e-05 en WASM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beat This! ONNX (este) | no disponible (10,5 MB / 83,2 MB en disco) | espectrograma mel 128 bandas, frames dinámicos | beat + downbeat tracking | MIT | Hugging Face, ONNX |
| CPJKU Beat This! (original PyTorch) | mismos pesos que este | misma entrada | beat + downbeat tracking | MIT | GitHub CPJKU/beat_this |
| audiorective models-beat-this-1 | mismos pesos base | misma entrada | beat + downbeat tracking | no disponible | Hugging Face (conversión anterior, sin reparación de batch dinámico) |

No se dispone de información sobre otros modelos comparables de beat tracking en la documentación proporcionada.

## Limitaciones y advertencias

- El ONNX no incluye frontend, selector de picos ni DBN; un uso incorrecto del preprocesado (centering, padding, filtros) invalida los resultados.
- La salida son logits, no probabilidades ni tiempos de evento; es responsabilidad del consumidor aplicar `Postprocessor(type="minimal", fps=50)` o el DBN nativo.
- No se certifica funcionamiento en GPU ni en WebGPU; la verificación en navegador es solo con WASM en Chromium 150.
- Las comprobaciones de paridad son sobre fixtures concretos, no un benchmark de accuracy de beat tracking.
- No debe sustituirse por los hashes de la conversión anterior de audiorective; los ficheros difieren por la reparación del batch dinámico y las versiones de herramientas.
- La model card retiene una nota upstream indicando que algunos ficheros de entrenamiento están "fully c..." (texto truncado en la información disponible); conviene consultar la nota completa en el repositorio original antes de uso comercial.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí puede producir marcas erróneas en audio no musical, con percusión atípica o con cambios de tempo extremos.
- Sesgos: no documentados en la información disponible; el rendimiento puede degradarse en géneros poco representados en el corpus de entrenamiento original.

## Enlaces

- Hugging Face: https://huggingface.co/openmirlab/beat-this-onnx
- Repositorio upstream CPJKU/beat_this (revisión b95c8ab0c58c2d9fcfd40508ae8dffbc05ac4f5c): https://github.com/CPJKU/beat_this/tree/b95c8ab0c58c2d9fcfd40508ae8dffbc05ac4f5c
- Exportador OpenMIRLab (commit d8bc726b8778a4d0d7082085495db0e015a54311): https://github.com/openmirlab/beat-this-infer/blob/d8bc726b8778a4d0d7082085495db0e015a54311/tools/export_onnx.py
- Preprocesado de referencia: https://github.com/openmirlab/beat-this-infer/blob/d8bc726b8778a4d0d7082085495db0e015a54311/src/beat_this_infer/preprocessing.py
- Checkpoint small0: https://cloud.cp.jku.at/public.php/dav/files/7ik4RrBKTS273gp/small0.ckpt
- Checkpoint final0: https://cloud.cp.jku.at/public.php/dav/files/7ik4RrBKTS273gp/final0.ckpt
