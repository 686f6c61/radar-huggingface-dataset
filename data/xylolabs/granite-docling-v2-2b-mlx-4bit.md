# Xylolabs/granite-docling-v2-2b-MLX-4bit

## Resumen
Granite-docling-v2-2b-MLX-4bit es la version cuantizada a 4 bits en formato MLX del modelo vision-lenguaje Granite Docling V2 2B de IBM, orientada a la conversion de imagenes de paginas en DocLang, un lenguaje de marcado que conserva tipo de elemento, posicion, orden de lectura y contenido. El modelo base convierte una pagina en encabezados, parrafos, listas, tablas con celdas combinadas, formulas LaTeX, codigo, imagenes con pies y texto interno, ademas de cabeceras y pies de pagina, exportable a Markdown, HTML o JSON mediante docling-core.

La cuantizacion de Xylolabs reduce los pesos del transformer a 4 bits manteniendo el codificador visual y los conectores en BF16, con un tamano de repositorio de 1,9 GB. Es relevante para despliegues con memoria limitada en hardware Apple Silicon mediante la libreria MLX y mlx-vlm, frente a los 2,35 GB de la variante de 6 bits y los 2,78 GB de la de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (granite_docling) basada en transformer, cuantizada con MLX |
| Parametros totales | 2B en el modelo base; recuento de parametros de esta version sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits MLX (menos de 4,5 bpw; codificador visual y conectores en BF16) |
| Idiomas soportados | No disponibles en la ficha; el modelo base declara mejoras en chino, japones, coreano, hindi, ruso y arabe, ademas de ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), repo de 1,9 GB |

## Arquitectura y entrenamiento
El modelo es una cuantizacion de `ibm-granite/granite-docling-v2-2b` (revision `1188de9c73d1`) realizada por Xylolabs. En esta version los pesos del transformer estan en 4 bits y el codificador visual junto con los conectores permanecen en BF16. El modelo base es un vision-lenguaje compacto de 2B parametros que genera DocLang directamente desde una imagen de pagina, integrando estructura, cajas delimitadoras y orden de lectura en la salida.

La cuantizacion se evaluo frente a BF16 en WikiText-2, chat con la plantilla de conversacion de granite y texto reservado, mientras que el prompt de pagina DocLang se ejecuto en NVIDIA H200. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset o tecnicas de alineacion como RLHF o DPO) en la informacion proporcionada, salvo la referencia a un informe tecnico en arXiv.

## Capacidades
- Generacion de DocLang a partir de imagenes de paginas: encabezados, parrafos, listas, codigo, formulas LaTeX y cabeceras y pies de pagina.
- Representacion de tablas con estructura completa de celdas, incluidas celdas combinadas y de cabecera.
- Deteccion de imagenes con su tipo, pie de foto y texto impreso interno; el prompt de descripcion detallada anade una descripcion.
- Prompts selectivos para decodificar solo tablas, formulas o texto con cajas.
- Exportacion de la salida a Markdown, HTML o JSON mediante docling-core.
- Procesamiento multilingue, con mejoras destacadas del modelo base en chino, japones, coreano, hindi, ruso y arabe, y en paginas mixtas chino-ingles.
- Lectura de notas y formularios manuscritos.
- Entrada de imagen y texto en formato conversacional (pipeline image-text-to-text).
- No se documentan capacidades de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso
- Digitalizacion de archivos PDF escaneados: el modelo convierte cada pagina en DocLang y permite exportar a JSON o Markdown con docling-core, conservando cajas y orden de lectura para reconstruir documentos estructurados.
- Extraccion de tablas de informes financieros o tecnicos: las tablas mantienen celdas combinadas y de cabecera, lo que facilita su conversion fiel a hojas de calculo o bases de datos.
- Procesamiento de articulos cientificos: la generacion de formulas en LaTeX y el marcado de subindices y superindices permiten preservar expresiones matematicas en el texto.
- Reconocimiento de formularios manuscritos: el modelo base lee notas y formularios a mano con mayor precision que generaciones anteriores, aunque el texto impreso sigue siendo mas preciso.
- Indexacion de libros con imagenes: cada ilustracion conserva tipo, pie y texto interno, y el prompt detallado anade descripcion, lo que mejora la recuperacion semantica de contenidos visuales.
- Extraccion selectiva de contenido en pipelines de documentos: los prompts especificos decodifican solo tablas, solo formulas o solo texto con cajas, reduciendo tiempo y ruido en tareas concretas.
- Despliegue local en equipos Apple Silicon: la cuantizacion de 4 bits ocupa 1,9 GB y funciona con mlx-vlm, adecuada para procesar lotes de paginas sin GPU dedicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se proporcionan metricas de fidelidad de la cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Media KL | Top-1 | Tokens DocLang |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 1,91 GB | 0,333407 | 0,327831 | 0,274151 | 0,311796 | 71,94 % | 70/70 |
| Xylolabs MLX 6-bit | 2,35 GB | 0,029347 | 0,067993 | 0,067129 | 0,054823 | 90,68 % | 70/70 |
| Xylolabs MLX 8-bit | 2,78 GB | 0,011059 | 0,008086 | 0,001505 | 0,006883 | 97,28 % | 70/70 |

