# qualcomm/NetVLAD

## Resumen

NetVLAD es un modelo de reconocimiento visual de lugares (*visual place recognition*) desarrollado originalmente en el paper arXiv:1511.07247 y redistribuido por Qualcomm como parte de su catálogo Qualcomm AI Hub Models. Se trata de una red convolucional basada en una columna vertebral VGG-16 que agrega descriptores locales densos en un descriptor VLAD compacto de 32.768 dimensiones, normalizado L2, mediante una asignación suave diferenciable a centroides de clúster aprendidos. El resultado es un vector adecuado para recuperación de lugares por vecino más cercano entre imágenes tomadas en condiciones variables de iluminación, punto de vista y estación.

La relevancia de esta ficha reside en que no es un modelo de lenguaje ni un modelo generativo, sino un extractor de características de imagen optimizado para inferencia en NPU de dispositivos Qualcomm (Snapdragon, Dragonwing y QCS). Qualcomm publica artefactos pre-exportados en ONNX y QNN_DLC, tanto en precisión float como en cuantización w8a8_mixed_int16, con métricas de latencia y memoria por chipset. Es, por tanto, una pieza útil para desarrolladores de robótica, SLAM ligero y localización en interiores o exteriores que necesiten ejecutar recuperación de imágenes en hardware móvil o embebido.

La información disponible no incluye número de parámetros, longitud de contexto (concepto no aplicable a un extractor de características) ni detalles del conjunto de entrenamiento; estos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con backbone VGG-16 y capa de agregacion NetVLAD (asignacion suave a centroides VLAD) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: extractor de caracteristicas de imagen) |
| Tipos de cuantizacion | float y w8a8_mixed_int16 (artefactos pre-exportados) |
| Idiomas soportados | no disponible (modelo de vision, no textual) |
| Licencia | MIT |
| Formato de pesos | PyTorch (libreria); artefactos exportados en ONNX y QNN_DLC |

## Arquitectura y entrenamiento

NetVLAD combina una red convolucional VGG-16 como extractor de descriptores locales por píxel con una capa de agregación VLAD diferenciable. Esa capa aprende centroides de clúster y, para cada descriptor local, calcula una asignación suave (soft assignment) sobre los centroides; la agregación de residuos ponderados produce un descriptor global de 32.768 dimensiones que se normaliza en norma L2. La salida sirve para búsqueda por similitud coseno o distancia euclídea entre consulta y base de datos de lugares.

El modelo original se publicó en el artículo arXiv:1511.07247 y la implementación de referencia citada por Qualcomm es la de Nanne (`pytorch-NetVlad`). Qualcomm no documenta en la información disponible el conjunto de datos de entrenamiento, el número de tokens o muestras vistas, ni si hubo etapas de ajuste fino específicas para su despliegue. Tampoco se documentan innovaciones adicionales como decodificación especulativa, atención lineal u otras técnicas propias de modelos generativos; la innovación relevante es la propia capa NetVLAD y la optimización de exportación para NPU mediante Qualcomm AI Hub Workbench y QAIRT.

## Capacidades

- Extracción de descriptores globales de imagen de 32.768 dimensiones, normalizados L2, para recuperación por vecino más cercano.
- Reconocimiento visual de lugares (*visual place recognition*) robusto a cambios de iluminación, estación y punto de vista, según la formulación original de NetVLAD.
- Clasificación de imagen como etiqueta de pipeline (`image-classification`), aunque el uso previsto es la recuperación, no la clasificación cerrada.
- Ejecución en NPU de chipsets Qualcomm con latencias de milisegundos (7,2 ms a 228 ms según chipset y precisión, según la tabla de rendimiento de la model card).
- Exportación con configuraciones personalizadas: pesos ajustados, formas de entrada propias y configuraciones de dispositivo/runtime mediante la librería Qualcomm AI Hub Models.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües; no es un modelo de lenguaje.
- No dispone de modo de visión generativo ni audio; su única modalidad de entrada es imagen.

## Casos de uso

