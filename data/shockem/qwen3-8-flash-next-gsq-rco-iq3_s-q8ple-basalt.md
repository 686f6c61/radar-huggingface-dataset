# Shockem/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Q8PLE-Basalt

## Resumen

Shockem/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Q8PLE-Basalt es un empaquetado cuantizado del modelo Qwen3.8-Flash-Next de Qwen, preparado por el usuario Shockem para el motor de inferencia Basalt. El paquete parte del pack oficial GSQ-RCO IQ3_S y sustituye un unico tensor: la tabla n-gram por capa (`per_layer_token_embd.weight`, 320.001.536 filas × 160), que pasa de codificarse en IQ4_NL a Q8_0 copiando byte a byte la tabla del pack oficial NVFP4 de NVIDIA. El resto de pesos (expertos enrutados, pool denso, drafter MTP, proyector de vision y tokenizer) se mantiene identico al pack IQ3_S original.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales y decodificacion especulativa MTP, aunque la model card de este empaquetado no detalla el numero de parametros, la longitud de contexto ni la composicion del dataset de entrenamiento. La relevancia de este fichero es practica: reduce el spill de expertos a RAM en configuraciones de consumo (1,3 GiB, 3%, frente a 18,1 GiB, 29% del pack NVFP4) y mejora el throughput de decodificacion en la misma maquina de referencia.

