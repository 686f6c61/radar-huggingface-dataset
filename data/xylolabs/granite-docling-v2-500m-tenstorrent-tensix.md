# Xylolabs/granite-docling-v2-500m-Tenstorrent-Tensix

## Resumen

`Xylolabs/granite-docling-v2-500m-Tenstorrent-Tensix` es una cuantizacion post-entrenamiento del modelo `ibm-granite/granite-docling-v2-500m` de IBM, un VLM de 500 millones de parametros especializado en conversion de imagenes de pagina a DocLang, un lenguaje de marcado que registra tipo, posicion y orden de lectura de cada elemento. Xylolabs redistribuye los pesos en formato tile-packed con tipos de datos `bfloat8_b` (`bfp8-packed/`) y `bfloat4_b` (`bfp4-packed/`) orientados al formato Tensix de Tenstorrent, manteniendo en BF16 las capas no cuantizadas (embeddings, router, normas, sesgos y convoluciones de patch).

El modelo resuelve la extraccion estructurada de documentos (encabezados, parrafos, listas, tablas con celdas combinadas, formulas LaTeX, codigo, imagenes con pie y texto impreso, cabeceras y pies) en una sola generacion, con un presupuesto de vision adaptativo que lee 64 tokens por tile en paginas normales y 256 en paginas densas. Es relevante porque permite desplegar un parser de documentos en hardware de bajo consumo o en aceleradores Tenstorrent con una degradacion medida frente a BF16 de 0.0027 KL en WikiText-2 con `bfp8` y 0.094 con `bfp4`.

