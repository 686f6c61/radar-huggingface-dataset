# Xylolabs/granite-docling-v2-2b-MLX-6bit

## Resumen

Granite Docling V2 2B es un modelo compacto de vision y lenguaje (VLM) desarrollado por el equipo Docling de IBM, especializado en la conversion de imagenes de pagina en DocLang, un lenguaje de marcado que registra el tipo, la posicion y el orden de lectura de cada elemento junto con su contenido. Un unico paso de generacion produce titulos, parrafos, listas, tablas con celdas combinadas, formulas LaTeX, codigo, imagenes con sus pies y el texto impreso en ellas, ademas de cabeceras y pies de pagina. El resultado se puede exportar a Markdown, HTML o JSON mediante `docling-core`.

La ficha que nos ocupa, `Xylolabs/granite-docling-v2-2b-MLX-6bit`, es una cuantizacion de 6 bits en formato MLX (2.35 GB) del modelo base `ibm-granite/granite-docling-v2-2b`, con el codificador visual y los conectores mantenidos en BF16. Se distribuye bajo licencia Apache 2.0 y esta pensada para inferencia en Apple Silicon con `mlx-vlm`.

Su relevancia actual radica en que sustituye a SmolDocling y Granite-Docling 258M con una mejora sustancial: segun el autor del modelo base, alcanza un 95.8% de contenido 1 - NED en 20.502 paginas de diez benchmarks, reduciendo la distancia de edicion del 23.3% al 4.2% respecto a la generacion anterior, y aun con cuantizacion de 6 bits mantiene una fidelidad alta (KL media de 0.0548 frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (familia Granite, compatible con `mlx-vlm` mediante el tipo de modelo `granite_docling`) |
| Parametros totales | 2B (segun el nombre del modelo base; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits en MLX (codificador visual y conectores en BF16); la familia incluye variantes 4-bit (1.91 GB) y 8-bit (2.78 GB) |
| Idiomas soportados | no disponibles de forma explicita; la model card del modelo base destaca mejoras en chino, japones, coreano, hindi, ruso, arabe y paginas mixtas chino-ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano de repositorio 2.4 GB |

## Arquitectura y entrenamiento

El modelo base Granite Docling V2 2B es un VLM compacto que procesa una imagen de pagina y genera directamente DocLang, un formato de marcado propio de Docling que codifica tipo de elemento, caja delimitadora, orden de lectura y contenido. El modelo cuantizado conserva el codificador visual y los conectores en BF16, de modo que el ahorro de memoria se concentra en la parte de lenguaje. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

La model card del modelo base menciona el uso de decodificacion especulativa MTP (Multi-Token Prediction) en vLLM para acelerar la inferencia, alcanzando unas 10 paginas por segundo en una H100 (unas 7 sin decodificacion especulativa). La cuantizacion 6-bit se evaluo contra BF16 en WikiText-2, en chat con la plantilla de Granite y en texto reservado (held-out), midiendo divergencia KL y acuerdo Top-1 con el modelo sin cuantizar.

## Capacidades

- Conversion de imagenes de pagina a DocLang con estructura, cajas delimitadoras y orden de lectura.
- Extraccion de texto, titulos, parrafos, listas, cabeceras y pies de pagina.
- Extraccion de tablas conservando estructura de celdas, celdas combinadas y filas de cabecera.
- Reconocimiento de formulas LaTeX, codigo, matematica en linea, subindices y superindices.
- Descripcion de imagenes: tipo, pie, texto impreso en la imagen y descripcion detallada mediante la etiqueta de prompt `[<detailed>]`.
- Prompts selectivos para generar solo tablas, solo formulas o texto con cajas.
- Multilingue, con enfasis en paginas mixtas y alfabetos no latinos.
- Reconocimiento de escritura manual (notas y formularios), con menor precision que el texto impreso.
- Exportacion del resultado a Markdown, HTML o JSON mediante `docling-core`.
- Inferencia conversacional compatible con `mlx-vlm` y la plantilla de chat de Granite.

## Casos de uso

- Digitalizacion de archivos empresariales en macOS: ejecutar el modelo con `mlx-vlm` sobre lotes de PDF escaneados y obtener DocLang exportable a Markdown o JSON para alimentar un indice de busqueda o un ERP.
- Extraccion de tablas financieras: solicitar unicamente el bloque de tablas para convertir estados de resultados y balances con celdas combinadas en hojas de calculo.
- Conversion de articulos cientificos a publicacion web: extraer formulas en LaTeX, figuras descritas y referencias en un solo paso y renderizar el resultado a HTML.
- Procesamiento de formularios manuscritos: digitalizar formularios cumplimentados a mano y volcarlos a JSON estructurado, aprovechando la mejora en escritura manual respecto a Granite-Docling 258M.
- Construccion de RAG sobre documentos tecnicos: transformar manuales y patentes con diagramas descritos a Markdown limpio para trocearlo e indexarlo.
- Etiquetado de datos de entrenamiento para vision por documento: generar DocLang anotado (tipos, cajas, orden de lectura) a partir de imagenes sin etiquetar.
- Migracion de documentacion heredada en alfabetos no latinos: tratar paginas en chino, japones, coreano, hindi, ruso o arabe de forma mas fiable que la generacion anterior.

## Benchmarks y rendimiento

El autor de la cuantizacion publica las siguientes metricas de fidelidad frente al modelo BF16 (medidas en NVIDIA DGX Spark GB10 para WikiText-2, chat y held-out; el prompt de pagina DocLang se ejecuto en una NVIDIA H200):

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL held-out | KL media | Top-1 | Tokens DocLang |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 1.91 GB | 0.333407 | 0.327831 | 0.274151 | 0.311796 | 71.94% | 70/70 |
| **Xylolabs MLX 6-bit** | 2.35 GB | 0.029347 | 0.067993 | 0.067129 | 0.054823 | 90.68% | 70/70 |
| Xylolabs MLX 8-bit | 2.78 GB | 0.011059 | 0.008086 | 0.001505 | 0.006883 | 97.28% | 70/70 |

La cuantizacion de 6 bits conserva la secuencia DocLang completa (70/70 tokens) con un acuerdo Top-1 del 90.68% y una KL media de 0.0548, frente a 0.3118 con 4 bits y 0.0069 con 8 bits.

En cuanto al modelo base, la model card declara un 95.8% de contenido 1 - NED en 20.502 paginas de diez benchmarks, frente al 23.3% de distancia de edicion de Granite-Docling 258M, y unas 10 paginas por segundo en una H100 con vLLM y decodificacion especulativa MTP (unas 7 sin ella).

## Requisitos de hardware

- VRAM o memoria unificada: el repositorio ocupa 2.4 GB y los pesos de 6 bits suman 2.35 GB; hay que anadir la memoria de activaciones y cache KV, de modo que se recomienda disponer de al menos 4-6 GB libres.
- GPU recomendadas: las metricas del autor se midieron en NVIDIA DGX Spark (GB10) y NVIDIA H200; el modelo base logra unas 10 paginas por segundo en una H100 con vLLM y decodificacion especulativa.
- Consumer GPU: al ser pesos MLX, la plataforma objetivo es Apple Silicon; no se proporciona informacion sobre GPU NVIDIA o AMD en formato MLX.
- Opciones de despliegue: `mlx-vlm` con `python -m mlx_vlm.generate`; el modelo base es compatible con Transformers, vLLM y MLX.
- Latencia y throughput: no disponibles para esta cuantizacion en MLX; para el modelo base, aproximadamente 10 paginas por segundo en H100 con MTP y 7 sin ela.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX 6-bit (esta ficha) | 2B (sin verificar) | no disponible | Top-1 90.68%, KL media 0.0548 frente a BF16 | Apache 2.0 | Hugging Face, `mlx-vlm` |
| Xylolabs MLX 8-bit | 2B (sin verificar) | no disponible | Top-1 97.28%, KL media 0.0069 frente a BF16 | Apache 2.0 | Hugging Face, `mlx-vlm` |
| Xylolabs MLX 4-bit | 2B (sin verificar) | no disponible | Top-1 71.94%, KL media 0.3118 frente a BF16 | Apache 2.0 | Hugging Face, `mlx-vlm` |
| Granite-Docling 258M | 258M | no disponible | 1 - NED de contenido 76.7% (23.3% de distancia de edicion) | Apache 2.0 segun licencia del modelo base | Hugging Face |
| Granite Docling V2 500M | 500M | no disponible | 94.0% a unas 18.5 paginas por segundo | no disponible en la informacion disponible | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinacion en imagenes complejas: el propio autor del modelo base reconoce que el texto impreso sigue siendo mas preciso que la escritura manual, lo que implica errores en documentos manuscritos.
- La cuantizacion de 6 bits reduce el acuerdo Top-1 con BF16 al 90.68% (frente al 97.28% de la variante de 8 bits), por lo que en flujos sensibles a exactitud conviene preferir la version de 8 bits.
- No se detallan sesgos conocidos, longitud de contexto ni lista de idiomas oficiales en la informacion disponible.
- La ficha corresponde a una cuantizacion de terceros (Xylolabs) sobre el modelo de IBM; las garantias de licencia Apache 2.0 aplican al modelo base, pero los cambios introducidos se documentan en el archivo `NOTICE` del repositorio.
- El modelo produce DocLang, no texto libre; su uso directo en tareas generativas fuera de la conversion de documentos no esta garantizado.
- Requiere `mlx-vlm` con soporte para `granite_docling`; versiones anteriores pueden fallar al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-6bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b/tree/1188de9c73d1944d15bbd03ea8691fffe9d1ac09
- Variante 4-bit: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-8bit
- Informe tecnico: https://arxiv.org/abs/2611.37727
- Benchmark Explorer: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Docling: https://github.com/docling-project/docling
- docling-core: https://github.com/docling-project/docling-core
- Modelo hermano 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
