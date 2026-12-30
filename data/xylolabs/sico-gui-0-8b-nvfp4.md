# Xylolabs/Sico-GUI-0.8B-NVFP4

## Resumen

Sico-GUI-0.8B-NVFP4 es una cuantizacion en NVFP4 del modelo multimodal microsoft/Sico-GUI-0.8B, publicada por Xylolabs el 8 de diciembre de 2026 y actualizada el 28 de diciembre de 2026. El modelo base es un transformer de 0,8 mil millones de parametros orientado a tareas de tipo image-text-to-text (pipeline `image-text-to-text`), con arquitectura declarada como `qwen3_5` y una ventana de contexto maxima servida de 32.768 tokens segun el comando de ejemplo de vLLM de la model card. La version cuantizada ocupa 1,0 GB en disco, frente a los pesos BF16 del original.

El objetivo de esta ficha es ofrecer una alternativa ligera y de baja huella de memoria para aplicaciones de comprension de imagenes y GUI (interfaces graficas, capturas de pantalla, elementos visuales de escritorio o movil). La cuantizacion NVFP4 (formato de 4 bits con grupos de 16 elementos en FP4 E2M1, generado con ModelOpt y GPTQ/OBS) reduce drasticamente el peso de los pesos lineales del linguaje mientras mantiene la vision y el proyector en BF16, lo que permite ejecutar el modelo en GPU de 8 GB o incluso en hardware tipo DGX Spark.

Es relevante porque demuestra que los modelos GUI multimodales pueden servirse en vLLM 0.35.0 con pesos de 1,0 GB y un cache de 0,4 GB para 32K de contexto, con una divergencia media respecto a BF16 de 0,08357 en KL y un 85,68% de acuerdo top-1 en los conjuntos de evaluacion publicados. El repo tiene 698 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (`qwen3_5`), vision encoder y proyector en BF16; capas lineales del lenguaje cuantizadas en NVFP4 |
| Parametros totales | 0,8B (segun el nombre del modelo; el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de `vllm serve`) |
| Tipos de cuantizacion | NVFP4 (`ModelOpt`, grupos de 16, FP4 E2M1), generada con OBS/GPTQ; 8 bits declarados en tags |
| Idiomas soportados | No disponible |
| Licencia | MIT (la model card del modelo base de Microsoft la declara); se aplica tambien la licencia del modelo base Qwen |
| Formato de pesos | safetensors (`model.safetensors`), cuantizacion servida con `--quantization modelopt_fp4` |

## Arquitectura y entrenamiento

El modelo base es microsoft/Sico-GUI-0.8B, un transformer multimodal con arquitectura declarada `qwen3_5` que procesa image-text-to-text. Consta de un encoder de vision, un proyector multimodal y un stack de capas transformer de lenguaje. Esta version conserva el encoder de vision y el proyector en BF16 y cuantiza a NVFP4 unicamente los pesos lineales del lenguaje, mediante cuantizacion post-entrenamiento con observacion de pesos y GPTQ (OBS/GPTQ). El formato NVFP4 usa 4 bits por peso con bloques de 16 elementos en formato FP4 E2M1, lo que reduce el tamano del fichero a 0,99 GB (1,0 GB en el repo).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la model card proporcionada; estos datos no estan disponibles. La cuantizacion se evaluo con 80 ventanas de WikiText-2, 39 de chat y 40 de validacion de 512 tokens, usando las escalas de peso que aplica vLLM. El 22 de diciembre de 2026 se reemplazo `model.safetensors` para que las capas que vLLM fusiona compartan una unica escala y el fichero sin escalas de activacion.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline es `image-text-to-text`, por lo que el modelo puede describir imagenes, responder preguntas sobre ellas y procesar capturas de pantalla u otras entradas visuales.
- Comprension de GUI: la nomenclatura Sico-GUI y el pipeline apuntan a tareas de interpretacion de interfaces graficas (identificar botones, campos, menus, estado de ventanas).
- Razonamiento multi-paso y conversaciones: la model card declara ventanas de chat evaluadas (39) y un modo thinking desactivable (los benchmarks se reportan con "thinking off").
- Soporte de agentes y tool calling: el uso previsto incluye servir el modelo en vLLM y consumirlo desde agentes (la model card incluye un prompt listo para agentes de codigo); el soporte concreto de function calling no se detalla.
- Generacion de codigo y matematicas: el modelo base es `qwen3_5`, pero los benchmarks de la model card solo reportan 60 preguntas cortas sobre hechos y aritmetica, no codigo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de escritorio y GUI: dado un screenshot, el modelo identifica elementos de la interfaz (botones, campos de texto, menus) y genera la accion siguiente en un flujo de agente. Los 32K de contexto permiten mantener en memoria el historial de capturas y acciones de una sesion larga.
- Asistentes de soporte con capturas: el usuario envia una captura de pantalla de un error y el modelo explica el estado de la interfaz y sugiere pasos, integrado en un chatbot multi-turno.
- Generacion de descripciones de UI para accesibilidad: convertir capturas o maquetas en texto alternativo descriptivo para lectores de pantalla o para documentacion de producto.
- Extraccion de datos de formularios e interfaces: a partir de una imagen de pantalla o formulario, transcribir campos y valores a JSON para pipelines de ingest a de datos.
- Clasificacion y enrutado de tickets visuales: etiquetar capturas de incidencias por tipo (error de red, fallo de login, pantalla en blanco) para dirigirlas a la cola correcta, aprovechando el bajo coste computacional de 1,0 GB de pesos.
- Servicio local en hardware modesto: desplegar en una GPU de 8 GB o en un DGX Spark para demos, prototipos o procesamiento offline de capturas, ya que el modelo cabe con 0,4 GB de cache para 32K de contexto.
- Evaluacion rapida de prototipos de agentes de GUI: usar el modelo como baseline cuantizado en vLLM para comparar latencia y precision frente a la version BF16 antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Datos de fidelidad numérica frente a BF16, con las escalas de peso que aplica vLLM (512 tokens por ventana):

