# Oguzbayrakdar/Unlimited-OCR

## Resumen

Unlimited-OCR es un modelo vision-language especializado en extraccion de texto y parseo de documentos, desarrollado por Baidu. Se presenta como una evolucion de DeepSeek-OCR y su propuesta central es el "one-shot long-horizon parsing": procesar documentos completos, incluidas multiples paginas o PDFs, en una sola pasada sin necesidad de segmentar manualmente el contenido. El modelo combina un codificador visual con un decoder de lenguaje para generar representaciones estructuradas (Markdown, HTML, SVG) a partir de imagenes de documentos.

Con aproximadamente 3.340 millones de parametros totales, se posiciona en la gama media de modelos vision-language, lo que lo hace desplegable en GPUs de consumo con cuantizacion. La informacion disponible no detalla el numero de parametros activos, por lo que no se confirma si emplea una arquitectura Mixture of Experts; el dato de parametros totales proviene de los safetensors del repositorio.

Es relevante ahora porque la digitalizacion masiva de documentos (facturas, formularios, articulos cientificos, PDFs escaneados) sigue siendo un cuello de botella en pipelines empresariales, y un modelo open source con licencia MIT y soporte para vLLM y SGLang reduce la dependencia de APIs propietarias de OCR. La licencia MIT facilita su integracion comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (codificador visual + decoder de lenguaje); detalles internos no disponibles |
| Parametros totales | 3.336.106.240 (~3,34 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32.768 tokens en generacion (max_length=32768 en los ejemplos de inferencia) |
| Tipos de cuantizacion | no disponible (la model card solo documenta bfloat16) |
| Idiomas soportados | multilingue (sin listado explicito de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 6,8 GB) |

## Arquitectura y entrenamiento

La informacion disponible describe un modelo vision-language con pipeline `image-text-to-text` y tarea secundaria `feature-extraction`, que acepta imagenes y produce texto estructurado. La model card no detalla la arquitectura interna (tipo de vision encoder, si usa atencion lineal, decodificacion especulativa u otras innovaciones), ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron fases de RLHF o DPO. Tampoco se confirma si la arquitectura es densa o MoE.

Lo que si se documenta es la interfaz de inferencia: el modelo expone metodos `infer` (imagen unica) e `infer_multi` (multiples paginas o PDFs), con dos configuraciones de resolucion para imagen unica (`gundam`: base_size=1024, image_size=640, crop_mode=True; `base`: base_size=1024, image_size=1024, crop_mode=False) y una sola configuracion para multipagina (image_size=1024). Incorpora control de repeticion mediante `no_repeat_ngram_size` y `ngram_window`, lo que sugiere que el entrenamiento o el decoding se ajustaron para evitar bucles en salidas largas, un problema tipico del OCR autoregresivo. El modelo requiere `trust_remote_code=True`, lo que implica codigo de modelado personalizado no incluido en transformers estandar.

## Capacidades

- Extraccion de texto (OCR) desde imagenes de documentos, con salida estructurada.
- Parseo de documentos completos en una sola pasada ("one-shot long-horizon parsing"), incluyendo documentos multipagina.
- Procesamiento de PDFs mediante conversion previa de paginas a imagenes (soporte documentado con PyMuPDF).
- Generacion de representaciones estructuradas editables; el ecosistema relacionado (Unlimited-SVG) apunta a redibujar imagenes como SVG estructurado.
- Soporte multilingue declarado en los metadatos del modelo.
- Conversacional: el pipeline permite interaccion de tipo image-text-to-text.
- Compatibilidad con vLLM y SGLang para despliegue en produccion.
- Soporte de entrenamiento via ms-swift.
- No se documenta soporte explicito de tool calling, function calling ni modos de razonamiento extendido (thinking).

## Casos de uso

- Digitalizacion masiva de facturas y albaranes: el modelo puede procesar lotes de imagenes y devolver texto estructurado, adecuado para alimentar sistemas de contabilidad o ERP; la ventana de 32.768 tokens permite salidas largas por documento.
- Conversion de PDFs escaneados a Markdown: usando `infer_multi` con paginas renderizadas a 300 dpi, se puede reconstruir el contenido de informes o libros completos en una sola llamada, reduciendo la logica de orquestacion.
- Extraccion de tablas y formularios: la salida estructurada facilita mapear campos a esquemas JSON o bases de datos en procesos de back office.
- Procesamiento de articulos cientificos: parseo de papers con ecuaciones y figuras para construir repositorios de conocimiento o indices de busqueda semantica.
- Archivado y busqueda documental: digitalizar fondos historicos o expedientes y generar texto indexable para motores de busqueda internos.
- Pipelines de automatizacion con vLLM: desplegar el modelo como servidor compatible con la API de OpenAI mediante la receta oficial de vLLM, integrarlo en flujos de CI/CD o en servicios de ingestion documental con throughput agregado.
- Preprocesado para RAG: convertir documentos corporativos en texto limpio antes de chunking y embedding, mejorando la calidad de la recuperacion frente a OCR tradicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 3,34 mil millones de parametros en bfloat16, los pesos ocupan aproximadamente 6,7 GB; sumando activaciones y cache KV para contextos de hasta 32.768 tokens, se recomienda un minimo de 12-16 GB de VRAM para imagen unica y algo mas para procesamiento multipagina.
- GPU recomendadas: A100 o H100 para produccion con vLLM/SGLang; RTX 4090 (24 GB) como opcion de gama alta de consumo.
- GPU de consumo: cabe en tarjetas de 16 GB o superiores (RTX 4080, RTX 4090, A6000); en 12 GB puede requerir cuantizacion, aunque la model card no documenta formatos cuantizados.
- Opciones de despliegue: transformers (probado con torch 2.10.0, CUDA 12.9 y transformers 4.57.1), vLLM (imagenes Docker `vllm/vllm-openai:unlimited-ocr` y variante CUDA 12.9 para Hopper), SGLang y Baidu Cloud.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-OCR (Baidu) | ~3,34 B | 32.768 tokens | OCR y parseo long-horizon | MIT | Hugging Face, ModelScope, Baidu Cloud |
| DeepSeek-OCR | no disponible | no disponible | OCR y compresion de contexto visual | no disponible | GitHub de DeepSeek |
| Unlimited-SVG (Baidu) | ~0,5 B activados | no disponible | Redibujado de imagenes a SVG | no disponible | GitHub de Baidu |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de rendimiento comparativo (benchmarks) para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de robustez; el comportamiento en documentos con caligrafia, idiomas de baja representacion o layouts atipicos es desconocido.
- Riesgo de alucinacion inherente a los modelos generativos: puede inventar texto en zonas ilegibles o degradadas; el control `no_repeat_ngram_size` mitiga bucles pero no garantiza fidelidad.
- El listado de idiomas soportados es generico ("multilingual"); no hay evaluacion por idioma, lo que impide garantizar calidad en castellano u otras lenguas concretas.
- Requiere `trust_remote_code=True`: ejecutar codigo personalizado del repositorio implica un riesgo de seguridad que debe evaluarse en entornos de produccion.
- La model card no documenta cuantizaciones (GGUF, AWQ, GPTQ), por lo que el despliegue en hardware limitado no esta cubierto oficialmente.
- Aunque la licencia MIT permite uso comercial sin restricciones, conviene revisar las dependencias (torch, PyMuPDF, etc.) y sus propias licencias antes de distribuir un producto.
- El modelo es reciente (publicado en 2026) y cuenta con solo 51 descargas en el momento de la consulta; la comunidad y el soporte son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Oguzbayrakdar/Unlimited-OCR
- Repositorio original en Hugging Face: https://huggingface.co/baidu/Unlimited-OCR
- GitHub: https://github.com/baidu/Unlimited-OCR
- Paper arXiv: https://arxiv.org/abs/2606.23050
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/baidu/Unlimited-OCR
- Receta de vLLM: https://recipes.vllm.ai/baidu/Unlimited-OCR
- ModelScope: https://modelscope.cn/models/PaddlePaddle/Unlimited-OCR
- Baidu Cloud (documentacion OCR): https://cloud.baidu.com/doc/OCR/s/fmr1p39gb
- Unlimited-SVG (modelo relacionado): https://github.com/baidu/Unlimited-SVG/
- ms-swift (entrenamiento): https://github.com/modelscope/ms-swift
- DeepSeek-OCR (predecesor): https://github.com/deepseek-ai/DeepSeek-OCR
- Trendshift: https://trendshift.io/repositories/62053
