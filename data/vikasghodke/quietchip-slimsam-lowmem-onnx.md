# vikasghodke/quietchip-slimsam-lowmem-onnx

## Resumen

quietchip-slimsam-lowmem-onnx es una reexportación en ONNX de 8 bits del modelo SlimSAM-77 (Xenova/slimsam-77-uniform), una variante podada de Segment Anything (SAM) de Meta, orientada a la generación de máscaras de segmentación en navegador mediante transformers.js. El autor, vikasghodke, ha modificado el codificador de imagen para reducir el pico de memoria mediante la ejecución capa por capa de las cuatro capas de atención global dentro de un operador `Scan` de ONNX, sin cambiar los pesos ni las operaciones matemáticas.

El modelo resuelve un problema concreto de despliegue: el archivo original provocaba fallos por agotamiento de memoria (`std::bad_alloc`) en Safari de iPhone al procesar imágenes de 1024 píxeles. Con esta variante, el pico de memoria WebAssembly baja de 1.631 MB a 204 MB, manteniendo una salida idéntica (diferencia máxima 0) y reduciendo el tiempo de ejecución de 7,4 s a 5,3 s en un portátil Apple con un hilo y onnxruntime-web.

Es relevante porque demuestra que es posible ejecutar un modelo de segmentación de imágenes de calidad SAM en dispositivos móviles y navegadores con recursos limitados, sin necesidad de GPU ni de servidor, manteniendo la licencia Apache-2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) podado de Segment Anything (SlimSAM), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de 1024 px) |
| Tipos de cuantizacion | ONNX de 8 bits (q8) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo deriva de SlimSAM-77, una versión podada de Segment Anything (SAM) de Meta desarrollada por Zigeng Chen et al. SlimSAM aplica poda estructurada al codificador de imagen ViT de SAM para reducir el coste computacional manteniendo la calidad de segmentación. La variante "77-uniform" hace referencia a la configuración de poda uniforme con un 77 % de reducción en el codificador.

La modificación introducida por vikasghodke afecta únicamente a la implementación del grafo ONNX: las cuatro capas de atención global que procesaban los 4.096 parches simultáneamente para todas las cabezas se reescriben para ejecutarse cabeza por cabeza dentro de un operador `Scan` de ONNX. Los pesos y las operaciones matemáticas son idénticos al modelo base Xenova/slimsam-77-uniform (commit 5850ab4), por lo que la salida numérica es exactamente la misma (diferencia máxima 0). No se dispone de información sobre el proceso de entrenamiento original de SlimSAM en la documentación proporcionada.

## Capacidades

- Generación de máscaras de segmentación de imágenes (pipeline `mask-generation`).
- Segmentación de objetos a partir de puntos de prompt o cajas, según el comportamiento estándar de SAM.
- Ejecución en navegador mediante transformers.js con `dtype: 'q8'` y `device: 'wasm'`.
- Ejecución en dispositivos móviles (Safari en iPhone) gracias a la reducción del pico de memoria.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso

- Segmentación interactiva en aplicaciones web: integrar el modelo con transformers.js para que el usuario seleccione objetos en una imagen directamente en el navegador, sin enviar datos a un servidor, aprovechando el bajo pico de memoria (204 MB) y la ejecución en WebAssembly.
- Herramientas de edición de imagen en móvil: usar el modelo en Safari de iPhone para recortar o aislar objetos en fotografías, escenario que el modelo original no podía cubrir por el fallo `std::bad_alloc`.
- Eliminación de fondos en el cliente: generar máscaras de segmentación en el navegador para aplicaciones de retoque fotográfico o creación de avatares, manteniendo la privacidad de las imágenes del usuario.
- Anotación asistida en aplicaciones de etiquetado: presegmentar objetos en imágenes para acelerar el etiquetado manual en herramientas web de anotación, con la ventaja de no requerir backend.
- Prototipado de pipelines de visión en entornos sin GPU: ejecutar segmentación en portátiles o dispositivos de gama baja mediante onnxruntime-web con un solo hilo, con tiempos de aproximadamente 5,3 s por imagen de 1024 px.
- Demos educativas y de investigación: mostrar el funcionamiento de SAM y SlimSAM en entornos donde no se puede instalar Python ni dependencias pesadas, usando únicamente el navegador.

## Benchmarks y rendimiento

Los únicos datos de rendimiento proporcionados corresponden a la comparación entre el archivo original y esta variante, medidos con onnxruntime-web, un hilo, una imagen de 1024 px en un portátil Apple:

| Metrica | Original | Este archivo |
|---|---|---|
| Pico de memoria WebAssembly | 1.631 MB | 204 MB |
| Tiempo (una ejecución, portátil Apple) | 7,4 s | 5,3 s |
| Diferencia maxima en la salida | — | 0 |

No se han publicado resultados de benchmarks de calidad de segmentación (mIoU, AP, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo previsto (WebAssembly en CPU); el pico de memoria es de 204 MB en WebAssembly.
- GPU recomendadas: no requiere GPU; el despliegue objetivo es CPU mediante WebAssembly.
- Cabe en dispositivos de consumo: sí, incluido iPhone con Safari, que era el objetivo de la optimización.
- Opciones de despliegue: transformers.js con `dtype: 'q8'` y `device: 'wasm'` sobre onnxruntime-web; también puede ejecutarse con ONNX Runtime en otros entornos.
- Latencia y throughput estimados: aproximadamente 5,3 s por imagen de 1024 px en un portátil Apple con un hilo; no se dispone de datos de throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quietchip-slimsam-lowmem-onnx | no disponible | imagen 1024 px | pico 204 MB, 5,3 s (portátil Apple, 1 hilo) | Apache-2.0 | Hugging Face |
| Xenova/slimsam-77-uniform | no disponible | imagen 1024 px | pico 1.631 MB, 7,4 s (mismas condiciones) | Apache-2.0 | Hugging Face |
| Segment Anything (SAM) original de Meta | no disponible en la información | imagen 1024 px | no disponible | Apache-2.0 (según la información del modelo base) | no disponible en la información |

No se dispone de datos de benchmarks de calidad para comparar los modelos en términos de precisión de segmentación.

## Limitaciones y advertencias

- El modelo es de segmentación de imágenes; no genera texto ni admite instrucciones en lenguaje natural.
- La salida es idéntica al modelo base, por lo que hereda las limitaciones de SlimSAM-77: calidad de segmentación inferior a SAM completo en escenarios complejos (no cuantificada en la información disponible).
- El rendimiento medido (5,3 s por imagen) puede ser insuficiente para aplicaciones en tiempo real en dispositivos lentos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los archivos podrían no estar subidos o la información está incompleta.
- No se especifican idiomas soportados ni otros metadatos; la licencia Apache-2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base Xenova/slimsam-77-uniform.
- No se han publicado evaluaciones independientes de esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/vikasghodke/quietchip-slimsam-lowmem-onnx
- Modelo base: https://huggingface.co/Xenova/slimsam-77-uniform
- Commit del modelo base: https://huggingface.co/Xenova/slimsam-77-uniform/tree/5850ab4
