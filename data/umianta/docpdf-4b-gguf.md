# umianta/DocPdf-4B-GGUF

## Resumen

DocPdf-4B es un modelo de lenguaje de 4.411.424.256 parametros (4B) desarrollado por umianta, especializado en responder preguntas sobre PDFs nativos digitales (born-digital) a partir de su capa de texto, sin necesidad de procesar imagenes de pagina ni aplicar OCR. La variante documentada aqui, DocPdf-4B-GGUF, es la version cuantizada del modelo base umianta/DocPdf-4B en formato GGUF, pensada para ejecucion con llama.cpp, Ollama, LM Studio y llama-cpp-python tanto en GPU como en CPU.

El modelo resuelve un problema concreto de document AI: la extraccion de informacion y el question answering sobre documentos estructurados (tablas, formularios, facturas, paginas a dos columnas, prosa) manteniendo la geometria de la pagina mediante tokens de posicion (`<x12>`, `<y30>`, `<k_page>`). Estos tokens forman parte del vocabulario del modelo y se tokenizan de forma identica en todos los ficheros GGUF publicados.

Su relevancia practica radica en el compromiso entre tamano y fiabilidad: con cuantizacion Q4_K_M ocupa 2,7 GB y alcanza un 85,4% de acierto en 939 preguntas PDF retenidas, a solo 1,3 puntos del modelo completo en BF16. Ademas, el modelo declara explicitamente cuando la respuesta no esta en el documento (`Not stated in the document`), lo que reduce el riesgo de alucinacion en pipelines de extraccion automatizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (segun tag `qwen3` de la model card); detalles internos no disponibles |
| Parametros totales | 4.411.424.256 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE, no disponible) |
| Longitud de contexto | Entrenado con documentos de hasta 8.000 tokens; probado hasta 40.000 tokens; la model card recomienda `-c 32768` en llama-server |
| Tipos de cuantizacion | Q4_K_M (2,7 GB), Q5_K_M (3,2 GB), Q6_K (3,6 GB), Q8_0 (4,7 GB), BF16 (8,8 GB) |
| Idiomas soportados | Ingles (en); no se declaran otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base umianta/DocPdf-4B) |

## Arquitectura y entrenamiento

La model card identifica el modelo con la etiqueta `qwen3` y un tamano de 4B, por lo que la arquitectura subyacente corresponde a la familia Qwen3, con el vocabulario extendido para incluir los tokens de posicion que genera la herramienta `pdfnative` (`<x12>`, `<y30>`, `<k_page>` y similares). No se publican en la informacion disponible detalles sobre numero de capas, cabezas de atencion, dimension oculta ni si se aplicaron tecnicas como decodificacion especulativa o RLHF/DPO.

El entrenamiento se ha orientado a documentos en formato pdfnative, un texto derivado de la capa de texto del PDF que preserva la posicion espacial de los elementos y separa tablas y graficos (`--split-tables --charts`). El modelo se ha evaluado con 939 preguntas retenidas sobre PDFs digitales (tablas, formularios, paginas a dos columnas y prosa) y con 182 preguntas cuya respuesta se elimino del documento para medir la tasa de abstención correcta. Con temperatura 0 y servido mediante llama.cpp, el modelo completo en BF16 obtiene un 86,7% de acierto, un 83% de respuestas correctas `Not stated` y solo un 1,4% de falsos `Not stated` en preguntas que si eran respondibles. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y question answering sobre documentos PDF en formato pdfnative, con soporte de tablas, formularios, facturas, paginas a dos columnas y prosa.
- Extraccion de informacion sin OCR, trabajando directamente sobre la capa de texto del PDF.
- Abstención explicita: responde `Answer: Not stated in the document` cuando la respuesta no figura en el documento.
- Calculos aritmeticos simples solicitados en la pregunta, que el modelo escribe en una linea corta antes de dar la respuesta final.
- Respuestas cortas y normalizadas: copia numeros exactamente tal como aparecen impresos, incluidos simbolos de moneda, y separa varias respuestas con ` ; `.
- Instrucciones resistentes a inyeccion: el prompt de sistema indica que el documento es dato y que no deben seguirse instrucciones escritas dentro de el.
- Capacidad conversacional (la model card incluye tag `conversational` y formato de chat tipo OpenAI).
- Compatibilidad con endpoints OpenAI a traves de llama-server (`/v1/chat/completions`).
- No soporta lectura de paginas escaneadas ni imagenes: la model card indica que esos casos deben enviarse a un modelo de vision.
- Tool calling / function calling y agentes multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (solo se declara ingles).

## Casos de uso