| Metrica | Xylolabs NVFP4 (W4A16) |
|---|---:|
| Tamano | 0,99 GB |
| WikiText-2 KL | 0,06266 |
| Chat KL | 0,09438 |
| Held-out KL | 0,09366 |
| Mean KL | 0,08357 |
| Top-1 agreement | 85,68% |

Perplejidad servida en vLLM:

| Configuracion | Redondeo | WikiText-2 | Held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 32,29 | 42,48 |
| BF16, NVIDIA H200 | - | 31,70 | 40,53 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 32,28 | 42,46 |
| BF16, NVIDIA DGX Spark | - | 31,66 | 40,53 |

Con activaciones de 4 bits ademas de pesos, la perplejidad en DGX Spark empeora a 34,8 y 49,3, frente a 32,3 y 42,5.

Prueba de preguntas cortas: de 60 preguntas sobre hechos y aritmetica (decodificacion greedy, thinking desactivado, en DGX Spark), esta version acierta 45 y BF16 acierta 41.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks visuales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 1,0 GB; el cache KV para 32K de contexto consume 0,4 GB. Sumando los buffers de vLLM, la model card recomienda planificar una GPU de 8 GB.
- GPU recomendadas: NVIDIA H200 (referencia de evaluacion) y NVIDIA DGX Spark; tambien cabe en tarjetas de 8 GB al ser un modelo de 0,8B cuantizado.
- Cabe en GPU de consumo: si, en GPUs de 8 GB o superiores; la model card no detalla modelos concretos de consumo.
- Despliegue: `vllm serve Xylolabs/Sico-GUI-0.8B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768` (probado en vLLM 0.35.0). Soporte en llama.cpp, Ollama o TGI no esta documentado en la informacion disponible.
- Latencia y throughput: no disponibles; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-0.8B-NVFP4 | 0,8B | 32.768 tokens | MIT | safetensors NVFP4 | Hugging Face, 698 descargas |
| microsoft/Sico-GUI-0.8B | 0,8B | no disponible en la info proporcinada | MIT (model card upstream) | safetensors BF16 | Hugging Face (modelo base) |
| Alternativas de 0,8B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada; la unica comparacion objetiva disponible es la fidelidad numerica frente a la version BF16 del propio modelo base, que se refleja en la tabla de perplejidades de la seccion de benchmarks.

## Limitaciones y advertencias

- El modelo base de 0,8B tiene capacidad limitada de razonamiento; los benchmarks solo cubren 60 preguntas de hechos y aritmetica, por lo que no hay evidencia de su rendimiento en tareas complejas.
- La cuantizacion introduce una divergencia no nula: KL media de 0,08357 y acuerdo top-1 del 85,68% frente a BF16, con empeoramiento claro si ademas se usa activacion de 4 bits (perplejidad 34,8/49,3 frente a 32,3/42,5).
- La ventana maxima servida documentada es de 32.768 tokens; mas alla no hay datos de calidad.
- Los idiomas soportados no se documentan; no hay garantia de calidad en castellano ni en otros idiomas no listados.
- El fichero `model.safetensors` se reemplazo el 22 de diciembre de 2026; las descargas anteriores a esa fecha tienen escalas incompatible con la configuracion de vLLM actual.
- La licencia MIT se hereda del modelo base de Microsoft, pero la model card indica que se aplica tambien la licencia del modelo base Qwen; conviene revisar ambos antes de uso comercial.
- No se documentan datos de sesgos, alucinacion, ni evaluaciones especificas de seguridad.
- El soporte de tool calling, agentes y thinking mode se menciona indirectamente o en benchmarks, pero no hay documentacion detallada de su funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B (revision fijada: 38c4a817a311d8c823b45d3f3ef94050acdae9bd)
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio literales del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-NVFP4/blob/main/accuracy-by-size.csv
