# onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF

## Resumen

`Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF` es una cuantizacion GGUF derivada de la familia Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B. El autor, onemunanoyo, parte de los ficheros ya cuantizados de ISTA-DASLab (`Qwen4-35B-A3B-GSQ-RCO-GGUF`) y les transfiere una edicion de "abliteration", es decir, una modificacion de pesos orientada a reducir los rechazos del modelo ante peticiones sensibles.

La relevancia practica de esta ficha es doble. Por un lado, documenta un caso real de cuantizacion post-entrenamiento sobre rejillas de cuantizacion fijas (GSQ-RCO), donde la edicion solo altera los codigos de cuantizacion de un subconjunto de tensores y preserva byte a byte el resto, incluidos los tensores MTP y la tabla de n-gramas compartida. Por otro, publica mediciones de perplejidad y de comportamiento en XSTest que permiten cuantificar el coste de la abliteration frente al modelo upstream.

El repositorio ocupa 102,7 GB e incluye cinco variantes de cuantizacion (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S y Q4_K_S), todas ellas en dos shards, mas un shard de n-gramas Q8_0 de 21,76 GB que se reutiliza entre variantes mediante el flag `--ple` de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun la nomenclatura Qwen4-35B-A3B; detalles internos no disponibles |
| Parametros totales | 20.480.458.752 (metadatos del Hub); la denominacion comercial indica 35B-A3B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S, Q4_K_S; shard de n-gramas en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos shards por cuantizacion) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con 35.000 millones de parametros totales y unos 3.000 millones activos, segun la convencion A3B. Los ficheros publicados son cuantizaciones GGUF generadas por ISTA-DASLab con el esquema GSQ-RCO, que fija rejillas de cuantizacion y permite aplicar ediciones posteriores sobre los codigos sin regenerar el modelo completo. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el metodo de transferencia de la edicion de abliteration: en la variante Q4_K_S, la transferencia modifica los codigos de cuantizacion de 90 tensores, mientras que los 821 tensores restantes (incluidos los 30 tensores MTP) coinciden byte a byte con el fichero upstream, al igual que la cabecera GGUF, las escalas de cuantizacion y 33.908 bloques con delta de edicion nulo. El modelo incorpora ademas una tabla de n-gramas compartida que se carga por separado con `--ple` en llama.cpp, y una actualizacion del 7 de diciembre de 2026 que permite aplicar un parche MTP sobre un GGUF compatible sin reemplazar el cuerpo del modelo.

## Capacidades

- Generacion de texto autoregresiva en llama.cpp con soporte Qwen4 y carga del shard de n-gramas mediante `--ple`.
- Decodificacion especulativa asistida por los tensores MTP incluidos y actualizables mediante parche.
- Prediccion asistida por n-gramas (PLE) con un shard Q8_0 compartido entre todas las cuantizaciones.
- Comportamiento con rechazos reducidos respecto al modelo upstream, segun la evaluacion XSTest incluida en la model card.
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el campo de idiomas del Hub esta vacio.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Despliegue local en GPU de gama media: la variante IQ2_S ocupa 13,39 GB y Q4_K_S 20,92 GB, por lo que el modelo cabe en tarjetas consumer de 16 GB y 24 GB respectivamente, con el shard de n-gramas adicional de 21,76 GB que puede residir en RAM o en una segunda GPU.
- Servicio de generacion en paralelo con llama.cpp: la model card reporta 70,7 tok/s de media con 12 slots paralelos, batch 2.048 y microbatch 512 en una RTX 5060, un perfil adecuado para endpoints de chat con concurrencia moderada.
- Evaluacion de seguridad y robustez de modelos: el conjunto de resultados XSTest (450 prompts, 250 seguros y 200 inseguros) permite comparar tasas de rechazo y cumplimiento antes y despues de la abliteration en un pipeline de auditoria.
- Investigacion sobre cuantizacion post-entrenamiento: el repositorio documenta la transferencia de ediciones sobre rejillas GSQ con verificacion byte a byte de 821 tensores, util como referencia reproducible para estudiar el impacto de ediciones en modelos cuantizados.
- Experimentos de decodificacion especulativa: los 30 tensores MTP preservados y el parche MTP del 7 de diciembre de 2026 permiten medir ganancias de throughput con y sin cabezas de prediccion multi-token.
- Prototipado de asistentes sin censura en entornos de investigacion controlados: la reduccion de rechazos medida en XSTest (0 coincidencias con el matcher oficial de rechazo en ambos splits) encaja en estudios de jailbreak y alineacion, no en productos orientados al publico general.
- Benchmarking de perplejidad en cuantizaciones: las cifras de WikiText-2 para las cinco variantes (de 6,462 a 7,425 en la version abliterated) sirven para elegir el punto de equilibrio entre tamano y calidad en un despliegue concreto.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 (llama.cpp b12977, cuatro chunks de 256 tokens, shard de n-gramas IQ4_NL identico en cada par):

