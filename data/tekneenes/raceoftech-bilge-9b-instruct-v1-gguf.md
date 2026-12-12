# tekneenes/RaceOfTech-Bilge-9B-Instruct-v1-GGUF

## Resumen

RaceOfTech-Bilge-9B-Instruct-v1-GGUF es la distribucion cuantizada en formato GGUF del modelo ajustado tekneenes/RaceOfTech-Bilge-9B-Instruct-v1, un modelo de 9.031.693.312 parametros derivado del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TUBITAK BILGEM (Turquia). El autor de esta release es el usuario de Hugging Face tekneenes, que publica una version comunitaria independiente, sin respaldo oficial de TUBITAK ni de BILGEM. El modelo esta orientado a generacion de texto instructiva, con enfasis en turco e ingles, y declara capacidades de codigo y matematicas.

La relevancia de esta ficha reside en que ofrece pesos GGUF listos para ejecutarse en llama.cpp, Ollama y LM Studio, con dos cuantizaciones concretas: Q4_K_M (5,15 GiB) y Q8_0 (8,94 GiB), lo que permite desplegar un modelo de 9B en hardware de consumo. La model card menciona que el modelo base sigue una arquitectura tipo Qwen3 (etiqueta qwen3) y emplea plantilla ChatML con token de fin de turno `<|im_end|>` (ID 1), un detalle operativo critico para la configuracion de inferencia.