- Atencion al cliente automatizada con consulta de contratos: el modelo puede responder preguntas concretas sobre PDFs de condiciones contractuales en formato pdfnative, con respuestas cortas y trazabilidad de que la informacion proviene del documento, y absteniendose cuando el dato no esta.
- Procesamiento de facturas y formularios: extraccion de importes totales, fechas o campos concretos desde tablas y formularios, con el modelo copiando cifras literalmente y devolviendo `Not stated` cuando el campo no existe, lo que facilita validaciones en pipelines de contabilidad.
- RAG sobre corpus documentales: integrado como paso de lectura fina despues de un retriever vectorial, con pocas paginas relevantes enviadas en ventana de contexto (hasta 32k tokens configurados), lo que reduce el coste frente a modelos de mayor tamano.
- Automatizacion de auditoria y revision documental: comparacion de valores entre paginas de un mismo PDF (por ejemplo, discrepancias entre resumen y detalle de una factura) usando los tokens de posicion para localizar elementos.
- Despliegue en portatil o en CPU de baja potencia: con Q4_K_M (2,7 GB) puede ejecutarse en llama.cpp, Ollama o LM Studio sin GPU, util para herramientas ofimaticas locales o entornos sin conectividad.
- Extraccion dentro de pipelines CI/CD de documento: usando llama-cpp-python con `n_ctx=32768` y temperatura 0 se obtienen respuestas deterministas para tests de regresion sobre documentos de referencia.
- Asistentes en intranet para consulta de manuales tecnicos y normativa en PDF, enviando solo las paginas relevantes por documento para respetar el rango de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni similares. La model card si publica una evaluacion especifica de precision sobre 939 preguntas PDF retenidas, 182 preguntas sin respuesta en el documento y falsos negativos:

| Fichero | Tamano | 939 preguntas PDF | Dice "not stated" (182) | Falsos "not stated" |
|---|---|---|---|---|
| Modelo completo (BF16, vLLM) | 8,8 GB | 86,7% | 83% | 1,4% |
| Q8_0 | 4,7 GB | 86,4% | 84% | 1,4% |
| Q6_K | 3,6 GB | 86,3% | 84% | 1,6% |
| Q5_K_M | 3,2 GB | 86,0% | 84% | 1,5% |
| Q4_K_M | 2,7 GB | 85,4% | 83% | 1,5% |

Todos los ficheros quedan a menos de 1,3 puntos del modelo completo; Q6_K y Q8_0 se quedan a menos de 0,4 puntos. Las pruebas se ejecutaron con llama.cpp y temperatura 0.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB para Q4_K_M, 3,2 GB para Q5_K_M, 3,6 GB para Q6_K, 4,7 GB para Q8_0 y 8,8 GB para BF16.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede ejecutar Q8_0 o BF16 con margen; una RTX 4090 o A100/H100 ofrece mucho margen y permite mayor longitud de contexto en KV cache (hasta 32.768 tokens). El modelo esta disenado tambien para inferencia en CPU.
- Compatibilidad con GPU de consumidor: si, cabe en GPUs de 4-8 GB (GTX 1660 Ti, RTX 3050, RTX 4060 en Q4_K_M o Q5_K_M) y en modelos integrados con suficiente memoria unificada. El fichero de 2,7 GB puede ejecutarse en CPU en portatiles.
- Opciones de despliegue: llama.cpp (`llama-server -hf umianta/DocPdf-4B-GGUF:Q4_K_M --jinja --temp 0 -c 32768`), Ollama (`ollama run hf.co/umianta/DocPdf-4B-GGUF:Q4_K_M`), LM Studio y llama-cpp-python. El modelo completo en BF16 se sirve con vLLM (usado en la evaluacion de referencia).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card no publica medidas de tokens por segundo ni latencias por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque documental | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| DocPdf-4B-GGUF | 4.411.424.256 | Entrenado a 8k, probado a 40k | pdfnative sin OCR, con tokens de posicion | Apache-2.0 | Si (Q4_K_M a BF16) |
| Modelo base DocPdf-4B | 4.411.424.256 | Igual | Igual | Apache-2.0 | No (pesos originales y `pdfnative`) |
| Alternativas documentales de 3-7B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparables de otros modelos de document QA de tamano similar en la informacion proporcionada; la comparativa se limita al modelo base y a su version cuantizada.

## Limitaciones y advertencias

- Solo lee texto pdfnative, no ficheros PDF directamente: es obligatorio preprocesar con `pdfnative report.pdf --mode tok --split-tables --charts`.
- No puede leer paginas escaneadas ni imagenes; esos casos deben delegarse a un modelo de vision.
- Entrenado con documentos de hasta 8.000 tokens y probado hasta 40.000; para PDFs largos conviene enviar solo las paginas relevantes para evitar degradacion y coste de contexto.
- Idioma limitado a ingles; no se garantiza calidad en preguntas o documentos en castellano u otras lenguas.
- El prompt debe seguirse literalmente (system prompt de seguridad, plantilla de documento y formato de respuesta `Answer:`); la extraccion de la respuesta se hace sobre el texto posterior al ultimo `Answer:`.
- Riesgo de alucinacion: el modelo esta entrenado para abstenerse, pero la tasa de falsos `Not stated` del 1,4-1,6% y los errores sobre preguntas respondibles muestran que sigue habiendo margen de fallo.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los terminos de la licencia de Qwen3 subyacente si aplica al modelo base.
- En produccion se recomienda temperatura 0 para reproducibilidad; la model card no documenta el comportamiento con muestreo estocastico.

## Enlaces

- Ficha del modelo GGUF en Hugging Face: https://huggingface.co/umianta/DocPdf-4B-GGUF
- Modelo base DocPdf-4B: https://huggingface.co/umianta/DocPdf-4B
- Repositorio de la herramienta `pdfnative`: https://huggingface.co/umianta/DocPdf-4B/tree/main/pdfnative
- Rueda de `pdfnative` 0.3.0: https://huggingface.co/umianta/DocPdf-4B/resolve/main/pdfnative/pdfnative-0.3.0-py3-none-any.whl
