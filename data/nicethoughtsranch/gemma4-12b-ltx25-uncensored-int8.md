# NiceThoughtsRanch/gemma4-12b-ltx25-uncensored-int8

## Resumen

`NiceThoughtsRanch/gemma4-12b-ltx25-uncensored-int8` es un text encoder de la familia Gemma, con 12.000 millones de parametros, cuantizado a int8/fp8, que forma parte del conjunto "LTX-2.5 uncensored set" destinado a su uso dentro de ComfyUI. El repositorio es un espejo de preservacion subido por el usuario NiceThoughtsRanch el 20 de diciembre de 2026 desde un banco de preservacion de ComfyUI, con un unico fichero `gemma4_12b_ltx25_uncensored-int8.safetensors` de 13.157.517.698 bytes (aproximadamente 13,2 GB) y hash SHA-256 `61e0ada28e8e016e5c5bbd7a830b0c4ed4a574a203e0d7d347db6474b77d00c9`.

El modelo no es un modelo generativo de texto de proposito general, sino un componente de codificacion de texto pensado para alimentar un pipeline de generacion (presumiblemente video, dado el nombre LTX-2.5) dentro del ecosistema ComfyUI. La model card indica que la cuantizacion int8/fp8 se deduce de los metadatos de cuantizacion del propio fichero, y que el conjunto al que pertenece se distribuye bajo la LTX-2.x Community License Agreement, aunque este artefacto concreto no incluye una licencia independiente.

Su relevancia es limitada fuera de ese contexto: se trata de un espejo de preservacion con cero descargas y cero likes en el momento de la consulta, sin model card tecnica detallada, sin benchmarks y sin informacion sobre arquitectura interna, datos de entrenamiento o idiomas. Resulta util unicamente para quien necesite reproducir exactamente el text encoder del conjunto LTX-2.5 uncensored en ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Gemma (transformer); detalles internos no disponibles |
| Parametros totales | 12B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 / fp8 (segun metadatos del fichero) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en este artefacto; el conjunto LTX-2.5 declara LTX-2.x Community License Agreement en los ficheros VAE y upscaler |
| Formato de pesos | safetensors (`gemma4_12b_ltx25_uncensored-int8.safetensors`, 13.157.517.698 bytes) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de identificar el modelo como un text encoder de la familia Gemma con 12B de parametros. No se especifica si se trata de un transformer denso o de una variante con atencion lineal, ni el numero de capas, dimensiones de atencion o tamano de vocabulario. Tampoco se documenta el proceso de entrenamiento: no hay datos sobre numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni sobre el procedimiento de cuantizacion aplicado, salvo la mencion de que la cuantizacion int8/fp8 se infiere de los metadatos del propio fichero.

El unico dato tecnico verificable es el origen: un espejo byte a byte de un artefacto del banco de preservacion de ComfyUI del autor, clasificado como COMFYUI-REFERENCE en el censo del 20 de diciembre de 2026. El sufijo "uncensored" sugiere que el conjunto del que forma parte ha sido modificado para eliminar filtros de contenido, pero no se documenta que tipo de ajuste (fine-tuning, abliteration u otro) se aplico al encoder.

## Capacidades

- Codificacion de texto para pipelines de generacion en ComfyUI: es su funcion declarada como text encoder del conjunto LTX-2.5.
- Integracion con el ecosistema ComfyUI, indicada por la etiqueta `comfyui`.
- Preservacion de artefactos: el repositorio actua como espejo verificable por hash SHA-256.
- Generacion de texto autonomo: no disponible; no hay evidencia de que el artefacto se distribuya para ese uso.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido, vision o audio: no disponible.

## Casos de uso

- Reproduccion exacta de pipelines LTX-2.5 en ComfyUI: el fichero permite reconstruir un flujo de generacion que dependa de este text encoder concreto, verificando la integridad mediante el SHA-256 documentado.
- Preservacion y auditoria de artefactos: el repositorio sirve como copia de referencia de un modelo retirado o poco comun, con trazabilidad de origen (ruta del banco, fecha de censo y hash).
- Investigacion sobre modelos "uncensored": permite estudiar como se comporta un text encoder de la familia Gemma tras la modificacion del conjunto LTX-2.5, comparando con el encoder original si se dispone de el.
- Desarrollo de flujos de generacion de video condicionados por texto: si el pipeline LTX-2.5 es de video, este encoder traduce prompts a embeddings que alimentan el modelo generador.
- Pruebas de cuantizacion int8/fp8 en encoders de 12B: el artefacto permite medir el impacto de la cuantizacion en la calidad de los embeddings generados dentro de un pipeline real.
- Integracion en entornos de investigacion con requisitos de contenido sin filtros: para equipos que necesiten prompts sin restricciones de seguridad en un contexto creativo controlado, siempre que la licencia del conjunto lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 13,2 GB solo para los pesos en int8/fp8; con overhead de activaciones y buffers de ComfyUI, se recomienda al menos 16 GB de VRAM.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB), H100 (80 GB) para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080, 4090, 3090, 4060 Ti de 16 GB).
- Opciones de despliegue: ComfyUI es el entorno declarado; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y al ser un text encoder de pipeline es poco probable que funcione como modelo de chat en esos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NiceThoughtsRanch/gemma4-12b-ltx25-uncensored-int8 | 12B | no disponible | no disponible (conjunto: LTX-2.x Community License) | Espejo en HF, 0 descargas |
| Gemma 2 12B (Google) | 12B | 8K tokens | Gemma Terms of Use | Ampliamente disponible |
| Gemma 3 12B (Google) | 12B | 128K tokens | Gemma Terms of Use | Ampliamente disponible |

La comparativa es aproximada: el artefacto de NiceThoughtsRanch es un text encoder de pipeline, no un modelo de chat, por lo que la comparacion directa con los Gemma publicos de Google solo es valida en terminos de tamano y familia. No hay datos de rendimiento del artefacto espejado.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no hay model card con arquitectura, contexto, idiomas ni datos de entrenamiento.
- Licencia no disponible en el artefacto: la model card remite a la LTX-2.x Community License Agreement del conjunto, pero no se incluye su texto en este fichero; antes de un uso comercial hay que verificar los terminos del conjunto completo.
- El sufijo "uncensored" implica que el modelo puede generar contenido sin filtros de seguridad; no es apto para despliegues orientados al publico sin controles adicionales.
- Riesgo de alucinacion y sesgos: no evaluables sin documentacion ni benchmarks.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion independiente del artefacto.
- Es un espejo de preservacion: el autor no es el desarrollador original del modelo, y no se garantiza mantenimiento ni soporte.
- Uso previsto restringido a ComfyUI y al pipeline LTX-2.5; usarlo como modelo de texto general no esta documentado ni probablemente soportado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NiceThoughtsRanch/gemma4-12b-ltx25-uncensored-int8
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
