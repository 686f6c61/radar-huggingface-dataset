# netprojects/Granite-Docling-v2-2B-MLX-6bit

## Resumen

Granite-Docling-v2-2B-MLX-6bit es una version cuantizada a 6 bits del modelo IBM Granite Docling v2 2B, convertida por NetProjects para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo original, desarrollado por IBM Granite, es un modelo de vision-lenguaje especializado en conversion de imagenes de documentos a DocLang, un formato estructurado que captura texto, maquetacion, tablas y formulas matematicas. Esta version mantiene la licencia Apache-2.0 del original y anade la infraestructura necesaria para inferencia local en hardware de Apple.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local y ligera (2.4 GB en disco) para tareas de parsing documental, sin depender de APIs en la nube. La cuantizacion uniforme de 6 bits con grupo de 64 se aplica a los pesos de lenguaje, mientras que la ruta de vision permanece sin cuantizar, lo que preserva la calidad en la extraccion de caracteristicas visuales.

El modelo cuenta con 2.201.851.376 parametros totales y un pipeline de image-text-to-text. No se dispone de informacion sobre la longitud de contexto ni sobre los idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (image-text-to-text) basada en Granite Docling v2; no se detalla la arquitectura interna |
| Parametros totales | 2.201.851.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits uniforme afín con grupo de 64 (pesos de lenguaje); ruta de vision sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); archivo principal de 2.35 GB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Se trata de un modelo de vision-lenguaje disenado para convertir imagenes de paginas de documentos en DocLang, un formato estructurado que representa texto, maquetacion, tablas y formulas. La version aqui descrita es una conversion a MLX con cuantizacion de 6 bits aplicada a los pesos de lenguaje, mientras que la ruta de vision no se cuantiza.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo base es `ibm-granite/granite-docling-v2-2b`, y esta version es una cuantizacion del mismo (relacion `quantized`).

## Capacidades

- Conversion de imagenes de documentos a DocLang, incluyendo texto, maquetacion, tablas y formulas.
- Extraccion de tablas con celdas numericas y estructura de filas y columnas.
- Reconocimiento de formulas matematicas en documentos.
- Procesamiento de imagenes de paginas completas (image-text-to-text).
- Generacion de texto estructurado en formato DocLang, deserializable a Markdown mediante `docling-core`.
- Decodificacion greedy soportada; el autor indica que el uso de la cabeza MTP (Multi-Token Prediction) del modelo upstream puede alterar la salida en algunos casos.
- Soporte de plantilla de chat mediante `apply_chat_template` con el token `<doclang>`.
- No se dispone de informacion sobre soporte de tool calling, agentes, capacidades multilingues ni modos de razonamiento extendido.

## Casos de uso

- Digitalizacion de facturas y extractos financieros: el modelo puede procesar recortes de tablas financieras y recuperar valores numericos con alta fidelidad (237/240 celdas numericas esperadas en la validacion del autor), lo que lo hace adecuado para pipelines de extraccion contable.
- Conversion de documentos escaneados a Markdown estructurado: mediante la deserializacion de DocLang a Markdown con `docling-core`, se puede integrar en flujos de publicacion o archivado documental.
- Extraccion de formulas en articulos cientificos o tecnicos: el modelo detecta y transcribe formulas matematicas presentes en la pagina, util para bases de conocimiento tecnico.
- Procesamiento local en Mac con Apple Silicon: al estar en formato MLX y ocupar 2.35 GB, permite ejecutar parsing documental en un portatil sin conexion a la nube, util para entornos con requisitos de privacidad.
- Preprocesamiento para RAG documental: la conversion de paginas a DocLang permite segmentar y estructurar contenido antes de indexarlo en un sistema de recuperacion aumentada.
- Validacion de maquetacion y orden de lectura: el modelo detecta spans de tabla y orden de columnas, aunque el autor advierte que puede intercalar columnas de texto; util como primer paso con revision humana.
- Automatizacion de ingesta de formularios y documentos administrativos: la extraccion de texto y estructura permite alimentar sistemas de gestion documental, con verificacion de numeros criticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona una validacion local cualitativa y cuantitativa:

| Prueba | Resultado |
|---|---|
| Recuperacion de celdas numericas en 12 recortes de tablas financieras (6 bits) | 237/240 valores esperados |
| Coincidencia exacta de multiset numerico en tablas | 9/11 tablas |
| Valores numericos emitidos (6 bits) | 249 (frente a 243 de las lineas base BF16 y 8 bits de IBM) |
| Lectura de `112` en fixtures sinteticos | Correcta en 6 bits; las versiones 4 y 5 bits leyeron `12` |
| Extraccion de formulas en fixtures sinteticos | Ambas formulas extraidas |
| Coincidencia con decodificacion greedy usando cabeza MTP | 13/16 casos |

El autor indica que la metrica de celdas numericas cuenta valores repetidos pero no verifica la posicion en filas o columnas. No se dispone de datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo principal de safetensors ocupa 2.35 GB, por lo que se requiere al menos esa cantidad de memoria unificada en Apple Silicon.
- GPU recomendadas: hardware Apple Silicon (serie M) con MLX; no se especifican modelos concretos.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente (orientativo: 8 GB o mas, aunque no confirmado por el autor).
- Opciones de despliegue: MLX-VLM (probado con `mlx-vlm==0.8.2`, `mlx==0.32.5`, `docling-core==2.109.0`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite-Docling-v2-2B-MLX-6bit (este) | 2.201.851.376 | no disponible | 6 bits MLX | Apache-2.0 | Hugging Face (netprojects) |
| IBM Granite Docling v2 2B (original) | no disponible | no disponible | BF16 | Apache-2.0 | Hugging Face (ibm-granite) |
| IBM Granite Docling v2 2B MLX 8-bit | no disponible | no disponible | 8 bits MLX | Apache-2.0 | Hugging Face (ibm-granite) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte que se deben verificar numeros importantes, orden de lectura y estructura de tablas contra la imagen original.
- En la validacion, el modelo intercalo dos columnas de texto, igual que las lineas base de comparacion.
- La salida de tablas combinadas repitio valores bajo una fila `Market` adicional.
- El uso de la cabeza MTP del modelo upstream puede alterar la salida respecto a la decodificacion greedy (13/16 coincidencias); se recomienda decodificacion simple cuando la reproducibilidad sea critica.
- La metrica de validacion no comprueba la posicion de filas y columnas, solo la presencia de valores.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion especifico, limitaciones de contexto o idioma.
- La licencia Apache-2.0 permite uso comercial, pero se debe consultar `LICENSE`, `NOTICE` y la model card upstream para la atribucion.
- El paquete no incluye un drafter MTP ni codigo de modelo ejecutable personalizado.
- La cuantizacion de 6 bits puede degradar la precision en comparacion con BF16 o 8 bits en algunos casos, aunque el autor reporta resultados cercanos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Granite-Docling-v2-2B-MLX-6bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Version MLX 8-bit de IBM: https://huggingface.co/ibm-granite/granite-docling-v2-2b-mlx
- Revision del codigo fuente: `1a542535d21bf6cc423f9b0fa96e94641b65217a`
