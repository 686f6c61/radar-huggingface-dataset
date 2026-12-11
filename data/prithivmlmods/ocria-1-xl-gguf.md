# prithivMLmods/OCRia-1-XL-GGUF

## Resumen

OCRia-1-XL-GGUF es la distribucion cuantizada en formato GGUF del modelo OCRia-1, un modelo vision-lenguaje de 4B parametros desarrollado por LlamaIndex sobre la base de Qwen3.5-4B. Su proposito es el parseo de documentos de una sola pagina directamente desde imagenes, sin necesidad de motores OCR externos ni capas de texto: transcribe documentos complejos a Markdown estructurado, convierte tablas con celdas combinadas (`colspan`/`rowspan`) y graficos en elementos HTML `<table>`, diagramas en bloques Mermaid, formulas y escritura manual en LaTeX, y formato fino en etiquetas semanticas. El repositorio, mantenido por prithivMLmods, ofrece los pesos en multiples cuantizaciones de 3 a 7 GB junto con el proyector multimodal (mmproj) necesario para las capacidades de vision.

La relevancia de esta version GGUF radica en que permite ejecutar un modelo de parseo documental de alta fidelidad en hardware de consumo mediante llama.cpp y Ollama, con decodificacion especulativa MTP integrada en los pesos. Segun la model card, el modelo base ocupa el primer puesto entre los modelos de pesos abiertos en ParseBench 2 (85,24 global sobre 4.317 paginas) y ParseBench 1 (84,65 global sobre 2.078 paginas, con 82,47 en graficos).