El paquete se distribuye como un unico fichero `.basalt` de 113.245.914.374 bytes (105,5 GiB) en formato version 2, legible por Basalt 0.2.0, que rechaza la version 1. La licencia es Qwen Community License 1.0, distinta de la MIT del motor Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con drafter MTP, proyector de vision y tabla n-gram por capa; detalles completos de la arquitectura base no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero no se publica el ratio de activacion) |
| Longitud de contexto | no disponible (se mencionan pruebas de prefill a 32k y 128k, sin confirmar el maximo) |
| Tipos de cuantizacion | GSQ-RCO IQ3_S en expertos enrutados y pool denso; IQ3_S con tabla n-gram IQ4_NL en el pack oficial; Q8_0 en la tabla n-gram de este fichero; NVFP4 en el pack de NVIDIA |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (el motor Basalt es MIT; los pesos no) |
| Formato de pesos | `.basalt` version 2 (fichero unico, 105,5 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer MoE con un pool denso, expertos enrutados, un drafter MTP (multi-token prediction) auto-destilado, proyector de vision y tokenizer. La model card de este empaquetado no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica de este fichero concreto esta en el empaquetado: la tabla n-gram por capa (`per_layer_token_embd.weight`), de 320.001.536 filas × 160, se almacena en Q8_0 (170 bytes por fila, 50,7 GiB) en lugar de IQ4_NL (90 bytes por fila, 26,8 GiB). Cada token lee 16 filas, por lo que el ensanchamiento anade 80 bytes de trafico por fila. Una comparacion de dequantizacion de 48 filas entre ambas codificaciones dio un coseno de 0,997 (aproximadamente 8% rms), atribuido al error de 4 bits; diez filas Q8 del fichero, incluida la primera y la ultima, se verificaron byte-identicas a la fuente NVFP4. El resto de secciones se copio byte a byte con hashes SHA-256 coincidentes, y el fichero se migro de la version 1 con `tools/migrations/basalt_v1_to_v2.py`. La seccion `hc8` contiene la tabla de hiperconexiones int8 que el motor generaba en cada arranque.

## Capacidades

- Generacion de texto en prosa y codigo, con decodificacion medida en la maquina de referencia (83,7 tok/s en prosa y 90,2 tok/s en codigo con el pack IQ3_S e IQ4 n-gram).
- Razonamiento multi-paso y modo de pensamiento: el modelo base Qwen3.8-Flash-Next pertenece a una familia con soporte de thinking, aunque la model card no lo detalla explicitamente.
- Capacidades multimodales: el paquete incluye proyector de vision, lo que habilita entrada de imagenes.
- Decodificacion especulativa mediante drafter MTP auto-destilado, integrado en el pack.
- Tabla n-gram por capa para prediccion de tokens a nivel de capa, con lectura de 16 filas por token.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con multiples GPU de consumo: el pack esta pensado para maquinas como la de referencia (3× RTX 5060 Ti de 16 GB con 37 GiB de presupuesto de RAM para expertos), donde el spill de expertos baja al 3% y se evita el coste de decodificacion del pack NVFP4.
- Generacion de codigo en pipelines de desarrollo: el rendimiento medido de 90,2 tok/s en codigo permite integrar el modelo en asistentes de autocompletado o revision de parches con latencia interactiva.
- Procesamiento de documentos largos con vision: el proyector de vision incluido permite tareas de extraccion y resumen sobre imagenes y PDF renderizados, combinado con prefill a 32k o 128k tokens.
- Evaluacion de calidad de cuantizaciones: el fichero sirve como referencia para comparar KLD y acuerdo top-1 frente a un Q8_0 de referencia (KLD 0,1547 y 87,25% de acuerdo top-1 para el pack IQ3_S; KLD 0,0680 y 91,46% para NVFP4).
- Servicio de inferencia self-hosted con Basalt: apuntando `server.model` al fichero `.basalt`, se obtiene un servidor sin flags adicionales, adecuado para entornos con requisitos de soberania de datos.
- Investigacion sobre decodificacion especulativa y tablas n-gram: la separacion entre expertos IQ3_S y tabla n-gram Q8_0 permite aislar el impacto de cada componente en calidad y throughput.
- Pruebas de regresion en hardware modesto: el arnes de 14 tests ejecutado en 35 s (14/14) frente a 104 s del pack NVFP4 facilita ciclos de validacion rapidos.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor en una maquina de 3× RTX 5060 Ti 16 GB con 37 GiB de presupuesto de RAM para expertos, no resultados de benchmarks academicos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

| Metrica | NVFP4 | IQ3_S con n-gram IQ4 |
|---|---:|---:|
| Spill de expertos a 37 GiB | 18,1 GiB (29%) | 1,3 GiB (3%) |
| Decodificacion en prosa (tok/s) | 55,3 | 83,7 |
| Decodificacion en codigo (tok/s) | 54,2 | 90,2 |
| Prefill 32k (tok/s) | 2646 | 2414 |
| Prefill 128k (tok/s) | 2491 | 2301 |
| Arnes de 14 tests × 3 | 104 s | 35 s (14/14 ambos) |

| Calidad frente a referencia Q8_0 (100 chunks de wikitext) | KLD | Acuerdo top-1 |
|---|---:|---:|
| IQ3_S oficial | 0,1547 | 87,25% |
| NVFP4 oficial | 0,0680 | 91,46% |

El fichero de este repositorio no se volvio a medir en benchmarks; solo se comprobo que una completion corta cargaba y respondia tras el injerto de la tabla n-gram. El KLD mide distancia a la referencia, no rendimiento en tareas.

## Requisitos de hardware

- VRAM: el fichero ocupa 105,5 GiB en disco; en la configuracion de referencia, los expertos se reparten entre VRAM y un presupuesto de 37 GiB de RAM del sistema, con 1,3 GiB de spill.
- GPU recomendadas: el autor valida 3× RTX 5060 Ti de 16 GB. No se han publicado pruebas con A100, H100 u otras GPU de datacenter.
- GPU de consumo: si, en configuraciones multi-GPU de 16 GB por tarjeta; no cabe en una unica GPU de consumo.
- Despliegue: exclusivamente mediante el motor Basalt 0.2.0 (fork de Strata), apuntando `server.model` al fichero `.basalt`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: 83,7 tok/s en prosa y 90,2 tok/s en codigo en decodificacion; prefill de 2414 tok/s a 32k y 2301 tok/s a 128k, medidos con el pack IQ3_S e IQ4 n-gram, no con este fichero exacto.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Spill a 37 GiB | Decodificacion prosa (tok/s) | KLD vs Q8_0 | Licencia |
|---|---|---|---:|---:|---:|---|
| Este fichero (Q8 n-gram) | `.basalt` v2 | IQ3_S + Q8_0 n-gram | 1,3 GiB (3%) | no re-bencheado | no medido (expertos IQ3_S) | Qwen Community 1.0 |
| Qwen3.8-FN GSQ-RCO IQ3_S oficial | `.basalt` | IQ3_S + IQ4_NL n-gram | 1,3 GiB (3%) | 83,7 | 0,1547 | Qwen Community 1.0 |
| Qwen3.8-FN NVFP4 oficial | `.basalt` | NVFP4 | 18,1 GiB (29%) | 55,3 | 0,0680 | Qwen Community 1.0 |
| Qwen3.8-Flash-Next (base) | safetensors | sin cuantizar | no disponible | no disponible | referencia | Qwen Community 1.0 |

## Limitaciones y advertencias

- El fichero no se ha vuelto a medir en benchmarks tras el injerto de la tabla n-gram Q8_0; solo se verifico una completion corta. Los numeros de rendimiento corresponden al pack IQ3_S con n-gram IQ4.
- Los expertos siguen en IQ3_S, por lo que la mayor parte de la brecha de calidad frente a Q8_0 (KLD 0,1547) se mantiene; solo la tabla n-gram iguala ahora la codificacion de NVFP4.
- La comparacion de dequantizacion de la tabla n-gram se limita a 48 filas y muestra un coseno de 0,997, es decir, un error aproximado del 8% rms respecto a la fuente.
- El formato `.basalt` version 2 solo lo lee Basalt 0.2.0; las versiones anteriores o motores alternativos no pueden cargarlo.
- El ensanchamiento de la tabla n-gram anade 80 bytes de trafico por fila y token leido, lo que incrementa el ancho de banda de memoria requerido.
- No hay informacion publicada sobre sesgos, tasas de alucinacion, cobertura idiomatica ni rendimiento en tareas estandar.
- La licencia Qwen Community License 1.0 impone condiciones para uso comercial distintas de las de una licencia permisiva; es necesario revisar el fichero LICENSE antes de desplegar en produccion.
- El repositorio tiene 2 likes y 4003 descargas, con mantenimiento por parte de un unico autor no oficial; conviene validar la integridad de los hashes de seccion antes de usarlo en entornos criticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shockem/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Q8PLE-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Pack Basalt de origen: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Motor Strata (origen del fork): https://github.com/Niko1221/Strata
- Paper GSQ: arXiv:2604.18556
- Paper RCO: arXiv:2605.00649
