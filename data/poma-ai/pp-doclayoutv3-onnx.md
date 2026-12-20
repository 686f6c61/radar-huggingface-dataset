# poma-ai/PP-DocLayoutV3-ONNX

## Resumen

PP-DocLayoutV3-ONNX es una exportacion a formato ONNX del modelo PP-DocLayoutV3 de PaddlePaddle, un detector de layout de documentos orientado a tareas de analisis estructural de paginas. El modelo identifica regiones como bloques de texto, titulos, tablas, figuras y formulas sobre una imagen de pagina, de modo que cada region pueda procesarse despues con el lector OCR adecuado. La version publicada por poma-ai se emplea en POMA PrimeCut on-prem, el motor de estructuración documental de POMA AI, donde se ejecuta en CPU junto a los lectores OCR.

Se trata de un modelo de deteccion de objetos (pipeline `object-detection`) derivado del modelo base `PaddlePaddle/PP-DocLayoutV3` y exportado a ONNX por `alex-dinh`. El repositorio ocupa aproximadamente 0,3 GB y se distribuye bajo licencia Apache-2.0. No se dispone de informacion publica sobre arquitectura interna, numero de parametros, longitud de contexto ni idiomas soportados en la informacion proporcionada.

Su relevancia actual radica en que el formato ONNX permite desplegar el detector en entornos sin GPU y sin el framework PaddlePaddle, integrándolo en pipelines de digitalizacion documental, archivado y extraccion de informacion estructurada en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de deteccion de objetos para layout documental) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el tag indica `base_model:quantized:PaddlePaddle/PP-DocLayoutV3`, sin detalle del esquema) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Se conoce que es un detector de objetos aplicado a layout documental, derivado de `PaddlePaddle/PP-DocLayoutV3`, y que la version publicada es una exportacion a ONNX realizada por `alex-dinh` y redistribuida sin cambios por poma-ai. El tag `base_model:quantized` sugiere que el modelo de origen o la exportacion incorpora algun esquema de cuantizacion, pero no se especifica cual.

No se dispone de datos sobre el conjunto de entrenamiento, numero de tokens o imagenes, composicion del dataset, ni sobre si se aplicaron tecnicas de ajuste fino o preferencia. Tampoco se documentan innovaciones tecnicas especificas en la model card.

## Capacidades

- Deteccion de regiones de layout en imagenes de pagina: bloques de texto, titulos, tablas, figuras y formulas.
- Salida compatible con pipelines de deteccion de objetos (cajas delimitadoras y clases de region).
- Integracion con lectores OCR posteriores para enrutar cada region al metodo de lectura adecuado.
- Ejecucion en CPU mediante runtime ONNX, sin dependencia de GPU ni de PaddlePaddle.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni tool calling, al ser un modelo de vision especializado.
- No se documentan capacidades multilingues ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo segmenta cada pagina en bloques de texto, titulos, tablas y figuras, permitiendo que un OCR posterior procese cada region con el lector y la configuracion adecuados.
- Extraccion de informacion de facturas y formularios: al aislar tablas y campos de texto, facilita la aplicacion de reglas de extraccion estructurada sobre regiones concretas.
- Archivado documental a gran escala: su ejecucion en CPU con ONNX permite procesar volumenes elevados de paginas en servidores sin GPU, reduciendo costes de infraestructura.
- Analisis de articulos cientificos: la deteccion de formulas, figuras y tablas permite separar contenido textual de contenido matematico o grafico para su tratamiento diferenciado.
- Pipelines de OCR on-premise: al integrarse en POMA PrimeCut on-prem junto a los lectores OCR, habilita despliegues en entornos con requisitos de privacidad o sin conectividad externa.
- Preprocesado para sistemas de recuperacion documental (RAG): la segmentacion por regiones mejora la calidad del texto extraido y la asociacion de titulos con sus secciones antes de indexar el contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecutarse en CPU mediante runtime ONNX.
- GPU recomendadas: no disponible; no se documenta soporte GPU especifico.
- Cabe en consumer GPU: no disponible; el despliegue de referencia es en CPU.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) en CPU; el modelo se usa en POMA PrimeCut on-prem junto a lectores OCR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poma-ai/PP-DocLayoutV3-ONNX | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (ONNX) |
| PaddlePaddle/PP-DocLayoutV3 | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (modelo base) |
| alex-dinh/PP-DocLayoutV3-ONNX | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (exportacion ONNX original) |

No se dispone de datos de rendimiento ni de parametros para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de robustez del modelo.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si existe riesgo de detecciones erroneas o regiones mal clasificadas en paginas de baja calidad o layouts atipicos.
- No se especifican limitaciones de idioma ni de resolucion de imagen en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero conviene conservar el fichero `LICENSE` y las atribuciones al modelo base y a la exportacion ONNX.
- El modelo es una exportacion sin cambios del trabajo de `alex-dinh`; posibles problemas de la exportacion original se heredan.
- No se documenta el esquema de cuantizacion aplicado, por lo que el impacto en precision frente al modelo base no es verificable con la informacion disponible.
- No se proporcionan metricas de precision, recall ni mAP, lo que dificulta validar su idoneidad en produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/poma-ai/PP-DocLayoutV3-ONNX
- Modelo base: https://huggingface.co/PaddlePaddle/PP-DocLayoutV3
- Exportacion ONNX original: https://huggingface.co/alex-dinh/PP-DocLayoutV3-ONNX
- Sitio de POMA AI: https://poma-ai.com
