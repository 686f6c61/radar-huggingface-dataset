# Xylolabs/granite-docling-v2-2b-Tenstorrent-Tensix

## Resumen

Granite-docling-v2-2b-Tenstorrent-Tensix es una distribucion cuantizada del modelo vision-lenguaje ibm-granite/granite-docling-v2-2b (revision 1188de9c73d1), un VLM de 2 mil millones de parametros orientado a la conversion de imagenes de documentos a DocLang, un lenguaje de marcado que preserva tipo de elemento, posicion, orden de lectura y contenido. La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., que empaqueta los pesos en formato tile-packed para los aceleradores Tensix de Tenstorrent (por ejemplo, un chip Blackhole).

El aporte de esta variante es la cuantizacion especifica para hardware Tensix: 308 matrices empaquetadas en `bfloat8_b` (`bfp8-packed/`, 3,63 GB) o `bfloat4_b` (`bfp4-packed/`, 2,80 GB), mientras que embeddings, LM head, MLPs de vision de anchura 4304, normalizaciones y sesgos permanecen en BF16. Es relevante porque permite ejecutar un modelo de parsing documental de 2B en un unico chip Blackhole mediante `tensix-runner` (v0.4.0 o superior), y porque la cuantizacion BFP8 conserva el 70/70 de los tokens DocLang frente al modelo BF16 con una correlacion de paso 0 de 0,999787.

