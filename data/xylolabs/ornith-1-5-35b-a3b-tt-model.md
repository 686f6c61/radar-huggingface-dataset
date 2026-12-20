# Xylolabs/Ornith-1.5-35B-A3B-tt-model

## Resumen

Ornith-1.5-35B-A3B-tt-model es un paquete de despliegue para hardware Tenstorrent Blackhole que permite ejecutar el modelo de lenguaje ornith-ai/Ornith-1.5-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B del identificador. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y no es un modelo entrenado desde cero sino un bundle de inferencia con pesos cuantizados y scripts de servicio.

El problema que resuelve es la ejecucion de un MoE de 35B en aceleradores Tenstorrent Blackhole (P150, 32 GB de GDDR6) mediante un servidor HTTP compatible con la API de OpenAI, usando el runtime tensix-runner y los kernels tensix-kernels sobre ttnn 0.83.0. Los pesos se sirven en formato bfp4 empaquetado (block floating point de 4 bits) con un tamano de 21,24 GB, lo que permite que el modelo quepa en un unico chip Blackhole.

Es relevante ahora porque amplia la disponibilidad de modelos MoE de gran tamano fuera del ecosistema NVIDIA/AMD, ofreciendo una via de despliegue gestionada con tt-model-manager (pull, serve, check, stop) y metricas de rendimiento publicadas para configuraciones de 1, 2 y 4 chips. La licencia de los pesos es MIT y los scripts del bundle son Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), segun tags del repositorio |
| Parametros totales | 35.000 millones (35B, segun el identificador) |
| Parametros activos | Aproximadamente 3.000 millones (A3B, segun el identificador) |
| Longitud de contexto | 4.224 tokens por defecto en el bundle; contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | bfp4 empaquetado (text-bfp4-packed) para Blackhole; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); Apache-2.0 (scripts y servidor del bundle) |
| Formato de pesos | Pesos empaquetados bfp4 en el repositorio Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix (carpeta text-bfp4-packed/, 21,24 GB) |

## Arquitectura y entrenamiento

El modelo subyacente, ornith-ai/Ornith-1.5-35B-A3B, es un transformer de tipo mixture-of-experts con 35B de parametros totales y unos 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La aportacion tecnica de este repositorio concreto es el pipeline de cuantizacion y ejecucion: los pesos se convierten a bfp4 empaquetado mediante el proyecto tensix-bfp-gptq de Xylolabs y se ejecutan con tensix-runner y tensix-kernels sobre ttnn 0.83.0. El bundle incluye un servidor HTTP compatible con OpenAI, gestion de caches locales de MoE que se empaquetan en el primer arranque y compilacion de kernels TT-NN por longitud de prompt. Las mediciones publicadas corresponden a decodificacion plana sin MTP (multi-token prediction).

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas no especificados (idiomas no disponibles en la model card).
- Soporte de tool calling: el bundle incluye el comando `tt-model check --tools` para verificar function calling.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no documentadas en detalle en este repositorio.
- Servidor HTTP compatible con la API de OpenAI, lo que facilita la integracion con clientes existentes.
- Ejecucion en aceleradores Tenstorrent Blackhole (P150 de 1 chip, p300 de 2 chips, p300x2 de 4 chips).
- Modo single-user (`max_num_seqs: 1`) con contexto por defecto de 4.224 tokens.
- Capacidades multimodales, de audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en hardware Tenstorrent: despliegue de un MoE de 35B en un unico chip Blackhole P150 con 32 GB de GDDR6, util para laboratorios que evaluan aceleradores alternativos a GPU.
- Servicio compatible con OpenAI para prototipos: el servidor HTTP expuesto en el puerto 20000 permite conectar clientes que hablan el protocolo de OpenAI sin adaptar el codigo de aplicacion.
- Asistentes con tool calling: el soporte verificado con `tt-model check --tools` habilita agentes que invocan funciones externas en flujos de un solo usuario.
- Evaluacion de cuantizacion bfp4: comparar la calidad y el rendimiento de pesos bfp4 empaquetados frente a otras precisiones en tareas de generacion de texto.
- Investigacion en eficiencia de MoE: medir throughput y latencia de un MoE 35B-A3B en configuraciones de 1, 2 y 4 chips con las metricas publicadas (TTFT, pp, tg, J/tok).
- Despliegue en entornos con restricciones de licencia permisiva: al ser MIT los pesos y Apache-2.0 los scripts, es apto para uso comercial interno sin obligaciones copyleft sobre los pesos.
- Benchmarking de infraestructura: usar el perfil p150/p300/p300x2 como carga de referencia para validar instalaciones de TT-KMD, ttnn y el stack de Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El repositorio si publica metricas de rendimiento de inferencia en Blackhole:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 265,7 | 1.926,8 | 73,79 | 63,7 | 0,796 | 1 chip, text-bfp4-packed (d4096: 71,62) |
| p300 | 512 | 128 | 1 | 207,7 | 2.465,2 | 86,86 | 106,4 | 1,106 | 2 chips, text-bfp4-packed (d4096: 85,50) |
| p300x2 | 512 | 128 | 1 | 180,4 | 2.837,6 | 95,27 | 185,7 | 1,722 | 4 chips, text-bfp4-packed (d4096: 93,54) |

