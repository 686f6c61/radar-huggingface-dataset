# umianta/DocPdf-4B-FP8-Dynamic

## Resumen

DocPdf-4B-FP8-Dynamic es la version cuantizada en FP8 dinamico del modelo DocPdf-4B, desarrollado por Umesh Khandelwal (usuario `umianta`). Se trata de un modelo de lenguaje de 4.400 millones de parametros orientado a responder preguntas sobre documentos PDF nativos digitales (facturas, formularios, tablas, texto a dos columnas) utilizando unicamente la capa de texto extraida del PDF, sin necesidad de renderizar imagenes ni aplicar OCR. El modelo esta construido sobre la familia Qwen3 y se distribuye bajo licencia Apache-2.0.

El problema que resuelve es el de question answering documental de bajo coste computacional: en lugar de procesar imagenes de pagina, trabaja con tokens de posicion derivados del PDF (236 tokens de posicion propios del modelo) y textos extraidos, lo que reduce drasticamente el coste de inferencia. Ademas, el modelo esta entrenado para responder "Not stated in the document" cuando la respuesta no aparece en el documento, mitigando las alucinaciones en extraccion de informacion.

Esta variante FP8-Dynamic reduce el tamano del repositorio de 8,8 GB (BF16) a 5,2 GB, manteniendo la precision practicamente intacta (86,2 % frente a 86,7 % en la bateria de 939 preguntas), y esta pensada para servir con vLLM sobre GPUs con soporte FP8 (NVIDIA Ada, Hopper y Blackwell).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), cuantizacion FP8 dinamico con compressed-tensors |
| Parametros totales | 4.411.424.256 (4,4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de despliegue usa `--max-model-len 40000` |
| Tipos de cuantizacion | FP8 dynamic (pesos FP8 por canal de salida, activaciones FP8 por token en tiempo de ejecucion); `lm_head` y embeddings en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con compressed-tensors y vLLM) |

## Arquitectura y entrenamiento

DocPdf-4B-FP8-Dynamic es la version cuantizada del modelo base DocPdf-4B, que a su vez se basa en la arquitectura Qwen3. La cuantizacion se realizo con la herramienta `llm-compressor` del proyecto vLLM mediante el esquema `FP8_DYNAMIC`: los pesos se cuantizan a FP8 por canal de salida y las activaciones a FP8 por token de forma dinamica en tiempo de ejecucion, sin necesidad de datos de calibracion. Se mantienen en BF16 el `lm_head` y las capas de embedding, incluidos los 236 tokens de posicion especificos de PDF que emplea el modelo.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si se empleo RLHF o DPO) no estan disponibles en la informacion proporcionada. Si se indica que el modelo base ha sido entrenado especificamente para preguntas sobre PDFs nativos digitales desde su capa de texto, cubriendo tablas, formularios, paginas a dos columnas y prosa, y que aprende a responder "Not stated in the document" cuando la respuesta no esta presente. La evaluacion recogida en la model card se realizo con vLLM a temperatura 0 sobre 939 preguntas de test, de las cuales 182 tenian la respuesta eliminada del documento.

## Capacidades

- Question answering sobre PDFs nativos digitales a partir de su capa de texto, sin OCR ni imagenes de pagina.
- Deteccion de respuestas ausentes: el modelo responde "Not stated in the document" cuando la informacion no esta en el documento (83 % de acierto en las 182 preguntas sin respuesta).
- Extraccion de informacion de tablas, formularios, facturas y texto a dos columnas.
- Compatible con patrones RAG: el modelo puede integrarse en pipelines de recuperacion y generacion documental.
- Generacion de texto conversacional de dominio general derivada de Qwen3.
- Despliegue optimizado para vLLM con cuantizacion FP8 dinamica.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Atencion al cliente sobre documentacion contractual: el modelo responde preguntas sobre contratos o polizas en PDF directamente desde su capa de texto, evitando el coste de OCR y de procesado de imagenes.
- Extraccion de campos en facturas y formularios: la arquitectura ha sido entrenada con tablas y formularios, y devuelve "Not stated in the document" cuando un campo no aparece, lo que facilita pipelines de ingesta documental con control de alucinaciones.
- Q&A sobre informes financieros con tablas: el modelo maneja tablas y texto a dos columnas, adecuado para consultar cifras y notas al pie en informes anuales.
- RAG documental de bajo coste: al no necesitar vision, puede desplegarse en GPUs de gama media con FP8 y servir como generador final en pipelines RAG.
- Revision de documentacion tecnica interna: permite consultar manuales o especificaciones en PDF mediante preguntas en lenguaje natural.
- Procesado por lotes de documentos: la reduccion de tamano a 5,2 GB y la cuantizacion FP8 permiten ejecutar mayor volumen de peticiones por GPU que la version BF16.
- Busqueda de clausulas ausentes: utilidad para auditoria donde saber que algo no aparece en el documento es tan importante como localizar lo que si aparece.

