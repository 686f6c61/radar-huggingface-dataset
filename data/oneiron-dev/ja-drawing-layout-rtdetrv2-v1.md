# oneiron-dev/ja-drawing-layout-rtdetrv2-v1

## Resumen

`ja-drawing-layout-rtdetrv2-v1` es un detector de layout basado en RT-DETRv2, publicado por oneiron-dev bajo licencia Apache 2.0, especializado en planos de ingenieria mecanica en japones e ingles. Se obtiene por ajuste fino de `docling-project/docling-layout-heron-101` a una resolucion de entrada de 1024x1024 y detecta nueve clases de regiones en una sola pasada: cinco macro (`title_block`, `bom_table`, `revision_table`, `notes_block`, `projection_view`) y cuatro micro (`dimension_callout`, `gdt_frame`, `surface_finish`, `balloon_callout`).

El problema que aborda es concreto: los modelos de layout para documentos de oficina detectan parrafos y tablas, pero fallan en cotas diminutas, marcos GD&T, simbolos de acabado superficial y cajetines de planos escaneados o cianotipos. El modelo resuelve esa carencia con un detector de objetos de 76,65 millones de parametros que corre a 55,94 paginas por segundo (17,88 ms por pagina) con 0,714 GiB de VRAM pico en una RTX 4090 en BF16 eager.

Su relevancia actual radica en la transferencia zero-shot: aunque los pesos se entrenaron exclusivamente con planos renderizados de forma procedural, el detector generaliza a 240 hojas CAD reales de 13 familias de piezas no vistas, con un F1 de 0,981 en `title_block` y 0,854 en `annotations` con umbral de score 0,50. Esto lo hace directamente usable en pipelines de digitalizacion de planos sin necesidad de datos CAD reales anotados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2 (transformer de deteccion de objetos end-to-end) |
| Parametros totales | 76.652.867 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada 1024x1024) |
| Tipos de cuantizacion | FP32 y BF16 verificados; no se documentan otras cuantizaciones |
| Idiomas soportados | ja, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, pipeline object-detection) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura RT-DETRv2, un detector de objetos end-to-end basado en transformer que sustituye las heuristicas de NMS por consultas de objeto aprendidas y decodificacion directa de cajas. Se parte del checkpoint `docling-project/docling-layout-heron-101` y se ajusta a resolucion 1024x1024 para capturar regiones micro de pequeno tamano, como cotas y marcos GD&T, que a resoluciones menores se pierden.

El entrenamiento se realizo integramente sobre planos renderizados de forma procedural, sin usar benchmarks CAD reales ni para entrenar ni para seleccionar el modelo. La evaluacion se hizo sobre un manifiesto de test congelado y disjunto por clusters, con bootstrap de B = 2000: 160 hojas multi-plantilla no vistas (estrato S1, 8 clusters de layout y fuente) y 240 hojas CAD reales de `dattasid/draftforge-cad-engineering-drawings` (estrato S2, 13 familias de piezas no vistas, solo evaluacion). El post-procesado es el estandar de `RTDetrV2ForObjectDetection` de Hugging Face con umbrales por defecto de 0,30 y 0,50. La ficha del autor registra tres rondas de iteracion sobre el mismo manifiesto, con la ronda 3 como release final.

## Capacidades

- Deteccion de objetos de layout en una sola pasada sobre imagenes de planos de ingenieria mecanica, con nueve clases definidas (`id2label` de 0 a 8).
- Deteccion de regiones macro: cajetin (`title_block`), lista de materiales (`bom_table`), tabla de revisiones (`revision_table`), bloque de notas (`notes_block`) y vistas de proyeccion (`projection_view`).
- Deteccion de regiones micro: cotas lineales, radiales, diametrales y de tolerancia (`dimension_callout`), marcos de tolerancia geometrica (`gdt_frame`), simbolos de acabado superficial (`surface_finish`) y globos de indice de pieza (`balloon_callout`).
- Soporte bilingue japones e ingles en los textos contenidos en los planos.
- Robustez ante variaciones de layout (rejilla superior, rejilla izquierda, ledger espejado, division superior/inferior, tira invertida), polaridad de cianotipo, rotacion de escaneo y ruido.
- No dispone de generacion de texto, tool calling, capacidades de agente ni modo de razonamiento; es exclusivamente un modelo de vision para deteccion.

