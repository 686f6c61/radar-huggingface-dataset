# Xylolabs/medgemma-2-26B-A4B-it-tt-model

## Resumen
`medgemma-2-26B-A4B-it-tt-model` es un paquete de despliegue publicado por Xylolabs que empaqueta la cuantizacion bfp4 del modelo medico `google/medgemma-2-26B-A4B-it` para ejecutarse sobre aceleradores Tenstorrent Blackhole (un chip P150 de 32 GB GDDR6). No es un modelo nuevo: es un artefacto de inferencia que incluye scripts de instalacion, servidor HTTP compatible con OpenAI y pesos empaquetados en formato bfp4 sobre `ttnn==0.83.0`.

El modelo base es un transformer MoE de la familia Gemma 4, con 26.000 millones de parametros totales y 4.000 millones activos por token (de ahi el sufijo A4B), afinado para tareas medicas. El paquete resuelve un problema concreto: llevar un modelo medico de ese tamano a hardware no NVIDIA con un flujo reproducible (`tt-model pull/serve/check`).

Su relevancia es acotada pero clara: demuestra que un MoE medico de 26B puede servirse en una sola tarjeta Blackhole P150 con 55,4 W medidos y 83,82 tokens/s de generacion en batch 1, lo que abre la puerta a despliegues en entornos con restricciones de suministro de GPU o de consumo energetico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Gemma 4 |
| Parametros totales | 26.000 millones (segun nombre del modelo) |
| Parametros activos | 4.000 millones (segun nombre del modelo) |
| Longitud de contexto | 4.352 tokens por defecto en este bundle |
| Tipos de cuantizacion | bfp4 (block floating point 4 bits, empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations Terms of Use (pesos); Apache-2.0 (scripts y servidor) |
| Formato de pesos | bfp4-packed (carpeta `bfp4-packed/` en el repo de pesos) |

## Arquitectura y entrenamiento
El modelo base `google/medgemma-2-26B-A4B-it` es un transformer con capas de mezcla de expertos (MoE) dispersa: 26B parametros totales con 4B activos por token. El sufijo `-it` indica ajuste por instrucciones. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

El artefacto de Xylolabs no modifica la arquitectura: aplica una cuantizacion bfp4 (block floating point de 4 bits) mediante su pipeline `tensix-bfp-gptq` y empaqueta los pesos para el runtime `ttnn` de Tenstorrent. La innovacion tecnica del bundle es de despliegue: compilacion de kernels TT-NN por longitud de prompt, empaquetado de caches MoE en el primer arranque y un servidor HTTP con API compatible con OpenAI sobre `tt-model-manager`.

## Capacidades
- Generacion de texto en dominio medico (el modelo base esta afinado para tareas clinicas).
- Razonamiento y respuesta a instrucciones (variante `-it`).
- Soporte de tool calling / function calling: el bundle incluye el comando `tt-model check --tools` para verificarlo.
- Capacidades multilingues: no disponibles en la informacion del bundle (el modelo base Gemma suele ser multilingue, pero no se detalla aqui).
- Vision: el modelo base puede tener capacidad multimodal, pero este bundle es solo texto; las entradas de imagen no se enrutan por el endpoint HTTP.
- Servido mediante endpoint HTTP compatible con OpenAI.

## Casos de uso
- Asistente clinico de apoyo a la documentacion: generar resumenes de notas clinicas y borradores de informes sobre hardware Tenstorrent en entornos donde no hay GPU NVIDIA disponibles, aprovechando que el modelo esta afinado en dominio medico.
- Triage de consultas medicas en texto: clasificar y priorizar consultas entrantes con un contexto de 4.352 tokens, suficiente para historiales breves, en despliegues de un solo usuario.
- Extraccion estructurada con tool calling: usar el soporte de herramientas para convertir texto clinico libre en campos estructurados (codigos, dosis, fechas) dentro de un pipeline interno.
- Despliegue en entornos con restricciones de consumo: el perfil P150 mide 55,4 W en generacion a 83,82 tokens/s, adecuado para instalaciones con presupuesto energetico limitado o refrigeracion pasiva.
- Prototipado e investigacion en hardware abierto: validar flujos de inferencia MoE cuantizada en bfp4 sobre Blackhole con `tt-model-manager` antes de escalar a P300 (2 chips, 112,92 tokens/s).
- Evaluacion comparativa de cuantizacion: servir la misma familia de modelos en bfp4 y medir degradacion frente a versiones en precision completa en tareas medicas internas.
- Servicio de un solo usuario para demos y validacion: el bundle fija `max_num_seqs: 1`, por lo que encaja en estaciones de trabajo individuales mas que en servicio multiinquilino.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de rendimiento del bundle en hardware Tenstorrent:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 205,5 | 2.491 | 83,82 | 55,4 | 0,642 | 1 chip bfp4-packed (d4096: 76,93) |
| p300 | 512 | 128 | 1 | 156,6 | 3.269 | 112,92 | 113,9 | 0,903 | 2 chips TP2 bfp4-packed (d4096: 105,30) |

Medido en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion trazada sin MTP, `ttnn` 0.83.0, telemetria hwmon a 4 Hz).

