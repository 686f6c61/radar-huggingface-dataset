# NextEra-Development/isnet-general-use-onnx

## Resumen

isnet-general-use-onnx es una exportación a formato ONNX del modelo ISNet (general use) para segmentación dicotómica de imágenes, es decir, para separar un objeto o sujeto del fondo con una máscara de alta precisión. El modelo original, ISNet, fue desarrollado por Xuebin Qin et al. y presentado en el paper *Highly Accurate Dichotomous Image Segmentation* (ECCV 2022). Esta versión concreta es un espejo (mirror) de los ficheros publicados por el usuario Ko033, mantenido por NextEra Development para que su herramienta gratuita de eliminación de fondos EditTube no dependa de una única subida.

El repositorio contiene dos ficheros ONNX ya convertidos y optimizados: una versión en fp16 de 88,1 MB y una versión cuantizada a int8 de 45,9 MB. No se ha reentrenado ni modificado ningún peso; se trata de una copia byte a byte con sumas de verificación SHA-256 documentadas, pensada para ejecutarse en el navegador mediante Transformers.js. Por su tamaño reducido y su licencia Apache-2.0, es una opción práctica para aplicaciones web de recorte de fondos sin backend.

La relevancia actual del modelo radica en su combinación de precisión (hereda la calidad de ISNet para matting fino) y ligereza de despliegue (menos de 100 MB, ejecutable en cliente). No es un modelo de lenguaje ni un modelo multimodal general: es un segmentador de imágenes especializado en una única tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ISNet (red de segmentación dicotómica de imágenes basada en U2-Net, según el paper DIS/ECCV 2022) |
| Parametros totales | no disponible (el repositorio solo publica el tamaño de los ficheros ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de 1024x1024 píxeles) |
| Tipos de cuantizacion | fp16 (88.141.111 bytes) e int8 cuantizado (45.902.969 bytes) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_fp16.onnx`, `onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

ISNet es una red convolucional para segmentación dicotómica de imágenes (DIS), una tarea que consiste en generar una máscara de probabilidad binaria de alta resolución que separe el objeto de interés del fondo. La arquitectura deriva del linaje U2-Net, con mecanismos de atención y supervisión intermedia orientados a preservar detalles finos en los bordes (matting). El modelo original fue entrenado por Xuebin Qin et al. y publicado en ECCV 2022; esta ficha no dispone de detalles sobre el número de tokens, la composición exacta del dataset ni el uso de RLHF/DPO, por lo que esos datos se consideran no disponibles.

La innovación de esta versión concreta no está en el entrenamiento, sino en el empaquetado: se han eliminado las salidas auxiliares del grafo ONNX (quedando solo `output_image`) y se ha convertido a fp16 e int8 con los scripts de Transformers.js. La entrada es un tensor float32 `[1, 3, 1024, 1024]` en RGB normalizado con `x / 255 - 0.5` (media 0.5, desviación 1.0), y la salida es un mapa de probabilidad float32 `[1, 1, 1024, 1024]` que debe normalizarse min-max por imagen para obtener el canal alfa final.

## Capacidades

- Segmentación de imágenes con separación sujeto/fondo (background removal) de alta precisión.
- Generación de mapas de probabilidad a resolución 1024x1024, adecuados para matting fino en bordes.
- Ejecución en navegador mediante Transformers.js y ONNX Runtime Web, sin backend.
- Inferencia en cliente con verificación de integridad por SHA-256 antes de ejecutar el modelo.
- Dos variantes de precisión: fp16 (mayor calidad) e int8 (menor tamaño y mayor velocidad).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y de una sola tarea.

## Casos de uso