Mediciones realizadas en Blackhole p300c (TT-QuietBox 2, TDP de 180 W), batch 1, decodificacion plana sin MTP, ttnn 0.83.0 y telemetria hwmon a 4 Hz.

## Requisitos de hardware

- Acelerador obligatorio: un chip Tenstorrent Blackhole con 32 GB de GDDR6 (P150); configuraciones multi-chip p300 (2 chips) y p300x2 (4 chips) soportadas.
- Memoria de pesos: 21,24 GB en formato text-bfp4-packed, lo que cabe en el chip unico.
- Sistema operativo y drivers: Linux x86_64, TT-KMD >= 2.11 y tt-model-manager; SFPI 7.96.0 se instala en el venv del bundle si es necesario.
- No es compatible con GPU consumer NVIDIA/AMD: el bundle esta especializado en el stack ttnn de Tenstorrent.
- Despliegue: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check` y `tt-model stop`; el servidor es compatible con OpenAI.
- Latencia y throughput: TTFT de 265,7 ms (p150), 207,7 ms (p300) y 180,4 ms (p300x2) con ISL 512 y OSL 128; generacion de 73,79 a 95,27 tok/s segun configuracion.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de calidad del modelo base en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.5-35B-A3B (base) | 35B totales, ~3B activos (MoE) | no disponible | MIT (segun este bundle) | Hugging Face: ornith-ai/Ornith-1.5-35B-A3B |
| Ornith-1.5-35B-A3B-tt-model | 35B totales, ~3B activos (MoE) | 4.224 tokens por defecto en el bundle | MIT (pesos), Apache-2.0 (scripts) | Hugging Face: Xylolabs/Ornith-1.5-35B-A3B-tt-model |
| Ornith-1.5-35B-A3B-Tenstorrent-Tensix | 35B totales, ~3B activos (MoE) | no disponible | MIT | Hugging Face: Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix |

No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Servicio de un solo usuario (`max_num_seqs: 1`): no apto para cargas concurrentes sin modificaciones.
- Contexto por defecto de 4.224 tokens, muy inferior al de muchos modelos actuales; el contexto maximo del modelo base no esta documentado aqui.
- Primer arranque lento: empaqueta caches locales de MoE y compila kernels TT-NN por longitud de prompt.
- Requiere hardware especifico: Linux x86_64, un chip Tenstorrent Blackhole (32 GB GDDR6) y TT-KMD >= 2.11; no funciona en GPU convencionales.
- Idiomas soportados no documentados; no se puede asumir buen rendimiento multilingue.
- No hay benchmarks de calidad publicados en este repositorio, por lo que el impacto de la cuantizacion bfp4 en la precision no esta cuantificado.
- Riesgo de alucinacion y sesgos del modelo base no evaluados en la informacion disponible.
- Licencia MIT en los pesos y Apache-2.0 en los scripts permite uso comercial, pero el proyecto es comunitario y no cuenta con soporte de Tenstorrent Inc.
- Las metricas de rendimiento publicadas son de batch 1 y decodificacion plana; no representan cargas de produccion con batching.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-tt-model
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
