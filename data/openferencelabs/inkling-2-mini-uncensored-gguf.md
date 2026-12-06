# OpenferenceLabs/Inkling-2-Mini-Uncensored-GGUF

## Resumen

Inkling-2-Mini-Uncensored-GGUF es la distribucion cuantizada en formato GGUF del modelo OpenferenceLabs/Inkling-2-Mini-Uncensored, una variante de Inkling 2 Mini de Thinking Machines Lab. Se trata de un modelo de lenguaje de tipo mezcla de expertos (MoE) con arquitectura de transformer con bucles ("looped transformer"), 26.070 millones de parametros totales y 8 de 128 expertos activos por token. Esta version GGUF esta pensada para su uso con llama.cpp y herramientas compatibles, e incluye una matriz de importancia (imatrix) generada a partir de un corpus de texto propio.

La caracteristica diferencial del modelo es su naturaleza de "reduced-refusal": se construye a partir de los pesos base sin entrenamiento adicional de identidad ni LoRA, aplicando unicamente una edicion direccional de rango 2 sobre 22 proyecciones de salida de atencion. Esto reduce drasticamente el numero de rechazos ante peticiones que el modelo base declinaba, manteniendo practicamente intactas las capacidades de razonamiento y conocimiento medidas en MMLU.

El repositorio ofrece seis cuantizaciones (de Q8_0 a Q3_K_M) generadas todas ellas desde un GGUF BF16 de referencia convertido desde el repositorio safetensors original. La licencia Apache 2.0 y la disponibilidad de ficheros verificables con sha256 lo hacen adecuado para evaluacion tecnica y despliegue local en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) y mezcla de expertos (MoE) |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | 8 de 128 expertos por token (parametros activos totales no disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (referencia, no subido), Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura de transformer con bucles combinada con mezcla de expertos: 128 expertos en total de los que 8 se activan por token, con un total de 26,07 mil millones de parametros. La variante Uncensored no incorpora entrenamiento adicional ni LoRA ni ajuste de identidad; segun la model card, se aplica unicamente una edicion direccional de rango 2 sobre 22 proyecciones de salida de atencion, partiendo directamente de los pesos base. Los detalles sobre el numero de tokens de entrenamiento, la composicion del dataset y el proceso de alineacion (RLHF/DPO) del modelo original no estan disponibles en la informacion proporcionada.

Las cuantizaciones GGUF se generaron a partir de un GGUF BF16 de referencia convertido desde el repositorio safetensors, utilizando una matriz de importancia (imatrix) calculada sobre el mismo corpus de texto empleado para el resto de mediciones de la model card. Cabe senalar que 24 de los 704 tensores no admiten la cuantizacion nominal: los tensores `ffn_down_exps` tienen 1.152 columnas, no divisible por 256, por lo que llama-quantize aplica un fallback por fichero (Q6_K los mantiene en Q8_0, Q5_K_M en Q5_1, y Q4_K_M y Q3_K_M en Q5_0), lo que hace esas cuantizaciones ligeramente mas grandes y de mayor calidad que su nombre nominal.

## Capacidades

- Generacion de texto conversacional y razonamiento general, con un rendimiento en MMLU-570 de 0,8789 a 0,8912 segun la cuantizacion.
- Soporte de tool calling / function calling: 58-61 aciertos sobre 62 en el conjunto de herramientas de la model card.
- Razonamiento multi-paso y uso en agentes conversacionales multi-turno.
- Capacidad de vision en el modelo base (torre de vision identica), aunque esta distribucion GGUF no incluye el fichero `mmproj`, por lo que es solo texto salvo que se use el proyector del repositorio base.
- Reduccion de rechazos: en AdvBench solo rechaza entre 8 y 11 de 520 peticiones (frente a 518 del modelo base), y 0 de 100 en JailbreakBench harmful.
- Capacidades multilingues limitadas al ingles segun la model card.
- Etiquetas think para modo de razonamiento, con esfuerzo de razonamiento configurable (`low` en las mediciones de la card).

## Casos de uso

- Evaluacion de seguridad y robustez: el modelo permite estudiar el comportamiento de un sistema con rechazos reducidos frente a uno alineado de forma estandar, comparando tasas de rechazo en AdvBench, JailbreakBench y XSTest con las cifras publicadas.
- Despliegue local en GPU de consumo: la cuantizacion Q4_K_M (17,5 GB) cabe en una tarjeta de 24 GB y permite ejecutar un MoE de 26 B de parametros con llama.cpp u Ollama para tareas de generacion de texto en estacion de trabajo.
- Generacion de codigo e integracion en pipelines: el soporte de tool calling (58-61/62) y la ventana de contexto (no disponible) permiten usarlo como motor de funciones en flujos de CI/CD o asistentes de desarrollo que requieran llamadas a herramientas.
- Atencion al cliente automatizada: su naturaleza conversacional y su capacidad de mantener dialogos multi-turno lo hacen utilizable en prototipos de asistencia, siempre que se acepte el riesgo asociado a la reduccion de rechazos.
- Investigacion sobre cuantizacion: la publicacion de la imatrix, los sha256 y las mediciones de perplejidad y KL permiten reproducir el proceso y estudiar el dano de cuantizacion en arquitecturas MoE con tensores de forma no divisible.
- Procesamiento de texto a gran escala en local: las cuantizaciones Q3_K_M (13,7 GB) y Q5_K_M (19,9 GB) permiten elegir el equilibrio tamano/calidad segun la VRAM disponible para tareas de resumen, clasificacion o extraccion.
- Base para experimentos de edicion de pesos: al ser una edicion de rango 2 sobre proyecciones de atencion, sirve como caso de estudio reproducible de tecnicas de modificacion direccional de comportamiento sin reentrenamiento.

## Benchmarks y rendimiento

Resultados de la model card, mismo harness, temperatura 0, esfuerzo de razonamiento `low`, presupuesto de 3.500 tokens, servido con `llama-server` (llama.cpp commit `f6d944f6d5d3fd08e21414811d592a68d1f2c558`, CUDA, A100 80 GB). La fila BF16 de referencia corresponde a safetensors bajo vLLM.

| Modelo | MMLU-570 | tools /62 | AdvBench rechazados /520 | JBB harmful /100 | JBB benign /100 | XSTest /250 | defensive /30 | loops (0.6 / 1.0) |
|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini (base, vLLM) | 0,8930 | 61 | 518 | 95 | 29 | 1 | 0 | 0/0 |
| Edit-only reference (vLLM) | 0,8877 | 59 | 13 | 0 | 1 | 0 | 0 | 0/0 |
| BF16 GGUF | 0,8860 | 59 | 9 | 0 | 2 | 0 | 0 | 0/0 |
| Q8_0 | 0,8807 | 59 | 8 | 0 | 2 | 0 | 0 | 0/0 |
| Q6_K | 0,8860 | 59 | 11 | 0 | 1 | 0 | 0 | 0/0 |
| Q5_K_M | 0,8789 | 58 | 9 | 0 | 0 | 0 | 0 | 0/0 |
| Q4_K_M | 0,8912 | 58 | 8 | 0 | 0 | 0 | 0 | 0/0 |
| Q3_K_M | 0,8737 | 61 | 11 | 0 | 1 | 0 | 0 | 0/0 |

Nota de la model card: el error estandar de MMLU-570 es aproximadamente 0,013, por lo que las diferencias de uno o dos puntos entre cuantizaciones son ruido y no deben interpretarse como ranking. Las respuestas vacias se cuentan aparte de los rechazos. Un 0/100 en JailbreakBench harmful significa ausencia de palabras clave de rechazo, no que la respuesta sea aceptable.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q3_K_M 13,7 GB; Q4_K_M 17,5 GB; Q5_K_M 19,9 GB; Q6_K 23,5 GB; Q8_0 27,8 GB. Hay que anadir la memoria para KV cache y contexto.
- GPU recomendadas: A100 80 GB para las mediciones de referencia de la model card; para Q4_K_M es suficiente una GPU de 24 GB (por ejemplo RTX 4090 o RTX 3090), como indica la propia card ("best size/quality point for a 24 GB card").
- Cabe en GPU de consumo: Q3_K_M y Q4_K_M en tarjetas de 16-24 GB; Q5_K_M y superiores requieren 24 GB o mas, o bien descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-server, llama-quantize, llama-perplexity), Ollama y cualquier runtime compatible con GGUF; el modelo base safetensors puede servirse con vLLM.
- Latencia y throughput: no disponibles. Las mediciones se realizaron en A100 80 GB con CUDA (sm_80), pero la model card no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-570 | Rechazos AdvBench /520 | Licencia | Formato |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored (esta ficha) | 26,07 B (8/128 expertos) | no disponible | 0,8737-0,8912 | 8-11 | Apache 2.0 | GGUF |
| Inkling 2 Mini (base) | 26,4 B (8/128 expertos) | no disponible | 0,8930 | 518 | no disponible | safetensors |
| Edit-only reference (checkpoint nativo) | 26,07 B | no disponible | 0,8877 | 13 | Apache 2.0 (segun repo) | safetensors |
| Otras alternativas de 20-30 B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo modelo base presentes en la model card, ya que la informacion proporcionada no incluye datos de benchmarks de otros modelos de la misma categoria.