La licencia es la OCRia-1 Model and Code License, gratuita para investigacion, uso personal y organizaciones no competidoras con ingresos y financiacion anuales inferiores a 2 millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) sobre Qwen3.5-4B, con Multi-Token Prediction (MTP) para decodificacion especulativa |
| Parametros totales | 4.962.050.048 (~4,96B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en la prueba documentada; longitud maxima no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL; proyector multimodal en BF16 y Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | ocria-1-license (OCRia-1 Model and Code License) |
| Formato de pesos | GGUF (mas archivo imatrix y proyectores mmproj en GGUF) |
| Tamano del repo | 26,7 GB |
| Modelo base | llamaindex/OCRia-1 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

OCRia-1 es un modelo vision-lenguaje construido sobre Qwen3.5-4B que incorpora un proyector multimodal para procesar imagenes de pagina y generar Markdown estructurado. El entrenamiento combino supervision fine-tuning (SFT) sobre 100.979 paginas reales y sinteticas, aprendizaje por refuerzo GRPO con recompensas verificables especificas por dimension (tablas, graficos, diagramas, matematicas, formato) y promediado de checkpoints. Esta combinacion de RL con recompensas verificables permite optimizar directamente la fidelidad estructural de la salida, no solo la similitud textual.

La version GGUF anade soporte de Multi-Token Prediction (MTP) integrado en los propios pesos: en lugar de requerir un modelo draft separado, la arquitectura incluye cabezas de salida adicionales que predicen varios tokens futuros en una sola pasada, acelerando la inferencia local. El modelo funciona con el razonamiento desactivado (etiquetas think deshabilitadas) y esta pensado para usarse con el mensaje de sistema de `prompt.txt` del modelo original, sin texto adicional del usuario.

## Capacidades

- Parseo de documentos de una sola pagina a Markdown estructurado directamente desde imagenes, sin OCR externo.
- Conversion de tablas multinivel y con celdas combinadas (`colspan`/`rowspan`) a elementos HTML `<table>`.
- Conversion de graficos y plots a tablas HTML.
- Conversion de diagramas a bloques Mermaid.
- Transcripcion de formulas matematicas y escritura manual a LaTeX.
- Captura de formato fino (tachado, subrayado, resaltado, casillas de verificacion, elementos de pagina y marcas de agua) como etiquetas semanticas.
- Grounding visual opcional a posteriori mediante `ocria_grounding`.
- Decodificacion especulativa MTP para acelerar la generacion.
- Soporte multimodal imagen-texto mediante el proyector mmproj.
- Capacidades de tool calling, agentes y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo transcribe la imagen de la pagina a Markdown con tablas HTML, preservando celdas combinadas, lo que facilita la extraccion posterior de lineas de detalle y totales sin preprocesado OCR.
- Conversion de informes financieros con graficos: al transformar plots en tablas HTML, permite alimentar pipelines de analisis de datos con los valores representados graficamente.
- Procesamiento de documentacion tecnica con diagramas: los diagramas se convierten en bloques Mermaid, lo que posibilita versionar la documentacion como codigo en repositorios Git.
- Extraccion de formulas cientificas: la salida en LaTeX permite reutilizar ecuaciones y expresiones matematicas en publicaciones, cuadernos o sistemas de algebra computacional.
- Archivado y busqueda de manuscritos: la transcripcion de escritura manual a texto estructurado habilita la indexacion y busqueda de documentos historicos o formularios rellenados a mano.
- Ingesta de documentos para RAG: integrado con LlamaIndex, el Markdown estructurado resultante se segmenta y embebe directamente, mejorando la recuperacion frente a texto plano extraido con OCR convencional.
- Digitalizacion de formularios con casillas: la deteccion de checkboxes como etiquetas semanticas permite procesar encuestas y formularios de forma automatizada.

## Benchmarks y rendimiento

Resultados del modelo base OCRia-1 segun la model card:

| Benchmark | Resultado | Detalle |
|---|---|---|
| ParseBench 2 (global) | 85,24 | Sobre 4.317 paginas; primer modelo de pesos abiertos |
| ParseBench 1 (global) | 84,65 | Sobre 2.078 paginas; primer modelo de pesos abiertos |
| ParseBench 1 (charts) | 82,47 | Subcategoria de graficos |

Rendimiento de inferencia documentado (Q4_K_XL con mmproj BF16, RTX PRO 6000 Blackwell de 96 GB, llama-cli, Flash Attention activado, MTP con `draft_n_max=2`, contexto de 4.096 tokens):

| Metrica | Valor |
|---|---|
| Velocidad media de procesamiento de prompt | 1.791,54 tokens/s |
| Velocidad media de generacion | 402,75 tokens/s |
| Tiempo total | 12,6 s |
| VRAM pico | 4,96 GiB |
| Utilizacion pico de GPU | 77% |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GiB en pico con Q4_K_XL y proyector BF16 (medido); entre 3 y 7 GB segun la cuantizacion elegida, mas el proyector (367 MB en Q8_0 o 676 MB en BF16).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM; las cuantizaciones IQ4 rondan los 3 GB y la Q8_K_XL los 6,79 GB.
- GPU recomendadas: RTX 4090, RTX 3090, RTX 4070 Ti o superiores para margen amplio; el test oficial uso una RTX PRO 6000 Blackwell.
- Opciones de despliegue: llama.cpp (llama-cli/llama-server), Ollama; el modelo original admite vLLM y Transformers con los pesos BF16.
- Latencia y throughput: 402,75 tokens/s de generacion y 1.791,54 tokens/s de procesamiento de prompt en el hardware del test; en GPU de consumo se espera un rendimiento inferior, no cuantificado en la informacion disponible.
- Se recomienda Flash Attention activado, KV cache en `q8_0` y razonamiento desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCRia-1-XL-GGUF | ~4,96B | 4.096 tokens (probado) | Parseo documental a Markdown con VLM | OCRia-1 License (gratuita con restricciones) | GGUF en Hugging Face |
| OCRia-1 (original) | ~4B | no disponible | Parseo documental a Markdown con VLM | OCRia-1 License | BF16 en Hugging Face, vLLM, Ollama |
| Alternativas de OCR/VLM de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado.
- Disenado para paginas individuales; el comportamiento con documentos multipagina no esta especificado.
- El contexto probado es de 4.096 tokens, lo que puede limitar la salida en paginas muy densas.
- Riesgo de alucinacion en la transcripcion de contenido ambiguo, especialmente en escritura manual o tablas complejas; conviene validar la salida en produccion.
- La licencia solo es gratuita para investigacion, uso personal y organizaciones no competidoras con ingresos y financiacion anuales inferiores a 2 millones de dolares; el uso comercial fuera de esos supuestos requiere revisar los terminos.
- Debe usarse con el mensaje de sistema de `prompt.txt` y sin texto adicional del usuario; desviarse de ese formato puede degradar la calidad.
- El razonamiento debe permanecer desactivado; activarlo no forma parte del flujo recomendado.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/OCRia-1-XL-GGUF
- Modelo base OCRia-1: https://huggingface.co/llamaindex/OCRia-1
- Licencia OCRia-1: https://huggingface.co/llamaindex/OCRia-1/blob/main/LICENSE
- Prompt de sistema recomendado: https://huggingface.co/llamaindex/OCRia-1/blob/main/prompt.txt
