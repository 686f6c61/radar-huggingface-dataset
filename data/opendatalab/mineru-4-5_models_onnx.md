# opendatalab/MinerU-4.5_models_onnx

## Resumen

MinerU-4.5_models_onnx es un paquete de modelos locales en formato ONNX publicado por OpenDataLab para el backend `onnx` de MinerU 4.5, la herramienta de codigo abierto de extraccion y analisis de documentos (parsing de PDF e imagenes). No se trata de un unico modelo generativo, sino de un conjunto de modelos especializados que cubren las distintas etapas del pipeline: deteccion de layout, deteccion y reconocimiento de texto (OCR), deteccion de sellos, reconstruccion de estructura de tablas y reconocimiento de formulas.

El repositorio ocupa 1,2 GB e incluye grafos en FP16 que se cargan directamente sin necesidad de descomprimir el archivo. La version 4.5 actualiza varios componentes respecto a MinerU 4, entre ellos la deteccion de layout con PP-DocLayoutV4, OCR con PP-OCRv6 (variantes Tiny y Small), deteccion de sellos con PP-OCRv4 Seal Det, y el reconocimiento de formulas con PP-FormulaNet Plus-M Lite.

Su relevancia radica en que permite ejecutar todo el pipeline de parsing documental de forma completamente local y sin dependencias de servicios en la nube, con pesos empaquetados para inferencia optimizada en ONNX Runtime y una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos ONNX especializados por tarea: deteccion (PP-DocLayoutV4, PP-OCRv6 Det, PP-OCRv4 Seal Det), reconocimiento (PP-OCRv6 Small Rec), estructura de tablas (UNet y LynxTSR) y formulas (PP-FormulaNet Plus-M Lite) |
| Parametros totales | No disponible (bundle de varios modelos; el tamano del repositorio es de 1,2 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelos de vision/OCR por imagen, no modelos de lenguaje) |
| Tipos de cuantizacion | Grafos en FP16 (version ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`graphs.zip` + `weights.data` para MFR/pp_formulanet_plus_m_lite), `manifest.json` con hashes |

## Arquitectura y entrenamiento

El paquete agrupa varios modelos ONNX independientes, cada uno dedicado a una tarea concreta del pipeline de parsing documental. La tabla de la model card detalla la asignacion: deteccion de layout con PP-DocLayoutV4; deteccion de texto con PP-OCRv6 Tiny Det para cuerpo de texto y Small Det para tablas; deteccion de sellos con PP-OCRv4 Seal Det; reconocimiento de texto con PP-OCRv6 Small Rec; estructura de tablas mediante UNet y LynxTSR; y reconocimiento de formulas con PP-FormulaNet Plus-M Lite.

Los grafos se distribuyen en FP16 y, segun la model card, el archivo se carga sin necesidad de extraerlo. Para el reconocimiento de formulas (MFR/pp_formulanet_plus_m_lite) es necesario descargar el directorio completo, manteniendo juntos `graphs.zip` y `weights.data`. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion de los datasets ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Deteccion de layout de pagina en documentos PDF e imagenes (PP-DocLayoutV4).
- Deteccion y reconocimiento de texto mediante OCR de dos pasadas (PP-OCRv6 Tiny/Small Det y Small Rec).
- Deteccion de sellos y estampillas en documentos (PP-OCRv4 Seal Det).
- Reconstruccion de la estructura de tablas con UNet y LynxTSR.
- Reconocimiento de formulas matematicas (PP-FormulaNet Plus-M Lite).
- Inferencia local completa mediante ONNX Runtime, sin dependencias de servicios externos.
- Verificacion de integridad de pesos con hashes incluidos en `manifest.json`.
- No se documentan capacidades de generacion de texto, tool calling, agentes ni multimodalidad generativa.

## Casos de uso

