# Xylolabs/granite-docling-v2-2b-MLX-4bit

## Resumen
Granite Docling V2 2B es un modelo de vision-lenguaje compacto de IBM (equipo Docling) que convierte la imagen de una pagina en DocLang, un lenguaje de marcado que registra el tipo, la posicion y el orden de lectura de cada elemento junto con su contenido. En una sola generacion devuelve titulos, parrafos, listas, tablas con celdas combinadas y de cabecera, formulas LaTeX, codigo, imagenes con su pie y el texto impreso en ellas, y cabeceras y pies de pagina. El resultado se puede exportar a Markdown, HTML o JSON con docling-core.

Sucesor de SmolDocling y Granite-Docling 258M, este modelo de 2B parametros alcanza un 95,8% de contenido correcto (1 - NED agrupado sobre 20.502 paginas de diez benchmarks), frente al 76,7% del modelo de 258M, y supera a sistemas mas del doble de grandes. Es relevante porque combina estructura, lectura de imagenes y multilingue en un modelo pequeno: rinde a unas 10 paginas por segundo en una H100 con vLLM y decodificacion especulativa MTP (unas 7 sin ella) y se ejecuta en Transformers, vLLM y MLX.

La ficha se centra en la cuantizacion MLX de 4 bits publicada por Xylolabs, que reduce los pesos a 1,91 GB manteniendo el codificador visual y los conectores en BF16, pensada para equipos Mac con memoria limitada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (VLM) sobre base Granite; no se detalla mas en la informacion disponible |
| Parametros totales | 2B (segun nombre y modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX, por debajo de 4,5 bpw); codificador visual y conectores en BF16 |
| Idiomas soportados | no disponible (la model card destaca mejoras en chino, japones, coreano, hindi, ruso y arabe, y paginas mixtas chino-ingles, pero no lista idiomas oficiales) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx); tamano del repo 1,9 GB |

## Arquitectura y entrenamiento
Modelo de vision-lenguaje que procesa una imagen de pagina y genera DocLang de forma autoregresiva. La cuantizacion de Xylolabs aplica 4 bits a los pesos del transformador y mantiene el codificador visual y los conectores en BF16, lo que preserva la extraccion de caracteristicas de imagen a cambio de un coste de memoria ligeramente mayor. El modelo base es ibm-granite/granite-docling-v2-2b (revision 1188de9c73d1).

No hay informacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La model card menciona decodificacion especulativa MTP en vLLM para acelerar la inferencia. La cuantizacion se evalua con divergencia KL frente al modelo BF16 en WikiText-2, texto de chat con la plantilla de Granite y texto reservado.

## Capacidades
- Conversion de imagen de pagina a DocLang con tipo de elemento, caja delimitadora y orden de lectura.
- Extraccion de texto, titulos, parrafos, listas, codigo, formulas LaTeX (matematica en linea, subindices y superindices) y cabeceras y pies de pagina.
- Tablas con estructura completa de celdas, incluidas celdas combinadas y de cabecera.
- Lectura de imagenes: tipo, pie de imagen y texto impreso dentro de ellas; el prompt detallado anade una descripcion.
- Generacion selectiva: se puede pedir solo tablas, solo formulas o solo texto con cajas.
- Multilingue, con mejoras notables frente a Granite-Docling 258M en chino, japones, coreano, hindi, ruso y arabe, y en paginas mixtas chino-ingles.
- Lectura de escritura manuscrita, aunque el texto impreso sigue siendo mas preciso.
- Exportacion del resultado a Markdown, HTML o JSON mediante docling-core.
- No hay informacion sobre tool calling ni uso como agente.

## Casos de uso
- Digitalizacion de archivo historico: convertir paginas escaneadas en DocLang y exportar a JSON o Markdown para indexar el contenido con la estructura y las cajas de cada elemento.
- Extraccion de tablas financieras: pedir solo las tablas al modelo y obtener la estructura completa de celdas, incluidos encabezados y combinaciones, para volcarla a bases de datos o hojas de calculo.
- Procesamiento de articulos cientificos: extraer formulas en LaTeX, figuras con pies y texto en linea a partir de PDFs renderizados como imagen, manteniendo el orden de lectura.
- Gestion de formularios manuscritos: leer notas y formularios escritos a mano y transformarlos en texto estructurado, aunque conviene validar el texto impreso con revision humana.
- Traduccion y analisis de documentos multilingues: procesar paginas en chino, japones, coreano, arabe o russo y exportarlas a HTML para pipelines de traduccion.
- Automatizacion en CI/CD de ingesta documental: ejecutar el modelo en vLLM sobre una GPU para convertir lotes de paginas a unas 7-10 paginas por segundo en una H100.
- Prototipado local en Mac: con la cuantizacion 4-bit MLX (1,91 GB) se puede probar el parsing de documentos en un portatil Apple sin conexion a la nube.

