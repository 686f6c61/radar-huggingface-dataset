# santi1810/mt_slm_doc_parse-4b-general

## Resumen

mt_slm_doc_parse-4b-general es un ajuste fino (LoRA fusionado en los pesos base) de Qwen/Qwen3.5-4B especializado en la conversion de imagenes de paginas de documentos a Markdown estructurado. Lo publica el usuario santi1810 en Hugging Face y resuelve el problema del parseo de documentos complejos: tablas con celdas combinadas, ecuaciones, graficos y diagramas de flujo que los conversores clasicos de OCR no preservan correctamente.

El modelo mantiene intacta la arquitectura, el tokenizer, el processor y la plantilla de chat del Qwen3.5-4B original; solo se adaptaron las capas lineales del modelo de lenguaje. El vision tower, el proyector y los pesos de prediccion multi-token son identicos byte a byte a los del modelo base. Los pesos se distribuyen en safetensors bf16 y el repositorio ocupa 18,7 GB.

Es relevante porque aborda una tarea muy concreta (page-to-markdown) con decisiones de diseno explicitas: tablas como HTML para conservar celdas fusionadas, ecuaciones en LaTeX, graficos como tabla de datos Markdown, diagramas como Mermaid y cabeceras, pies y numeros de pagina como comentarios HTML. Esta especializacion lo hace util en pipelines de digitalizacion documental donde la fidelidad estructural importa mas que la generacion libre de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-4B: vision tower + proyector + modelo de lenguaje con atencion lineal), ajuste LoRA fusionado |
| Parametros totales | 4.659.865.088 (4,66 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a), un transformer multimodal con torre de vision, proyector y un modelo de lenguaje que combina atencion lineal y pesos de prediccion multi-token. El ajuste fino se aplico exclusivamente a las capas lineales del modelo de lenguaje mediante LoRA, y los adaptadores se fusionaron de vuelta en los pesos base. El resto de componentes (vision tower, proyector, tokenizer, processor, plantilla de chat y pesos de prediccion multi-token) se conservan sin cambios.

El entrenamiento uso el conjunto publico microtensor-io/doc-parse-4b-general (revision 5c4c37b), compuesto por paginas de documentos renderizadas desde los PDF del conjunto junto con su Markdown de pagina, ademas de filas de tablas, graficos y layout. Las licencias son por fila segun LICENSES.md del dataset (informacion publica SEC, dominio publico del Federal Register, PMC y arXiv CC0 o CC BY, CORD CC BY 4.0, CDLA-Permissive), con anotaciones bajo los terminos del dataset de Microtensor. La evaluacion se hizo con documentos completos reservados (held out por documento entero), lo que evita filtraciones entre train y test.

Un detalle tecnico relevante: los 48 tensores float32 del modelo base (pesos `A_log` de atencion lineal y pesos de normalizacion) se almacenan en bf16, segun el requisito del arena de publicar safetensors en bf16. No se documenta en la informacion disponible el uso de RLHF o DPO, ni el numero total de tokens de entrenamiento.

## Capacidades

- Conversion de imagen de pagina a Markdown estructurado, con foco en fidelidad estructural.
- Tablas representadas como HTML, de modo que las celdas combinadas (rowspan/colspan) se conservan.
- Ecuaciones representadas en LaTeX.
- Graficos convertidos a tabla de datos en Markdown.
- Diagramas de flujo representados en Mermaid.
- Cabeceras, pies de pagina y numeros de pagina emitidos como comentarios HTML.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Modo de razonamiento desactivable (`enable_thinking=False`) para decodificacion directa.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico en la informacion disponible.

## Casos de uso

