# Xylolabs/granite-docling-v2-500m-MLX-8bit

## Resumen

Granite Docling V2 500M es un modelo de vision-lenguaje de 500 millones de parametros desarrollado por el equipo Docling de IBM, disenado especificamente para convertir imagenes de paginas en DocLang, un lenguaje de marcado que registra el tipo, la posicion y el orden de lectura de cada elemento junto con su contenido. La version aqui presentada es una cuantizacion de 8 bits en formato MLX publicada por Xylolabs, pensada para ejecucion en Apple Silicon, que mantiene el encoder de vision y los conectores en BF16 y ocupa 0,72 GB en disco.

El modelo resuelve el problema del parseo estructurado de documentos: una sola generacion produce encabezados, parrafos, listas, tablas con celdas combinadas y de cabecera, formulas LaTeX, codigo, imagenes con sus pies y el texto impreso en su interior, asi como cabeceras y pies de pagina. El resultado puede exportarse a Markdown, HTML o JSON mediante `docling-core`. Su relevancia actual radica en que supera en precision a modelos de mayor tamano (Nemotron 3.5 Parse de 0,6B y Unlimited-OCR 2 de 3,3B) con un presupuesto de vision adaptativo y una velocidad de aproximadamente 18,5 paginas por segundo en una H100 con vLLM y decodificacion especulativa MTP.

