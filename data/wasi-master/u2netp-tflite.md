# wasi-master/u2netp-tflite

## Resumen

U2-Net-P TFLite es una conversión al formato TensorFlow Lite del modelo U2-Net-P (la variante pequeña de U2-Net), una red neuronal convolucional diseñada para la detección de objetos salientes y la eliminación de fondos en imágenes. El modelo original fue desarrollado por Xuebin Qin et al. y publicado en el artículo *U2-Net: Going Deeper with Nested U-Structure for Salient Object Detection* (Pattern Recognition, 2020). Esta versión concreta la mantiene el usuario wasi-master como dependencia del proyecto WM Keyboard, una aplicación de teclado que utiliza la segmentación para recortar fondos.

El repositorio contiene una copia sin modificar del archivo float32 publicado originalmente por abhimanyu666 (convertido con onnx2tf), empaquetado en un único fichero `u2netp.tflite` de 4,57 MB. No se ha realizado ningún reentrenamiento ni ajuste fino: la fidelidad respecto al ONNX de rembg es muy alta, con una diferencia máxima de 3e-5 en cualquier salida sobre la misma entrada.

Su relevancia práctica radica en que ofrece segmentación de objetos salientes en un artefacto de menos de 5 MB, ejecutable en CPU y en dispositivos móviles o embebidos mediante el runtime de TFLite, sin necesidad de GPU. Es una opción adecuada cuando se prioriza el tamaño y la portabilidad sobre la precisión máxima de los modelos de segmentación más grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U2-Net-P (U-structure nested, CNN encoder-decoder con bloques RSU) |
| Parametros totales | no disponible (pesos en float32; fichero de 4.575.464 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 320x320x3) |
| Tipos de cuantizacion | float32 (única variante publicada en este repo) |
| Idiomas soportados | no aplica (procesamiento de imagen) |
| Licencia | Apache-2.0 (copyright Xuebin Qin et al.) |
| Formato de pesos | TFLite (`.tflite`), tensor de entrada `input.1` `[1, 320, 320, 3]` RGB, salida `1959` de `serving_default` |

## Arquitectura y entrenamiento

U2-Net-P es la variante reducida de U2-Net, una red convolucional con estructura en U anidada. El encoder y el decoder están compuestos por bloques RSU (ReSidual U-blocks) que capturan características multi-escala sin perder resolución espacial, y el modelo genera máscaras de saliencia fusionadas a partir de varias salidas intermedias. La variante "P" reduce el número de canales y bloques respecto al U2-Net completo para disminuir el coste computacional.

No se dispone de información en este repositorio sobre el dataset de entrenamiento, el número de imágenes utilizadas ni si hubo etapas de refinamiento posteriores; esos detalles corresponden al artículo original de Xuebin Qin et al. (2020). Esta versión TFLite se obtuvo mediante conversión con onnx2tf a partir de un ONNX previo y no incluye ningún proceso de entrenamiento ni cuantización adicional: los pesos permanecen en float32.

El preprocesado es específico: la imagen de entrada se redimensiona a 320x320, se divide por el valor de píxel más brillante de la imagen y se normaliza con la media y desviación de ImageNet. La salida es una máscara de saliencia fusionada que puede usarse directamente como canal alfa para recortar el fondo.

## Capacidades