## Casos de uso

- Digitalizacion de archivos de planos historicos: el modelo detecta cajetines, tablas de revisiones y bloques de notas en cianotipos y planos escaneados con rotacion y ruido, permitiendo extraer metadatos estructurados (numero de plano, revision, escala, material) antes de pasar a OCR.
- Extraccion de listas de materiales: la deteccion de `bom_table` y `balloon_callout` permite localizar la tabla de piezas y los globos que la referencian, facilitando la asociacion entre componentes y sus indices en la vista.
- Alimentacion de pipelines de OCR con regiones: al aislar cotas, marcos GD&T y simbolos de acabado superficial, se puede dirigir el OCR y los modelos de reconocimiento simbolico solo a las regiones relevantes, reduciendo falsos positivos sobre lineas y rayado del dibujo.
- Control de calidad de documentacion tecnica: verificar de forma automatica que un plano contiene cajetin, tabla de revisiones y bloque de notas antes de archivarlo o publicarlo en un PLM.
- Indexacion y busqueda de repositorios CAD: procesar lotes de planos a 55,94 paginas por segundo en una sola RTX 4090 para construir un indice por tipo de region y metadatos extraidos del cajetin.
- Conversion de planos a formato estructurado: combinar las cajas detectadas con OCR para reconstruir un documento con secciones (vistas, notas, BOM, cajetin) y alimentar sistemas de documentacion o visores interactivos.
- Procesamiento en produccion con requisitos de memoria ajustados: con 0,714 GiB de VRAM pico en BF16, el modelo cabe holgadamente en GPUs consumer y permite desplegar varios workers por GPU para tareas de digitalizacion masiva.

## Benchmarks y rendimiento

Estrato S1: 160 hojas multi-plantilla no vistas (8 clusters de layout y fuente).

| Precision | mAP50 | mAP50:95 | Macro F1@0.30 | Macro F1@0.50 | Peor cluster mAP50:95 | Peor cluster Macro F1@0.50 |
|---|---:|---:|---:|---:|---:|---:|
| FP32 | 1.0000 | 0.9870 | 0.9946 | 0.9973 | 0.9653 | 0.9835 |
| BF16 | 1.0000 | 0.9869 | 0.9943 | 0.9969 | no disponible | no disponible |

Bootstrap por clusters (8 clusters): mAP50:95 medio 0.9876 con IC 95% [0.9802, 0.9929]; Macro F1@0.50 medio 0.9976 con IC 95% [0.9935, 1.0000]. Paridad FP32/BF16: delta de 0.00008 en mAP50:95 y 0.00035 en Macro F1@0.50.

Estrato S2: 240 hojas CAD reales zero-shot (DraftForge, 13 clusters de familias de piezas no vistas).

| Umbral | Detecciones / pagina | Global P / R / F1 | `title_block` P / R / F1 | `annotations` P / R / F1 | `views` P / R / F1 |
|---:|---:|---|---|---|---|
| 0.30 | 14.85 | 0.737 / 0.785 / 0.760 | 0.987 / 0.975 / 0.981 | 0.837 / 0.859 / 0.848 | 0.256 / 0.329 / 0.288 |
| 0.50 | 12.88 | 0.813 / 0.751 / 0.781 | 0.987 / 0.975 / 0.981 | 0.878 / 0.830 / 0.854 | 0.326 / 0.258 / 0.288 |
| 0.70 | 11.59 | 0.852 / 0.709 / 0.774 | 0.991 / 0.971 / 0.981 | 0.915 / 0.785 / 0.845 | 0.333 / 0.213 / 0.260 |

Bootstrap por clusters (13 familias CAD): `title_block` F1@0.50 medio 0.9864, IC 95% [0.9770, 0.9949], peor cluster 0.9573 (`df_test_dirty`); `annotations` Recall@0.30 medio 0.8805, IC 95% [0.8530, 0.9082], peor cluster 0.8061 (`df_test_dirty`); `annotations` Precision@0.30 medio 0.8370, IC 95% [0.8072, 0.8653], peor cluster 0.7470 (`df_test_key`).