- Digitalizacion masiva de archivos historicos: el pipeline combina layout, OCR y deteccion de sellos para extraer texto estructurado de escaneos antiguos, manteniendo el orden de lectura y separando regiones como sellos y parrafos.
- Extraccion de texto de facturas y albaranes: PP-DocLayoutV4 identifica campos y bloques, mientras PP-OCRv6 reconoce el texto y LynxTSR reconstruye las tablas de importes, lo que permite generar datos estructurados para sistemas contables.
- Transposicion de articulos cientificos: la combinacion de OCR y PP-FormulaNet Plus-M Lite convierte formulas e imagenes de publicaciones en texto y expresiones matematicas procesables, util para buscadores academicos o bases de conocimiento.
- Procesamiento de documentos en entornos sin red: al ser un bundle ONNX local, puede desplegarse en infraestructura aislada (sector publico, banca, sanidad) donde no se permite enviar documentos a APIs externas.
- Indexacion de contratos y expedientes para busqueda interna: el parser PRODUCE texto y layout estructurados a partir de PDFs escaneados, que alimentan posteriormente un motor RAG o un buscador de texto completo.
- Extraccion de tablas en informes financieros: UNet y LynxTSR reconstruyen la estructura de celdas, permitiendo exportar tablas a CSV/XLSX para analisis con hojas de calculo o pipelines de BI.
- Integracion en pipelines de digitalizacion documental: los scripts `mineru-kit models download` y `verify` facilitan la descarga y validacion reproducible de los pesos en entornos CI/CD o en despliegues contenedorizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no especificada en la informacion disponible; el repositorio completo ocupa 1,2 GB en disco y los modelos son de tamano reducido (variantes Tiny/Small de OCR), por lo que la inferencia es viable en GPU de gama media y probablemente en CPU.
- GPU recomendadas: no se documentan; por el tamano de los modelos, es esperable que cualquier GPU NVIDIA con soporte CUDA para ONNX Runtime (desde RTX 3060 en adelante) sea suficiente.
- GPU consumer: previsiblemente si (tarjetas con 4-8 GB de VRAM o inferencia en CPU), aunque no se aporta confirmacion oficial.
- Opciones de despliegue: ONNX Runtime como backend principal integrado en MinerU 4.5; la model card no menciona vLLM, llama.cpp, Ollama ni TGI (no son modelos de lenguaje).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparativas en la informacion proporcionada. Como referencia por herramienta y origen:

| Aspecto | MinerU-4.5_models_onnx | MinerU-4_models_onnx | Otros parsers OCR |
|---|---|---|---|
| Desarrollador | OpenDataLab | OpenDataLab | no disponible |
| Layout | PP-DocLayoutV4 | version anterior | no disponible |
| OCR | PP-OCRv6 Tiny/Small | version anterior | no disponible |
| Formulas | PP-FormulaNet Plus-M Lite | version anterior | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 | no disponible |
| Formato | ONNX (FP16) | ONNX | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje generativo: no sirve para chat, generacion de texto ni razonamiento; su uso esta limitado a parsing documental.
- La model card no especifica los idiomas soportados por el OCR; la cobertura multilingue no puede confirmarse a partir de los datos disponibles.
- Para el reconocimiento de formulas es obligatorio descargar el directorio `MFR/pp_formulanet_plus_m_lite/` completo y mantener `graphs.zip` y `weights.data` juntos; la omision de uno de los archivos impide la carga.
- Los clientes anteriores de MinerU deben seguir usando MinerU 4 (`opendatalab/MinerU-4_models_onnx`) en lugar de este paquete, segun la propia model card.
- La informacion disponible no detalla sesgos, precision del OCR ni tasas de error; estas deberian evaluarse en el corpus concreto de uso antes de llevar el sistema a produccion.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y las atribuciones correspondientes.
- El repositorio muestra un numero de descargas y likes de 0 en el momento de la consulta y una fecha de creacion muy reciente (17 de diciembre de 2026), lo que sugiere que la comunidad aun no ha validado ampliamente esta version; conviene probarla en un entorno controlado antes de adoptarla.

## Enlaces

- Hugging Face: https://huggingface.co/opendatalab/MinerU-4.5_models_onnx
- ModelScope: https://modelscope.cn/models/OpenDataLab/MinerU-4.5_models_onnx
- Documentacion de fuentes de modelos de MinerU: https://opendatalab.github.io/MinerU/usage/model_source/
- Version anterior (MinerU 4): https://huggingface.co/opendatalab/MinerU-4_models_onnx
- Manifiesto de hashes: https://huggingface.co/opendatalab/MinerU-4.5_models_onnx/blob/main/manifest.json
