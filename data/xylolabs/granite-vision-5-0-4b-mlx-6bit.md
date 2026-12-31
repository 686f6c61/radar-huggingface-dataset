# Xylolabs/granite-vision-5.0-4b-MLX-6bit

## Resumen

Granite Vision 5.0 4B es un modelo vision-lenguaje (VLM) compacto de 4.000 millones de parametros desarrollado por IBM, especializado en comprension de documentos visuales: extrae datos de graficos, convierte tablas complejas a formatos estructurados (HTML u OTSL), captura campos definidos por un esquema JSON en facturas y formularios, y describe imagenes, figuras y diagramas. Esta ficha corresponde a la cuantizacion MLX de 6 bits publicada por Xylolabs sobre el modelo base `ibm-granite/granite-vision-5.0-4b`, pensada para ejecucion en Apple Silicon mediante `mlx-vlm`.

El modelo se disena como complemento de conversores de documentos como Docling: el conversor analiza la pagina y Granite Vision enriquece el resultado extrayendo y resumiendo los elementos visuales complejos. La version 5.0 anade extraccion multi-panel de graficos, graficos en 12 idiomas, tablas en chino y japones, y una etapa de post-entrenamiento GRPO con recompensas especificas por tarea. Mantiene la misma arquitectura que Granite Vision 4.1 4B y los mismos prompts, con la excepcion de que elimina la salida JSON de tablas.

La cuantizacion 6-bit de Xylolabs reduce el peso a 4,29 GB manteniendo un 96,63% de acuerdo top-1 con el modelo BF16 en WikiText-2, un 97,52% en chat y un 97,01% en texto retenido, lo que la convierte en una opcion equilibrada entre tamano y fidelidad para despliegue local en Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (encoder visual + proyector + LM transformer); la model card cita arquitectura de Granite Vision 4.1 4B |
| Parametros totales | 4B (denominacion del modelo); recuento sin verificar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit (pesos del LM y capa de salida), embeddings 8-bit, encoder visual y proyectores en BF16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (graficos en 12 idiomas; tablas en chino y japones) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 4,3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Granite Vision 4.1 4B: un encoder visual acoplado a un modelo de lenguaje mediante proyectores. En esta cuantizacion MLX de 6 bits, los pesos del LM se cuantizan a 6 bits con embeddings y capa de salida en 8 bits, mientras que el encoder visual y los proyectores se mantienen en BF16 para preservar la fidelidad en la comprension de imagenes.

El entrenamiento de la version 5.0 incluye datos reelaborados y una etapa de post-entrenamiento con GRPO (Group Relative Policy Optimization) con recompensas especificas por tarea, que mejora la precision en extraccion de graficos y pares clave-valor, y mantiene o mejora ligeramente las tablas recortadas. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset. Las tareas de graficos y tablas se activan mediante etiquetas especiales (por ejemplo, `<chart2csv>`, `<chart2summary>`, `<tables_html>`, `<tables_otsl>`).

## Capacidades

- Generacion de texto y comprension de imagenes en modo conversacional (pipeline `image-text-to-text`).
- Extraccion de datos de graficos a CSV, incluyendo figuras multi-panel con extraccion por panel y resumen del conjunto.
- Generacion de resumenes de graficos y de codigo Python que recrea un grafico.
- Conversion de tablas complejas (celdas combinadas, disenos irregulares) a HTML y OTSL.
- Extraccion de campos definidos por un esquema JSON en facturas, recibos, formularios y otros documentos.
- Descripcion y resumen de imagenes, diagramas y fotografias; respuesta a preguntas simples sobre imagenes de documentos.
- Extraccion de elementos de interfaz (bounding box, clase y texto) desde capturas de pantalla de aplicaciones web y de escritorio.
- Soporte multilingue en 12 idiomas para graficos y en chino y japones para tablas.
- No se menciona soporte de tool calling ni de agentes en la informacion disponible.

## Casos de uso

