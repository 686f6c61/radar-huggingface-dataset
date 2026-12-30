# vostraga/halogen-qwen4-35b-a3b-ht5-rufix

## Resumen

`vostraga/halogen-qwen4-35b-a3b-ht5-rufix` es una modificacion no oficial del modelo cuantizado `peonist-ai/halogen-qwen4-35b-a3b-ht5`, a su vez derivado de Qwen4-35B-A3B (MoE de 35.000 millones de parametros con 3.000 millones activos, segun la nomenclatura A3B). Su proposito concreto es corregir un defecto reproducible: el modelo original intercala caracteres chinos en respuestas redactadas en ruso.

La modificacion se limita a reemplazar una unica capa, `lm_head`, fusionando en ella el delta de la LoRA `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` sobre las 66.518 de 248.320 filas de tokens que contienen caracteres chinos, y recompresionandola al mismo formato de 5 bits. El resto de los pesos es identico byte a byte al fichero publicado.

Es relevante porque demuestra un flujo de parcheado quirurgico de un checkpoint cuantizado en formato propietario (`.hgn`), sin reentrenamiento completo: segun las mediciones del autor, las respuestas en ruso con caracteres chinos bajan de 17 de 24 a 3 de 24, manteniendo las tareas verificables en 62 de 63. El alcance es muy restringido: solo se ejecuta en el servidor halogen sobre AMD Strix Halo (gfx1151).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en Qwen4-35B-A3B |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits (formato HT5 / `.hgn`, `lm_head` recompresionado a 5 bits) |
| Idiomas soportados | ru, en |
| Licencia | Apache-2.0 |
| Formato de pesos | `.hgn` (formato halogen, fichero `qwen4-35b-a3b-ht5.hgn`), tamano de repo 23,4 GB |

## Arquitectura y entrenamiento

Arquitectura transformer con mezcla de expertos (MoE) heredada de Qwen4-35B-A3B: 35.000 millones de parametros totales y 3.000 millones activos por token. El repositorio no documenta la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo base Qwen4-35B-A3B y no se reproducen en la model card proporcionada.

La innovacion tecnica de esta variante es el parcheado de la cabeza de salida. Se parte del checkpoint de 5 bits publicado, se identifica la representacion de la capa `lm_head` en el formato `.hgn` (documentado en `HT5.md` de `Sarpar12/bf16-to-hgn`), se fusiona el delta de una LoRA multilingue unicamente en las 66.518 filas que contienen caracteres chinos (fusionarlo en todas las filas provocaba errores ortograficos en nombres dentro de llamadas a herramientas) y se vuelve a comprimir la capa a 5 bits. El error relativo de la nueva capa frente a su peso de origen es del 4,03 %, frente al 4,20 % de la capa publicada. La comparacion mediante `halogen-encode compare` confirma que solo esos dos registros del fichero cambian. No hay reentrenamiento adicional.

## Capacidades

- Generacion de texto en ruso e ingles; redaccion de respuestas largas en ruso con menor probabilidad de intercalar caracteres chinos.
- Tareas verificables de aritmetica, generacion de codigo, consulta de hechos y llamadas a herramientas, mantenidas segun las mediciones del autor.
- Tool calling / function calling con nombres correctos en llamadas a herramientas (0 nombres mal escritos en 600 llamadas).
- Preguntas sobre imagenes (tablas, recibos, formas, graficos, carteles): la model card reporta 21 de 21 correctas con el mismo esquema de ejecucion, lo que implica capacidad multimodal en el modelo base, aunque no se detalla la arquitectura de vision.
- Capacidad de escribir chino cuando se le pide de forma explicita (copia un cartel chino de una imagen 3 de 3 veces).
- Decodificacion especulativa mediante drafter MTP (`HALOGEN_DRAFTER=mtp`), usada en las mediciones y no verificada con el drafter de bloques por defecto.
- Sin informacion sobre modo de razonamiento explicito, audio o soporte de agentes multi-paso mas alla de las llamadas a herramientas.

## Casos de uso

- Atencion al cliente en ruso: el modelo puede mantener respuestas en ruso sin deriva a caracteres CJK, que degradean la percepcion de calidad en produccion; apto para entornos donde la salida se publica sin revision humana.
- Copia de texto en chino a partir de imagenes: cuando el idioma objetivo es chino, el modelo sigue transcribiendo caracteres correctamente, por lo que sirve para digitalizacion de carteles y carteles de tienda.
- Extraccion estructurada de recibos y tablas en ruso: la model card reporta 21 de 21 aciertos en preguntas sobre imagenes, lo que permite plantearlo para captura documental con preguntas en ruso.
- Integracion de agente con herramientas: con 0 nombres mal escritos en 600 llamadas, es adecuado para flujos de function calling donde un nombre de parametro corrupto rompe la ejecucion.
- Ejecucion local en estaciones de trabajo AMD Strix Halo: unifica inferencia y servidor en un solo equipo, con el formato `.hgn` movido en memoria de la iGPU gfx1151.
- Evaluacion de parcheado quirurgico de cuantizaciones: el repositorio sirve como referencia reproducible para corregir sesgos de salida sin reentrenar ni cuantizar de nuevo el modelo completo.