- Localización y relocalización en robótica móvil: el descriptor de 32.768 dimensiones permite construir un índice de lugares y recuperar el candidato más cercano a la imagen actual para inicializar o corregir un sistema SLAM, con inferencia en NPU a 8-40 ms en chipsets Snapdragon de gama alta.
- SLAM Visual ligero en dispositivos Android: al ejecutarse en NPU con artefactos QNN_DLC u ONNX y consumos de memoria del orden de decenas a cientos de megabytes (hasta 346 MB en el peor caso documentado), es viable en un teléfono o en un SoC Dragonwing.
- Navegación asistida en interiores: recuperación de la posición aproximada a partir de una base de imágenes de pasillos, plantas o almacenes, usando distancia L2 entre descriptores normalizados.
- Inspección industrial y seguimiento de activos: comparación de fotografías tomadas por un dron o un vehículo guiado para detectar si un punto de inspección coincide con una referencia previa bajo iluminación distinta.
- Detección de cambios y monitorización de obra: indexación de imágenes periódicas de un emplazamiento y recuperación de la vista más parecida para alinear y comparar.
- Realidad aumentada y experiencias basadas en ubicación: reconocimiento de un entorno previamente mapeado para anclar contenido digital en la posición correcta, con latencia compatible con uso interactivo en Snapdragon 8 Elite (7-8 ms en float).
- Recuperación de imágenes en aplicaciones de búsqueda visual: uso del vector como representación global en un índice ANN (por ejemplo, FAISS) para búsqueda de "lugares parecidos" en catálogos fotográficos.
- Prototipado en hardware embebido: validación de pipelines de visión en plataformas Dragonwing IQ-8275, IQ-9075, QCS8550 o QCS6490 antes de portar a producción, con métricas ya publicadas de latencia y pico de memoria.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks académicos (por ejemplo, recalls de Pittsburgh 30k o Tokyo 24/7). Los únicos datos cuantitativos publicados son métricas de latencia y memoria por chipset y precisión en NPU, que se resumen a continuación en una selección representativa:

| Chipset | Runtime | Precision | Inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 7,198 | 4 - 152 |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 7,428 | 4 - 153 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 8,3 | 0 - 148 |
| Snapdragon X2 Elite | ONNX | float | 10,6 | 4 - 4 |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 11,299 | 2 - 146 |
| Snapdragon X Elite | ONNX | float | 19,308 | 26 - 26 |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 36,14 | 4 - 190 |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | w8a8_mixed_int16 | 7,459 | 1 - 160 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a8_mixed_int16 | 8,782 | 1 - 181 |
| Snapdragon X2 Elite | ONNX | w8a8_mixed_int16 | 9,478 | 1 - 1 |
| Snapdragon X Elite | ONNX | w8a8_mixed_int16 | 24,098 | 10 - 10 |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a8_mixed_int16 | 34,299 | 1 - 207 |
| Dragonwing QCS6490 | ONNX | w8a8_mixed_int16 | 134,791 | 161 - 168 |
| Dragonwing Q-6690 | ONNX | w8a8_mixed_int16 | 228,27 | 116 - 300 |
| Snapdragon 7 Gen 4 Mobile | ONNX | w8a8_mixed_int16 | 70,597 | 163 - 346 |

En todos los casos documentados la unidad de cómputo principal es la NPU.

## Requisitos de hardware

- Inferencia orientada a NPU de Qualcomm: los artefactos QNN_DLC y ONNX están compilados para QAIRT 2.51 y ONNX Runtime 1.30.0, y la model card reporta unidad de cómputo primaria NPU en todos los chipsets listados.
- Memoria pico observada: desde 1 MB en w8a8_mixed_int16 sobre Snapdragon X2 Elite hasta 346 MB en w8a8_mixed_int16 sobre Snapdragon 7 Gen 4 y Dragonwing Q-7790; en float el rango va de 4 MB a 190 MB.
- Latencia: 7,2-11,3 ms en la gama Snapdragon 8 Elite / X2 Elite en float; 19-36 ms en X Elite, 8 Gen 1 y QCS8450; hasta 134-228 ms en Dragonwing QCS6490, Q-6690 y Q-7790 con cuantización w8a8_mixed_int16.
- GPU de escritorio: no hay datos publicados para A100, H100 ni RTX 4090; el modelo está empaquetado para dispositivos Qualcomm, por lo que estos aceleradores no aparecen en la documentación disponible.
- Opciones de despliegue: ONNX Runtime (artefactos ONNX float y w8a8_mixed_int16), QNN DLC (QAIRT), y exportación propia mediante la librería Qualcomm AI Hub Models. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- No se han publicado cifras de throughput (imágenes por segundo) más allá de la recíproca de las latencias indicadas: aproximadamente 88-139 imágenes/s en float sobre Snapdragon 8 Elite Gen 5/Gen 6 y del orden de 4-7 imágenes/s en los Dragonwing de gama más baja con cuantización.