- Digitalizacion de informes financieros: el modelo convierte paginas escaneadas con tablas de balances en HTML con celdas combinadas, lo que permite reconstruir la estructura contable sin post-procesado manual.
- Extraccion de articulos cientificos: las ecuaciones se emiten en LaTeX y las tablas de resultados como HTML, de modo que el contenido puede reutilizarse directamente en entornos de publicacion cientifica o en bases de datos de literatura.
- Conversion de documentacion regulatoria: documentos del Federal Register y similares se transforman en Markdown con cabeceras y numeros de pagina preservados como comentarios HTML, lo que facilita la trazabilidad de citas.
- Procesamiento de diagramas tecnicos: los diagramas de flujo se convierten a Mermaid, lo que permite versionar la estructura del diagrama en un repositorio Git en lugar de mantener una imagen opaca.
- Pipelines de ingesta documental: integrado con decodificacion greedy y thinking desactivado, el modelo ofrece una salida determinista y predecible adecuada para procesos por lotes donde se requiere reproducibilidad.
- Archivado de graficos como datos: los graficos de barras o lineas se convierten en tablas Markdown, lo que permite consultar los valores numericamente en lugar de depender de una imagen.
- Construccion de corpus para RAG: la salida Markdown estructurada sirve como base para indexacion y recuperacion en sistemas de generacion aumentada, al conservar la jerarquia y las tablas del documento original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos (4,66 mil millones de parametros a 2 bytes), mas el coste de activaciones, cache KV y el procesamiento de imagenes; en la practica se recomienda reservar entre 12 y 16 GB.
- GPU recomendadas para bf16: A100, H100, L40S o RTX 4090 (24 GB), que permiten cargar el modelo completo con margen para imagenes de pagina de alta resolucion.
- GPU de consumo: cabe en RTX 4090 y en GPUs con 16 GB o mas; en GPUs de 12 GB puede requerir cuantizacion, aunque no se documentan pesos cuantizados en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada en la model card); no se documenta compatibilidad explicita con vLLM, llama.cpp, Ollama o TGI, aunque la tag `endpoints_compatible` sugiere uso via Inference Endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_doc_parse-4b-general | 4,66 mil millones | No disponible | Page-to-Markdown con HTML, LaTeX y Mermaid | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,66 mil millones | No disponible | Multimodal generalista | Apache 2.0 | Hugging Face |
| Conversores OCR clasicos (p. ej. Tesseract) | No aplica | No aplica | OCR de texto plano | Apache 2.0 | Amplia |

La comparacion con el modelo base es directa: comparten arquitectura y numero de parametros, y la diferencia esta en el ajuste LoRA para parseo documental. Frente a OCR clasico, la ventaja es la preservacion de estructura (tablas HTML, LaTeX, Mermaid), aunque no se dispone de metricas comparativas publicadas en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea (page-to-markdown); su uso como modelo conversacional general no esta documentado y probablemente degrade respecto al base.
- No se documentan los idiomas soportados; la composicion del dataset de entrenamiento (SEC, Federal Register, PMC, arXiv, CORD) sugiere predominio del ingles, con riesgo de menor calidad en documentos en castellano.
- Riesgo de alucinacion en tablas y ecuaciones: el modelo puede generar valores o simbolos plausibles pero incorrectos, especialmente en imagenes de baja calidad o tablas muy densas.
- No se dispone de benchmarks publicados, por lo que el rendimiento real frente al base o a alternativas no puede cuantificarse.
- La longitud de contexto no esta documentada; documentos con paginas muy densas o imagenes de alta resolucion pueden exceder la ventana efectiva.
- La licencia Apache 2.0 permite uso comercial, pero las licencias del dataset de entrenamiento son por fila y deben revisarse si se redistribuyen derivados de datos concretos.
- La salida depende de la instruccion de sistema y del formato exacto de entrada (imagen seguida de "Page N", thinking desactivado, decodificacion greedy); desviarse de ese protocolo puede degradar la calidad.
- El repositorio ocupa 18,7 GB, lo que implica costes de almacenamiento y descarga considerables para un modelo de 4,66 mil millones de parametros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/santi1810/mt_slm_doc_parse-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/doc-parse-4b-general
- Revision del modelo base citada: 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Revision del dataset citada: 5c4c37b