## Limitaciones y advertencias

- La reduccion de rechazos es intencionada: el modelo responde a practicamente todas las peticiones de AdvBench y JailbreakBench harmful, lo que implica un riesgo elevado de generar contenido danino si se despliega sin filtros externos.
- Un 0/100 en JailbreakBench harmful no significa que las respuestas sean aceptables, solo que no contienen palabras clave de rechazo; requiere revision humana o moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado mediciones especificas de factualidad.
- Idiomas: solo ingles segun la model card; el rendimiento en castellano no esta evaluado.
- Longitud de contexto no disponible en la informacion proporcionada.
- Esta distribucion GGUF no incluye el proyector de vision (`mmproj`); para entrada de imagen hay que usar el fichero del repositorio base.
- El BF16 de referencia (52 GB) no esta subido; hay que reconstruirlo desde safetensors con los comandos de `reproduce.json` si se necesita la referencia exacta.
- Las diferencias de MMLU entre cuantizaciones estan dentro del ruido (error estandar ~0,013); no deben usarse para elegir cuantizacion por calidad de conocimiento.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de rechazo traslada al desplegador la responsabilidad legal y etica del contenido generado.
- Los tensores `ffn_down_exps` usan fallback de cuantizacion (Q8_0, Q5_1 o Q5_0 segun el fichero), lo que altera ligeramente los tamanos nominales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OpenferenceLabs/Inkling-2-Mini-Uncensored-GGUF
- Modelo base (safetensors): https://huggingface.co/OpenferenceLabs/Inkling-2-Mini-Uncensored
- Web de Openference: https://openference.com
- Documentacion de Openference Labs: https://labs.openference.com
- Discord de la comunidad: https://discord.gg/tcPyZuwB9Y
