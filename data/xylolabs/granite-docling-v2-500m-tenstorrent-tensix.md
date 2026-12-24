# Xylolabs/granite-docling-v2-500m-Tenstorrent-Tensix

## Resumen

Granite Docling V2 500M es un modelo de vision-lenguaje de aproximadamente 500 millones de parametros disenado por el equipo Docling de IBM para convertir imagenes de paginas en DocLang, un lenguaje de marcado que anota tipo de elemento, posicion y orden de lectura junto al contenido. Esta ficha corresponde concretamente a la cuantizacion comunitaria de Xylolabs que adapta los pesos del modelo original (revision `5c755096c2bd`) al formato tensoril `bfloat8_b` y `bfloat4_b` empaquetado para los chips Tensix de Tenstorrent (Blackhole y Wormhole).

El modelo resuelve un problema concreto de extraccion documental: sustituir pipelines fragmentados de OCR, deteccion de layout y analisis de tablas por una unica generacion autorregresiva que devuelve encabezados, parrafos, listas, tablas con celdas combinadas, formulas LaTeX, codigo, imagenes con leyenda y texto impreso incrustado, ademas de cabeceras y pies de pagina. Su innovacion principal es un enrutador de densidad aprendido que consume 64 tokens por mosaico de vision en paginas normales y re-codifica a 256 tokens por mosaico en paginas densas como periodicos o texto CJK de cuerpo pequeno.