El modelo base, desarrollado por el equipo Docling de IBM, sustituye a SmolDocling-256M-preview y Granite-Docling 258M, y reporta un 95,8 % de 1 − NED de contenido agregado sobre 20.502 paginas de diez benchmarks. La licencia es Apache-2.0, igual que la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (VLM) de tipo Granite, con decodificador de texto y torre de vision; pesos empaquetados para Tensix |
| Parametros totales | 2B (modelo base granite-docling-v2-2b); 308 matrices empaquetadas en bfp8/bfp4, resto en BF16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b` (bfp8-packed, 3,63 GB) y `bfloat4_b` (bfp4-packed, 2,80 GB); en bfp4-packed el decodificador de texto (192 matrices) usa bfloat4_b calibrado por activaciones y vision/connector (116 matrices) permanece en bfloat8_b; embeddings, LM head, MLPs de vision (anchura 4304), norms y biases en BF16 |
| Idiomas soportados | no disponible (la model card no los enumera; el base es Granite, multilingue segun IBM) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con carpetas `bfp8-packed/` y `bfp4-packed/` (tile-packed para Tensix); exportable a BF16 con tensix-bfp-gptq; tamano del repo 6,4 GB |

## Arquitectura y entrenamiento

El modelo base es un VLM compacto de 2B parametros disenado para convertir una imagen de pagina en DocLang, un formato de marcado que registra para cada elemento su tipo, su caja delimitadora y su orden de lectura, ademas del contenido. Una sola generacion produce encabezados, parrafos, listas, tablas con celdas combinadas y de cabecera, formulas en LaTeX, codigo, imagenes con sus pies y el texto impreso dentro de ellas, y cabeceras y pies de pagina. El resultado se puede exportar a Markdown, HTML o JSON con `docling-core`.

Sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) la informacion disponible no detalla nada: la model card remite al informe tecnico arXiv:2611.37727. Respecto a la capa de cuantizacion de Xylolabs, si hay detalle: se empaquetan 308 matrices en `bfloat8_b` o `bfloat4_b` con la libreria `tensix-bfp-gptq`, y en la variante bfp4 el decodificador de texto usa `bfloat4_b` calibrado con activaciones mientras que las 116 matrices de vision y connector quedan en `bfloat8_b`. La integracion con hardware se hace via `tensix-runner` (v0.4.0+), que compila kernels en la primera ejecucion y sirve el modelo como texto de entrada y texto de salida.

## Capacidades

- Conversion de pagina a DocLang: extrae encabezados, parrafos, listas, codigo, cabeceras y pies de pagina con tipo, bounding box y orden de lectura.
- Tablas complejas: conserva la estructura completa de celdas, incluidas celdas combinadas y de cabecera.
- Formulas matematicas: emite formulas en LaTeX e identifica matematicas en linea, subindices y superindices dentro del texto.
- Imagenes: describe figuras, incluidos sus pies y el texto impreso en su interior.
- Exportacion: el DocLang generado se convierte a Markdown, HTML o JSON mediante `docling-core`.
- Generacion de texto: el pipeline es `text-generation` y `tensix-runner` funciona como modelo texto-a-texto.
- Capacidades multilingues: no disponibles como lista explicita en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Modo thinking o vision en tiempo de ejecucion con tensix-runner: no disponible; el runner sirve el modelo de texto, no la torre de vision.

## Casos de uso

- Digitalizacion masiva de archivos empresariales: procesar lotes de PDF escaneados y convertirlos a Markdown o JSON estructurado con `docling-core`; el modelo base reporta 95,8 % de 1 − NED de contenido sobre 20.502 paginas de diez benchmarks, por lo que es adecuado para pipelines de ingesta documental.
- Extraccion de tablas financieras: conservar celdas combinadas y cabeceras en informes trimestrales o estados contables, que luego se cargan en una base de datos estructurada sin reconstruccion manual.
- Conversion de articulos cientificos: extraer formulas en LaTeX, figuras con pies y referencias en un unico paso, reduciendo el trabajo de transcripcion manual en repositorios academicos.
- Generacion de documentacion tecnica a partir de manuales escaneados: pasar imagenes de pagina a Markdown con bloques de codigo preservados, integrable en un repositorio de documentacion.
- Procesamiento en el borde con aceleradores Tenstorrent: ejecutar el parsing en un chip Blackhole con `bfp4-packed/` (2,80 GB) o `bfp8-packed/` (3,63 GB) mediante `tensix-runner`, util en entornos donde no se quiere depender de GPU de NVIDIA.
- Evaluacion de cuantizacion en pipelines de vision-lenguaje: usar los informes `quant_report.json` y `BENCHMARKS.md` para medir la perdida de fidelidad de bfp8 frente a bfp4 en tareas de DocLang antes de desplegar en produccion.
- Verificacion de integridad de pesos empaquetados: `python -m tensix_bfp.packed verify` y `unpack` permiten auditar la exportacion a BF16 en un entorno CI antes de subir artefactos.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion medidas en NVIDIA H200 (PyTorch 2.15.0+cu132, TF32 desactivado) contra el modelo BF16, en WikiText-2 (40x512), texto held-out (40x512) y un prompt de pagina DocLang.

| Carpeta | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 | Tokens DocLang | Step-0 PCC |
|---|---:|---:|---:|---:|---:|---|---:|
| Xylolabs BFP8 `bfp8-packed/` | 3,63 GB | 0,029164 | 92,26 % | 0,014018 | 93,44 % | 70/70 | 0,999787 |
| Xylolabs BFP4 `bfp4-packed/` | 2,80 GB | 0,252727 | 69,70 % | 0,409505 | 68,81 % | 66/70 | 0,990294 |

Para el modelo base no se detallan en la informacion disponible tablas de MMLU, HumanEval o GSM8K; solo se cita el 95,8 % de 1 − NED de contenido agregado sobre 20.502 paginas de diez benchmarks, frente a 23,3 % de distancia de edicion en Granite-Docling 258M (que baja a 4,2 %). El informe tecnico arXiv:2611.37727 y docling.ai/benchmarks contienen el resto.

## Requisitos de hardware

- Inferencia en Tensix: un unico chip Blackhole con `tensix-runner` v0.4.0 o superior; la primera ejecucion compila los kernels y tarda mas.
- Huella de pesos: 3,63 GB en `bfp8-packed/` y 2,80 GB en `bfp4-packed/`.
- GPU recomendadas: no disponible; la model card solo documenta la ejecucion en Tensix.
- Cabida en GPU de consumo: no disponible como dato de la model card; la medicion de fidelidad se hizo en H200 pero no se indican requisitos de VRAM para inferencia en GPU.
- Opciones de despliegue: `tensix-runner` (texto a texto sobre Tensix) y `tensix-bfp-gptq` para verificar o desempaquetar a BF16; el modelo base es compatible con `transformers` y el pipeline `text-generation`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento DocLang | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-docling-v2-2b-Tenstorrent-Tensix (este) | 2B, 308 matrices en bfp8/bfp4, resto BF16 | no disponible | 70/70 tokens en bfp8; 66/70 en bfp4 | Apache-2.0 | Hugging Face; ejecucion via tensix-runner |
| ibm-granite/granite-docling-v2-2b (base) | 2B | no disponible | 95,8 % 1 − NED en 20.502 paginas | Apache-2.0 | Hugging Face |
| ibm-granite/granite-docling-v2-500m | 500M | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Granite-Docling 258M | 258M | no disponible | 23,3 % de distancia de edicion | Apache-2.0 | Hugging Face |
| SmolDocling-256M-preview | 256M | no disponible | no disponible | no disponible | Hugging Face (docling-project) |

## Limitaciones y advertencias

- Solo pesos empaquetados para Tensix: la model card indica que `tensix-runner` sirve el modelo de texto; la torre de vision queda fuera de ese runner, por lo que la tarea de conversion de imagen a DocLang necesita un flujo distinto al documentado.
- Fidelidad degradada en bfp4: el top-1 en WikiText-2 baja al 69,70 % y el held-out al 68,81 %, con KL de 0,25 y 0,41 frente a BF16; solo se conservan 66 de 70 tokens DocLang. Para tareas sensibles conviene bfp8.
- Riesgo de alucinacion en la descripcion de imagenes y la transcripcion de formulas: inherente a un VLM de 2B, no documentado cuantitativamente en la informacion disponible.
- Sesgos: no disponibles; el modelo hereda los del base Granite, no se detallan.
- Idiomas: no disponibles como lista explicita; no conviene asumir cobertura fuera de los idiomas del base sin verificacion.
- Caja negra de entrenamiento: el numero de tokens, la composicion del dataset y el uso de RLHF/DPO no se detallan en la informacion proporcionada.
- Marca: proyecto comunitario independiente no afiliado, patrocinado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar LICENSE y NOTICE con la revision de origen y las modificaciones.
- Estado: creado el 2026-12-20 con 0 descargas y 0 likes; sin evidencia comunitaria de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-2b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b (revision 1188de9c73d1944d15bbd03ea8691fffe9d1ac09)
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/granite-docling-v2-2b-tenstorrent-tensix/
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico: https://arxiv.org/abs/2611.37727
- Benchmark Explorer: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Docling: https://github.com/docling-project/docling
- docling-core: https://github.com/docling-project/docling-core
- Hermano de 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- SmolDocling-256M-preview: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Artefactos de evaluacion de cuantizacion citados en la model card: BENCHMARKS.md, quant_report.json, MANIFEST, LICENSE y NOTICE en el repositorio del modelo
- Paper adicional citado en las etiquetas: arXiv:2305.03393
