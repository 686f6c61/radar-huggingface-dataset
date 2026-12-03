# trojan0x/smallprint-1.5b-merged

## Resumen

smallprint-1.5b-merged es un modelo de compresion de documentos desarrollado por el usuario trojan0x, obtenido al fusionar un adaptador LoRA (r=16, α=32, 2 epocas, bf16) sobre Qwen2.5-1.5B-Instruct. El resultado es un modelo causal autocontenido de 1.543.714.304 parametros que no requiere PEFT para su uso: se carga como cualquier otro modelo de lenguaje y se invoca con `generate`. Resuelve un problema concreto: reducir la longitud de un documento preservando la utilidad para responder preguntas sobre el, es decir, compresion agnostica a la pregunta en lugar de seleccion de frases guiada por una consulta.

La innovacion principal es el objetivo de entrenamiento: las compresiones se generaron de forma que un lector ancla congelado (Mistral-Small-24B-Instruct-2501) pudiera seguir respondiendo preguntas fundamentadas sobre el texto comprimido, de modo que la utilidad para QA queda preservada por construccion. El modelo opera en una banda de compresion de aproximadamente 2x a 7x, dependiendo del contenido, y esta pensado como preprocesado para pipelines de recuperacion aumentada y contextos largos.

Es relevante porque demuestra que un modelo de 1.5B puede superar a metodos de compresion establecidos como LLMLingua-2 en varios regimenes de compresion agresiva, con una licencia Apache-2.0 permisiva y un coste de inferencia muy bajo. Su limitacion practica es que no alcanza ratios exactos solicitados y que su entrenamiento y evaluacion se restringen al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), adaptador LoRA fusionado |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens en el ejemplo de uso (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 3,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso, y le incorpora un adaptador LoRA con rango 16 y α=32, entrenado durante 2 epocas en bf16 sobre 250 documentos de libros de dominio publico de Project Gutenberg, fragmentados en 2.278 chunks. El adaptador se fusiona en los pesos base, por lo que el checkpoint publicado es bit a bit equivalente a la suma del modelo base y el adaptador publicado en `trojan0x/smallprint-1.5b`.

La innovacion tecnica esta en el protocolo de datos: las compresiones de entrenamiento se filtraron segun la capacidad de un lector ancla congelado (Mistral-Small-24B-Instruct-2501) para responder preguntas fundamentadas, lo que alinea la salida del compresor con la retencion de informacion factual. El prompt de sistema exige preservar nombres, numeros, fechas, cantidades y relaciones causales, y prohibe anadir informacion. No se documentan fases de RLHF o DPO especificas en la informacion disponible.

## Capacidades

- Compresion de documentos agnostica a la pregunta: recibe un documento y un ratio objetivo de compresion, y devuelve una version mas corta.
- Preservacion de entidades factuales: nombres, numeros, fechas, cantidades y relaciones causales.
- Generacion de texto y summarization como tarea de pipeline declarada.
- Seguimiento de instrucciones via plantilla de chat (system + user) heredada de Qwen2.5-Instruct.
- Control aproximado del ratio de compresion mediante instruccion en el prompt.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Compresion previa en pipelines RAG: reducir los chunks recuperados antes de pasarlos al modelo generador, con un ratio objetivo de 3x-5x, para disminuir coste de tokens y latencia manteniendo la respondibilidad.
- Procesado de contextos largos en produccion: condensar documentos de hasta 16.384 tokens antes de alimentar un lector mayor, aprovechando que la utilidad para QA se preserva por construccion.
- Resumen orientado a recuperacion de informacion: generar versiones cortas de articulos o informes donde un sistema posterior debe localizar hechos concretos, en lugar de resumenes abstractivos genericos.
- Preprocesado de corpus documentales: aplicar compresion en lote a bibliotecas de texto en ingles para reducir almacenamiento y coste de indexacion.
- Evaluacion de pipelines de compresion: usar el checkpoint como baseline reproducible frente a LLMLingua-2 o truncacion en experimentos academicos, dado que el paper reporta comparativas celda a celda.
- Prototipado en hardware de consumo: desplegar un compresor de documentos en una unica GPU consumer gracias al tamano de 1.5B y licencia Apache-2.0, sin dependencias de PEFT.
- Filtrado de ruido en ingestion de datos: eliminar redundancia de documentos antes de entrenar o indexar, con la advertencia de que el ratio real varia entre 2x y 7x.

## Benchmarks y rendimiento

Precision retenida (F1) frente al mismo lector sobre el documento completo; 50 documentos por benchmark.

| Benchmark | Lector | smallprint | LLMLingua-2 | Truncation |
|---|---|---|---|---|
| LongBench (mezcla QASPER+HotpotQA) | Qwen2.5-1.5B | 0,605 @ 5,7x | 0,554 @ 4,8x | 0,334 @ 5,0x |
| LongBench (mezcla QASPER+HotpotQA) | Gemma-2-2B | 0,505 @ 5,7x | 0,463 @ 4,8x | 0,279 @ 5,0x |
| NarrativeQA (10x solicitado) | Qwen2.5-1.5B | 0,697 @ 7,1x | 0,490 @ 10,3x | 0,545 @ 10,0x |
| MuSiQue (2x solicitado) | Qwen2.5-1.5B | 0,525 @ 2,1x | 1,064 @ 1,9x | 0,638 @ 2,0x |

En MuSiQue a 2x-3x, LLMLingua-2 retiene mas que smallprint, y la truncacion es competitiva en algunas celdas a 2x; el paper reporta explicitamente estas victorias de los baselines.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,1 GB de pesos mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100 son suficientes y sobradas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna de 8 GB o mas; con cuantizacion adicional cabria en GPUs de 4-6 GB, aunque no se documentan cuantizaciones publicadas.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `generate`), y previsiblemente vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF; solo transformers esta documentado en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smallprint-1.5b-merged | 1,54B | 16.384 (uso documentado) | Compresion agnostica a la pregunta | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 (heredado) | LLM generalista | Apache-2.0 | Hugging Face |
| LLMLingua-2 | no aplica (metodo) | no aplica | Compresion de prompts | MIT (segun su repo) | Libreria |
| Truncacion | no aplica | no aplica | Baseline trivial | no aplica | no aplica |