## Benchmarks y rendimiento
Precision del modelo base (datos de la model card de IBM):

| Metrica | Valor |
|---|---|
| Contenido correcto (1 - NED agrupado, 20.502 paginas, 10 benchmarks) | 95,8% |
| NED Granite-Docling 258M (referencia) | 23,3% |
| NED Granite-Docling V2 2B | 4,2% |
| Rendimiento en H100 con vLLM y MTP | ~10 paginas/s |
| Rendimiento en H100 sin MTP | ~7 paginas/s |

Precision de la cuantizacion MLX 4-bit frente a BF16 (medida en NVIDIA DGX Spark GB10 y H200 para el prompt DocLang):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 | Tokens DocLang |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (este repo) | 1,91 GB | 0,333407 | 0,327831 | 0,274151 | 0,311796 | 71,94% | 70/70 |
| MLX 6-bit | 2,35 GB | 0,029347 | 0,067993 | 0,067129 | 0,054823 | 90,68% | 70/70 |
| MLX 8-bit | 2,78 GB | 0,011059 | 0,008086 | 0,001505 | 0,006883 | 97,28% | 70/70 |

La cifra de Top-1 (71,94%) es la tasa de coincidencia de token principal con la salida BF16, no una metrica de exactitud de parsing.

## Requisitos de hardware
- VRAM/RAM estimada: el repo pesa 1,9 GB en pesos 4-bit, mas memoria para la cache KV y el codificador visual en BF16; no se especifica un requisito exacto.
- GPU recomendadas: H100 (hasta ~10 paginas/s con vLLM y MTP), NVIDIA DGX Spark GB10 y H200 citadas en las mediciones; funciona en Apple Silicon mediante MLX.
- Cabe en GPU de consumo y en Mac Apple Silicon con memoria unificada gracias a los 1,91 GB de pesos.
- Despliegue: vLLM y Transformers para GPU; mlx-vlm para Apple Silicon (`python -m mlx_vlm.generate --model Xylolabs/granite-docling-v2-2b-MLX-4bit --image page.png --prompt "<doclang>" --max-tokens 1024`).
- Latencia y throughput: los datos de paginas/s corresponden al modelo base en H100; no hay mediciones de throughput para la version MLX 4-bit.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| Granite Docling V2 2B (este) | 2B | no disponible | 95,8% contenido 1 - NED | Apache-2.0 |
| Granite Docling V2 500M | 500M | no disponible | 94,0% contenido 1 - NED, ~18,5 paginas/s | Apache-2.0 (mismo proyecto) |
| Granite-Docling 258M | 258M | no disponible | NED 23,3% | Apache-2.0 |
| SmolDocling | 256M | no disponible | no disponible | no disponible |

La model card cita como comparados a dots.mocr, MinerU 2.5 Pro, Chandra y Nemotron 3.5 Parse, pero no se dan sus cifras en la informacion disponible.

## Limitaciones y advertencias
- La cuantizacion 4-bit degrada notablemente la fidelidad frente a BF16: KL medio 0,31 y top-1 71,94%, muy inferior al 6-bit (KL 0,05, top-1 90,68%). Para produccion donde se exija precision conviene usar 6-bit u 8-bit.
- La lectura de escritura manuscrita es menos precisa que la de texto impreso.
- No hay informacion sobre sesgos conocidos.
- Riesgo de alucinacion en la descripcion de imagenes con el prompt detallado y en la extraccion de texto poco visible.
- La lista oficial de idiomas no esta disponible; los idiomas citados corresponden a mejoras relativas, no a cobertura garantizada.
- Licencia Apache-2.0 con NOTICE de modificaciones por parte de Xylolabs; revisar NOTICE para el uso comercial.
- El modelo es una cuantizacion de terceros, no oficial de IBM; conviene fijar la revision y verificar la exactitud con el propio corpus.

## Enlaces
- Hugging Face (cuantizacion): https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Version 6-bit: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-6bit
- Version 8-bit: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-8bit
- Informe tecnico: https://arxiv.org/abs/2611.37727
- Referencia adicional: https://arxiv.org/abs/2305.03393
- Explorador de benchmarks: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Proyecto Docling: https://github.com/docling-project/docling
- docling-core: https://github.com/docling-project/docling-core
- Hermano 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