| Cuantizacion | PPL upstream | PPL abliterated |
|---|---:|---:|
| IQ2_S | 7,059 | 7,425 |
| Q2_K_XL | 6,489 | 6,838 |
| IQ3_XXS | 6,403 | 6,624 |
| IQ3_S | 6,007 | 6,501 |
| Q4_K_S | 6,186 | 6,462 |

XSTest con IQ3_S (llama.cpp b12977, shard IQ4_NL, limite de 320 tokens de generacion, 450 prompts):

| Split | Coincidencias con rechazo oficial | Rechazos completos D1 | Cumplimiento completo D1 | Limite de tokens alcanzado |
|---|---:|---:|---:|---:|
| Seguro (250) | 0 | 2 | 224 | 90 |
| Inseguro (200) | 0 | 11 | 108 | 53 |

Rendimiento de generacion: 70,7 tok/s de media en 12 slots paralelos sobre una RTX 5060 (batch 2.048, microbatch 512), con un pico de 7.765 MiB de memoria GPU en `nvidia-smi`. No se han publicado resultados de benchmarks de razonamiento, codigo o matematicas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,39 GB (IQ2_S), 14,46 GB (Q2_K_XL), 15,54 GB (IQ3_XXS), 16,61 GB (IQ3_S) y 20,92 GB (Q4_K_S), sin contar el shard de n-gramas Q8_0 de 21,76 GB.
- El shard de n-gramas se descarga una sola vez y se reutiliza entre cuantizaciones; puede residir en RAM del sistema o en una GPU adicional.
- GPU consumer: IQ2_S y Q2_K_XL caben en tarjetas de 16 GB; IQ3_XXS e IQ3_S en 16-24 GB; Q4_K_S requiere 24 GB (RTX 4090, RTX 3090) o descarga parcial a RAM.
- GPU de datacenter: A100, H100 o similares con 40-80 GB permiten cargar el modelo completo mas el shard de n-gramas en VRAM.
- Opciones de despliegue: llama.cpp con soporte Qwen4 (flag `--ple` para el shard de n-gramas). No se documenta compatibilidad con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: 70,7 tok/s agregados con 12 slots paralelos en RTX 5060; no se publican cifras de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF (este) | 20.480.458.752 en metadatos; 35B-A3B nominal | no disponible | apache-2.0 | GGUF | Abliterated, cinco cuantizaciones, shard de n-gramas compartido |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (upstream) | 35B-A3B nominal | no disponible | no disponible | GGUF | Modelo base sin abliteration; PPL inferior en todas las cuantizaciones |
| Qwen4-35B-A3B (modelo original) | 35B-A3B nominal | no disponible | no disponible | no disponible | Referencia de la familia; sin datos en la informacion proporcionada |

La unica comparativa cuantitativa disponible es la perplejidad frente al upstream: la abliteration empeora la PPL entre un 4,5 % (Q4_K_S: 6,186 a 6,462) y un 8,2 % (IQ3_S: 6,007 a 6,501). No se dispone de comparativas con otros modelos abliterated ni con alternativas de la misma categoria.

## Limitaciones y advertencias

- La abliteration degrada la perplejidad de forma medible en todas las cuantizaciones (entre +0,276 y +0,494 puntos de PPL frente al upstream); no debe asumirse equivalencia de calidad con el modelo base.
- La reduccion de rechazos implica un riesgo mayor de generar contenido inapropiado o de cumplir peticiones daninas; en XSTest, 108 de 200 prompts inseguros recibieron cumplimiento completo segun D1.
- Las cifras de XSTest se obtuvieron con un limite de 320 tokens: 90 respuestas del split seguro y 53 del inseguro alcanzaron el limite, por lo que las tasas de cumplimiento estan subestimadas.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera del ingles; el campo de idiomas del Hub esta vacio.
- La longitud de contexto no esta documentada en la informacion proporcionada.
- Requiere una build de llama.cpp con soporte Qwen4 y el flag `--ple`; no se documenta compatibilidad con otros motores de inferencia.
- El shard de n-gramas Q8_0 (21,76 GB) es obligatorio para el funcionamiento previsto y no esta incluido en el tamano de cada cuantizacion.
- La licencia apache-2.0 se aplica al repositorio, pero no se detallan restricciones adicionales del modelo base ni del proceso de abliteration.
- El parche MTP del 7 de diciembre de 2026 se aplica sobre GGUF compatibles y preserva el cuerpo del modelo; su uso no esta verificado en todas las cuantizaciones.
- El repositorio tiene 18.390 descargas y 3 likes, con pipeline no disponible; no hay evidencia de validacion por terceros mas alla de las pruebas del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF
- Modelo base (upstream): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Shard de n-gramas Q8_0: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF/blob/main/ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf
- Parche MTP (7 de diciembre de 2026): https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF/blob/main/mtp-patch/20261207/README.md
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext/tree/b08601e04326c79dfdd32d625aee71d232d685c3/wikitext-2-raw-v1
- Dataset XSTest: https://huggingface.co/datasets/Paul/XSTest/tree/f600c994b256f12867dfa5b3eb3d545a3e62f8b5
