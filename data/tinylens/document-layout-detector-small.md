# tinylens/document-layout-detector-small

## Resumen

tinylens/document-layout-detector-small es un modelo de deteccion de objetos especializado en el analisis de maquetacion de documentos. Lo desarrolla el autor tinylens y su funcion es localizar, en la imagen de una pagina, una caja delimitadora por cada region estructural entre las 11 clases definidas por DocLayNet: pie de foto, nota al pie, formula, elemento de lista, pie de pagina, cabecera, imagen, cabecera de seccion, tabla, texto y titulo. No genera texto ni responde preguntas: es un componente de vision que alimenta pipelines de extraccion de documentos (document AI) con la geometria de la pagina ya segmentada.

El modelo parte de D-FINE small, una arquitectura de deteccion de objetos con decodificacion por refinamiento, y se ha reentrenado exclusivamente sobre DocLayNet v1.2, partiendo de los pesos de ustc-community/dfine-small-coco. Con solo 10,2 millones de parametros alcanza 76,54 de mean AP en el conjunto de test oficial de DocLayNet, 2,02 puntos por encima del mejor modelo comparable (Aryn deformable-detr-DocLayNet, de 41M de parametros) y con un coste de CPU de 122 ms por pagina en su variante int8.

Su relevancia practica esta en el binomio tamano-rendimiento: 16 MB en ONNX int8, licencia Apache-2.0 y ejecucion en CPU, lo que permite integrar deteccion de maquetacion en entornos sin GPU, en el navegador o en servicios de alto volumen. La model card incluye un demo que corre integramente en el navegador sin subir documentos, y el modelo declara compatibilidad con endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE small (detector de objetos, familia transformer con decodificacion por refinamiento) |
| Parametros totales | 10.261.461 (10,2M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 960x960) |
| Tipos de cuantizacion | fp32 (ONNX, 46 MB) e int8 (ONNX, 16 MB); pesos safetensors en el repo |
| Idiomas soportados | no disponible (el modelo no procesa texto; las etiquetas de clase estan en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx fp32 y model_quantized.onnx int8) |

## Arquitectura y entrenamiento

El modelo es un D-FINE small, un detector de objetos de la familia DETR con un mecanismo de refinamiento iterativo de las cajas y de las distribuciones de probabilidad por clase. La entrada es una imagen de pagina RGB normalizada a [0, 1] y redimensionada a 960x960 **sin preservar la relacion de aspecto**; la salida son 300 consultas (queries), cada una con un vector de 11 probabilidades sigmoideas (una por clase DocLayNet) y una caja en formato centro-x, centro-y, ancho y alto relativa a la imagen. La lista de clases es `["caption", "footnote", "formula", "list_item", "page_footer", "page_header", "picture", "section_header", "table", "text", "title"]` y esta disponible en `config.json` como `id2label`.

El entrenamiento se realizo exclusivamente sobre el dataset docling-project/DocLayNet-v1.2, partiendo de los pesos de ustc-community/dfine-small-coco (preentrenado en COCO). La model card no detalla el numero de tokens, la composicion exacta del dataset ni si hubo etapas de ajuste adicionales mas alla del fine-tuning supervisado sobre DocLayNet. La evaluacion se hizo sobre las 4.999 paginas del split de test oficial de DocLayNet (informes financieros, manuales, articulos cientificos, leyes y regulaciones, patentes y licitaciones publicas) con imagenes cuadradas de 1025x1025 tal como se distribuyen en DocLayNet-v1.2, y ninguno de los modelos comparados fue entrenado con esas paginas.

## Capacidades

- Deteccion de maquetacion de documentos: devuelve una caja por region en las 11 clases de DocLayNet.
- Deteccion de tablas como region (clase `table`); para estructura interna de tablas el autor remite a tinylens/table-structure-detector-small.
- Deteccion de imagenes, formulas, listas, titulos, cabeceras y pies de pagina, notas al pie y pie de foto.
- Ejecucion en CPU con ONNX Runtime (122 ms por pagina en int8) y en navegador mediante el demo oficial.
- Compatibilidad con la libreria transformers mediante `DFineForObjectDetection`, sin codigo remoto.
- Salida COCO-style con umbral de confianza configurable y supresion de duplicados por IoU (el autor recomienda quedarse con la caja de mayor puntuacion cuando dos cajas de la misma clase superan IoU 0,5).
- No soporta tool calling, agentes, generacion de texto, vision general, audio ni razonamiento multi-paso: es un detector puro.

