# Shockem/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Q8PLE-Basalt

## Resumen

Qwen3.8-Flash-Next GSQ-RCO IQ3_S, Q8 n-gram es un empaquetado cuantizado del modelo base Qwen/Qwen3.8-Flash-Next, publicado por el usuario Shockem en Hugging Face. Se distribuye como un unico fichero `.basalt` (version 2 del formato, 105,5 GiB) para el motor de inferencia Basalt, un fork de Strata. El paquete parte del pack oficial GSQ-RCO IQ3_S de ISTA-DASLab y sustituye una unica matriz: la tabla n-gram por capa (`per_layer_token_embd.weight`, 320.001.536 filas x 160), que pasa de IQ4_NL a Q8_0 copiando byte a byte la tabla del pack oficial NVFP4 de NVIDIA.

El modelo base es un Mixture-of-Experts de la familia Qwen3.8, orientado a generacion de texto, razonamiento y codigo, con un drafter MTP (multi-token prediction) autodestilado y un proyector de vision incluidos en el pack. La relevancia de este empaquetado es practica: mantiene los expertos en IQ3_S (46,84 GiB) pero mejora la precision de la tabla n-gram, que en el pack IQ3_S original estaba en IQ4_NL. Segun las mediciones del autor, el pack IQ3_S sin modificar desborda solo 1,3 GiB de expertos (3%) con un presupuesto de 37 GiB de RAM para expertos en una maquina con 3x RTX 5060 Ti de 16 GB, frente a los 18,1 GiB (29%) del pack NVFP4 oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) con drafter MTP y proyector de vision; formato Basalt v2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor reporta pruebas de prefill a 32k y 128k) |
| Tipos de cuantizacion | GSQ-RCO IQ3_S (expertos enrutados), IQ3_S (pool denso), Q8_0 (tabla n-gram por capa, 170 bytes por fila), int8 (tabla de hiperconexiones `hc8`), NVFP4/FP8 en el pack de origen |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (el motor Basalt es MIT; los pesos no) |
| Formato de pesos | `.basalt` version 2 (un unico fichero de 113.245.914.374 bytes, 105,5 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts. El pack incluye los expertos enrutados cuantizados con GSQ-RCO en IQ3_S (46,84 GiB), el pool denso, un drafter MTP autodestilado, el proyector de vision y el tokenizador. La innovacion concreta de este empaquetado es la tabla n-gram por capa `per_layer_token_embd.weight`, con 320.001.536 filas de 160 elementos: en el pack IQ3_S oficial ocupa 26,8 GiB (90 bytes por fila, IQ4_NL) y aqui ocupa 50,7 GiB (170 bytes por fila, Q8_0). Cada token lee 16 filas de esa tabla, por lo que el sobrecoste de trafico es de 80 bytes por fila.

El autor verifico la sustitucion comparando 48 filas desquantizadas de ambas codificaciones (coseno 0,997, aproximadamente 8% de rms, atribuido al error de 4 bits) y comprobo que diez filas Q8, incluida la primera y la ultima, eran identicas byte a byte a la fuente NVFP4. El resto del pack se copio con hashes de seccion coincidentes. El fichero se migro de la version 1 a la version 2 del formato con `tools/migrations/basalt_v1_to_v2.py`, que valida el SHA-256 de cada seccion; la seccion `profile` desaparece y la seccion `hc8` (tabla int8 de hiperconexiones) queda almacenada en el fichero en lugar de construirse en cada arranque. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en prosa y codigo, segun las mediciones de decodificacion del autor (83,7 tok/s en prosa y 90,2 tok/s en codigo con el pack IQ3_S IQ4 n-gram).
- Razonamiento y resolucion de tareas de dificultad alta: el autor reporta 14/14 en un harness de 14 pruebas ejecutado tres veces.
- Procesamiento de vision: el pack incluye proyector de vision.
- Generacion especulativa mediante drafter MTP autodestilado.
- Contexto largo: se reportan pruebas de prefill a 32k y 128k tokens.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en equipos con VRAM limitada: con 3x RTX 5060 Ti de 16 GB y 37 GiB de presupuesto de RAM para expertos, el pack IQ3_S solo desborda 1,3 GiB (3%) de expertos, lo que permite ejecutar un MoE de gran tamano en hardware de consumo con decodificacion de 83,7 tok/s en prosa.
- Generacion de codigo asistida en local: el autor mide 90,2 tok/s de decodificacion en codigo y 14/14 en el harness de pruebas, adecuado para autocompletado y generacion de funciones con latencia baja.
- Procesamiento de documentos largos: el prefill de 2.414 tok/s a 32k y 2.301 tok/s a 128k permite analizar contratos, informes o repositorios completos en una sola pasada.
- Tareas con entrada visual: el proyector de vision incluido permite describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas.
- Evaluacion comparativa de cuantizaciones: el pack sirve como referencia para medir el impacto de la precision de la tabla n-gram (Q8_0 frente a IQ4_NL) manteniendo los expertos en IQ3_S, con KLD de 0,1547 y acuerdo top-1 del 87,25% frente a una referencia Q8_0 en 100 fragmentos de wikitext.
- Despliegue con el motor Basalt: basta con apuntar `server.model` al fichero `.basalt`, sin flags adicionales del motor, lo que simplifica la integracion en pipelines de inferencia propios.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Metrica | NVFP4 | IQ3_S, n-gram IQ4 |
|---|---:|---:|
| Desbordamiento de expertos con 37 GiB | 18,1 GiB (29%) | 1,3 GiB (3%) |
| Decodificacion prosa / codigo (tok/s) | 55,3 / 54,2 | 83,7 / 90,2 |
| Prefill 32k / 128k (tok/s) | 2.646 / 2.491 | 2.414 / 2.301 |
| Harness de 14 pruebas x 3 | 104 s | 35 s, 14/14 en ambos |

| Calidad frente a referencia Q8_0 (100 fragmentos wikitext) | KLD | Acuerdo top-1 |
|---|---:|---:|
| Pack IQ3_S oficial | 0,1547 | 87,25% |
| Pack NVFP4 oficial | 0,0680 | 91,46% |

El autor advierte que estas mediciones se hicieron con la tabla n-gram IQ4_NL y que este fichero no se ha vuelto a medir con benchmark; solo se comprobo que una completion corta cargaba y respondia tras el empalme. El KLD mide distancia frente a la referencia, no una puntuacion de tarea. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el fichero ocupa 105,5 GiB. Con 3x RTX 5060 Ti de 16 GB y 37 GiB de presupuesto de RAM para expertos, el pack IQ3_S desborda 1,3 GiB de expertos (3%).
- GPU recomendadas: el autor solo reporta pruebas con 3x RTX 5060 Ti de 16 GB; no hay datos para A100, H100 u otras.
- Cabe en GPU de consumo: si, segun la configuracion reportada de 3x RTX 5060 Ti de 16 GB mas RAM del sistema.
- Despliegue: motor Basalt (fork de Strata), version 0.2.0 o superior, que lee `.basalt` version 2 y rechaza la version 1. Se configura apuntando `server.model` al fichero. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 83,7 tok/s en prosa y 90,2 tok/s en codigo; prefill de 2.414 tok/s a 32k y 2.301 tok/s a 128k (medidos con el pack IQ3_S con n-gram IQ4, no con este fichero).

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | Desbordamiento a 37 GiB | Decodificacion (tok/s) | Licencia |
|---|---|---:|---:|---:|---|
| Este pack (IQ3_S + n-gram Q8_0) | IQ3_S / Q8_0 | 105,5 GiB | no re-medido (esperado ~1,3 GiB) | no re-medido | Qwen Community 1.0 |
| Qwen3.8-Flash-Next GSQ-RCO IQ3_S oficial | IQ3_S / IQ4_NL | 112.534.980.259 bytes (v1) | 1,3 GiB (3%) | 83,7 / 90,2 | Qwen Community 1.0 |
| Qwen3.8-Flash-Next NVFP4 oficial | NVFP4 | no disponible | 18,1 GiB (29%) | 55,3 / 54,2 | Qwen Community 1.0 |

## Limitaciones y advertencias

- El pack no ha sido re-bencheado tras la sustitucion de la tabla n-gram; el rendimiento reportado corresponde al pack IQ3_S con tabla IQ4_NL.
- Los expertos siguen en IQ3_S, por lo que la mayor parte de la brecha de calidad frente a Q8_0 (KLD 0,1547 frente a 0,0680 del NVFP4) se mantiene.
- La diferencia entre la tabla IQ4_NL y la Q8_0 es de aproximadamente 8% de rms en la comparacion de 48 filas desquantizadas (coseno 0,997), atribuida al error de cuantizacion de 4 bits.
- Licencia Qwen Community License 1.0: no es una licencia permisiva tipo MIT o Apache; revisar las restricciones de uso comercial antes de desplegar en produccion. El motor Basalt es MIT, pero los pesos no.
- El fichero solo es compatible con Basalt 0.2.0 o superior en formato `.basalt` version 2; la version 1 se rechaza.
- Riesgo de alucinacion, sesgos conocidos y limitaciones de idioma: no disponible en la informacion proporcionada.
- El autor no reporta datos de idiomas soportados ni de parametros totales o activos.

## Enlaces

- Hugging Face: https://huggingface.co/Shockem/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Q8PLE-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Pack Basalt de origen: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Pack GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Motor Strata (origen del fork): https://github.com/Niko1221/Strata
- Paper GSQ: arXiv:2604.18556
- Paper RCO: arXiv:2605.00649