Es relevante ahora por tres motivos: adelanta en precision a modelos varios veces mayores (Afirmado en la model card: 94,0 % de recuperacion de contenido `1 - NED` sobre 20.502 paginas de diez benchmarks, frente a Nemotron 3.5 Parse de 0,6B y Unlimited-OCR 2 de 3,3B), reduce la distancia de edicion del 23,3 % de Granite-Docling 258M al 6,0 %, y esta exportacion permite ejecutarlo en hardware no NVIDIA. Esta ficha documenta la variante Tensix, no el modelo base en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (imagen-texto a texto), con codificador de vision por parches y enrutador de densidad de tokens de vision; no es MoE |
| Parametros totales | ~500M (500 millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfp8-packed/` (`bfloat8_b` empaquetado, 0,76 GB) y `bfp4-packed/` (`bfloat4_b`, 0,62 GB); en la variante bfp4 el decodificador de texto (220 matrices) usa bfloat4 calibrado en activaciones y vision/conector (87 matrices) permanecen en bfloat8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (hereda la del modelo base `ibm-granite/granite-docling-v2-500m`) |
| Formato de pesos | safetensors empaquetados en teselas Tensix (`bfp8-packed/`, `bfp4-packed/`) con 307 matrices empaquetadas; capas no cuantizadas (embeddings, router, norms, biases y convoluciones de parches) en BF16 |

## Arquitectura y entrenamiento

El modelo original es un VLM de ~500M parametros con pipeline `image-text-to-text`. Recibe imagenes de pagina divididas en mosaicos (tiles) y las codifica mediante un codificador de vision con convoluciones de parches; un enrutador de densidad aprendido decide, por pagina, un presupuesto de vision adaptativo de 64 o 256 tokens por mosaico, de modo que solo las paginas densas gastan el presupuesto alto. La salida es DocLang, un formato estructurado que incluye tipo de elemento, caja delimitadora, orden de lectura y contenido, exportable a Markdown, HTML o JSON con `docling-core`.

La exportacion de Xylolabs aplica GPTQ sobre el modelo base con estadisticas de calibracion, manteniendo en BF16 todas las capas no lineales y de normalizacion. La model card del exportador reporta 307 matrices empaquetadas y deja los detalles completos en `BENCHMARKS.md`, `quant_report.json` y `MANIFEST`. No se proporciona informacion sobre el corpus de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si se aplicaron tecnicas de alineamiento como RLHF o DPO.

## Capacidades

- Conversion de imagen de pagina a DocLang con estructura completa: encabezados, parrafos, listas, tablas con celdas combinadas y de cabecera, formulas LaTeX, codigo, imagenes con leyenda y texto impreso, cabeceras y pies de pagina.
- Anotacion de posicion: cada elemento incluye tipo y caja delimitadora, ademas del orden de lectura.
- Matematicas en linea, subindices y superindices marcados dentro del texto.
- Presupuesto de vision adaptativo mediante enrutador de densidad (64 o 256 tokens por mosaico).
- Prompt `[<detailed>]` para anadir descripcion textual de las imagenes.
- Prompts selectivos para extraer solo los elementos deseados de la pagina.
- Exportacion posterior a Markdown, HTML y JSON con `docling-core`.
- Soporte de ejecucion en chips Tenstorrent Tensix (Blackhole) mediante `tensix-runner` v0.2.1 o superior, limitado a texto en esta exportacion.
- Tool calling, function calling, modo razonamiento (`thinking mode`), audio y capacidades agenticas: no disponible.

## Casos de uso

- Digitalizacion masiva de archivos: el modelo convierte lotes de paginas escaneadas a DocLang con estructura y coordenadas, y el resultado se transforma a Markdown o JSON con `docling-core` como paso previo a un indice de busqueda. La ventaja economica es que un modelo de ~500M cabe en hardware modesto y no necesita un pipeline separado de OCR mas layout.
- Extraccion de tablas financieras: las tablas complejas con celdas combinadas y de cabecera se emiten con su estructura completa en una sola generacion, lo que evita reconstruir la rejilla a partir de detecciones independientes.
- Conversion de articulos cientificos a formato estructurado: formulas LaTeX, subindices, superindices y figuras con leyenda y texto incrustado se preservan, lo que facilita indexar contenido matematico y generar versiones HTML.
- Procesado de periodicos y paginas de alta densidad: el enrutador de densidad re-codifica a 256 tokens por mosaico cuando la pagina es densa, manteniendo legibilidad en texto pequeno y CJK sin penalizar las paginas normales con el presupuesto alto.
- Digitalizacion de formularios y documentos administrativos: las cajas delimitadoras permiten localizar campos en la pagina y enlazarlos con sistemas de gestion documental.
- Despliegue en hardware Tenstorrent: con los pesos `bfp8-packed/` o `bfp4-packed/` cargados por `tensix-runner` en un chip Blackhole, se pueden ejecutar tareas de generacion de texto sobre el modelo sin depender de GPU NVIDIA. En esta exportacion, el modo soportado es solo texto: no lee imagenes ni documentos.
- Evaluacion de cuantizacion para investigadores: los directorios `bfp8-packed` y `bfp4-packed`, con `quant_report.json` y `BENCHMARKS.md`, sirven para comparar degradacion de precision frente a BF16 antes de decidir el nivel de compresion.

## Benchmarks y rendimiento

Resultados reportados en la model card del exportador Tensix (medicion en NVIDIA H200, PyTorch 2.15.0+cu132, TF32 desactivado, frente a BF16 en WikiText-2 40x512, texto retenido 40x512 y una pagina DocLang):

| Carpeta | Tamano | KL WikiText-2 | Top-1 | KL texto retenido | Top-1 | Tokens DocLang | PCC paso 0 |
|---|---:|---:|---:|---:|---:|---|---:|
| `bfp8-packed/` | 0,76 GB | 0,002714 | 96,46 % | 0,005591 | 95,80 % | 27/71 | 0,999683 |
| `bfp4-packed/` | 0,62 GB | 0,094048 | 80,88 % | 0,200792 | 79,08 % | 34/71 | 0,981763 |

Resultados del modelo base (`ibm-granite/granite-docling-v2-500m`) reportados en su model card:

| Metrica | Valor |
|---|---|
| Recuperacion de contenido `1 - NED` (pool de 20.502 paginas, 10 benchmarks) | 94,0 % |
| Distancia de edicion frente a Granite-Docling 258M | 6,0 % (antes 23,3 %) |
| Comparativa | Por delante de Nemotron 3.5 Parse (0,6B) y Unlimited-OCR 2 (3,3B) |

No se han publicado resultados tipo MMLU, HumanEval o GSM8K en la informacion disponible; la evaluacion publicada se centra en tareas de conversion documental.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene ~500M parametros; en BF16 serian aproximadamente 1 GB de pesos y en las exportaciones Tensix se habla de 0,76 GB (`bfp8-packed`) y 0,62 GB (`bfp4-packed`). El pico real de VRAM con activaciones y buffers de vision no esta documentado.
- GPU recomendadas en la evaluacion del exportador: NVIDIA H200 (usada para las metricas de precision). El modelo original no incluye recomendaciones de GPU en la informacion disponible.
- Cabida en GPU de consumo: previsiblemente si en tarjetas de 8 GB o mas, dado el tamano; no hay validacion publicada en la informacion disponible.
- Opciones de despliegue: `tensix-runner` v0.2.1 o posterior sobre un chip Tenstorrent Blackhole (solo texto en esta exportacion); `tensix-bfp-gptq` para verificar o desempaquetar a BF16; el modelo base puede ejecutarse en infraestructura PyTorch/transformers al haberse medido en H200.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documental | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 500M (base) | ~500M | no disponible | 94,0 % `1 - NED` en 20.502 paginas | Apache-2.0 | Hugging Face |
| Xylolabs granite-docling-v2-500m-Tenstorrent-Tensix | ~500M | no disponible | Mismo modelo cuantizado; top-1 de 96,46 % (bfp8) y 80,88 % (bfp4) frente a BF16 en WikiText-2 | Apache-2.0 | Hugging Face |
| Granite Docling V2 2B | ~2.000M | no disponible | Hermano mayor de la misma familia; sin cifras en la informacion disponible | Apache-2.0 | Hugging Face |
| Nemotron 3.5 Parse | 0,6B | no disponible | Por detras de Granite Docling V2 500M segun la model card | no disponible | no disponible |
| Unlimited-OCR 2 | 3,3B | no disponible | Por detras de Granite Docling V2 500M segun la model card | no disponible | no disponible |
| Granite-Docling 258M | ~258M | no disponible | Distancia de edicion del 23,3 % (80,6 % de recuperacion `1 - NED`) | Apache-2.0 | Hugging Face |
| SmolDocling 256M (preview) | ~256M | no disponible | Predecesor, inferior al 258M | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es una exportacion cuantizada comunitaria: no esta publicada ni respaldada por Tenstorrent Inc., IBM ni el equipo Docling. La model card del exportador lo declara de forma explicita.
- `tensix-runner` solo procesa texto con este modelo: no lee imagenes ni documentos, por lo que el caso de uso de conversion documental no es ejecutable con esa herramienta en esta exportacion.
- La cuantizacion introduce perdida de precision medible: en `bfp4-packed`, el KL sobre WikiText-2 salta de 0,002714 a 0,094048 y el top-1 cae del 96,46 % al 80,88 %. Para produccion documental conviene validar con `bfp8-packed` o comparar contra BF16.
- En `bfp4-packed`, las matrices de vision y conector se mantienen en bfloat8, de modo que la reduccion de tamano afecta principalmente al decodificador de texto.
- Riesgo de alucinacion en contenido estructurado: no se publican tasas de error por tipo de elemento ni evaluaciones de fidelidad en tablas y formulas en la informacion disponible.
- Idiomas soportados no documentados en esta ficha; las capacidades multilingues no estan confirmadas.
- Longitud de contexto no disponible, lo que impide planificar el procesado de paginas muy densas sin pruebas propias.
- Licencia Apache-2.0 sin restricciones conocidas para uso comercial, pero las marcas Tenstorrent, Tensix, Blackhole y Wormhole estan sujetas a registro y no implican respaldo del proyecto comunitario.
- El repo tiene 0 descargas y 0 me gusta en el momento de la consulta: no hay evidencia de uso en produccion ni de soporte de la comunidad.

## Enlaces

- Hugging Face (esta exportacion): https://huggingface.co/Xylolabs/granite-docling-v2-500m-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Hermano 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Predecesor Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- Predecesor SmolDocling 256M: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Explorador de benchmarks: https://docling.ai/benchmarks
- Repositorio Docling: https://github.com/docling-project/docling
- Proyecto `docling-core`: https://github.com/docling-project/docling-core
- Ejecucion en Tenstorrent (`tensix-runner`): https://github.com/XylolabsInc/tensix-runner
- Cuantizacion y desempaquetado (`tensix-bfp-gptq`): https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.37727
- Referencia adicional (arXiv): https://arxiv.org/abs/2305.03393