## Casos de uso

- Digitalizacion de facturas y albaranes: el detector localiza cabeceras, tablas, texto y pies de pagina para que un pipeline posterior recorte cada region y la envie a un motor de OCR o a un extractor de campos, reduciendo el ruido de texto irrelevante.
- Procesamiento de articulos cientificos: identifica formulas, imagenes y pies de foto para separar el contenido visual del texto corrido antes de la extraccion de metadatos o de la conversion a Markdown.
- Conversion de PDF a formatos estructurados: integrado en un conversor tipo docling, aporta la geometria de las regiones que permite reconstruir el orden de lectura y la jerarquia de secciones.
- Analisis de informes financieros y licitaciones publicas: al estar entrenado sobre DocLayNet, que incluye estas tipologias, detecta tablas y cabeceras de seccion en documentos administrativos de gran extension.
- Procesamiento masivo en servidores sin GPU: con 16 MB en int8 y 122 ms por pagina en CPU, permite indexar decenas de miles de paginas al dia en una sola maquina sin coste de acelerador.
- Aplicaciones web privacy-first: el demo del autor demuestra que el modelo puede ejecutarse en el navegador del usuario, de modo que el documento nunca sale del dispositivo, util para despachos legales o entornos sanitarios.
- Preprocesado para OCR selectivo: al detectar que regiones son texto frente a imagenes o formulas, se puede aplicar OCR solo a las zonas relevantes y ahorrar computo.

## Benchmarks y rendimiento

Resultados de la model card: AP estilo COCO (IoU 0,50:0,95, hasta 100 detecciones por pagina) por clase y media sobre las 11 clases, en las 4.999 paginas del test oficial de DocLayNet. El tiempo de CPU corresponde al modelo int8 ONNX con ONNX Runtime (el modelo evaluado) o a PyTorch (los demas), y el autor lo califica de aproximado.

| Modelo | Parametros | Licencia | Mean AP (DocLayNet test) | AP50 | ms CPU / pagina |
|---|---|---|---|---|---|
| tinylens/document-layout-detector-small (este modelo) | 10,2M | Apache-2.0 | 76,54 | 90,18 | 122 |
| tinylens/document-layout-detector-base | 19,5M | Apache-2.0 | 78,38 | 91,32 | 230 |
| Aryn deformable-detr-DocLayNet | 41,0M | Apache-2.0 | 74,52 | 90,85 | 1766 |
| docling-layout-heron | 42,8M | Apache-2.0 | 69,01 | 86,35 | 336 |
| docling-layout-egret-medium | 19,5M | Apache-2.0 | 66,79 | 85,06 | 163 |
| docling-layout-egret-large | 31,1M | Apache-2.0 | 66,19 | 85,50 | 249 |
| docling-layout-egret-xlarge | 62,5M | Apache-2.0 | 65,93 | 85,27 | 425 |
| avbiswas dfine-nano-doclaynet | 3,7M | Apache-2.0 | 66,18 | 84,20 | 104 |
| PP-DocLayoutV3 | 33,2M | Apache-2.0 | 36,47 | 57,78 | 549 |