El modelo se publica bajo la licencia Bilge Community 1.0, con restricciones de uso y redistribucion que remiten al texto oficial en bilge.gov.tr/license. No se han publicado datos sobre longitud de contexto, composicion del dataset de entrenamiento ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K); la unica evaluacion disponible es una suite comunitaria propia de 54 preguntas en cinco dominios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (segun etiqueta del autor; sin detalle oficial) |
| Parametros totales | 9.031.693.312 (9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (en este repo); BF16 en el modelo base |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Bilge Community 1.0 (bilge-community-1.0) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo deriva de BILGEM-AI/Bilge-9B-base y que se etiqueta como qwen3, lo que sugiere una arquitectura transformer decoder-only con los componentes habituales de la familia Qwen3. No obstante, la model card no detalla numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. El ajuste instructivo se describe como una etapa unica de SFT (single-stage SFT), sin mencion de RLHF ni DPO en esta release; existe ademas un adaptador LoRA con rango r=64 publicado por el mismo autor.

No se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion. La unica informacion operativa relevante es el uso de plantilla ChatML con token EOS `<|im_end|>` (ID 1), y la advertencia del autor de mantener `repeat_penalty = 1.0` para preservar la parada por EOS y la precision aritmetica y de codigo.

## Capacidades

- Generacion de texto instructiva en turco e ingles, con formato de conversacion ChatML.
- Razonamiento y respuesta a preguntas en cinco dominios segun la suite del autor: turco, codigo, matematicas, ingles y retencion de contexto.
- Generacion de codigo: la evaluacion comunitaria reporta 11/12 en la categoria de coding.
- Razonamiento matematico basico: 11/12 en la categoria de math de la suite comunitaria.
- Capacidad multilingue limitada a turco e ingles; no se declaran otros idiomas.
- Parada limpia de generacion mediante `<|im_end|>`: 53/54 respuestas con EOS limpio en la suite del autor.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Asistente conversacional en turco: el modelo puede gestionar dialogos multi-turno con plantilla ChatML y responder en turco con calidad declarada de 12/12 en la suite del autor; adecuado para prototipos de atencion al cliente en ese idioma.
- Generacion de codigo en local: con Q4_K_M (5,15 GiB) puede ejecutarse en un portatil con 8 GB de RAM/VRAM y asistir en tareas de autocompletado o explicacion de codigo, integrable en editores via llama.cpp u Ollama.
- Educacion y tutoria en matematicas basicas: la puntuacion de 11/12 en math de la suite comunitaria sugiere utilidad para resolver y explicar problemas aritmeticos sencillos en turco o ingles.
- Traduccion y adaptacion turco-ingles: al ser bilingue declarado, puede emplearse en tareas de traduccion informal o reescritura entre ambos idiomas, con limitaciones por falta de benchmarks formales.
- Despliegue en entornos con hardware modesto: la cuantizacion Q4_K_M permite ejecutar el modelo en GPUs de consumo de 8 GB o en CPU con llama.cpp, util para demos y pruebas de concepto sin infraestructura dedicada.
- Prototipado de chatbots con LM Studio u Ollama: los comandos documentados (`ollama run hf.co/...`) facilitan pruebas rapidas de instrucciones y prompts sin escribir codigo de inferencia.
- Investigacion comparativa de modelos turcos: sirve como referencia en evaluaciones comunitarias de modelos 9B en turco, junto a Tigin-9B, Mert-Bilge-9B y KTS-Bilge-9B.

## Benchmarks y rendimiento

La unica evaluacion disponible es la suite comunitaria de 54 preguntas en cinco dominios publicada por el autor, con `repeat_penalty=1.0`:

| Modelo | Overall | Clean EOS | TR | Coding | Math | ENG | Retention |
|---|---|---|---|---|---|---|---|
| AlperKTS/KTS-Bilge-9B-Sohbet (SFT + DPO) | 52/54 (96,3%) | 54/54 | 11/12 | 12/12 | 12/12 | 9/10 | 8/8 |
| tekneenes/RaceOfTech-Bilge-9B-Instruct-v1 (SFT) | 51/54 (94,4%) | 53/54 | 12/12 | 11/12 | 11/12 | 9/10 | 8/8 |
| OrkhonAI/Tigin-9B-Instruct | 49/54 (90,7%) | 54/54 | 11/12 | 11/12 | 11/12 | 8/10 | 8/8 |
| merterbak/Mert-Bilge-9B-Instruct-TR | 49/54 (90,7%) | 54/54 | 11/12 | 12/12 | 10/12 | 8/10 | 8/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores proceden de una suite propia del autor y no son directamente comparables con evaluaciones academicas.

## Requisitos de hardware

- VRAM/RAM estimada para Q4_K_M: 8 GB o mas (fichero de 5,15 GiB).
- VRAM/RAM estimada para Q8_0: 12-16 GB o mas (fichero de 8,94 GiB).
- Modelo BF16 completo: requiere aproximadamente 18 GB de VRAM (9B parametros a 2 bytes), aunque el autor no lo indica explicitamente.
- GPU de consumo: Q4_K_M cabe en GPUs de 8 GB (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070); Q8_0 requiere 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090).
- GPU de datacenter: A100, H100 o L40S para BF16 y para mayor throughput.
- Despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run hf.co/...`), LM Studio; no se documenta soporte de vLLM ni TGI para esta version GGUF.
- Parametros de inferencia recomendados por el autor: `repeat_penalty=1.0`, `temp=0.6`, `top_p=0.9`, stop `<|im_end|>`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall (suite 54) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tekneenes/RaceOfTech-Bilge-9B-Instruct-v1 | 9B | no disponible | 51/54 (94,4%) | Bilge Community 1.0 | GGUF, BF16, LoRA |
| AlperKTS/KTS-Bilge-9B-Sohbet | 9B | no disponible | 52/54 (96,3%) | no disponible | no disponible |
| OrkhonAI/Tigin-9B-Instruct | 9B | no disponible | 49/54 (90,7%) | no disponible | no disponible |
| merterbak/Mert-Bilge-9B-Instruct-TR | 9B | no disponible | 49/54 (90,7%) | no disponible | no disponible |

Los cuatro modelos comparten la base Bilge-9B y se evaluan con la misma suite comunitaria, por lo que la comparacion es homogenea en metodologia pero no en benchmarks academicos. No se dispone de datos de contexto, licencia ni formatos de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse principalmente en turco e ingles, puede presentar sesgos culturales y linguisticos de esos corpus.
- Riesgo de alucinacion: no evaluado formalmente; la suite del autor no mide veracidad factual.
- Limitaciones de contexto e idioma: solo se declaran turco e ingles; la longitud de contexto no esta disponible, lo que impide planificar usos con documentos largos.
- Restricciones de licencia: Bilge Community 1.0 puede imponer condiciones al uso comercial y a la redistribucion; es obligatorio revisar bilge.gov.tr/license antes de produccion.
- Falta de respaldo oficial: la model card indica explicitamente que no es una release oficial de TUBITAK ni de TUBITAK BILGEM, ni esta avalada por ellos.
- Configuracion delicada: usar `repeat_penalty` distinto de 1.0 degrada la parada por EOS y la precision aritmetica y de codigo, segun el autor.
- Ausencia de benchmarks academicos: no hay MMLU, HumanEval ni GSM8K, por lo que las afirmaciones de calidad se basan en una suite propia de 54 preguntas.
- Sin soporte documentado de tool calling ni agentes: no apto para pipelines que requieran function calling sin validacion previa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y mantenimiento inciertos.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1-GGUF
- Modelo base BF16: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1
- Adaptador LoRA: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1-LoRA
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge Community 1.0: https://bilge.gov.tr/license
