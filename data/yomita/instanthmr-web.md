# yomita/instanthmr-web

## Resumen

InstantHMR (variante medium, fit1) para navegador es una conversión del modelo de recuperación de malla humana InstantHMR, desarrollado por Adjel, Chalabi y Bonnet y publicado originalmente por el usuario momolesang en Hugging Face. Este paquete concreto, distribuido por yomita, adapta los pesos a ONNX en fp32 para que funcionen en onnxruntime-web sobre WebGPU y WASM, lo que permite ejecutar la inferencia directamente en el navegador sin backend. El modelo resuelve el problema de estimar la pose y la forma del cuerpo humano (human mesh recovery) a partir de un único recorte RGB de 288×288 píxeles.

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje, sino de un componente de visión por computador empaquetado para el analizador web STS (sit-to-stand). El repositorio ocupa 0,2 GB y contiene dos grafos ONNX: la red InstantHMR con su ajuste cinemático y el modelo corporal MHR de Meta, que convierte pose y forma en 70 keypoints 3D y 18.439 vértices. No hay pipeline declarado, ni idiomas, ni datos de benchmarks publicados.

La licencia es un punto crítico: los pesos se distribuyen bajo la SAM License y, además, la variante medium está restringida a uso no comercial porque parte de sus imágenes de entrenamiento solo tienen licencia de investigación. El modelo corporal MHR es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para human mesh recovery (InstantHMR medium con ajuste cinemático) exportada a ONNX; incluye el modelo corporal MHR de Meta como segundo grafo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen de 288×288 RGB uint8) |
| Tipos de cuantizacion | fp32 (los pesos originales en fp16 se convirtieron a fp32); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | SAM License; la variante medium es solo para uso no comercial; el modelo MHR es Apache-2.0 |
| Formato de pesos | ONNX (instanthmr-medium-fit1-web.onnx y mhr-body.onnx) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de InstantHMR más allá de que se trata de un modelo de recuperación de malla humana con un ajuste cinemático integrado en un único grafo. La entrada es un recorte RGB de 288×288 píxeles junto con un vector CLIFF, la caja de recorte y parámetros de cámara; la salida comprende la pose MHR (204 valores), la forma (45 valores), la traslación de cámara y 70 keypoints 2D. El segundo grafo, mhr-body.onnx, es el modelo corporal MHR de Meta sin modificar, que recibe pose y forma y devuelve 70 keypoints 3D y 18.439 vértices.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, ya que no es un modelo de lenguaje. La model card sí documenta tres cambios técnicos respecto al original: conversión de fp16 a fp32 para permitir ejecución en navegadores sin la extensión shader-f16 de WebGPU (unas 40 veces más rápido que fp16 en CPU), ajuste de ceil_mode a 0 en el MaxPool del stem (resultado idéntico con kernel 2×2, stride 1 y sin padding, porque el MaxPool de WebGPU de onnxruntime-web no lo soporta) y reordenación de los ejes de un nodo Slice de [1, 0] a [0, 1] para corregir la salida de shape_params. En CPU, las salidas coinciden con el original con un error de hasta 0,012 en traslación de cámara (metros) y 0,3 px en keypoints 2D; WebGPU y WASM coinciden entre sí con un margen de 2e-5.

## Capacidades

- Estimación de pose y forma corporal 3D a partir de una sola imagen RGB de 288×288 píxeles.
- Recuperación de malla humana completa: 18.439 vértices y 70 keypoints 3D mediante el modelo MHR.
- Predicción de 70 keypoints 2D y de la traslación de cámara en metros.
- Inferencia en navegador mediante onnxruntime-web sobre WebGPU y WASM, sin servidor.
- Integración en el analizador web STS (sit-to-stand) para evaluación de movimiento.
- No dispone de generación de texto, tool calling, agentes, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Análisis de sentadilla y levantamiento (sit-to-stand) en navegador: el modelo alimenta el analizador STS web, estimando pose y forma del sujeto en cada fotograma para calcular ángulos articulares y trayectorias sin enviar vídeo a un servidor.
- Evaluación fisioterapéutica remota: un paciente graba con la webcam y el modelo extrae keypoints 3D y malla corporal en local, lo que reduce el coste de infraestructura y mejora la privacidad al no transmitir imágenes.
- Monitorización ergonómica en el puesto de trabajo: procesamiento en el propio navegador de capturas periódicas para detectar posturas de riesgo, aprovechando que la inferencia WebGPU no requiere backend.
- Aplicaciones de fitness con feedback en tiempo real: el modelo proporciona pose y cámara por fotograma, suficiente para corregir la alineación corporal durante un ejercicio guiado.
- Investigación en visión por computador: reproducción de resultados de InstantHMR en entornos web o de escritorio mediante ONNX Runtime, con tolerancias documentadas frente al original.
- Prototipado rápido de demos de captura de movimiento: al ser un paquete ONNX autocontenido de 0,2 GB, se puede desplegar como recurso estático en una página web sin instalar dependencias de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta tolerancias de conversión: error máximo de 0,012 en traslación de cámara (metros) y 0,3 px en keypoints 2D en CPU respecto al original, y concordancia de 2e-5 entre las salidas WebGPU y WASM.

## Requisitos de hardware

- Almacenamiento: repositorio de 0,2 GB; ambos grafos ONNX deben descargarse al cliente.
- VRAM: no disponible; al ejecutarse en navegador, el consumo depende del backend (WebGPU usa memoria de GPU compartida, WASM usa RAM).
- GPU: cualquier GPU compatible con WebGPU; en su defecto, funciona por CPU vía WASM.
- Cabe en GPU de consumo: sí, al ser un modelo de visión de tamaño moderado ejecutado en el navegador; no se especifican modelos concretos.
- Despliegue: onnxruntime-web sobre WebGPU o WASM; también puede ejecutarse con ONNX Runtime nativo en escritorio.
- Latencia y throughput: no disponibles; la model card solo indica que la versión fp32 es unas 40 veces más rápida que fp16 en CPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de recuperación de malla humana (como SMPL-based HMR, CLIFF o PyMAF) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Restricción de licencia: los pesos están bajo la SAM License y la variante medium es solo para uso no comercial, porque parte de sus imágenes de entrenamiento tienen licencia de investigación o no comercial. El uso comercial requiere revisar la licencia y contactar con los autores originales.
- El modelo MHR de Meta es Apache-2.0, pero la red InstantHMR que lo acompaña no lo es; no se pueden tratar como un único paquete con la misma licencia.
- Entrada muy restringida: un único recorte de 288×288 píxeles; no maneja vídeo de forma nativa ni escenas con múltiples personas sin recortes previos.
- Dependencia de la caja de recorte y del vector CLIFF: errores en la detección previa degradan la estimación de cámara y de forma.
- Sin información sobre sesgos demográficos, robustez ante oclusiones o ropa holgada; la model card no los documenta.
- Riesgo de alucinación no aplica (no es generativo), pero sí de estimaciones plausibles pero incorrectas en poses extremas.
- No hay benchmarks publicados, por lo que no se puede comparar su precisión con alternativas sin evaluarlo directamente.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de mantenimiento continuo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yomita/instanthmr-web
- Modelo original: https://huggingface.co/momolesang/InstantHMR
- Licencia SAM: https://huggingface.co/yomita/instanthmr-web/blob/main/LICENSE-SAM
- Paper de referencia: Adjel, Chalabi y Bonnet, *InstantHMR: Real-Time Human Mesh Recovery on Your Phone*, 2026, HAL hal-05854387