La model card indica que este modelo queda por detras del mejor comparado en 5 de las 11 clases, entre ellas nota al pie (75,78 frente a 76,20 de Aryn) y formula (66,29 frente a 69,38 de docling-layout-egret-large). El texto proporcionado se interrumpe en la clase `picture`, por lo que el desglose completo por clase no esta disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 ocupa 16 MB y puede ejecutarse en CPU.
- GPU recomendadas: cualquiera con al menos 1 GB de memoria si se quiere acelerar la inferencia (RTX 4090, A100, H100); no es necesario hardware de datacenter.
- Cabe en cualquier GPU de consumo, e incluso en el navegador mediante el demo oficial.
- Opciones de despliegue: ONNX Runtime (via `onnx/model_quantized.onnx` o `onnx/model.onnx`), transformers con `DFineForObjectDetection` (sin codigo remoto), y endpoints de Hugging Face (el modelo declara `endpoints_compatible`).
- Latencia y throughput: 122 ms por pagina en CPU con el modelo int8 segun la model card; el resto de cifras de latencia en GPU no estan disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Mean AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinylens/document-layout-detector-small | 10,2M | imagen 960x960 | 76,54 | Apache-2.0 | Hugging Face, ONNX + safetensors |
| tinylens/document-layout-detector-base | 19,5M | imagen 960x960 | 78,38 | Apache-2.0 | Hugging Face |
| Aryn deformable-detr-DocLayNet | 41,0M | imagen con lado corto 800 px | 74,52 | Apache-2.0 | Hugging Face |
| docling-layout-egret-medium | 19,5M | imagen 640x640 | 66,79 | Apache-2.0 | Hugging Face |

Frente a sus alternativas directas, este modelo ofrece la mejor relacion entre precision y coste computacional de la tabla: supera en mean AP a modelos de 2 a 6 veces mas grandes y solo queda por detras de su hermano base (19,5M, +1,84 puntos de AP) y de algunas clases concretas de docling-layout-egret-large y Aryn. Todos los comparados comparten licencia Apache-2.0.

## Limitaciones y advertencias

- Es un detector de maquetacion, no un modelo de lenguaje: no genera texto, no responde preguntas y no soporta tool calling ni agentes.
- El redimensionado a 960x960 no preserva la relacion de aspecto, lo que puede distorsionar la geometria en paginas con formatos muy alargados.
- Queda por detras del mejor modelo comparado en 5 de las 11 clases (nota al pie, formula y otras), por lo que en documentos con muchas formulas o notas al pie conviene evaluar alternativas.
- Entrenado solo con DocLayNet: su rendimiento fuera de las tipologias de ese dataset (informes financieros, manuales, articulos, leyes, patentes, licitaciones) no esta validado y puede degradarse en maquetaciones atipicas.
- El dataset DocLayNet tiene licencia CDLA-Permissive-1.0, distinta de la licencia del modelo (Apache-2.0); conviene revisar las condiciones de uso de los datos si se redistribuye.
- Riesgo de cajas duplicadas de la misma clase: el autor recomienda aplicar supresion por IoU superior a 0,5.
- El umbral de confianza (0,4 en los ejemplos de la model card) afecta directamente a la precision y al recall; debe calibrarse por caso de uso.
- No hay informacion sobre sesgos demograficos o geograficos; al ser un modelo de vision sobre documentos, el sesgo relevante seria el de las tipologias documentales representadas en DocLayNet.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/document-layout-detector-small
- Modelo hermano base: https://huggingface.co/tinylens/document-layout-detector-base
- Demo en el navegador: https://huggingface.co/spaces/tinylens/document-layout-detector
- Detector de tablas: https://huggingface.co/tinylens/table-detector-small
- Detector de estructura de tablas: https://huggingface.co/tinylens/table-structure-detector-small
- Modelo base: https://huggingface.co/ustc-community/dfine-small-coco
- Dataset: https://huggingface.co/datasets/docling-project/DocLayNet-v1.2
- Comparado Aryn deformable-detr-DocLayNet: https://huggingface.co/Aryn/deformable-detr-DocLayNet
- Comparado docling-layout-heron: https://huggingface.co/docling-project/docling-layout-heron
- Comparado docling-layout-egret-medium: https://huggingface.co/docling-project/docling-layout-egret-medium
- Comparado docling-layout-egret-large: https://huggingface.co/docling-project/docling-layout-egret-large
- Comparado docling-layout-egret-xlarge: https://huggingface.co/docling-project/docling-layout-egret-xlarge
- Comparado avbiswas dfine-nano-doclaynet: https://huggingface.co/avbiswas/dfine-nano-doclaynet
- Comparado PP-DocLayoutV3: https://huggingface.co/PaddlePaddle/PP-DocLayoutV3_safetensors