Frente a LLMLingua-2, smallprint gana en LongBench y NarrativeQA a ratios altos, pero pierde en MuSiQue a 2x-3x. Frente a la truncacion, gana de forma clara en LongBench y NarrativeQA, con resultados mixtos a ratios bajos.

## Limitaciones y advertencias

- El ratio de compresion logrado es dependiente del contenido: el modelo alcanza una banda de aproximadamente 2x a 7x, no el ratio exacto solicitado; es la limitacion principal reportada en el paper.
- Existe un reentrenamiento con ratio ajustado (run2) publicado como LoRA separado, no fusionado en este checkpoint.
- Entrenado y evaluado unicamente en ingles; el rendimiento en otros idiomas no esta documentado.
- Entrenado sobre libros de dominio publico de Project Gutenberg, lo que puede introducir sesgos de dominio y estilo literario poco representativos de textos tecnicos o conversacionales.
- Riesgo de alucinacion: el prompt prohibe anadir informacion, pero no hay garantia formal; conviene validar la fidelidad en produccion.
- El modelo esta optimizado para preservar respondibilidad por un lector concreto (Mistral-Small-24B-Instruct-2501); la utilidad con otros lectores puede diferir.
- Uso comercial permitido por Apache-2.0, sin restricciones adicionales documentadas.
- Con 0 descargas y 1 like en el momento de la ficha, la validacion externa es practicamente nula; tratarlo como modelo de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trojan0x/smallprint-1.5b-merged
- Adaptador LoRA original: https://huggingface.co/trojan0x/smallprint-1.5b
- Reentrenamiento run2 (LoRA): https://huggingface.co/trojan0x/smallprint-1.5b/tree/main/run2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper ACL-format: referenciado en el repositorio fuente del autor; URL directa no disponible en la informacion proporcionada.