La arquitectura combina un encoder de vision con un router de densidad aprendido que lee 64 tokens por tile en paginas normales y re-codifica paginas densas (periodicos, texto CJK pequeno) a 256 tokens por tile. Es sucesor de SmolDocling y Granite-Docling 258M, y esta disponible bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (encoder de vision + LLM) con router de densidad adaptativo |
| Parametros totales | 500M (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit MLX (encoder de vision y conectores en BF16); existen variantes 4-bit y 6-bit del mismo autor |
| Idiomas soportados | Multilingue; mejor rendimiento que la version 258M en chino, japones, coreano, hindi, ruso, arabe y paginas mixtas chino-ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 0,72 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema vision-lenguaje: un encoder de vision procesa la imagen de la pagina y la proyecta mediante conectores al espacio del modelo de lenguaje, que genera la secuencia DocLang. La innovacion principal es el router de densidad aprendido, que decide dinamicamente cuantos tokens de vision asignar a cada tile de la imagen (64 en paginas ordinarias, 256 en paginas densas como periodicos o impresion CJK pequena), reduciendo el coste computacional en documentos sencillos sin penalizar los complejos.

La salida en DocLang codifica cada elemento con su tipo y bounding box, preserva la estructura completa de celdas en tablas y marca matematicas en linea, subindices y superindices dentro del texto. El prompt `[<detailed>]` anade descripciones de imagenes. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Conversion de imagenes de pagina a DocLang con tipos de elemento, posiciones y orden de lectura.
- Extraccion de encabezados, parrafos, listas, tablas (con celdas combinadas y de cabecera), formulas LaTeX, codigo y pies de imagen.
- Lectura del texto impreso dentro de las imagenes, con descripcion adicional mediante el prompt `[<detailed>]`.
- Generacion selectiva: se puede pedir solo tablas, solo formulas o solo texto con cajas, y el modelo no decodifica nada mas.
- Exportacion a Markdown, HTML o JSON mediante `docling-core`.
- Capacidad multilingue reforzada en chino, japones, coreano, hindi, ruso y arabe, y en paginas mixtas chino-ingles.
- Lectura de texto manuscrito (notas y formularios), aunque el texto impreso sigue siendo mas preciso.
- Soporte de decodificacion especulativa MTP para acelerar la inferencia.
- No se menciona soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de archivos: procesar lotes de documentos escaneados a DocLang y exportarlos a Markdown o JSON para ingestas posteriores, aprovechando la velocidad de ~18,5 paginas por segundo en H100.
- Extraccion de tablas financieras: solicitar unicamente las tablas de un informe y obtener su estructura completa de celdas combinadas y cabeceras, sin decodificar el resto de la pagina.
- Conversion de articulos cientificos a Markdown: recuperar formulas LaTeX, subindices, superindices y pies de figura en un unico paso, listo para publicacion o indexacion.
- Procesamiento de documentos multilingues: parsear paginas en chino, japones, coreano, hindi, ruso o arabe, o mixtas chino-ingles, con precision superior a la version 258M.
- Lectura de formularios manuscritos: extraer campos rellenados a mano en encuestas o formularios, con la advertencia de que el texto impreso es mas fiable.
- Clasificacion y enrutado de paginas: usar el tipo y bounding box de cada elemento para decidir si una pagina contiene tablas, formulas o imagenes antes de un pipeline posterior.
- Ejecucion local en Apple Silicon: desplegar el parseo de documentos en un Mac con MLX sin depender de GPU dedicada, gracias a los 0,72 GB del modelo cuantizado.
- Analisis de prensa y periodicos: aprovechar el presupuesto de vision de 256 tokens por tile para paginas densas con texto pequeno.

## Benchmarks y rendimiento

Precision del modelo base (Granite Docling V2 500M) segun la model card:

| Metrica | Valor |
|---|---|
| Content 1 - NED (pooled, 20.502 paginas, 10 benchmarks) | 94,0% |
| Distancia de edicion vs Granite-Docling 258M | 6,0% frente a 23,3% |
| Velocidad en 1x H100 con vLLM + MTP | ~18,5 paginas/s |
| Velocidad en 1x H100 con vLLM sin MTP | ~14 paginas/s |

Comparativa de cuantizaciones MLX de Xylolabs (medido en NVIDIA H200, PyTorch 2.15.0+cu132, transformers 5.27.0, frente a BF16):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Tokens DocLang |
|---|---:|---:|---:|---:|---:|---:|---|
| MLX 4-bit | 0,53 GB | 0,070289 | 0,076327 | 0,124805 | 0,090474 | 83,42% | 24/72 |
| MLX 6-bit | 0,63 GB | 0,005002 | 0,005738 | 0,024364 | 0,011701 | 95,05% | 72/72 |
| MLX 8-bit | 0,72 GB | 0,000328 | 0,000319 | 0,008482 | 0,003043 | 98,57% | 72/72 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,72 GB en 8-bit; el modelo base de 500M en BF16 requiere aproximadamente 1 GB de pesos mas el overhead de activaciones y KV cache.
- GPU recomendadas: H100 para maxima velocidad (~18,5 paginas/s con vLLM y MTP); el modelo es lo bastante pequeno para ejecutarse en GPUs consumer de gama media.
- Cabe en GPU consumer: si, con amplio margen, en cualquier GPU con al menos 2-4 GB de VRAM; en Apple Silicon mediante MLX.
- Opciones de despliegue: MLX y `mlx-vlm` (esta version), Transformers y vLLM (modelo base), con soporte de decodificacion especulativa MTP en vLLM.
- Latencia y throughput: ~18,5 paginas/s en una H100 con vLLM + MTP y ~14 paginas/s sin MTP (datos del modelo base).

## Comparativa con modelos similares

| Modelo | Parametros | Content 1 - NED | Licencia | Disponibilidad |
|---|---|---|---|---|
| Granite Docling V2 500M | 500M | 94,0% | Apache-2.0 | Hugging Face, MLX/Transformers/vLLM |
| Granite-Docling 258M | 258M | Distancia de edicion 23,3% | Apache-2.0 | Hugging Face |
| Nemotron 3.5 Parse | 0,6B | Inferior a 94,0% | No disponible | No disponible |
| Unlimited-OCR 2 | 3,3B | Inferior a 94,0% | No disponible | No disponible |
| Granite Docling V2 2B | 2B | Mas preciso, ~10 paginas/s en H100 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El texto manuscrito se lee con menor precision que el texto impreso.
- El recuento de parametros de 500M proviene del nombre del modelo base y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La cuantizacion 8-bit introduce una divergencia media KL de 0,003043 frente a BF16 y un 98,57% de acuerdo Top-1; la variante 4-bit degrada notablemente la salida DocLang (24/72 tokens correctos).
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni longitud de contexto maxima en la documentacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las obligaciones de atribucion y el archivo NOTICE del autor.
- Esta version MLX requiere `mlx-vlm` con soporte de `granite_docling` y esta orientada a Apple Silicon; para despliegue en GPU NVIDIA conviene usar el modelo base en Transformers o vLLM.
- El modelo esta especializado en parseo de documentos; no es un modelo de proposito general y no se documenta soporte de tool calling ni de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Variante 4-bit: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-6bit
- Informe tecnico: https://arxiv.org/abs/2611.37727
- Benchmark Explorer: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Repositorio Docling: https://github.com/docling-project/docling
- Hermano 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Repositorio docling-core: https://github.com/docling-project/docling-core
- SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
