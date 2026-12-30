# Xylolabs/granite-docling-v2-500m-Tenstorrent-Tensix

## Resumen

Granite Docling V2 500M es un modelo vision-lenguaje (VLM) de 500 millones de parametros desarrollado por el equipo Docling de IBM, disenado especificamente para convertir imagenes de paginas en DocLang, un lenguaje de marcado que registra tipo de elemento, posicion y orden de lectura junto con el contenido. Una sola generacion produce titulos, parrafos, listas, tablas con celdas combinadas y de cabecera, formulas LaTeX, codigo, imagenes con sus pies y el texto impreso dentro de ellas, ademas de cabeceras y pies de pagina. El resultado se puede exportar a Markdown, HTML o JSON mediante docling-core.

La ficha que nos ocupa es la version cuantizada y empaquetada en tiles para aceleradores Tenstorrent Tensix, publicada por Xylolabs, que contiene los pesos del modelo base ibm-granite/granite-docling-v2-500m en formatos bfloat8_b (bfp8-packed) y bfloat4_b (bfp4-packed). Se trata de un proyecto comunitario independiente, no afiliado a Tenstorrent Inc. El repositorio ocupa 1.4 GB y se distribuye bajo licencia Apache-2.0.

Es relevante porque demuestra la portabilidad de un VLM especializado en parsing de documentos a hardware no-GPU mediante cuantizacion en bloque y empaquetado en tiles, manteniendo una fidelidad alta frente a BF16 (KL de 0.002714 en WikiText-2 y PCC de 0.999683 en el paso 0 para BFP8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer con router de densidad aprendido y codificador de vision adaptativo (307 matrices empaquetadas en Tensix) |
| Parametros totales | 500M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (bfp8), bfloat4_b (bfp4); embeddings, router, normas, sesgos y convoluciones de patch en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados en tiles (bfp8-packed/, bfp4-packed/) |

## Arquitectura y entrenamiento

El modelo base es un VLM de 500M de parametros que combina un codificador de vision con un decodificador de texto transformer. Su innovacion principal es un router de densidad aprendido que decide, por pagina, si lee 64 tokens por tile en paginas ordinarias o re-codifica paginas densas (como periodicos o texto CJK pequeno) a 256 tokens por tile, ofreciendo un presupuesto de vision adaptativo. Sobre esa base, Xylolabs ha aplicado una cuantizacion en bloque estilo GPTQ especifica para el formato de datos de Tensix (bfloat8_b y bfloat4_b) mediante la herramienta tensix-bfp-gptq. En bfp4-packed, las 220 matrices del decodificador de texto usan bfloat4_b calibrado por activaciones mientras que las 87 matrices de vision y conector permanecen en bfloat8_b.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplico RLHF o DPO. El repositorio se basa en la revision 5c755096c2bd del modelo original y documenta las modificaciones frente a la fuente en NOTICE.

## Capacidades

- Conversion de imagenes de pagina a DocLang: titulos, parrafos, listas, tablas (incluidas celdas combinadas y de cabecera), formulas LaTeX, codigo, imagenes con pies y texto incrustado, y cabeceras y pies de pagina.
- Exportacion del resultado a Markdown, HTML o JSON mediante docling-core.
- Presupuesto de vision adaptativo controlado por el router de densidad para paginas densas.
- Inferencia de texto a texto via tensix-runner (el runner sirve el modelo de texto: entrada de texto, salida de texto).
- Verificacion y desempaquetado a BF16 con tensix-bfp-gptq.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (aunque el modelo base menciona tratamiento de impresion CJK pequena).

## Casos de uso

- Pipelines de digitalizacion de documentos: convertir lotes de PDFs escaneados en Markdown/JSON estructurado que alimente un indice de busqueda o una base RAG, gracias a la salida DocLang con orden de lectura.
- Extraccion de tablas de informes financieros: recuperar tablas con celdas combinadas y cabeceras para su carga en una hoja de calculo o en un pipeline de datos.
- Digitalizacion de articulos cientificos: capturar formulas LaTeX y codigo junto con figuras y sus pies para repositorios academicos.
- Recuperacion de texto en periodicos y texto CJK pequeno: aprovechar el re-codificado de paginas densas a 256 tokens por tile para no perder contenido.
- Procesamiento local en aceleradores Tenstorrent Blackhole: ejecutar el parsing sin GPU mediante tensix-runner, util en entornos con requisitos de soberania de datos o consumo energetico.
- Evaluacion de cuantizacion en investigacion: comparar BFP8 frente a BFP4 usando los scripts de verify/unpack y las metricas disponibles en BENCHMARKS.md para decidir el compromiso entre tamano y fidelidad.

## Benchmarks y rendimiento

Medido en NVIDIA H200 (PyTorch 2.15.0+cu132, TF32 desactivado) frente a BF16 sobre WikiText-2 (40x512), texto retenido (40x512) y un prompt de pagina DocLang:

| Carpeta | Tamano | WikiText-2 KL | top-1 | texto retenido KL | top-1 | tokens DocLang | Step-0 PCC |
|---|---:|---:|---:|---:|---:|---|---:|
| Xylolabs BFP8 bfp8-packed/ | 0.76 GB | 0.002714 | 96.46% | 0.005591 | 95.80% | 27/71 | 0.999683 |
| Xylolabs BFP4 bfp4-packed/ | 0.62 GB | 0.094048 | 80.88% | 0.200792 | 79.08% | 34/71 | 0.981763 |

Ademas, segun la model card del modelo base, Granite Docling V2 500M alcanza un 94.0% de contenido (1 − NED) agrupado sobre 20,502 paginas de diez benchmarks, por delante de Nemotron 3.5 Parse (0.6B) y Unlimited-OCR 2 (3.3B), y reduce la distancia de edicion del 23.3% de Granite-Docling 258M al 6.0%. No se han publicado resultados completos de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica a GPU; la ejecucion esta orientada a aceleradores Tenstorrent Blackhole mediante tensix-runner (v0.4.0 o posterior). El repositorio exige 1.4 GB en disco y las carpetas cuantizadas pesan 0.76 GB (bfp8) y 0.62 GB (bfp4).
- GPU recomendadas: no disponible para inferencia en GPU; las mediciones de fidelidad se hicieron en NVIDIA H200.
- Cabe en consumer GPU: no disponible; el reparto es para silicio Tensix, no para GPU de consumo.
- Opciones de despliegue: tensix-runner (un chip Blackhole), tensix-bfp-gptq para verificar/desempaquetar a BF16. vLLM, llama.cpp, Ollama y TGI no estan documentados para este paquete.
- Latencia y throughput: no disponible; la primera ejecucion compila los kernels y tarda mas, pero no se reportan tiempos concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs granite-docling-v2-500m Tenstorrent Tensix (esta ficha) | 500M | no disponible | 0.002714 KL (BFP8) / 0.094048 KL (BFP4) | Apache-2.0 | HF (repo comunitario) |
| ibm-granite/granite-docling-v2-500m | 500M | no disponible | 94.0% (1 − NED) en 20,502 paginas | Apache-2.0 | HF oficial |
| Granite-Docling 258M | 258M | no disponible | 23.3% de distancia de edicion | no disponible en esta ficha | HF |
| Nemotron 3.5 Parse | 0.6B | no disponible | inferior a Granite Docling V2 500M segun modelo base | no disponible | no disponible |
| Unlimited-OCR 2 | 3.3B | no disponible | inferior a Granite Docling V2 500M segun modelo base | no disponible | no disponible |

## Limitaciones y advertencias

- Proyecto comunitario independiente: no esta afiliado, avalado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El runner tensix-runner solo sirve el modelo de texto (texto a texto); las capacidades de vision del modelo base no se ejercitan necesariamente en esa via.
- BFP4 degrada notablemente la fidelidad: KL de 0.094 frente a 0.0027 en BFP8, top-1 del 80.88% frente a 96.46% y 34/71 tokens DocLang frente a 27/71.
- No hay informacion sobre sesgos, alucinacion, idiomas soportados ni longitud de contexto del modelo; no disponible en esta ficha.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar NOTICE para conocer la revision exacta de la fuente y las modificaciones aplicadas.
- No se han publicado resultados de throughput ni latencia para la ejecucion en hardware Tensix.
- La primera ejecucion compila los kernels y tarda mas, lo que puede complicar despliegues sensibles al arranque en frio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-500m-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Revision del modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m/tree/5c755096c2bda47ca448794fb842f758dd959a58
- Guia del modelo en Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/granite-docling-v2-500m-tenstorrent-tensix/
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico (arXiv 2611.37727): https://arxiv.org/abs/2611.37727
- Referencia adicional (arXiv 2305.03393): https://arxiv.org/abs/2305.03393
- Explorador de benchmarks: https://docling.ai/benchmarks
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Proyecto Docling: https://github.com/docling-project/docling
- Docling Core: https://github.com/docling-project/docling-core
- Hermano 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
