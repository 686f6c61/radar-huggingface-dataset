# Suraponn/typhoon-ocr2-0.8b-GGUF

## Resumen
Typhoon OCR V2 0.8B GGUF es la version cuantizada en formato GGUF del modelo Typhoon OCR V2 0.8B, un parser de documentos disenado especificamente para tailandes e ingles. El modelo original lo desarrolla Typhoon AI (SCB 10X) y este repositorio lo publica el usuario Suraponn para su uso con llama.cpp y herramientas compatibles. Dada una imagen de una pagina, el modelo devuelve los elementos de maquetacion en orden de lectura, cada uno con categoria, bounding box y texto, ademas de responder preguntas sobre el documento y extraer informacion clave en JSON.

El modelo resuelve el problema del analisis estructural de documentos (document parsing) en entornos donde se necesita extraer contenido con fidelidad de formato: tablas en HTML, formulas en LaTeX y texto en Markdown. Es relevante porque ofrece capacidades de OCR estructurado en un tamano muy reducido (752 millones de parametros) que cabe en hardware de consumo, con cuantizaciones que van desde 529 MB (Q4_K_M) hasta 1,52 GB (f16).

La ficha se centra en la distribucion GGUF, que mantiene el rendimiento del modelo original en bf16 segun las metricas del autor: la version Q8_0 alcanza 77,4 en MDPBench, identico al modelo original con vLLM. La licencia es Apache 2.0, aunque el uso esta sujeto a los terminos de OpenTyphoon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con encoder de imagen |
| Parametros totales | 752.393.024 (0,75B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens recomendados en llama.cpp (16.384 para imagen + 16.384 para respuesta) |
| Tipos de cuantizacion | f16 (16-bit), Q8_0 (8-bit), Q4_K_M (4-bit k-quant medium) |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | Apache 2.0 (sujeta a OpenTyphoon Terms and Conditions) |
| Formato de pesos | GGUF (llama.cpp) |
| Encoder de imagen | mmproj-typhoon-ocr2-0.8b-f16.gguf (205 MB, requerido) |
| Tamano del repo | 3,1 GB |
| Presupuesto de imagen | 16.384 tokens (hasta 16,7 MP; 1 token = 32x32 px) |

## Arquitectura y entrenamiento
El modelo es un transformer multimodal de tipo image-text-to-text con un encoder de imagen separado (mmproj) que se distribuye como archivo GGUF independiente y debe cargarse junto con los pesos del modelo. La tarea principal es el parsing de documentos: recibe una imagen de pagina y genera una lista JSON de elementos de maquetacion con 13 categorias posibles (header, title, text, figure, table, formula, figure_caption, table_caption, formula_caption, figure_footnote, table_footnote, page_footnote, footer), cada una con bounding box en una rejilla 0-1000 relativa al ancho y alto de la pagina.

El modelo fue entrenado con un conjunto fijo de prompts y sin modo de razonamiento (thinking), por lo que la model card recomienda desactivar el bloque de razonamiento en la plantilla de chat. Para el parsing completo de pagina se debe usar exactamente el prompt publicado en la model card. Los detalles de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada; el informe tecnico referenciado (arXiv:2611.27494) describe el metodo y la evaluacion.

## Capacidades
- Parsing de documentos: extrae elementos de maquetacion en orden de lectura con categoria, bounding box y texto.
- Conversion de tablas a HTML y de formulas a LaTeX; el resto de texto se emite en Markdown.
- Respuesta a preguntas sobre el contenido de un documento.
- Extraccion de informacion clave en formato JSON.
- Soporte bilingue: tailandes e ingles.
- OCR de documentos digitales y fotografias de paginas.
- Integracion con llama.cpp y herramientas construidas sobre el (llama-server, endpoints compatibles con OpenAI).
- No dispone de modo de razonamiento (fue entrenado sin el) ni de tool calling ni capacidades de agente segun la informacion disponible.

## Casos de uso
- Digitalizacion de archivos administrativos tailandeses: el modelo extrae texto, tablas y formulas de documentos escaneados, manteniendo el orden de lectura y los bounding boxes para reconstruir el documento en Markdown o HTML.
- Procesamiento de facturas y formularios: con la extraccion JSON y las categorias de maquetacion, se pueden aislar campos y tablas para alimentar sistemas de contabilidad o ERP.
- Conversion de articulos cientificos a Markdown: las formulas salen en LaTeX y las tablas en HTML, lo que facilita su publicacion en plataformas tecnicas o su indexacion en buscadores academicos.
- Atencion al cliente con documentos adjuntos: el modelo puede responder preguntas sobre el contenido de una pagina (por ejemplo, condiciones de un contrato) gracias a su ventana de contexto de hasta 40.960 tokens.
- Digitalizacion masiva en hardware de consumo: con la cuantizacion Q4_K_M (529 MB) o Q8_0 (812 MB), el modelo puede ejecutarse en GPUs consumer y procesar lotes de paginas sin infraestructura dedicada.
- Extraccion de datos para pipelines de RAG: los elementos parseados con bounding boxes permiten trocear documentos por regiones y enriquecer los fragmentos con metadatos de posicion y categoria.
- Procesamiento de documentos bilingues tailandes-ingles: adecuado para organizaciones que operan en Tailandia y necesitan normalizar contenido en ambos idiomas.

## Benchmarks y rendimiento

| Archivo | Precision | Tamano | MDPBench | MDPBench Thai |
|---|---|---|---|---|
| Pesos originales (bf16, vLLM) | – | – | 77,4 | 77,2 |
| typhoon-ocr2-0.8b-f16.gguf | 16-bit float | 1,52 GB | 77 | 76,9 |
| typhoon-ocr2-0.8b-Q8_0.gguf | 8-bit | 812 MB | 77,4 | 78 |
| typhoon-ocr2-0.8b-Q4_K_M.gguf | 4-bit k-quant medium | 529 MB | 75,8 | 76,7 |

MDPBench consta de 320 paginas tailandesas e inglesas, digitales y fotografiadas. Las pruebas se ejecutaron con llama-server (build a691b23, CUDA, NVIDIA H100), decodificacion greedy, razonamiento desactivado y presupuesto de imagen de 16.384 tokens (16,7 MP). La model card indica que diferencias de unas decimas entre archivos estan dentro de la variacion entre ejecuciones. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 0,5 GB para Q4_K_M, 0,8 GB para Q8_0 y 1,5 GB para f16, mas 205 MB del encoder de imagen (mmproj f16).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; las pruebas oficiales se realizaron en NVIDIA H100 con CUDA.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: llama.cpp (llama-server), con soporte de endpoint compatible con OpenAI; la model card no menciona soporte de vLLM para los GGUF (el modelo original bf16 si se evaluo con vLLM).
- Parametros de despliegue recomendados: `-c 40960`, `--image-max-tokens 16384`, `--reasoning off`, `-ngl 999`; para servir varias peticiones simultaneas, usar `-np N` y multiplicar `-c` por N.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Typhoon OCR V2 0.8B GGUF (este) | 0,75B | 40.960 tokens (recomendado) | th, en | Apache 2.0 (terminos OpenTyphoon) | GGUF |
| Typhoon OCR V2 0.8B (original) | 0,75B | no disponible | th, en | Apache 2.0 (terminos OpenTyphoon) | bf16 |
| Otros modelos OCR de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa con otras soluciones de OCR o document parsing.

## Limitaciones y advertencias
- El modelo solo soporta tailandes e ingles; no esta entrenado para otros idiomas.
- Requiere usar exactamente el prompt de parsing publicado en la model card para el analisis de pagina completa; otros prompts pueden degradar el resultado.
- Es necesario ampliar las imagenes para que su lado largo sea de al menos 1.600 pixeles; el modelo lee mal las imagenes pequenas, especialmente el texto tailandes.
- El modelo fue entrenado sin modo de razonamiento; activar el bloque de razonamiento en la plantilla de chat puede alterar el comportamiento esperado.
- Riesgo de alucinacion en la extraccion de texto: la model card exige que el texto de salida sea exactamente el original, pero no se documentan tasas de error en la informacion disponible.
- Los sesgos conocidos no estan documentados en la informacion proporcionada.
- El uso esta sujeto a los OpenTyphoon Terms and Conditions ademas de la licencia Apache 2.0; conviene revisarlos antes de un despliegue comercial.
- La cuantizacion Q4_K_M pierde aproximadamente 1,5 puntos en MDPBench respecto a Q8_0; se recomienda Q8_0 para produccion.
- No se documentan capacidades de tool calling, agentes ni vision general mas alla del parsing de documentos.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Suraponn/typhoon-ocr2-0.8b-GGUF
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.27494
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Terminos de OpenTyphoon: https://opentyphoon.ai/tac
