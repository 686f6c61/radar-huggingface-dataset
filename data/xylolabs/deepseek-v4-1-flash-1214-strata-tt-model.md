# Xylolabs/DeepSeek-V4.1-Flash-1214-Strata-tt-model

## Resumen

DeepSeek-V4.1-Flash-1214-Strata-tt-model es un paquete de despliegue publicado por Xylolabs que adapta el modelo base DeepSeek-V4.1-Flash-1214 (un MoE de 763.000 millones de parametros con mecanismo Engram) para ejecutarse sobre hardware Tenstorrent Blackhole P300x2, una configuracion de cuatro chips con 128 GB de GDDR6. No es un modelo nuevo: es un artefacto de inferencia que empaqueta los pesos en formato "packed weights" junto con los scripts necesarios para que `tt-model` (tt-model-manager) lo sirva como servidor de generacion de texto.

El problema que resuelve es la ejecucion de un modelo frontera de gran escala sobre aceleradores no-GPU de Tenstorrent en lugar de NVIDIA, con un perfil de rendimiento medido: 7,27 tok/s de generacion, 41,0 tok/s de prefill y 20,50 J/tok para un contexto de entrada de 512 tokens y salida de 128, con un solo usuario. Las tablas Engram se mantienen en disco del host, lo que permite que los pesos empaquetados (132 GB) quepan en los 128 GB de GDDR6 del sistema.

Es relevante ahora por su valor como referencia de portabilidad: demuestra que un MoE de 763B puede servirse en un nodo de cuatro chips Blackhole con paralelismo tensor y experto (TP4+EP4) y con un consumo medido de 149,1 W, dentro de un proyecto comunitario no afiliado a Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mecanismo Engram (segun la model card) |
| Parametros totales | 763B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens (limite del despliegue segun la model card) |
| Tipos de cuantizacion | pesos empaquetados en formato Strata (BFP/GPTQ segun el repositorio tensix-bfp-gptq); no se detallan niveles de cuantizacion |
| Idiomas soportados | no disponible (la model card indica "text only", sin lista de idiomas) |
| Licencia | MIT (pesos); scripts Apache-2.0 |
| Formato de pesos | Packed weights Strata (132 GB) + dos ficheros Engram (203 GB) en disco del host |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de 763.000 millones de parametros que incorpora un mecanismo denominado Engram, descrito en la model card como tablas de memoria asociativa que en este despliegue se mantienen en el disco del host en lugar de residir en la memoria del acelerador. El paquete Strata aplica un esquema de cuantizacion/packing BFP-GPTQ (el repositorio de referencia se llama `tensix-bfp-gptq`) para que los pesos ocupen 128 GB de GDDR6 distribuidos en cuatro chips Blackhole.

El despliegue usa paralelismo combinado TP4 (tensor) y EP4 (experto) sobre un anillo 1x4 de chips P300c, con "traced" execution y replay del paso de decodificacion, segun la tabla de rendimiento. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. El changelog del 27 de diciembre de 2026 indica que las llamadas a herramientas y sus resultados llegan al modelo en su formato nativo y que el modo de razonamiento ("thinking") puede activarse por peticion, mediante tt-strata v0.1.5.

## Capacidades

- Generacion de texto en ingles como caso medido (la model card indica que el prompt de benchmark es prosa en ingles).
- Soporte de llamadas a herramientas (tool calls) y de sus resultados en el formato propio del modelo, segun el changelog del 2026-12-27.
- Modo de razonamiento activable por peticion (etiquetas think) a partir de tt-strata v0.1.5.
- Razonamiento y generacion de codigo: no detallado en la model card, pero inherente al modelo base; no hay benchmark que lo cuantifique en la informacion disponible.
- Capacidades multilingues: no disponibles (no se lista idioma alguno).
- Solo texto: la model card indica explicitamente "text only".
- Sin vision ni audio documentados.
- Un unico usuario concurrente (`max_num_seqs: 1`) en la configuracion de referencia.

## Casos de uso

