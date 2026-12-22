# SandLogicTechnologies/PaddleOCR-VL-1.8-GGUF

## Resumen

PaddleOCR-VL-1.8 es un modelo de vision-lenguaje (VLM) especializado en OCR multilingue, analisis de documentos y extraccion de informacion visual estructurada, desarrollado por PaddlePaddle. Este repositorio concreto, publicado por SandLogicTechnologies, contiene variantes cuantizadas en formato GGUF del modelo original, optimizadas para inferencia local eficiente mediante llama.cpp.

El modelo combina un codificador visual con un modelo de lenguaje basado en ERNIE 4.5 y cuenta con aproximadamente 0,9 mil millones de parametros (466.654.208 parametros en los pesos completos segun los metadatos del Hub). Su proposito es reconocer texto, tablas, formulas matematicas, graficos y sellos en imagenes de documentos, con soporte principal para ingles y chino, ademas de capacidades multilingues.

Resulta relevante porque la version 1.8 mejora el reconocimiento de caracteres raros, elementos documentales complejos y lenguas poco representadas mediante datos de entrenamiento refinados y ajuste supervisado de parametros completos. La disponibilidad de cuantizaciones GGUF (IQ3_M, IQ4_NL, IQ4_XS, Q6_K) permite desplegar el modelo en hardware con recursos limitados, desde CPU hasta GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual + modelo de lenguaje basado en ERNIE 4.5 |
| Parametros totales | 466.654.208 (metadatos del Hub); la model card indica ~0,9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_M, IQ4_NL, IQ4_XS, Q6_K (formato GGUF) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de vision-lenguaje compuesto por un codificador visual y un modelo de lenguaje basado en ERNIE 4.5. El modelo original mantiene la arquitectura de reconocimiento de generaciones anteriores de PaddleOCR-VL, incorporando pesos actualizados mediante refinamiento de datos de entrenamiento especializados y ajuste supervisado de parametros completos (full-parameter SFT).

El preentrenamiento se apoya en la arquitectura existente de PaddleOCR-VL, conservando el codificador visual y los componentes de modelado del lenguaje basados en ERNIE, y heredando capacidades multilingues de reconocimiento de texto y representacion visual. El ajuste por instrucciones se realizo sobre conjuntos de datos de reconocimiento documental especificos de la tarea, incluyendo muestras con caracteres poco comunes, escrituras de lenguas minoritarias, tablas complejas y expresiones matematicas. Se emplearon filtrado de datos, anotacion por consenso, generacion de datos sinteticos y analisis iterativo de errores para identificar debilidades de reconocimiento y refinar los conjuntos de entrenamiento posteriores. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- OCR multilingue: reconocimiento de texto en multiples idiomas y sistemas de escritura, incluidas escrituras poco representadas y caracteres poco comunes.
- Comprension de documentos: extraccion de informacion textual y estructurada de documentos escaneados, paginas fotografiadas y regiones de imagenes documentales.
- Reconocimiento de tablas: identificacion de contenido tabular y relaciones estructuradas dentro de imagenes de documentos.
- Reconocimiento de formulas matematicas: extraccion de expresiones matematicas y conversion de formulas visuales a representaciones textuales.
- Reconocimiento de graficos y sellos: identificacion de elementos graficos y sellos en documentos.
- Text spotting: localizacion y reconocimiento de texto en imagenes.
- Entrada multimodal: texto e imagen; salida unicamente textual.
- No consta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de archivos: el modelo puede procesar lotes de documentos escaneados para extraer texto y estructura, reduciendo la necesidad de pipelines OCR tradicionales con multiples modelos especializados.
- Extraccion de datos de facturas y formularios: al reconocer tablas y texto estructurado, es adecuado para convertir facturas, albaranes o formularios en datos explotables para sistemas ERP o contables.
- Procesamiento de documentacion cientifica: la capacidad de reconocimiento de formulas matematicas permite extraer expresiones y contenido de articulos tecnicos y publicaciones academicas.
- Analisis de documentos con sellos y graficos: en entornos administrativos o legales, puede detectar sellos y elementos graficos junto con el texto asociado, util para verificacion documental.
- OCR en entornos con recursos limitados: las variantes IQ3_M e IQ4_XS permiten ejecutar reconocimiento documental en equipos de borde o CPU, habilitando digitalizacion local sin dependencia de la nube.
- Soporte multilingue en atencion al cliente: puede extraer texto de documentos enviados por usuarios en ingles, chino u otros idiomas, facilitando la clasificacion y el enrutamiento de solicitudes.
- Integracion en pipelines de ingestion de datos: al estar en formato GGUF y ser compatible con llama.cpp, puede insertarse en flujos de preprocesamiento documental para alimentar bases de datos vectoriales o sistemas RAG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la cuantizacion (tamanos indicados en la model card respecto a 16 bits de 892,42 MB):
  - IQ3_M: aproximadamente 239,26 MB de pesos (reduccion del 73,19 %).
  - IQ4_NL: aproximadamente 280,08 MB de pesos (reduccion del 68,62 %).
  - IQ4_XS: aproximadamente 269,66 MB de pesos (reduccion del 69,78 %).
  - Q6_K: aproximadamente 367,46 MB de pesos (reduccion del 58,82 %).
- El tamano total del repositorio es de 2,1 GB, ya que incluye todas las variantes.
- GPU recomendadas: no disponible de forma especifica; por el tamano del modelo (menos de 1 GB en pesos cuantizados), cabe en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090, e incluso en GPUs integradas con suficiente memoria compartida.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna con al menos 1-2 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); no se mencionan vLLM, Ollama ni TGI en la informacion disponible, aunque Ollama suele soportar GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8 (GGUF) | ~0,9B (466M en metadatos) | no disponible | OCR y comprension documental | Apache 2.0 | Hugging Face (GGUF) |
| PaddleOCR-VL (generaciones previas) | no disponible | no disponible | OCR y comprension documental | Apache 2.0 | Hugging Face |
| Alternativas de OCR VLM | no disponible | no disponible | OCR documental | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos concretos de la misma categoria.

## Limitaciones y advertencias

- Las cuantizaciones agresivas (especialmente IQ3_M) pueden reducir la fidelidad en reconocimiento de tablas complejas, formulas matematicas y caracteres raros; conviene validar la precision frente al modelo BF16 original.
- IQ4_NL e IQ4_XS ofrecen un compromiso entre compresion y fidelidad, pero la model card recomienda validar la precision en estructuras documentales complejas frente al modelo original.
- Q6_K prioriza fidelidad numerica sobre compresion maxima, con mayor requisito de almacenamiento y memoria.
- El modelo esta orientado a tareas de OCR y comprension documental; no consta que sea adecuado para generacion de texto general, razonamiento complejo ni conversacion abierta.
- Idiomas principales limitados a ingles y chino, con soporte multilingue adicional no cuantificado en la informacion disponible.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribucion y avisos de la licencia.
- El repositorio GGUF es una cuantizacion de terceros (SandLogicTechnologies) del modelo base PaddlePaddle/PaddleOCR-VL-1.8; la calidad de la cuantizacion no esta verificada en la informacion disponible.
- No se proporcionan datos de contexto maximo, por lo que no puede garantizarse el rendimiento en documentos de gran extension.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/SandLogicTechnologies/PaddleOCR-VL-1.8-GGUF
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