- Segmentación de objetos salientes y eliminación de fondo en imágenes RGB.
- Generación de máscaras de saliencia fusionadas a partir de múltiples mapas intermedios.
- Inferencia en CPU y en dispositivos móviles o embebidos gracias al runtime de TFLite.
- Entrada de tamaño fijo 320x320; no admite resoluciones arbitrarias sin redimensionar.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No incluye modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Eliminación de fondo en aplicaciones móviles: el artefacto de 4,57 MB se integra en apps Android o iOS con el intérprete de TFLite y procesa imágenes localmente sin conexión, algo adecuado para teclados o editores de fotos como WM Keyboard.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU, permite recortar fondos de catálogos de producto o imágenes de inventario en máquinas modestas.
- Preprocesado para pipelines de visión: la máscara de saliencia puede alimentar etapas posteriores de recorte, composición o aumento de datos en modelos de clasificación o detección.
- Herramientas de edición de imagen en el navegador o en escritorio: con un runtime TFLite ligero se puede ofrecer recorte automático en aplicaciones de escritorio o web sin depender de servicios en la nube.
- Automatización de fondos para vídeo o streaming: aplicando el modelo fotograma a fotograma se obtiene una máscara para sustituir el fondo en tiempo casi real en hardware de gama baja.
- Generación de datasets de segmentación: la máscara predicha sirve como etiqueta preliminar para anotación asistida o para filtrar imágenes en la construcción de datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una comparación de fidelidad frente al ONNX de rembg: la diferencia máxima en cualquier salida sobre la misma entrada es de 3e-5, lo que indica que la conversión a TFLite es prácticamente equivalente al modelo original en float32.

## Requisitos de hardware

- VRAM estimada: no aplica en la mayoría de despliegues; el modelo está pensado para CPU y no requiere GPU.
- GPU recomendadas: no necesarias; en caso de usar GPU, cualquier GPU compatible con el delegado GPU de TFLite.
- Cabe en GPU de consumo: sí, aunque no es el escenario objetivo; el fichero de 4,57 MB ocupa una fracción mínima de memoria en cualquier GPU moderna (RTX 4090, etc.).
- Despliegue: runtime de TensorFlow Lite (Python, C++, Java/Kotlin, Swift), con delegados opcionales de CPU, GPU o NNAPI en Android.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del dispositivo y del delegado utilizado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| U2-Net-P TFLite (este) | no disponible (4,57 MB float32) | 320x320x3 | TFLite | Apache-2.0 | Variante pequeña, optimizada para CPU y móvil |
| U2-Net (completo) | no disponible | 320x320x3 | ONNX, PyTorch | Apache-2.0 | Mayor precisión, mayor coste computacional |
| rembg (ONNX) | no disponible | variable | ONNX | MIT/Apache según modelo | Referencia usada para validar la fidelidad de esta conversión |

No se dispone de datos de rendimiento comparativo (IoU, F1, latencia) en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo exclusivamente de segmentación de saliencia: no genera texto, no razona y no admite instrucciones.
- Entrada fija de 320x320; imágenes de otra resolución deben redimensionarse, lo que puede degradar la máscara en objetos pequeños.
- El preprocesado es sensible al valor de píxel más brillante de la imagen (normalización por el máximo), por lo que imágenes muy oscuras o con ruido pueden producir máscaras poco fiables.
- Riesgo de máscaras imprecisas en escenas con múltiples objetos salientes o fondos complejos; el modelo está pensado para un objeto principal.
- No se han documentado sesgos específicos, pero al ser un modelo de visión puede heredar sesgos del dataset de entrenamiento original, no disponible en este repositorio.
- Licencia Apache-2.0: permite uso comercial con atribución y conservación del aviso de copyright de Xuebin Qin et al.; conviene revisar los términos exactos antes de redistribuir.
- Repositorio con muy poca actividad (23 descargas, 0 likes) y sin mantenimiento documentado; la procedencia de los pesos se limita a una copia de un tercero.

## Enlaces

- Hugging Face: https://huggingface.co/wasi-master/u2netp-tflite
- Repositorio original de U2-Net: https://github.com/xuebinqin/U-2-Net
- Proyecto WM Keyboard: https://github.com/wasi-master/wmkeyboard
- Conversión original en TFLite: https://huggingface.co/abhimanyu666/u2nettflite
- Artículo: Qin et al., *U2-Net: Going Deeper with Nested U-Structure for Salient Object Detection*, Pattern Recognition 2020.
