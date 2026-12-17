# prithivMLmods/OCRia-1-XL-GGUF

## Resumen

OCRia-1-XL-GGUF es la distribucion cuantizada en formato GGUF de OCRia-1, un modelo vision-lenguaje de 4.962.050.048 parametros (aproximadamente 4B activos en pesos completos) desarrollado por LlamaIndex sobre la base de Qwen3.5-4B. El modelo esta disenado especificamente para el parseo de documentos de una sola pagina a partir de imagenes, sin necesidad de motores OCR externos ni de capas de texto previas, transcribiendo el contenido a Markdown estructurado.

La relevancia de esta publicacion reside en que el autor de la cuantizacion (prithivMLmods) ofrece un rango amplio de variantes GGUF con calibracion mediante importance matrix (imatrix), desde IQ2_XXS de 1.89 GB hasta Q8_K_XL de 6.79 GB, lo que permite ejecutar el modelo en hardware de consumo. Ademas, incorpora soporte de Multi-Token Prediction (MTP) para decodificacion especulativa integrada en los propios pesos, acelerando la inferencia local sin requerir un modelo draft separado.

El modelo base figura como el mejor modelo de pesos abiertos en ParseBench 2 (85.24 global sobre 4.317 paginas) y ParseBench 1 (84.65 global sobre 2.078 paginas), segun la model card del autor original. La licencia es la OCRia-1 Model and Code License, gratuita para investigacion, uso personal y organizaciones no competidoras con menos de 2 millones de dolares de ingresos y financiacion anuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) derivada de Qwen3.5-4B, con cabezas de Multi-Token Prediction (MTP) |
| Parametros totales | 4.962.050.048 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL (calibradas con imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | ocria-1-license (OCRia-1 Model and Code License) |
| Formato de pesos | GGUF (el modelo base se distribuye en BF16, 10.35 GB) |

## Arquitectura y entrenamiento

OCRia-1 se construye sobre Qwen3.5-4B como modelo vision-lenguaje de aproximadamente 4B parametros, orientado a la transcripcion de documentos a Markdown. El entrenamiento se realizo en tres fases segun la model card: supervised fine-tuning sobre 100.979 paginas reales y sinteticas, aprendizaje por refuerzo GRPO con recompensas verificables especificas por dimension, y promediado de checkpoints (checkpoint averaging).

La innovacion tecnica mas destacable de esta distribucion GGUF es la integracion de Multi-Token Prediction (MTP) como extension del formato: los ficheros incluyen cabezas de salida adicionales dentro de la arquitectura principal que predicen varios tokens futuros en un unico forward pass, habilitando decodificacion especulativa sin modelo draft externo. Las cuantizaciones emplean importance matrix (imatrix) para calibrar la perdida de precision por capa. El modelo base funciona con el razonamiento desactivado (reasoning off) y se recomienda usar el mensaje de sistema de prompt.txt sin texto adicional del usuario.

## Capacidades

- Generacion de texto y transcripcion de imagenes de documentos a Markdown estructurado.
- Parseo de tablas complejas, incluidas tablas multinivel y con celdas combinadas (colspan/rowspan), convertidas a elementos HTML `<table>`.
- Conversion de graficos y diagramas: los graficos de tipo plot se transcriben a tablas HTML y los diagramas a bloques Mermaid.
- Transcripcion de matematicas y escritura manuscrita a LaTeX.
- Captura de formato fino mediante etiquetas semanticas: tachado, subrayado, resaltados, casillas de verificacion, elementos de pagina (page furniture) y marcas de agua.
- Grounding visual opcional a posteriori mediante `ocria_grounding`.
- Decodificacion especulativa mediante MTP integrado en los pesos GGUF.
- Modo de razonamiento desactivable (reasoning off), recomendado por el autor para tareas de parseo.
- Capacidad multimodal image-text-to-text.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo recibe la imagen de la pagina y devuelve Markdown con las tablas de lineas de pedido convertidas a HTML `<table>`, preservando celdas combinadas, lo que facilita la extraccion posterior de campos estructurados.
- Extraccion de tablas financieras de informes anuales: el soporte de colspan/rowspan y de tablas multinivel permite reconstruir balances y estados de resultados sin post-procesado manual de la estructura.
- Conversion de documentacion tecnica con diagramas: los diagramas se transcriben a bloques Mermaid, de modo que la documentacion resultante puede renderizarse y versionarse en repositorios Git.
- Procesamiento de articulos cientificos: la transcripcion de formulas a LaTeX y de graficos a tablas HTML permite indexar contenido matematico y visual en pipelines de busqueda o RAG.
- Pipelines de RAG sobre PDF escaneados: al no requerir capa de texto ni motor OCR externo, el modelo se integra en flujos de LlamaIndex para convertir paginas escaneadas en Markdown indexable.
- Digitalizacion de formularios manuscritos: la capacidad de transcribir escritura manuscrita a texto y LaTeX resulta util en la captura de formularios y notas de campo.
- Despliegue en entornos con recursos limitados: las variantes IQ2/IQ3 (1.89-2.54 GB) permiten ejecutar el parseo en equipos sin GPU dedicada o con VRAM reducida, a costa de perdida de calidad documentada por el autor.
- Aceleracion de inferencia local mediante MTP: los ficheros GGUF con cabezas MTP permiten decodificacion especulativa sin modelo draft, reduciendo la latencia en servidores de parseo por lotes.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base OCRia-1, no a las variantes GGUF cuantizadas:

| Benchmark | Resultado | Notas |
|---|---|---|
| ParseBench 2 | 85.24 global | Sobre 4.317 paginas; mejor modelo de pesos abiertos segun la model card |
| ParseBench 1 | 84.65 global | Sobre 2.078 paginas |
| ParseBench 1 (charts) | 82.47 | Subconjunto de graficos |

No se han publicado resultados de benchmarks especificos para las variantes GGUF cuantizadas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con cuantizaciones IQ2/IQ3, 3-4.5 GB con IQ4/Q4/Q5, 4.5-7 GB con Q6/Q8, mas el overhead del contexto y del procesador de vision.
- El modelo base en BF16 ocupa 10.35 GB, por lo que requiere al menos 12-16 GB de VRAM para ejecutarse sin cuantizar.
- GPU recomendadas: el modelo cuantizado cabe en GPU de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; en datacenter, A100, H100 y L40S con margen amplio.
- Cabe en consumer GPU: si, en cualquiera con 8 GB o mas usando cuantizaciones de 4 bits o inferiores.
- Opciones de despliegue: llama.cpp y Ollama para los ficheros GGUF; vLLM y Transformers para el modelo base BF16; la model card menciona compatibilidad con text-generation-inference y endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. El autor indica que MTP acelera la inferencia local mediante decodificacion especulativa, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCRia-1-XL-GGUF | ~4.96B | no disponible | Parseo de documentos a Markdown | ocria-1-license (uso comercial restringido) | GGUF en Hugging Face |
| OCRia-1 (base) | ~4.96B | no disponible | Parseo de documentos a Markdown | ocria-1-license | BF16 en Hugging Face |
| Qwen3.5-4B | ~4B | no disponible | LLM multimodal base | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks ni de contexto de modelos OCR comparables en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas como Nougat, GOT-OCR o modelos de vision-lenguaje generalistas.

## Limitaciones y advertencias

- El modelo esta orientado a documentos de una sola pagina; el parseo multipagina no se menciona como capacidad soportada.
- Solo soporta ingles segun el campo de idiomas; el rendimiento en documentos en castellano u otros idiomas no esta documentado.
- Las cuantizaciones de 2 y 3 bits (IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS) presentan perdida de calidad reconocida por el autor; para produccion se recomiendan IQ4_NL, IQ4_XS, Q4_K_XL, Q5_K_XL o Q6_K_XL.
- La licencia OCRia-1 Model and Code License restringe el uso comercial gratuito a organizaciones no competidoras con menos de 2 millones de dolares de ingresos y financiacion anuales; el resto requiere licencia comercial.
- Riesgo de alucinacion en la transcripcion de contenido visual: no se han publicado tasas de error por tipo de documento en la informacion disponible.
- El modelo debe ejecutarse con el razonamiento desactivado y el prompt de sistema recomendado; desviarse de esa configuracion puede degradar la calidad del parseo.
- No hay datos publicados de longitud de contexto, por lo que la gestion de documentos densos o de gran resolucion debe validarse empiricamente.
- El repositorio ocupa 44.5 GB en total por incluir todas las variantes; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/OCRia-1-XL-GGUF
- Modelo base OCRia-1: https://huggingface.co/llamaindex/OCRia-1
- Licencia: https://huggingface.co/llamaindex/OCRia-1/blob/main/LICENSE
- Prompt de sistema recomendado: https://huggingface.co/llamaindex/OCRia-1/blob/main/prompt.txt
