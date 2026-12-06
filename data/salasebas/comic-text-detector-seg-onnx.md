# salasebas/comic-text-detector-seg-onnx

## Resumen

`salasebas/comic-text-detector-seg-onnx` es una exportación parcial del modelo `comic-text-detector` de dmMaze, un detector de texto para cómics y manga. En concreto, este repositorio contiene únicamente la cabeza de segmentación de texto (`seg`) extraída como un grafo ONNX independiente, manteniendo los pesos originales sin modificar. El modelo original se apoya en una columna vertebral YOLOv5 y produce tres salidas: bloques de texto (`blk`), máscara de texto (`seg`) y líneas de texto (`det`); aquí se conservan solo los nodos necesarios para la máscara.

El modelo resuelve una tarea muy específica: generar una máscara de probabilidad píxel a píxel que indique qué zonas de una página de cómic contienen texto. Está pensado para alimentar pipelines de traducción automática de manga en el navegador, y de hecho el autor lo utiliza en Yomi, una extensión de navegador que traduce manga in situ ejecutando el modelo con ONNX Runtime Web y WebGPU.

Su relevancia práctica radica en la eficiencia: al eliminar las cabezas `blk` y `det`, el grafo resultante ocupa 65,6 MB y reduce el tiempo de inferencia de 131 ms a 77 ms para una entrada de 1024 px en un Apple M5 Pro con WebGPU en Chrome, manteniendo la salida `seg` idéntica bit a bit a la del modelo original. Es, por tanto, una pieza de infraestructura más que un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLOv5 (columna vertebral heredada de comic-text-detector), grafo ONNX parcial con solo la cabeza de segmentación |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen fija 1024x1024) |
| Tipos de cuantización | no disponible (pesos en float32 según la firma de entrada/salida) |
| Idiomas soportados | no disponible (la tarea es detección visual de texto, independiente del idioma) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`comic-text-detector-seg.onnx`, 65,6 MB, SHA-256 `b9bbd5a6b23884c373173a0dab856e940339f3afa6f90ff3affa54fbb59a4b68`) |

## Arquitectura y entrenamiento

El modelo es una extracción de subgrafo del `comic-text-detector` original, que emplea una columna vertebral YOLOv5 con tres cabezas de salida: `blk` (bloques de texto), `seg` (máscara de texto) y `det` (líneas de texto). Este repositorio conserva exclusivamente los nodos que alimentan la salida `seg`, de modo que la entrada es un tensor `images` float32 de forma `[1, 3, 1024, 1024]` con valores RGB escalados a `[0, 1]`, y la salida es `seg` float32 de forma `[1, 1, 1024, 1024]` con la probabilidad de que cada píxel sea texto.

La extracción se realizó con `onnx.utils.extract_model` a partir del archivo `comictextdetector.pt.onnx` de la release beta-0.2.1 de manga-image-translator (SHA-256 `1a86ace74961413cbd650002e7bb4dcec4980ffa21b2f19b86933372071d718f`), descargado a su vez desde `mayocream/comic-text-detector-onnx` en el commit `a5d67ec772adef819ef5b0e7aa701fcf4c8bf74a`. No se ha reentrenado ni ajustado el modelo: los pesos son los originales de dmMaze. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes, ni sobre el uso de RLHF/DPO, por tratarse de un modelo de visión y de una mera exportación.

## Capacidades

- Segmentación de texto en imágenes de cómic y manga: produce una máscara de probabilidad píxel a píxel (1024x1024) que identifica las regiones con texto.
- Entrada de imagen RGB normalizada a `[0, 1]` con forma fija `[1, 3, 1024, 1024]`.
- Salida determinista e idéntica bit a bit a la del modelo original para la cabeza `seg`.
- Ejecución en navegador mediante ONNX Runtime Web con backend WebGPU.
- No incluye detección de bloques de texto (`blk`) ni de líneas de texto (`det`), que se han eliminado del grafo.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente visual de segmentación.
- Independiente del idioma: detecta regiones de texto con independencia del sistema de escritura.

## Casos de uso