- Eliminación de fondos en herramientas web: EditTube usa este modelo para recortar el sujeto de una foto directamente en el navegador, sin subir la imagen a un servidor y sin coste de cómputo en backend.
- Generación de avatares y fotos de perfil: el mapa de probabilidad 1024x1024 permite obtener un canal alfa limpio para composición sobre fondos personalizados.
- Catálogos de producto y e-commerce: recorte automático de productos sobre fondo blanco o transparente para fichas de tienda, con un modelo de menos de 90 MB que cabe en un CDN.
- Edición fotográfica rápida en cliente: integración en editores web o aplicaciones de escritorio basadas en Electron que necesiten matting sin dependencias de nube.
- Preprocesado para pipelines de visión: separar el sujeto antes de pasarlo a otro modelo (clasificación, detección o generación) para reducir ruido de fondo.
- Prototipado e investigación en segmentación DIS: al ser Apache-2.0 y ONNX, sirve como línea base reproducible y ligera para comparar exportaciones fp16 frente a int8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas como IoU, F-measure o S-measure para estas exportaciones ONNX, ni comparaciones numéricas con el modelo original. Tampoco se documentan latencias ni throughput.

## Requisitos de hardware

- VRAM estimada: el fichero fp16 ocupa 88 MB y el int8 46 MB; la inferencia requiere memoria adicional para activaciones a 1024x1024, pero no se dispone de cifras oficiales.
- GPU recomendadas: no disponible. Al ser un modelo pequeño, es apto para GPU de consumo, pero no hay datos publicados de rendimiento por modelo.
- Cabe en GPU de consumo: sí, por tamaño de pesos; ejecutable también en CPU y en el navegador vía WebGPU/WebGL con ONNX Runtime Web.
- Opciones de despliegue: Transformers.js (diseño principal), ONNX Runtime (Web, CPU, CUDA), y cualquier runtime compatible con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| isnet-general-use-onnx (este) | no disponible | 1024x1024 | Apache-2.0 | ONNX fp16/int8 | Espejo de Ko033, orientado a navegador |
| ISNet original (xuebinqin/DIS) | no disponible | variable | Apache-2.0 | PyTorch | Modelo de referencia del paper ECCV 2022 |
| rembg (isnet-general-use) | no disponible | variable | MIT (código) | ONNX/PyTorch | Empaquetado de referencia del que procede el ONNX |
| U2-Net | no disponible | 320x320 | Apache-2.0 | PyTorch/ONNX | Arquitectura predecesora, menor resolución de salida |

No se dispone de datos de rendimiento comparativo (IoU, F-measure) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no genera texto, no razona y no procesa lenguaje; cualquier uso fuera de segmentación de imágenes no es válido.
- Resolución de entrada fija de 1024x1024: imágenes de otra relación de aspecto deben redimensionarse, lo que puede afectar a la precisión en objetos muy alargados o pequeños.
- Riesgo de segmentación incorrecta en escenas con múltiples sujetos, fondos complejos o bordes de bajo contraste; no hay métricas publicadas que cuantifiquen este riesgo.
- La salida es un mapa de probabilidad, no una máscara binaria: requiere normalización min-max y umbralizado por parte de la aplicación.
- Sesgos: no documentados en la información disponible; al ser un modelo visual, puede heredar sesgos del dataset de entrenamiento original de ISNet.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de licencia y la atribución a los autores originales (Xuebin Qin et al.) y a los empaquetadores (rembg, Ko033, NextEra Development).
- Es un espejo no oficial del modelo original: la responsabilidad de integridad recae en las sumas SHA-256 publicadas, que la aplicación debe verificar.
- No hay garantía de mantenimiento ni soporte por parte del autor del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/NextEra-Development/isnet-general-use-onnx
- Repositorio original del ONNX: https://huggingface.co/Ko033/isnet-general-use-onnx
- Código y paper de ISNet/DIS: https://github.com/xuebinqin/DIS
- Herramienta EditTube background remover: https://edittube-app.netlify.app/tools/background-remover
- rembg (exportación ONNX de referencia): https://github.com/danielgatis/rembg
- Paper: *Highly Accurate Dichotomous Image Segmentation*, ECCV 2022 (referenciado en la model card; sin URL directa en la información disponible)