En cuanto al modelo base, la model card declara un 95,8 % de contenido 1 − NED agrupado sobre 20 502 paginas de diez benchmarks, con una distancia de edicion del 4,2 % frente al 23,3 % de Granite-Docling 258M. Tambien declara aproximadamente 10 paginas por segundo en una H100 con vLLM y decodificacion especulativa MTP, y unas 7 sin ella.

## Requisitos de hardware
- El repositorio ocupa 1,9 GB; no se proporciona una cifra de VRAM ni de memoria unificada recomendada.
- Estretamente orientado a MLX, por lo que el despliegue natural es en hardware Apple Silicon; la model card no detalla modelos concretos de chip.
- Las mediciones de fidelidad se realizaron en NVIDIA DGX Spark (GB10) y NVIDIA H200, pero no equivalen a requisitos de ejecucion local de la version MLX.
- El modelo base declara ejecucion en Transformers, vLLM y MLX; esta cuantizacion concreta requiere mlx-vlm con soporte de `granite_docling`.
- Rendimiento del modelo base: unas 10 paginas por segundo en una H100 con vLLM y decodificacion especulativa MTP, y unas 7 sin ella; no se proporciona throughput para MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granité-docling-v2-2b-MLX-4bit (Xylolabs) | 2B (cuantizado a 4 bits) | No disponible | Media KL 0,311796; Top-1 71,94 % frente a BF16 | Apache-2.0 | Hugging Face, MLX |
| Granite-docling-v2-2b MLX 6-bit (Xylolabs) | 2B (6 bits) | No disponible | Media KL 0,054823; Top-1 90,68 % | Apache-2.0 | Hugging Face, MLX |
| Granite-docling-v2-2b MLX 8-bit (Xylolabs) | 2B (8 bits) | No disponible | Media KL 0,006883; Top-1 97,28 % | Apache-2.0 | Hugging Face, MLX |
| Granite-Docling 258M (IBM) | 258M | No disponible | Distancia de edicion 23,3 % frente al 4,2 % de V2 2B | No disponible en esta ficha | Hugging Face |
| Granite Docling V2 500M (IBM) | 500M | No disponible | 94,0 % de contenido 1 − NED a unas 18,5 paginas por segundo | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias
- La cuantizacion de 4 bits muestra una divergencia notable frente a BF16: media KL de 0,311796 y acuerdo Top-1 del 71,94 %, muy por debajo del 6 y 8 bits; puede ser insuficiente para tareas que requieran maxima fidelidad de reconstruccion.
- Al ser una version cuantizada, existe riesgo de degradacion en la generacion de DocLang (la ficha solo verifica que los 70 tokens de doclang coinciden, no la calidad de la salida final).
- El modelo base tiene 2B parametros y un dominio especializado; no se documentan capacidades generales de razonamiento ni de codigo fuera del parsing de documentos.
- La precision en texto manuscrito es inferior a la del texto impreso.
- El recuento de parametros no esta verificado por Hugging Face, segun consta en la informacion.
- La licencia Apache-2.0 no impone restricciones conocidas para uso comercial, pero se recomienda revisar el aviso NOTICE del repositorio para los terminos de la modificacion.
- No se especifica la longitud de contexto, lo que limita el diseno de pipelines con paginas muy densas o conversaciones multi-pagina.
- La cuantizacion esta creada para MLX; no se garantiza su funcionamiento en otros runtimes sin conversion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Version 6 bits de Xylolabs: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-6bit
- Version 8 bits de Xylolabs: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-8bit
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.37727
- Benchmark Explorer: https://docling.ai/benchmarks
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Repositorio Docling: https://github.com/docling-project/docling
- Docling Core: https://github.com/docling-project/docling-core
- Hermano de 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- SmolDocling 256M: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- Articulo arXiv adicional citado en tags: https://arxiv.org/abs/2305.03393
