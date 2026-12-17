# opendatalab/MinerU-4.5_models_onnx

## Resumen

MinerU-4.5_models_onnx es un paquete de modelos en formato ONNX publicado por opendatalab para el parseo local de documentos PDF e imagenes con el backend `onnx` de MinerU 4.5. No es un modelo generativo unico, sino un conjunto de modelos especializados que cubren el pipeline completo de extraccion de documentos: deteccion de layout (PP-DocLayoutV4), deteccion de texto (PP-OCRv6 Tiny Det y Small Det), deteccion de sellos (PP-OCRv4 Seal Det), reconocimiento de texto (PP-OCRv6 Small Rec), estructura de tablas (UNet y LynxTSR) y reconocimiento de formulas (PP-FormulaNet Plus-M).

El paquete esta pensado para ejecucion local sin depender de APIs externas, con un tamano de repositorio de 0.8 GB. El encoder y el decoder de PP-FormulaNet Plus-M se distribuyen como un par emparejado en FP32; MinerU genera variantes FP16 localmente para las GPU compatibles. La version 4.5 sustituye a MinerU 4, y los clientes antiguos deben seguir usando el paquete anterior.

Por su naturaleza de bundle de modelos de vision y OCR en ONNX, su relevancia radica en que permite desplegar pipelines de extraccion documental en entornos con recursos limitados o sin acceso a red, manteniendo el control sobre los datos procesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos de vision y OCR (deteccion de layout, deteccion y reconocimiento de texto, deteccion de sellos, estructura de tablas UNet/LynxTSR, reconocimiento de formulas encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de vision, no aplica contexto de texto) |
| Tipos de cuantizacion | FP32 para PP-FormulaNet Plus-M; FP16 generado localmente por MinerU para GPU compatibles; no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la ficha; la model card indica que los modelos originales conservan sus licencias y atribucion respectivas (ver aviso y licencia de LynxTSR) |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx` y demas modelos en ONNX) |

## Arquitectura y entrenamiento

El paquete agrupa varios modelos con arquitecturas distintas segun la tarea. La deteccion de layout usa PP-DocLayoutV4; la deteccion de texto combina PP-OCRv6 Tiny Det para texto de cuerpo y Small Det para tablas; la deteccion de sellos usa PP-OCRv4 Seal Det; el reconocimiento de texto emplea PP-OCRv6 Small Rec; la estructura de tablas se resuelve con UNet y LynxTSR; y el reconocimiento de formulas usa PP-FormulaNet Plus-M, con un encoder y un decoder emparejados en FP32.

No se proporciona informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre tecnicas de ajuste como RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas mas alla de la disponibilidad de variantes FP16 generadas localmente para GPU compatibles y la verificacion de integridad mediante `manifest.json` con hashes de archivos.

## Capacidades

- Deteccion de layout de pagina sobre PDF e imagenes mediante PP-DocLayoutV4.
- Deteccion de texto diferenciada: PP-OCRv6 Tiny Det para cuerpo de texto y Small Det para tablas.
- Deteccion de sellos con PP-OCRv4 Seal Det.
- Reconocimiento de texto con PP-OCRv6 Small Rec.
- Reconocimiento de estructura de tablas con UNet y LynxTSR.
- Reconocimiento de formulas con PP-FormulaNet Plus-M (encoder y decoder emparejados en FP32).
- Ejecucion local con backend ONNX, sin dependencia de APIs externas.
- Verificacion de integridad de los modelos descargados mediante `mineru-kit models verify`.
- Descarga gestionada mediante `mineru-kit models download` desde Hugging Face o ModelScope.
- Soporte de generacion local de variantes FP16 para GPU compatibles.

## Casos de uso

- Extraccion de texto de PDFs escaneados en entornos sin red: el paquete permite ejecutar todo el pipeline OCR en local con ONNX, procesando documentos sensibles sin enviar datos a servicios externos.
- Digitalizacion de facturas y documentos administrativos con tablas: la combinacion de PP-OCRv6 Small Det, PP-OCRv6 Small Rec y los modelos de estructura de tablas (UNet y LynxTSR) permite extraer contenido tabular de forma estructurada.
- Conversion de articulos cientificos a texto y formula: PP-FormulaNet Plus-M reconoce formulas matematicas, lo que facilita la conversion de papers en PDF a formatos como Markdown o LaTeX.
- Procesamiento de documentos con sellos oficiales: PP-OCRv4 Seal Det detecta sellos, util en la verificacion de contratos, certificados y documentos legales.
- Pipeline de ingesta documental en servidores con GPU limitada: al disponer de variantes FP16 generadas localmente, el paquete puede desplegarse en GPU de gama media para procesar lotes de documentos.
- Integracion en flujos de trabajo con MinerU: el paquete se descarga y verifica mediante `mineru-kit`, lo que permite automatizar la preparacion del entorno en pipelines de CI/CD o en contenedores.
- Archivado y busqueda de documentos historicos: la extraccion de texto y layout permite indexar documentos antiguos escaneados para su posterior busqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0.8 GB en disco, y PP-FormulaNet Plus-M se distribuye en FP32 con variantes FP16 generadas localmente para GPU compatibles.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona soporte para GPU compatibles con FP16.
- Cabe en GPU consumer: no disponible; al tratarse de modelos de vision y OCR de tamano moderado, es plausible su ejecucion en GPU consumer, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: backend ONNX integrado en MinerU 4.5, con descarga y verificacion mediante `mineru-kit`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| MinerU-4.5_models_onnx | Bundle de modelos de parseo documental (layout, OCR, tablas, formulas) | ONNX | no disponible (licencias de los modelos originales) | Hugging Face y ModelScope |
| MinerU-4_models_onnx | Bundle de la version anterior | ONNX | no disponible | Hugging Face (recomendado para clientes antiguos) |
| Modelos OCR individuales (PP-OCR, PP-DocLayout) | Modelos sueltos por tarea | ONNX u otros | segun cada modelo | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento ni de parametros para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La licencia del paquete no esta indicada en la ficha; la model card senala que los modelos originales conservan sus licencias y atribucion, por lo que es necesario revisar el aviso y la licencia de LynxTSR antes de un uso comercial.
- No se especifican los idiomas soportados por los modelos OCR, lo que limita la evaluacion de su cobertura multilingue.
- No hay informacion sobre sesgos, tasas de alucinacion ni precision en benchmarks.
- El paquete esta orientado exclusivamente al parseo de documentos; no es un modelo generativo de texto.
- Los clientes de versiones anteriores de MinerU deben seguir usando MinerU 4, ya que este paquete es especifico de MinerU 4.5.
- El encoder y el decoder de PP-FormulaNet Plus-M deben usarse como par emparejado en FP32; mezclar variantes puede degradar el reconocimiento de formulas.
- La generacion de variantes FP16 es local y depende de GPU compatibles; en hardware no compatible se usara FP32, con mayor consumo de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/opendatalab/MinerU-4.5_models_onnx
- ModelScope: https://modelscope.cn/models/OpenDataLab/MinerU-4.5_models_onnx
- Configuracion de MinerU (fuente de modelos): https://opendatalab.github.io/MinerU/usage/model_source/
- Paquete anterior MinerU 4: https://huggingface.co/opendatalab/MinerU-4_models_onnx
- Aviso de LynxTSR: Table/LynxTSR/NOTICE (dentro del repositorio)
- Licencia de LynxTSR: Table/LynxTSR/LICENSE (dentro del repositorio)
- Manifiesto de hashes: manifest.json (dentro del repositorio)