- Prototipado de inferencia sobre aceleradores Tenstorrent: el paquete permite arrancar el modelo con `tt-model pull` y `tt-model serve` en un nodo Blackhole P300x2 sin escribir kernels propios, util para equipos que evaluan la plataforma.
- Investigacion de cuantizacion BFP-GPTQ: al estar los pesos empaquetados en formato Strata con el repositorio `tensix-bfp-gptq` publico, sirve para reproducir y auditar el esquema de compresion sobre un MoE de 763B.
- Experimentos de arquitecturas con memoria externa: el mecanismo Engram en disco del host (dos ficheros, 203 GB) permite estudiar el compromiso entre capacidad de memoria y latencia de lectura.
- Validacion de pipelines de tool calling agente: el soporte nativo de llamadas a herramientas y el modo de razonamiento por peticion permiten integrar el servidor (`--port 20000`) en un agente con un solo usuario, adecuado para demos y pruebas de integracion.
- Benchmarking de eficiencia energetica: con 20,50 J/tok medidos y 149,1 W de consumo, es un punto de comparacion para estudios de coste por token frente a GPUs.
- Evaluacion de portabilidad de modelos frontera: sirve como referencia de que un MoE de 763B puede desplegarse en 128 GB de GDDR6 con TP4+EP4 y contexto de 2.048 tokens, para planificar migraciones de inferencia.
- Generacion de texto de proposito general en un entorno de nodo unico: el servidor expone generacion de texto con `tt-model check` y es util para pruebas de humo de la pila completa (TT-KMD >= 2.11, tt-model-manager).

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT | pp (prefill) | tg (generacion) | Consumo | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 12,5 s | 41,0 tok/s | 7,27 tok/s | 149,1 W | 20,50 | 4 chips TP4+EP4, traced, Engram en el host, 31,41 GiB/chip |

Condiciones de medida segun la model card: TT-QuietBox 2 (180 W/chip), batch 1, CPU host Ryzen 9 9950X con boost desactivado (4,3 GHz), prompt en prosa inglesa y replay de un paso grabado durante la decodificacion. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/GDDR6: 128 GB repartidos en cuatro chips Blackhole P300c (31,41 GiB por chip segun la tabla de rendimiento); los pesos empaquetados ocupan 132 GB en disco.
- GPU recomendadas: no aplica; el despliegue esta pensado para Tenstorrent Blackhole P300x2 (2x P300c en anillo 1x4). No se documenta soporte para NVIDIA ni AMD en esta ficha.
- Memoria del host: 256 GB de RAM o una unidad NVMe para leer las tablas Engram; el inicio descarga 132 GB de pesos y 203 GB de dos ficheros Engram salvo que `--store` y `--engram-dir` apunten a carpetas ya pobladas.
- Entorno: Linux x86_64, TT-KMD >= 2.11, `tt-model-manager` (tt-model). Consumo energetico medido de 149,1 W en el perfil de referencia.
- Puesta en marcha: el primer arranque compila kernels para todas las longitudes de prompt antes de escuchar; arranques posteriores tardan unos 4 minutos.
- Latencia y throughput: TTFT de 12,5 s con ISL 512; 41,0 tok/s en prefill y 7,27 tok/s en generacion con un solo usuario.
- No cabe en GPUs de consumo: el modelo base tiene 763B de parametros y el paquete exige el nodo Blackhole completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Strata-tt-model | 763B (MoE con Engram) | 2.048 tokens en este despliegue | 7,27 tok/s tg, 41,0 tok/s pp, 20,50 J/tok en P300x2 | MIT (pesos), Apache-2.0 (scripts) | Hugging Face, Xylolabs |
| DeepSeek-V4.1-Flash-1214 (base) | 763B (MoE con Engram) | no disponible | no disponible | MIT | Hugging Face, deepseek-ai |
| DeepSeek-V4.1-Flash-1214-Strata | 763B | no disponible | no disponible (pesos empaquetados para Blackhole) | MIT | Hugging Face, Xylolabs |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en el material proporcionado.

## Limitaciones y advertencias

- Contexto limitado a 2.048 tokens en este despliegue, muy por debajo de lo habitual en modelos frontera.
- Un unico usuario concurrente (`max_num_seqs: 1`): no es apto para produccion multiusuario.
- Solo texto; sin capacidades de vision ni audio.
- No hay lista de idiomas ni evaluacion multilingue documentada; el unico benchmark usa prosa en ingles.
- Las tablas Engram viven en disco del host, lo que anade una dependencia de E/S y 203 GB de almacenamiento adicional.
- Riesgo de alucinacion no evaluado en la informacion disponible; no hay resultados de benchmarks de calidad.
- El primer arranque compila kernels para cada longitud de prompt, lo que alarga la puesta en marcha.
- Requiere hardware especifico de Tenstorrent; no es portable a GPUs sin reempaquetar.
- Proyecto comunitario independiente: la model card declara explicitamente que no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc., y que Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en comunidad.
- Licencia MIT en pesos y Apache-2.0 en scripts: uso comercial permitido, pero conviene verificar las condiciones del modelo base y de las dependencias de tt-model-manager.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Strata-tt-model
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pesos empaquetados Strata: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Strata
- Repositorio BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