## Requisitos de hardware
- Hardware obligatorio: un chip Tenstorrent Blackhole (P150, 32 GB GDDR6) para el perfil de un chip; dos chips en TP2 para el perfil p300.
- Sistema operativo y controladores: Linux x86_64, TT-KMD >= 2.11; el instalador provisiona SFPI 7.96.0 en el venv del bundle si hace falta.
- VRAM: no aplica en el sentido de GPU NVIDIA; los pesos bfp4 se cargan en la memoria GDDR6 del chip Blackhole. No se indica el consumo de memoria exacto en la informacion disponible.
- No cabe en GPU de consumo (RTX 4090, etc.) con este bundle: el runtime es especifico de Tenstorrent (`ttnn`, `tensix-runner`, `tensix-kernels`).
- Despliegue: `tt-model pull Xylolabs/medgemma-2-26B-A4B-it-tt-model --with-weights`, `tt-model serve ... --port 20000`, `tt-model check` y `tt-model check --tools`. El servidor expone una API compatible con OpenAI.
- Latencia y throughput: TTFT de 205,5 ms y 83,82 tokens/s en p150; 156,6 ms y 112,92 tokens/s en p300 (batch 1, ISL 512, OSL 128).
- Nota de arranque: la primera ejecucion empaqueta caches MoE y compila kernels TT-NN por longitud de prompt, por lo que el tiempo de inicio es mayor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medgemma-2-26B-A4B-it-tt-model (este) | 26B totales / 4B activos | 4.352 tokens (bundle) | Blackhole P150 / P300 | HAI-DEF Terms (pesos) + Apache-2.0 (scripts) | Hugging Face, 50 descargas |
| google/medgemma-2-26B-A4B-it | 26B totales / 4B activos | no disponible en esta ficha | GPU NVIDIA/AMD via frameworks estandar | HAI-DEF Terms | Hugging Face (modelo base) |
| Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix | 26B totales / 4B activos | no disponible | Blackhole (pesos bfp4-packed) | HAI-DEF Terms | Hugging Face (repo de pesos referenciado) |

No se dispone de datos de benchmarks comparativos frente a alternativas medicas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias
- Solo texto: las entradas de imagen no se enrutan por el endpoint HTTP de este bundle.
- Servicio de un solo usuario: `max_num_seqs: 1` y contexto por defecto de 4.352 tokens; no esta pensado para carga concurrente.
- Arranque lento: el primer lanzamiento empaqueta caches MoE y compila kernels TT-NN por longitud de prompt.
- Dependencia de hardware y software muy especificos: Linux x86_64, un chip Blackhole con 32 GB GDDR6 y TT-KMD >= 2.11.
- Licencia restrictiva: los pesos se rigen por los Health AI Developer Foundations Terms of Use, con restricciones de uso de la seccion 3.2 y una politica de usos prohibidos aplicable a cualquiera que use o redistribuya los pesos. No es una licencia permisiva para uso comercial sin revision legal.
- Dominio medico: el modelo base esta orientado a salud; cualquier salida debe tratarse como no diagnostica y requiere supervision profesional. Riesgo de alucinacion inherente a modelos de lenguaje, agravado en un dominio sensible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas: no se detalla la cobertura linguistica del bundle.
- Proyecto comunitario: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-tt-model
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Repositorio de pesos bfp4: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-tt-model/
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Pipeline tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
