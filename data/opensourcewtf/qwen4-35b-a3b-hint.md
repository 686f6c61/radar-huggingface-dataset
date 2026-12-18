# OpensourceWTF/Qwen4-35B-A3B-HINT

## Resumen

Qwen4-35B-A3B-HINT es un pack cuantizado de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por el equipo Qwen. Lo publica el usuario OpensourceWTF el 9 de diciembre de 2026 y combina dos formatos propietarios de cuantizacion: HINT4L (4 bits con tabla de busqueda) para los expertos enrutados y HINT8 (8 bits con rotacion de Hadamard) para el tronco y la cabeza MTP. El objetivo es reducir el peso en disco a 22,82 GB frente a los pesos BF16 originales, manteniendo una fidelidad alta respecto al modelo base (KLD media de 0,0402 y coincidencia del token mas probable del 92,15 %).

El pack esta pensado para ejecutarse en Apple silicon mediante el servidor mlx-serve con el plugin CommunityServe `qwen4_hint8`, que aprovecha los aceleradores neuronales (NAX) de los chips Apple M5. La cuantizacion se selecciono con GPTQ usando hessianos del modelo BF16 sobre texto de RedPajama. El modelo base es un MoE de 35B parametros totales con 3B activos, orientado a generacion de texto, razonamiento y codigo, con licencia Apache 2.0.

La relevancia de este pack radica en que permite servir un MoE de 35B en hardware de consumo Apple con un compromiso calidad/velocidad medido y documentado: 20.143,6 tok/s de prefill y 232,55 tok/s de decode a 16K en modo greedy. Es un ejemplo de cuantizacion agresiva con evaluacion cuantitativa de la degradacion frente al BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) |
| Parametros totales | 35B (segun nombre del modelo base; no verificado en la model card) |
| Parametros activos | 3B (segun nombre del modelo base; no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HINT4L (4 bits, tabla de busqueda) para expertos enrutados; HINT8 (8 bits, rotacion de Hadamard) para tronco y cabeza MTP; GPTQ para seleccion de codigos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato HINT4L/HINT8 propio de TurboNAX) |

Datos adicionales del pack: 4,375 bits por peso en los expertos enrutados, 8,125 bits por peso en el tronco y 4,709 bits por peso sobre el total de pesos lineales cuantizados. Tamano en disco de 22,82 GB sin la tabla n-gram. La tabla n-gram (20,48 mil millones de valores) se distribuye por separado en OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4XL (12,16 GB en formato HINT4XL, frente a 40,96 GB en BF16).

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. La cuantizacion de este pack se realizo con el cuantizador de TurboNAX, la libreria de kernels int8 y herramientas de cuantizacion del autor. HINT8 multiplica cada bloque de 256 pesos por una matriz de Hadamard con signo de 256 puntos, almacena un codigo int8 por peso y una escala f32 por bloque (`s = max(a / 127, 1e-20)`, donde `a` es el mayor valor absoluto del bloque); los kernels aplican la misma rotacion a las activaciones de entrada. HINT4L usa la misma rotacion y una escala f32 por bloque de 256 pesos, pero ajusta las escalas a los pesos en lugar de aplicar la regla de HINT8; almacena un codigo de 4 bits por peso y un selector de 4 bits por grupo de 16 pesos que elige una de las 16 filas de una tabla int8 fija, y el codigo elige uno de los 16 valores de esa fila. Las tablas residen en los kernels de TurboNAX, no en el pack.

Los codigos de cuantizacion se seleccionaron con GPTQ a partir de hessianos del modelo BF16 evaluados sobre texto de RedPajama. La cabeza MTP (multi-token prediction) se actualizo el 12 de diciembre de 2026. La evaluacion de calidad frente al BF16 se realizo sobre el conjunto de test de Wikitext-2 en 36 ventanas de 8.192 tokens (294.876 posiciones puntuadas), comparando las distribuciones del siguiente token con la divergencia KL. El plugin `qwen4_hint8` ejecuta los productos int8 en los aceleradores neuronales (NAX) de la GPU de los chips Apple M5.

## Capacidades

- Generacion de texto autoregresiva con el modelo base Qwen4-35B-A3B.
- Razonamiento y generacion de codigo heredados del modelo base (no se detallan capacidades especificas en la model card).
- Prediccion multi-token mediante la cabeza MTP incluida en el pack.
- Per-layer embedding con tabla de busqueda n-gram de 20,48 mil millones de valores (distribuida en repositorio separado).
- Ejecucion en Apple silicon via mlx-serve con el plugin CommunityServe `qwen4_hint8`.
- Soporte de tool calling, function calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia local en Mac con chip Apple M5: el pack esta disenado para mlx-serve con el plugin `qwen4_hint8` y aprovecha los aceleradores NAX, permitiendo servir un MoE de 35B en un equipo de escritorio con 232,55 tok/s de decode a 16K.
- Prototipado de aplicaciones de razonamiento y codigo en estaciones de trabajo Apple: al ocupar 22,82 GB en disco (mas 12,16 GB si se anade la tabla n-gram), cabe en el almacenamiento y memoria unificada de un Mac de gama alta sin necesidad de GPU dedicada.
- Evaluacion comparativa de tecnicas de cuantizacion: el pack incluye metricas de KLD, coincidencia top-1 y ratio de perplejidad frente al BF16, util para investigadores que estudian el impacto de cuantizaciones de 4 y 8 bits en modelos MoE.
- Despliegue con prediccion especulativa: la cabeza MTP incluida permite acelerar la decodificacion en servidores mlx-serve que soporten multi-token prediction.
- Generacion de texto por lotes en entornos con memoria limitada: el formato HINT4L reduce los expertos enrutados a 4,375 bits por peso, lo que facilita ejecutar el modelo en equipos con menos memoria unificada que la requerida por el BF16.
- Experimentacion con tablas n-gram de embedding: el repositorio separado Qwen4-35B-A3B-NGRAM-HINT4XL permite sustituir la tabla BF16 (40,96 GB) por una version de 4 bits (12,16 GB) con una degradacion medida de KLD de 0,0392 a 0,0402.