## Benchmarks y rendimiento

Evaluacion sobre 939 preguntas de test, servido con vLLM a temperatura 0:

| Modelo | Tamano | 939 preguntas PDF | Acierta "not stated" (182) | Falsos "not stated" |
|---|---|---|---|---|
| Modelo completo (BF16) | 8,8 GB | 86,7 % | 83 % | 1,4 % |
| FP8-Dynamic (este repo) | 5,2 GB | 86,2 % | 83 % | 1,3 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5-6 GB para los pesos FP8, mas la cache KV; con `--max-model-len 40000` la memoria adicional depende del batch y de la longitud de las secuencias.
- GPU recomendadas: NVIDIA Ada (L4, L40S, RTX 4090), Hopper (H100, H200) y Blackwell, al ser las que soportan FP8 de forma nativa.
- Cabe en GPU de consumo: si, en GPUs con soporte FP8 como la RTX 4090; en GPUs sin FP8 nativo el rendimiento sera inferior o la cuantizacion debera emularse.
- Opciones de despliegue: vLLM es la via documentada (`vllm serve umianta/DocPdf-4B-FP8-Dynamic --served-model-name DocPdf-4B --max-model-len 40000`). Para llama.cpp, Ollama y LM Studio existe una variante GGUF separada en `umianta/DocPdf-4B-GGUF`. El tag `text-generation-inference` aparece en los metadatos del Hub, aunque no se detalla el procedimiento con TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| DocPdf-4B-FP8-Dynamic | 4,4 B | 5,2 GB | no disponible (ejemplo: 40.000) | 86,2 % en 939 preguntas PDF | Apache-2.0 |
| DocPdf-4B (BF16) | 4,4 B | 8,8 GB | mismo modelo base | 86,7 % en 939 preguntas PDF | Apache-2.0 |
| DocPdf-4B-GGUF | 4,4 B | no disponible | no disponible | no disponible | Apache-2.0 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se garantiza un comportamiento adecuado en castellano ni en otros idiomas.
- Solo procesa PDFs nativos digitales; los PDFs escaneados o sin capa de texto requieren OCR externo, ya que no hay pipeline de vision.
- La cuantizacion FP8 puede introducir pequenas diferencias numericas respecto a la version BF16 (0,5 puntos porcentuales menos en la bateria de test), aunque no se han publicado evaluaciones de sesgos ni de otros dominios.
- El modelo esta en desarrollo reciente (repositorio creado el 27 de diciembre de 2026) con 0 descargas y 1 like en el Hub, por lo que la validacion comunitaria es practicamente inexistente.
- Aunque la licencia Apache-2.0 permite uso comercial, no se detallan condiciones adicionales del modelo base Qwen3 que pudieran afectar a la redistribucion.
- La dependencia de vLLM y de `pdfnative` (`mode="tok", split_tables=True, charts=True`) implica que el prompt y el formato de tokens deben respetarse; desviarse de ese formato puede degradar la precision y aumentar las alucinaciones.
- No se dispone de informacion sobre soporte de tool calling, modo de razonamiento o robustez frente a documentos mal formateados.

## Enlaces

- Hugging Face: https://huggingface.co/umianta/DocPdf-4B-FP8-Dynamic
- Modelo base: https://huggingface.co/umianta/DocPdf-4B
- Version GGUF: https://huggingface.co/umianta/DocPdf-4B-GGUF
- Herramienta de cuantizacion: https://github.com/vllm-project/llm-compressor