## Benchmarks y rendimiento

El autor publica una comparativa propia con halogen 0.26.0 y `HALOGEN_DRAFTER=mtp`, ejecutando cada prompt una vez (las preguntas sobre imagenes en dos maquinas con ajustes identicos y el resto en una sola):

| Metrica | 5-bit publicado | Esta version |
|---|---|---|
| Respuestas en ruso con caracteres chinos | 17 de 24 | 3 de 24 |
| Caracteres chinos totales | 80 | 8 |
| Tareas verificables (aritmetica, codigo, consulta de hechos, llamadas a herramientas) | 62 de 63 | 62 de 63 |
| Nombres mal escritos en 600 llamadas a herramientas | 0 | 0 |
| Preguntas sobre imagenes (tabla, recibo, formas, grafico, carteles) | 21 de 21 | 21 de 21 |
| Descripciones libres de imagen en ruso con caracteres chinos | 4 de 6 | 0 de 6 |
| Copia literal de un cartel chino | no disponible | 3 de 3 |

No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks publicos en la informacion disponible.

## Requisitos de hardware

- Inferencia restringida a AMD Strix Halo con gfx1151; la model card indica explicitamente `inference: false` a efectos genericos y que el fichero no carga en transformers, vLLM, llama.cpp, Ollama ni LM Studio.
- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 23,4 GB y el fichero `qwen4-35b-a3b-ht5.hgn` se ejecuta en la memoria unificada de la iGPU de Strix Halo.
- GPU recomendadas: AMD Strix Halo (gfx1151) con el servidor `peonist-ai/halogen-flash-server`. No hay soporte documentado para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: solo en la categoria de soluciones con memoria unificada tipo Strix Halo; no se documenta ejecucion en RTX de 24 GB.
- Despliegue: servidor halogen, con `HALOGEN_DRAFTER=mtp` para reproducir las mediciones. Requiere superponer el fichero sobre la descarga de `peonist-ai/halogen-qwen4-35b-a3b-ht5`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento comparado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `peonist-ai/halogen-qwen4-35b-a3b-ht5` | 35B MoE (3B activos) | no disponible | 17/24 respuestas rusas con caracteres chinos; 62/63 tareas verificables | Apache-2.0 | Hugging Face, formato `.hgn` |
| `vostraga/halogen-qwen4-35b-a3b-ht5-rufix` (esta version) | 35B MoE (3B activos) | no disponible | 3/24; 62/63 | Apache-2.0 | Hugging Face, formato `.hgn` |
| `Qwen/Qwen4-35B-A3B` | 35B MoE (3B activos) | no disponible | no disponible | Apache-2.0 | Hugging Face, pesos originales |
| `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` | LoRA sobre el modelo base | no disponible | no disponible | no disponible | Hugging Face |

La LoRA de LPFchan no es un modelo completo, sino el delta aplicado sobre `lm_head` en esta version. No se han encontrado en la informacion proporcionada alternativas con el mismo parche y el mismo formato.

## Limitaciones y advertencias

- El parche no elimina por completo el problema: en las 24 respuestas rusas medidas siguen apareciendo caracteres chinos en 3 casos (8 caracteres en total).
- No corrige el uso de palabras en ingles dentro de frases en ruso: segun la model card, hay 53 en el fichero publicado y 71 en esta version, es decir, el parche lo empeora ligeramente en esa dimension.
- Las mediciones son de una sola ejecucion por prompt (n=24 en respuestas rusas, n=6 en descripciones libres de imagen y n=600 en llamadas a herramientas), por lo que no permiten afirmar significacion estadistica.
- No se han probado idiomas distintos del ruso ni el drafter de bloques por defecto (solo `HALOGEN_DRAFTER=mtp`).
- Las conversaciones largas no se midieron, solo se probaron a mano y segun el autor se sostuvieron.
- Compatibilidad limitada: el fichero solo funciona con halogen sobre AMD Strix Halo; no hay soporte en transformers, vLLM, llama.cpp, Ollama ni LM Studio.
- Es una modificacion no oficial: no es una publicacion de Qwen, peonist-ai ni LPFchan. No se ofrece garantia de soporte.
- El uso de la LoRA de LPFchan implica su propia licencia, no detallada en la informacion disponible; la licencia declarada es Apache-2.0 por las partes de las que compone.
- Riesgo de alucinacion propio de un modelo de 35B con 3B parametros activos y de las tareas abiertas; no se documentan evaluaciones de sesgo.

## Enlaces

- Modelo: https://huggingface.co/vostraga/halogen-qwen4-35b-a3b-ht5-rufix
- Modelo base cuantizado: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht5
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Servidor halogen: https://github.com/peonist-ai/halogen-flash-server
- Descripcion del formato HT5: https://github.com/Sarpar12/bf16-to-hgn
