# spuntly/foto-web

## Resumen

`spuntly/foto-web` es un paquete de modelos ONNX derivados de terceros, publicado por el usuario spuntly, pensado para ejecutar eliminación de fondo y detección de puntos faciales directamente en el navegador mediante `onnxruntime-web`. El repositorio no contiene un modelo nuevo entrenado desde cero, sino tres artefactos reempaquetados: los modelos de segmentación `sfondo-*` (BiRefNet_lite de ZhengPeng7 en tres resoluciones), los modelos faciales `viso-*` y `maglia` (de Longpipe) y el propio motor WebAssembly de `onnxruntime-web` 1.31.1. El objetivo declarado es que las fotos no salgan del dispositivo del visitante y que el sitio descargue los ficheros una sola vez.

La relevancia es de despliegue: los pesos se han cuantizado a 6 bits (8 bits para los modelos faciales) con una escala por canal y empaquetados en ficheros `*.pesi.gz` compartidos por todas las resoluciones, y las convoluciones deformables se han reescrito como operaciones `GridSample` más convoluciones 1x1, manteniendo los valores con una diferencia máxima de 4e-5 y aproximadamente una cuarta parte de la memoria. No es un modelo de lenguaje ni un modelo multimodal generativo: es un conjunto de redes de visión para tareas concretas de imagen, con licencia MIT y soporte de ejecución en CPU y GPU dentro del navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (redes de segmentación de imagen y de landmarks faciales, exportadas a ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen de 384, 512 o 1024 px) |
| Tipos de cuantizacion | 6 bits con una escala por canal en los modelos `sfondo-*`; 8 bits en los modelos faciales `viso-*` y `maglia`; variantes de 16 bits en los ficheros `*-16.onnx.gz` |
| Idiomas soportados | No disponible (tarea de visión, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (embebido o con datos externos `w`) y ficheros propietarios `*.pesi.gz` (gzip) con índice JSON, escalas float32 por canal y valores int8 |

## Arquitectura y entrenamiento

La ficha del repositorio no describe el entrenamiento original de las redes; indica únicamente la procedencia de cada pieza. La parte de eliminación de fondo procede de `ZhengPeng7/BiRefNet_lite` en el commit `2ae66b9b0d60c56f52edeb37328a1fa5e425bfcc`, obra de Peng Zheng y colaboradores, con licencia MIT. La parte facial procede de `Longpipe/longpipe` en el commit `521aefefe13e238aeb8bab0916e6dfe2456bbdd1`, con licencia MIT tanto para código como para pesos, y cubre detección de cinco puntos faciales y una malla facial de 478 puntos. El motor de ejecución es `onnxruntime-web` 1.31.1, sin modificar y comprimido con gzip en dos variantes, `motore-cpu.wasm.gz` y `motore-gpu.wasm.gz`.

Los cambios introducidos por el publicador son de optimización para el navegador. Cada convolución deformable se sustituye por un único `GridSample` y una convolución 1x1 por punto del kernel, produciendo los mismos resultados con una diferencia máxima de 4e-5 y aproximadamente un cuarto de la memoria. Los pesos se guardan a 6 bits (8 bits en los modelos faciales), con una escala por canal, en un solo fichero compartido por todas las resoluciones; el navegador los restaura a 32 o 16 bits antes de ejecutar el grafo. El formato `*.pesi.gz` contiene un entero uint32 con la longitud del índice, un índice JSON de pares `[shape, axis]` y, por cada tensor, sus escalas float32 y sus valores int8 en orden channel-first; los grafos los solicitan como datos externos llamados `w`, uno tras otro.

## Capacidades

- Eliminación de fondo en imágenes con tres resoluciones seleccionables: 384, 512 y 1024 px.
- Segmentación de imagen como tarea principal declarada en el pipeline (`image-segmentation`).
- Detección de cinco puntos faciales mediante los modelos `viso-*` (`viso-alto`, `viso-largo`).
- Malla facial de 478 puntos mediante el modelo `maglia`.
- Ejecución local en el navegador con `onnxruntime-web`, en versión CPU o GPU (WebAssembly comprimido incluido).
- Procesamiento sin envío de la imagen a servidores: los ficheros se descargan una vez y la inferencia ocurre en el dispositivo.
- No dispone de soporte de tool calling ni de generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Editor de fotos en web con eliminación de fondo en el cliente: integrar `sfondo-384`, `sfondo-512` o `sfondo-1024` en un flujo de edición de avatar o producto, de modo que la imagen del usuario no se suba a ningún servidor y se cumpla la minimización de datos personales.
- Retoque facial interactivo sin backend: usar `viso-*` y `maglia` para alinear, recortar o aplicar filtros sobre los 478 puntos de la malla facial localmente, reduciendo coste de GPU en servidor y latencia de red.
- Sistemas de subida de imágenes con límites de privacidad (RGPD y entornos sanitarios o educativos): ejecutar la segmentación antes de enviar la imagen, ya recortada, al almacenamiento, de forma que el original no salga del dispositivo.
- Generación de miniaturas y recortes de catálogo en comercio electrónico: elegir `sfondo-384` para previsualizaciones rápidas y `sfondo-1024` para la exportación final, reutilizando el mismo fichero `sfondo.pesi.gz` en ambos casos.
- Aplicaciones web progresivas o páginas estáticas sin proceso de servidor: el paquete incluye el motor WebAssembly (`motore-cpu.wasm.gz`, `motore-gpu.wasm.gz`) y grafos ONNX, con lo que la inferencia se puede servir desde un CDN y ejecutar aunque no haya backend disponible.
- Validación de calidad facial en formularios y verificaciones sencillas: comprobar la presencia y orientación de la cara a partir de los cinco puntos de `viso-*` antes de permitir el envío de una foto de perfil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato numérico de calidad aportado es la fidelidad de la reescritura de la convolución deformable: diferencia máxima de 4e-5 respecto al modelo original. El repositorio también publica tamaños y hashes SHA-256 de cada fichero, que permiten verificar integridad pero no medir precisión.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia de tamaño, el fichero de pesos de segmentación `sfondo.pesi.gz` ocupa 31 362 765 bytes y el de los modelos faciales `viso.pesi.gz` 1 182 558 bytes, ambos cuantizados a 6 y 8 bits respectivamente; el consumo en memoria tras descomprimir a 16 o 32 bits es mayor.
- GPU recomendadas: no disponible. La variante `motore-gpu.wasm.gz` (7 101 248 bytes frente a 3 792 479 bytes de la CPU) apunta a ejecución con aceleración gráfica del navegador (WebGPU/WebGL); cualquier GPU integrada en una portátil moderna o dedicada de gama media es candidata razonable, pero no hay datos publicados de rendimiento.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, sin cifras publicadas que lo confirmen.
- Opciones de despliegue: `onnxruntime-web` 1.31.1 (incluido en el repositorio); también se podría usar con otros runtimes ONNX, siempre que soporten los datos externos `w` y el formato `*.pesi.gz`, algo que el repositorio no documenta.
- Latencia y throughput: no disponibles.
- Espacio en disco y red: el conjunto completo suma del orden de 44 MB comprimidos, repartidos entre los once ficheros ONNX y los dos ficheros de pesos.

## Comparativa con modelos similares

| Modelo | Tipo | Resoluciones / salida | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `spuntly/foto-web` | Paquete ONNX para navegador (BiRefNet_lite + Longpipe + onnxruntime-web) | 384, 512, 1024 px; 5 puntos y malla de 478 puntos | 6 bits y 8 bits, ficheros `*.pesi.gz` zipped | MIT | Hugging Face, repo de 0.0 GB declarado |
| `ZhengPeng7/BiRefNet_lite` | Segmentación de imagen original | No disponible en la informacion suministrada | Pesos originales | MIT | Hugging Face |
| `Longpipe/longpipe` | Puntos faciales y malla facial original | 5 puntos y 478 puntos | Pesos originales | MIT | Hugging Face |

Los modelos comparables directos son los dos orígenes del paquete; para ambos se dispone de licencia MIT y procedencia verificable por commit, pero no de una comparativa de rendimiento publicada en esta información.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo día: no hay evidencia pública de uso ni de validación por terceros.
- El tamaño del repo figura como 0.0 GB pese a contener ficheros que suman decenas de megabytes; conviene comprobar los hashes SHA-256 publicados antes de integrarlo en producción.
- Los pesos están cuantizados a 6 y 8 bits con una escala por canal; aunque la reescritura de la convolución deformable mantiene una diferencia máxima de 4e-5, no hay un informe publicado de degradación de precisión frente a los modelos originales.
- La ejecución en el navegador depende de que el runtime soporte los datos externos `w` en el formato `*.pesi.gz`; el repositorio no documenta compatibilidad con otras herramientas, como conversión a GGUF o uso con runtimes ONNX de escritorio.
- Al ser un paquete derivado, los riesgos de sesgo y de fallos de segmentación son los de BiRefNet_lite y Longpipe; no se publican avales sobre fondos de baja calidad, oclusiones o imágenes con múltiples caras.
- No hay información sobre idiomas, porque las tareas son de visión; no aplica a elaboración de texto.
- Licencia MIT sin restricción de uso comercial, pero se deben mantener los avisos de copyright de los tres orígenes (ZhengPeng, Sam Bhattacharyya y Microsoft Corporation).

## Enlaces

- Hugging Face: https://huggingface.co/spuntly/foto-web
- Modelo original de segmentación: https://huggingface.co/ZhengPeng7/BiRefNet_lite (commit `2ae66b9b0d60c56f52edeb37328a1fa5e425bfcc`)
- Modelo original de puntos faciales y malla: https://huggingface.co/Longpipe/longpipe (commit `521aefefe13e238aeb8bab0916e6dfe2456bbdd1`)
- Motor de ejecución: https://www.npmjs.com/package/onnxruntime-web (versión 1.31.1)