## Comparativa con modelos similares

La información disponible no incluye tablas comparativas frente a otros modelos de *visual place recognition*, y los resultados de búsqueda web obtenidos (páginas corporativas y enciclopédicas de Qualcomm) no aportan alternativas técnicas. Se indica únicamente la comparación de configuraciones internas del propio repositorio:

| Variante | Precision | Chipset de referencia | Latencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| NetVLAD ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 8,3 | 0 - 148 |
| NetVLAD ONNX | w8a8_mixed_int16 | Snapdragon 8 Elite Gen 5 For Galaxy | 8,782 | 1 - 181 |
| NetVLAD ONNX | float | Snapdragon X2 Elite | 10,6 | 4 - 4 |
| NetVLAD ONNX | w8a8_mixed_int16 | Snapdragon X2 Elite | 9,478 | 1 - 1 |

Comparativa con modelos alternativos (por ejemplo, CosPlace, MixVPR, EigenPlaces): no disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no hay documentación disponible sobre sesgos en el reconocimiento de lugares; al basarse en VGG-16 y en un conjunto de entrenamiento no especificado en esta ficha, el rendimiento puede degradarse en dominios visuales alejados de los datos originales del paper.
- Alucinación: no aplica en sentido generativo, pero sí existe riesgo de recuperar un lugar incorrecto cuando las condiciones de captura difieren mucho de la base de datos; el modelo devuelve siempre un descriptor, y el umbral de aceptación debe calibrarse en la aplicación.
- Contexto e idioma: no es un modelo textual; "idioma" y "longitud de contexto" no son parámetros aplicables. La salida depende de la resolución y las formas de entrada admitidas por el artefacto exportado.
- Licencia: MIT según la model card; el uso comercial está permitido, pero conviene verificar las condiciones del repositorio de referencia (`pytorch-NetVlad`) y de los artefactos de Qualcomm AI Hub, que pueden tener términos propios de descarga y uso.
- Producción: los artefactos pre-exportados están ligados a versiones concretas de QAIRT 2.51 y ONNX Runtime 1.30.0; actualizaciones de SDK pueden requerir re-exportación. La model card indica que el contenido mostrado se cortó en la tabla de rendimiento, por lo que faltan filas finales de chipset.
- Los enlaces de descarga apuntan a `qaihub-public-assets.s3.us-west-2.amazonaws.com` con versiones `v0.70.0`; la disponibilidad a largo plazo de esos objetos depende de Qualcomm.
- El uso en GPU de escritorio no está documentado ni validado por el autor para este empaquetado.
- No se dispone de número de parámetros ni de coste de entrenamiento, lo que limita estimar requisitos de memoria distintos de los medidos en NPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/NetVLAD
- NetVLAD en Qualcomm AI Hub: https://aihub.qualcomm.com/models/netvlad
- Repositorio Qualcomm AI Hub Models (v0.70.0, netvlad): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/netvlad
- Repositorio general de Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación de referencia en PyTorch: https://github.com/Nanne/pytorch-NetVlad
- Paper arXiv:1511.07247: https://arxiv.org/abs/1511.07247
- Artefacto ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/netvlad/releases/v0.70.0/netvlad-onnx-float.zip
- Artefacto ONNX w8a8_mixed_int16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/netvlad/releases/v0.70.0/netvlad-onnx-w8a8_mixed_int16.zip
- Artefacto QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/netvlad/releases/v0.70.0/netvlad-qnn_dlc-float.zip
- Imagen de demostración: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/netvlad/web-assets/model_demo.png
- Página corporativa de Qualcomm: https://www.qualcomm.com/
- Información de la compañía: https://www.qualcomm.com/company
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
- Qualcomm en Wikipedia: https://en.wikipedia.org/wiki/Qualcomm