La ficha describe tanto el modelo base como la cuantizacion publicada por Xylolabs, que es un proyecto comunitario independiente no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer con vision encoder, conector y decoder de texto; router de densidad aprendido para presupuesto de vision adaptativo |
| Parametros totales | ~500 millones (modelo base); 307 matrices empaquetadas en la cuantizacion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b` (bfp8-packed), `bfloat4_b` en decoder de texto + `bfloat8_b` en vision/conector (bfp4-packed); capas no cuantizadas en BF16 |
| Idiomas soportados | no disponible (la model card del base menciona mejoras en chino, japones, coreano, hindi, ruso y arabe, y paginas mixtas chino-ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors tile-packed (Tenstorrent Tensix); repo de 1.4 GB; `bfp8-packed/` 0.76 GB, `bfp4-packed/` 0.62 GB |

## Arquitectura y entrenamiento

El modelo base es un VLM de 500M parametros de la familia Granite Docling V2, sucesor de SmolDocling-256M-preview y Granite-Docling-258M. Emite DocLang, un formato estructurado que anota cada elemento con su tipo, bounding box y orden de lectura, y que puede exportarse a Markdown, HTML o JSON mediante `docling-core`. Incluye un router de densidad aprendido que decide entre 64 y 256 tokens de vision por tile segun la densidad de la pagina.

La cuantizacion de Xylolabs aplica GPTQ/calibracion de activaciones sobre 307 matrices y usa `bfloat4_b` en las 220 matrices del decoder de texto mientras mantiene 87 matrices de vision y conector en `bfloat8_b` en el export `bfp4-packed/`. El proceso de verificacion y desempaquetado a BF16 se realiza con la herramienta `tensix-bfp-gptq`. No se dispone de datos sobre el dataset de entrenamiento, numero de tokens, uso de RLHF/DPO ni innovaciones adicionales del modelo base en la informacion proporcionada.

## Capacidades

- Conversion de imagen de pagina a DocLang con estructura completa: encabezados, parrafos, listas, tablas con celdas combinadas y de cabecera, formulas LaTeX, codigo, imagenes con pie y texto interno, cabeceras y pies de pagina.
- Salida exportable a Markdown, HTML y JSON via `docling-core`.
- Presupuesto de vision adaptativo: 64 tokens por tile en paginas normales y 256 en paginas densas (periodicos, texto CJK pequeno).
- Prompts selectivos: permite pedir solo tablas, solo formulas o solo texto con bounding boxes, decodificando unicamente lo solicitado.
- Modo `[<detailed>]` para descripcion de imagenes.
- Multilingue, con mejoras notables frente a Granite-Docling 258M en chino, japones, coreano, hindi, ruso, arabe y paginas mixtas chino-ingles.
- Lectura de escritura manual en notas y formularios, con menor precision que texto impreso.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de archivo empresarial: procesar lotes de PDFs escaneados y convertir cada pagina a Markdown o JSON estructurado con bounding boxes, apto para indexacion posterior en sistemas RAG sobre documentacion tecnica y legal.
- Extraccion de tablas financieras: solicitar unicamente las tablas de un informe anual o balance para obtener celdas combinadas y cabeceras preservadas, evitando decodificar el resto del contenido.
- Conversion de articulos cientificos: extraer formulas LaTeX, figuras con pie y referencias manteniendo el orden de lectura, listo para ingesta en gestores de bibliografia o bases de conocimiento.
- Procesamiento de prensa multilingue: usar el presupuesto de 256 tokens por tile en periodicos y paginas con caracteres CJK o arabe para mantener fidelidad en documentos densos.
- Digitalizacion de formularios manuscritos: convertir notas y formularios escaneados a texto estructurado, aceptando que el texto impreso sigue siendo mas fiable que el manuscrito.
- Despliegue en hardware Tenstorrent: cargar los pesos `bfp8-packed/` o `bfp4-packed/` en aceleradores Wormhole o Blackhole para parsing de documentos en el borde o en servidores de bajo consumo.
- Extraccion selectiva de codigo: pedir solo bloques de codigo de manuales tecnicos o libros de programacion para construir datasets de entrenamiento o documentacion.

## Benchmarks y rendimiento

Resultados de la cuantizacion de Xylolabs medidos en NVIDIA H200 (PyTorch 2.15.0+cu132, TF32 desactivado) frente a BF16 en WikiText-2 (40x512), texto held-out (40x512) y un prompt de pagina DocLang:

| Carpeta | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 | DocLang tokens | Step-0 PCC |
|---|---:|---:|---:|---:|---:|---|---:|
| `bfp8-packed/` | 0.76 GB | 0.002714 | 96.46% | 0.005591 | 95.80% | 27/71 | 0.999683 |
| `bfp4-packed/` | 0.62 GB | 0.094048 | 80.88% | 0.200792 | 79.08% | 34/71 | 0.981763 |

Datos del modelo base publicados en la model card:

| Metrica | Granite Docling V2 500M | Referencias citadas |
|---|---|---|
| 1 - NED agrupado (20.502 paginas, 10 benchmarks) | 94.0% | Nemotron 3.5 Parse (0.6B) y Unlimited-OCR 2 (3.3B) por debajo |
| Distancia de edicion vs Granite-Docling 258M | 6.0% (frente a 23.3% del 258M) | - |
| Throughput en una H100 | ~18.5 paginas por segundo | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos cuantizados ocupan 0.76 GB (`bfp8-packed/`) y 0.62 GB (`bfp4-packed/`); el modelo base en BF16 ronda 1 GB. Sumando activaciones y cache, la inferencia cabe en menos de 2 GB en GPU consumer.
- GPU recomendadas: H100 para el throughput de referencia (~18.5 paginas/s); cualquier GPU consumer con 4 GB o mas es suficiente para inferencia en BF16 o con los exports cuantizados.
- Aceleradores Tenstorrent Wormhole y Blackhole (Tensix): destino principal de los exports tile-packed; la model card los menciona como marcas de Tenstorrent Inc. aunque el proyecto es independiente.
- Opciones de despliegue: `transformers` con los pesos desempaquetados a BF16 via `tensix-bfp-gptq`; el repo es `endpoints_compatible`. No se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI para los formatos tile-packed.
- Latencia y throughput: ~18.5 paginas/s en una H100 para el modelo base; no disponible para los exports cuantizados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 500M (este, cuantizado) | 500M | no disponible | 94.0% 1-NED agrupado | Apache-2.0 | Hugging Face (repo Xylolabs) |
| Granite-Docling 258M | 258M | no disponible | 23.3% distancia de edicion | Apache-2.0 | Hugging Face (ibm-granite) |
| SmolDocling-256M-preview | 256M | no disponible | predecesor, sin dato comparativo en la ficha | Apache-2.0 | Hugging Face (docling-project) |
| Nemotron 3.5 Parse | 0.6B | no disponible | por debajo del 94.0% 1-NED | no disponible | no disponible |
| Unlimited-OCR 2 | 3.3B | no disponible | por debajo del 94.0% 1-NED | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion `bfp4-packed/` degrada notablemente la fidelidad: top-1 de 80.88% en WikiText-2 y 34/71 tokens DocLang frente a 27/71 en `bfp8`; para produccion conviene `bfp8-packed/` o BF16.
- Los exports tile-packed estan orientados a Tensix y requieren desempaquetado con `tensix-bfp-gptq` antes de usarse en `transformers`; no son directamente consumibles por runtimes estandar.
- La lectura de escritura manual es menos precisa que la de texto impreso.
- Riesgo de alucinacion en imagenes de baja calidad o paginas muy densas, inherente a modelos VLM de 500M; no hay evaluacion publicada de tasas de alucinacion.
- No se documenta la longitud de contexto maxima ni la lista completa de idiomas; las mejoras multilingues se citan de forma cualitativa.
- La licencia Apache-2.0 permite uso comercial, pero es necesario conservar el aviso de modificaciones de Xylolabs (NOTICE) y no atribuir el proyecto a Tenstorrent Inc.
- Proyecto comunitario independiente, sin soporte oficial de IBM ni de Tenstorrent; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-500m-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Hermano 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Predecesor Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- SmolDocling-256M-preview: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Informe tecnico: https://arxiv.org/abs/2611.37727
- Benchmark Explorer: https://docling.ai/benchmarks
- Docling: https://github.com/docling-project/docling
- docling-core: https://github.com/docling-project/docling-core
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