- Digitalizacion de informes financieros: el modelo extrae series de datos de graficos a CSV y genera resumenes, integrándose en pipelines de analisis donde el conversor de documentos (Docling) aporta el texto y el modelo enriquece los elementos visuales.
- Procesamiento de facturas y recibos: con un esquema JSON de campos, extrae importes, fechas y conceptos directamente de los documentos escaneados, reduciendo la necesidad de OCR especializado.
- Conversion de tablas de publicaciones cientificas a OTSL o HTML: soporta celdas combinadas y disenos complejos, adecuado para bases de conocimiento estructuradas.
- Analisis de figuras multi-panel en articulos: extrae los datos de cada panel y produce un resumen conjunto, util para revisiones sistematicas.
- Automatizacion de UI testing: a partir de capturas de pantalla de aplicaciones web o de escritorio, identifica elementos de interfaz con bounding box, clase y texto para generar localizadores.
- Accesibilidad y descripcion de contenido visual: genera descripciones y respuestas a preguntas sobre diagramas y fotografias en 12 idiomas, util en sistemas de atencion o documentacion.
- Ejecucion local en Apple Silicon: la cuantizacion MLX 6-bit permite desplegar extraccion de documentos en equipos Mac sin GPU dedicada de datacenter.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente al modelo BF16 (divergencia KL media y acuerdo top-1 del LM):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 3,50 GB | 0,036985 | 90,84% | 0,037632 | 93,30% | 0,033137 | 90,52% |
| Xylolabs MLX 6-bit | 4,29 GB | 0,005763 | 96,63% | 0,004199 | 97,52% | 0,003533 | 97,01% |
| Xylolabs MLX 8-bit | 5,08 GB | 0,002268 | 97,83% | 0,001563 | 98,55% | 0,001554 | 97,90% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 4,3 GB; se necesita margen adicional para el encoder en BF16, el contexto y activaciones, por lo que se recomienda al menos 8 GB de memoria unificada en Apple Silicon.
- Plataforma: la libreria es MLX, por lo que el despliegue esta orientado a Apple Silicon (chips M-series); no se menciona soporte para GPU NVIDIA.
- GPU recomendadas: no disponible para este formato; para el modelo base en BF16 se requeririan aproximadamente 8-10 GB de VRAM, aunque la model card no lo especifica.
- Opciones de despliegue: `mlx-vlm>=0.8.6` con `python -m mlx_vlm.generate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta cuantizacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs granite-vision-5.0-4b-MLX-6bit | 4B | no disponible | Apache-2.0 | MLX/safetensors | Cuantizacion 6-bit, 4,29 GB, orientada a Apple Silicon |
| Xylolabs granite-vision-5.0-4b-MLX-4bit | 4B | no disponible | Apache-2.0 | MLX/safetensors | 3,50 GB, menor fidelidad (90,84% top-1 en WikiText-2) |
| Xylolabs granite-vision-5.0-4b-MLX-8bit | 4B | no disponible | Apache-2.0 | MLX/safetensors | 5,08 GB, mayor fidelidad (97,83% top-1 en WikiText-2) |
| ibm-granite/granite-vision-5.0-4b | 4B | no disponible | Apache-2.0 | BF16 | Modelo base sin cuantizar |
| ibm-granite/granite-docling-v2-2b | 2B | no disponible | no disponible | no disponible | Modelo complementario para conversion de paginas completas |

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a modelos VLM: la extraccion de datos de graficos y tablas puede producir valores inexactos; conviene validar en dominios criticos.
- La version 5.0 elimina la salida JSON de tablas (`<tables_json>`), lo que rompe flujos existentes que dependian de ese formato; es necesario migrar a HTML u OTSL.
- La cuantizacion 6-bit introduce una divergencia respecto al BF16 (KL de 0,0058 en WikiText-2), aceptable pero no nula; en tareas de extraccion precisa puede ser preferible la variante 8-bit.
- Solo se documenta despliegue via MLX en Apple Silicon; no hay informacion sobre otros backends.
- No se dispone de datos sobre sesgos, longitud de contexto maxima ni throughput.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso de licencia y el archivo NOTICE incluido en el repo.
- El recuento de parametros figura como no verificado en la informacion del repo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-MLX-6bit
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Variante 4-bit: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-MLX-8bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/granite-vision-5.0-4b-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Granite Docling v2 (2B): https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Granite Docling v2 (500M): https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Granite Embedding Vision: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Granite Vision 4.1 4B: https://huggingface.co/ibm-granite/granite-vision-4.1-4b
- Docling: https://github.com/docling-project/docling
- Referencias arXiv citadas en los tags: 1911.10683, 2603.11243, 2502.09927, 2603.27064, 2402.03300, 2203.12555, 2406.04334