- Traducción de manga en el navegador: integrado en extensiones como Yomi, el modelo genera la máscara de texto sobre la página y permite aislar las regiones a traducir sin enviar la imagen a un servidor, gracias a su ejecución local con WebGPU.
- Preprocesado en pipelines de traducción automática de cómics: la máscara `seg` sirve para recortar o enmascarar el texto antes de pasarlo a un OCR y a un traductor, reduciendo el ruido de fondo.
- Limpieza y retocado digital: la máscara permite identificar y eliminar o sustituir el texto original de una página escaneada para su reedición.
- Indexación y búsqueda de archivos de manga: al detectar regiones de texto se pueden generar recortes que alimenten un OCR y permitan búsqueda full-text sobre la colección.
- Herramientas de accesibilidad: generación de máscaras para superponer subtítulos o traducciones sobre las viñetas originales en lectores de cómic.
- Investigación en visión por computador: como componente ligero y reproducible (65,6 MB, ONNX) para experimentos de segmentación de texto en dominios de ilustración, con inferencia de 77 ms por imagen de 1024 px en hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la latencia medida por el autor: 77 ms por entrada de 1024 px en un Apple M5 Pro con WebGPU en Chrome, frente a 131 ms con el modelo completo, lo que supone una reducción de aproximadamente el 41 % en tiempo de inferencia.

## Requisitos de hardware

- VRAM estimada: el archivo ONNX ocupa 65,6 MB en float32; la inferencia con una entrada de 1024x1024 requiere un consumo moderado de memoria, aunque no se especifica una cifra exacta.
- GPU recomendadas: cualquier GPU compatible con WebGPU para el caso de uso en navegador; en servidor, GPUs consumer o profesionales con soporte ONNX Runtime (RTX 4090, A100, H100) son sobradamente suficientes para este tamaño.
- Cabe en GPU consumer: sí, con amplio margen, dado el reducido tamaño del grafo.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web con WebGPU en el navegador); también puede servirse con otros runtimes compatibles con ONNX.
- Latencia y throughput: 77 ms por imagen de 1024 px en Apple M5 Pro con WebGPU en Chrome (dato del autor); no se dispone de cifras de throughput para otros hardware.

## Comparativa con modelos similares

| Modelo | Tarea | Tamaño | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `salasebas/comic-text-detector-seg-onnx` | Segmentación de texto (solo cabeza `seg`) | 65,6 MB | ONNX | GPL-3.0 | Extracción parcial, 77 ms/imagen en M5 Pro |
| `mayocream/comic-text-detector-onnx` | Detección completa (`blk`, `seg`, `det`) | no disponible | ONNX | GPL-3.0 (heredada) | Modelo completo del que se extrae este grafo |
| `dmMaze/comic-text-detector` (original) | Detección completa | no disponible | PyTorch | GPL-3.0 | Modelo fuente en PyTorch |

No se dispone de datos de benchmarks comparativos con otros modelos de segmentación de texto en cómic en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en segmentación de texto en cómic/manga; no es un modelo de propósito general ni genera texto.
- No incluye las cabezas `blk` ni `det`, por lo que no sirve para detectar bloques o líneas de texto completos; para ello hay que usar el modelo completo.
- Entrada de forma fija `[1, 3, 1024, 1024]`: las imágenes deben redimensionarse a ese tamaño, lo que puede afectar a la precisión en páginas con texto muy pequeño.
- Licencia GPL-3.0: impone obligaciones de copyleft para uso comercial y distribución; conviene revisar la compatibilidad con el producto antes de integrarlo.
- No se dispone de información sobre sesgos, tasas de alucinación o limitaciones idiomáticas específicas; al ser un modelo visual, el riesgo de alucinación de texto no aplica, pero sí el de falsos positivos/negativos en la máscara.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación comunitaria.
- Depende de la cadena de exportación documentada; cambios en el modelo fuente o en el commit referenciado podrían romper la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/salasebas/comic-text-detector-seg-onnx
- Repositorio Yomi: https://github.com/salasebas/yomi
- Script de exportación: https://github.com/salasebas/yomi/blob/main/packages/engine/scripts/export-text-segmenter.py
- Modelo fuente ONNX (mayocream): https://huggingface.co/mayocream/comic-text-detector-onnx
- Modelo original (dmMaze): https://github.com/dmMaze/comic-text-detector
- Release beta-0.2.1 de manga-image-translator: https://github.com/zyddnys/manga-image-translator/releases/tag/beta-0.2.1