## Benchmarks y rendimiento

Calidad frente al modelo BF16 (evaluada sobre Wikitext-2, 36 ventanas de 8.192 tokens, 294.876 posiciones):

| Pack | Mean KLD ± SE | Same top-1 token ± SE | PPL ratio ± SE | p99 KLD | Max KLD |
|---|---:|---:|---:|---:|---:|
| HINT4L con tabla n-gram de 4 bits (pack actual desde 2026-12-13) | 0,040220 ± 0,000880 | 92,15 ± 0,12 % | 1,000668 ± 0,000664 | 0,4427 | 9,697 |
| HINT4L con tabla n-gram BF16 (pack hasta 2026-12-13) | 0,039183 ± 0,000824 | 92,21 ± 0,12 % | 1,000051 ± 0,000710 | 0,4358 | 8,693 |

Rendimiento declarado: 20.143,6 tok/s de prefill y 232,55 tok/s de decode a 16K en modo greedy.

Notas metodologicas: la referencia es el release BF16 de Qwen4-35B-A3B ejecutado en oMLX 0.8.5. Las mediciones se hicieron con el plugin `qwen4_hint8` en los commits `0ffd0893` (tabla BF16) y `6aa5a498` (tabla de 4 bits), con TurboNAX en `13e349fc` y `d7516cb2` respectivamente. Las metricas incluyen rutas int8 en tiempo de ejecucion del plugin (indexador de atencion y router), por lo que miden el pack tal como lo sirve el plugin, no solo los pesos. No se midio la KLD en el commit `a17e8340` de main. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el pack ocupa 22,82 GB en disco sin la tabla n-gram; con la tabla n-gram HINT4XL (12,16 GB) el total ronda los 35 GB. Se requiere memoria unificada suficiente para pesos mas cache KV, no cuantificada en la informacion disponible.
- GPU recomendadas: chips Apple M5-family con aceleradores neuronales (NAX), requisito del plugin `qwen4_hint8` para los productos int8.
- Cabe en GPU de consumo: si, en equipos Apple silicon M5 con memoria unificada suficiente; no se indica compatibilidad con GPU NVIDIA/AMD.
- Opciones de despliegue: mlx-serve con el plugin CommunityServe `qwen4_hint8` (compilado desde main en el commit `a17e8340` o posterior). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 20.143,6 tok/s de prefill y 232,55 tok/s de decode a 16K, greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HINT (este pack) | 35B totales / 3B activos (segun nombre) | no disponible | HINT4L/HINT8 (safetensors) | Apache 2.0 | Hugging Face, 285 descargas |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Qwen4-35B-A3B-NGRAM-HINT4XL | tabla n-gram de 20,48 mil millones de valores | no disponible | HINT4XL | no disponible en la informacion | Hugging Face (repositorio complementario) |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparativa de rendimiento con alternativas de otros autores.

## Limitaciones y advertencias

- Dependencia de hardware y software especificos: el pack requiere Apple silicon M5 con aceleradores NAX, mlx-serve y el plugin CommunityServe `qwen4_hint8` en el commit `a17e8340` o posterior; no es portable a otros backends.
- La tabla n-gram no esta incluida en este repositorio desde el 13 de diciembre de 2026; sin descargar Qwen4-35B-A3B-NGRAM-HINT4XL el modelo pierde esa componente.
- Degradacion medida frente al BF16: KLD media de 0,0402, con p99 de 0,4427 y maximo de 9,697; el 7,85 % de las posiciones no coinciden en el token mas probable.
- Las metricas de KLD incluyen rutas int8 del plugin, por lo que no aislan el efecto de los pesos cuantizados.
- La evaluacion de calidad se limita a Wikitext-2; no hay datos de MMLU, HumanEval, GSM8K ni de otros dominios.
- El alcance del recuento de parametros no esta verificado; los 35B/3B proceden del nombre del modelo base.
- No se dispone de informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni restricciones adicionales de la licencia Apache 2.0 mas alla de las estandar.
- El modelo base es de diciembre de 2026 y el pack tiene solo 285 descargas y 4 likes; el ecosistema de plugins y kernels es incipiente.

## Enlaces

- Repositorio del pack: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Tabla n-gram HINT4XL: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4XL
- Servidor mlx-serve: https://github.com/ddalcu/mlx-serve
