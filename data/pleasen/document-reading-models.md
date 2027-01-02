# pleasen/document-reading-models

## Resumen

`pleasen/document-reading-models` es un repositorio agregado, no un modelo original, publicado por el usuario `pleasen` el 1 de enero de 2027. Contiene copias empaquetadas y parcialmente cuantizadas de varios modelos de PaddlePaddle orientados a la lectura de documentos: un modelo visión-lenguaje de OCR (`PaddleOCR-VL-1.8`), un modelo de análisis de layout (`PP-DocLayoutV4`), un modelo de detección de regiones (`UVDoc`) y modelos de detección y reconocimiento de texto (`PP-OCRv6_small_det` y `PP-OCRv6_small_rec`). El objetivo declarado es alimentar una aplicación móvil que convierte fotos de documentos en PDF sin conexión.

El repositorio reúne en un único paquete los pesos en formato GGUF y ONNX listos para inferencia local en dispositivos con recursos limitados. La cuantización Q4_K_M del modelo VLM y Q8_0 del encoder reduce el tamaño del repositorio a 1,2 GB, lo que lo hace viable en un teléfono de gama alta. Todos los componentes derivan de modelos publicados bajo licencia Apache 2.0.

El interés técnico del paquete radica en combinar en un único pipeline un VLM de OCR y un conjunto clásico de OCR basado en detección + reconocimiento, lo que permite elegir entre precisión (VLM) y velocidad (OCR clásico) según las restricciones del dispositivo. No hay información sobre métricas de calidad ni sobre el pipeline de integración en la app.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (mezcla de modelos PaddlePaddle: VLM OCR, layout, detección y reconocimiento de texto) |
| Parametros totales | 438.947.440 (metadatos del Hub, agregado del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (VLM), GGUF Q8_0 (encoder), ONNX (layout, UVDoc, OCR det/rec) |
| Idiomas soportados | Griego, tamil, télugu, tailandés, árabe, cirílico, devanagari y coreano (según modelos de reconocimiento incluidos); el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y ONNX |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: agrupa y renombra artefactos publicados por PaddlePaddle. La parte VLM se basa en `PaddlePaddle/PaddleOCR-VL-1.8`, cuyos pesos se han cuantizado con llama.cpp a Q4_K_M (modelo principal) y Q8_0 (encoder). El componente de layout proviene de `PP-DocLayoutV4_onnx`, el de detección de texto de `PP-OCRv6_small_det_onnx` y el de reconocimiento de `PP-OCRv6_small_rec_onnx`, además de varios modelos móviles de reconocimiento de distintos alfabetos (`el`, `ta`, `te`, `th`, `arabic`, `cyrillic`, `devanagari`, `korean`) de la familia PP-OCRv5.

No se dispone de información sobre la arquitectura interna del VLM, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La única innovación documentada en el autor es el flujo de trabajo de cuantización y empaquetado.

## Capacidades

- Extracción de texto de imágenes de documentos mediante VLM de OCR (`document-vlm.gguf` con encoder Q8_0).
- OCR clásico en dos etapas: detección de cajas de texto (`text-detection.onnx`) y reconocimiento posterior (`text-recognition/main.*`).
- Análisis de layout de página para segmentar bloques (`layout.onnx`).
- Detección y corrección de curvatura de documentos fotografiados (`uvdoc.onnx`).
- Reconocimiento de texto en múltiples alfabetos: griego, tamil, télugu, tailandés, árabe, cirílico, devanagari y coreano.
- Ejecución completamente sin conexión en dispositivo (gracias a GGUF y ONNX).
- No se documenta soporte de tool calling, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Escaneo de documentos en móvil sin conexión: la app puede capturar una foto y aplicar UVDoc + layout + OCR + VLM OCR para reconstruir un PDF buscable localmente, sin depender de servicios en la nube.
- Digitalización de recibos y facturas en campo: la combinación de layout y OCR permite segmentar cabecera, cuerpo y total; el VLM puede resolver campos sospechosos cuando el OCR clásico falla.
- Accesibilidad para personas con discapacidad visual: el VLM describe el contenido de la página y el OCR extrae el texto, todo ejecutado en el propio dispositivo con cuantización Q4_K_M.
- Extracción de texto de libros y documentos multilingües: los modelos de reconocimiento incluidos cubren alfabetos no latinos (griego, tamil, télugu, árabe, devanagari, coreano), útiles para aplicaciones de traducción offline.
- Digitalización de formularios manuscritos impresos: detección de cajas + reconocimiento produce estructuras campo-valor reutilizables en flujos de RRHH o logística en dispositivos sin red.
- Archivado masivo en entornos sin conectividad (zonas rurales, transporte, aviación): el pipeline puede procesar lotes de fotos con latencias predecibles en CPUs de móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repo ocupa 1,2 GB en disco; el VLM en Q4_K_M y su encoder Q8_0 son el componente dominante y encajan en el presupuesto de memoria de un móvil moderno (6-8 GB de RAM) con ejecución en CPU.
- GPU recomendadas: no disponibles. Por el formato (GGUF/ONNX) y el caso de uso declarado, está pensado para CPU móvil y aceleración opcional (GPU/NPU) del dispositivo.
- Cabe en GPU consumer: no es el objetivo declarado. En una RTX 4090 (24 GB) o superior cabría con holgadez, pero no es la aplicación para la que fue empaquetado.
- Opciones de despliegue: llama.cpp (para los GGUF), ONNX Runtime (para los ONNX), entornos móviles Android/iOS con bindings de ONNX Runtime o llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Uso principal |
|---|---|---|---|---|---|
| `pleasen/document-reading-models` | 438,9 M (agregado) | No disponible | Apache 2.0 | GGUF + ONNX | Pipeline OCR y layout para móvil |
| `PaddlePaddle/PaddleOCR-VL-1.8` (base) | No disponible | No disponible | Apache 2.0 | Pesos PaddlePaddle / GGUF | OCR VLM |
| `PaddlePaddle/PP-DocLayoutV4_onnx` (base) | No disponible | No disponible | Apache 2.0 | ONNX | Layout de documentos |
| `PaddlePaddle/PP-OCRv6_small_det` + `_rec` (base) | No disponible | No disponible | Apache 2.0 | ONNX | Detección y reconocimiento de texto |

## Limitaciones y advertencias

- Repositorio agregado, no un modelo entrenado: no hay mejora técnica sobre los modelos originales de PaddlePaddle; únicamente cambios de nombres y cuantización.
- No es un repositorio oficial de PaddlePaddle, tal como indica el propio autor.
- La cuantización Q4_K_M del VLM introduce pérdida de precisión frente a los pesos originales; conviene validar en las lenguas y tipos de documento objetivo.
- No se han publicado benchmarks, métricas de precisión ni evaluación de idiomas: no es posible comparar la calidad con los modelos base.
- No hay información sobre sesgos, idiomas de entrenamiento del VLM ni comportamiento con documentos manuscritos o degradados.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de tests y documentación de rendimiento obliga a una validación propia antes de producción.
- Descargas y likes nulos en el momento de la consulta, lo que dificulta valorar el mantenimiento del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/pleasen/document-reading-models
- Modelo base principal: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Modelo base de layout: https://huggingface.co/PaddlePaddle/PP-DocLayoutV4_onnx
- Modelo base de rectificación UVDoc: https://huggingface.co/PaddlePaddle/UVDoc_onnx
- Modelo base de detección: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_onnx
- Modelo base de reconocimiento: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