Progresion de iteraciones sobre el mismo manifiesto congelado:

| Ronda | S1 mAP50:95 | S1 Macro F1@0.50 | S2 `title_block` F1@0.50 | S2 `annotations` F1@0.30 / @0.50 | S2 `views` F1@0.50 | RTX 4090 BF16 bs=1 |
|---|---:|---:|---:|---|---:|---:|
| Ronda 1 | 0.9863 | 0.9961 | 0.987 | 0.813 / 0.819 | 0.281 | 69.15 paginas/s (14.46 ms) |
| Ronda 2 | 0.9890 | 0.9986 | 0.948 | 0.773 / 0.791 | 0.365 | 55.52 paginas/s (18.01 ms) |
| Ronda 3 (esta release) | 0.9870 | 0.9973 | 0.981 | 0.848 / 0.854 | 0.288 | 55.94 paginas/s (17.88 ms) |

## Requisitos de hardware

- VRAM pico medida: 0,714 GiB en BF16 eager sobre una RTX 4090 con batch size 1.
- GPU recomendadas: cualquier GPU con al menos ~1 GiB de VRAM libre en BF16; la medicion de referencia es en RTX 4090.
- Cabe en GPU consumer: si, con amplio margen, en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en GPUs de gama baja.
- Opciones de despliegue: libreria `transformers` con `RTDetrV2ForObjectDetection` y post-procesado estandar (umbrales 0.30 y 0.50); el autor no documenta despliegues con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un detector de objetos.
- Latencia y throughput: 17,88 ms por pagina y 55,94 paginas por segundo en RTX 4090 con BF16, batch size 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ja-drawing-layout-rtdetrv2-v1` | 76.652.867 | 1024x1024 | S1 mAP50:95 0.9870; S2 `title_block` F1@0.50 0.981, `annotations` F1@0.50 0.854 | apache-2.0 | Hugging Face, transformers |
| `docling-project/docling-layout-heron-101` (modelo base) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face |
| Modelos de layout para documentos de oficina (categoria generica) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | no disponible |

La informacion disponible solo permite comparar con el modelo base, del que no se detallan parametros ni metricas. No se dispone de datos de benchmarks de alternativas en la misma categoria de deteccion de layout en planos de ingenieria.

## Limitaciones y advertencias

- El rendimiento zero-shot en CAD real es solido en `title_block` (F1 0.981) y `annotations` (F1 0.854), pero bajo en `views` (F1 0.288 en todos los umbrales), por lo que la deteccion de vistas de proyeccion en planos reales no es fiable sin ajuste adicional.
- Las metricas S1 se obtuvieron sobre planos renderizados proceduralmente; aunque hay transferencia zero-shot a CAD real, el dominio de entrenamiento no incluye planos reales.
- Riesgo de falsos positivos y negativos en planos con ruido o baja calidad: el peor cluster de `annotations` Precision@0.30 cae a 0.7470 (`df_test_key`) y el peor Recall@0.30 a 0.8061 (`df_test_dirty`).
- El modelo solo cubre japones e ingles; planos en otros idiomas no estan soportados.
- Es un detector de layout, no un OCR ni un reconocedor de simbolos: no extrae el texto ni interpreta el contenido de las regiones detectadas.
- La licencia Apache 2.0 permite uso comercial, pero el dataset de evaluacion DraftForge (CC BY 4.0) no se redistribuye con el modelo y su uso se restringe a evaluacion.
- No se documentan sesgos especificos ni riesgos de alucinacion en el sentido de generacion de texto, al no ser un modelo generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/ja-drawing-layout-rtdetrv2-v1
- Modelo base: https://huggingface.co/docling-project/docling-layout-heron-101
- Dataset de evaluacion DraftForge (CC BY 4.0, solo evaluacion): https://huggingface.co/datasets/dattasid/draftforge-cad-engineering-drawings
