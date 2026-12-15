# OhRats/Qwen4-35B-A3B-STCQuant

## Resumen

OhRats/Qwen4-35B-A3B-STCQuant es una cuantizacion del modelo Qwen/Qwen4-35B-A3B publicada por el usuario OhRats en diciembre de 2026. Emplea una tecnica propia denominada STCQuant (Spherical Tail-Biting Trellis Quantization), que combina una rotacion FWHT-128 por bloques con una codificacion en trellis de 16 estados y 4 bits de memoria (nu=4), con un ancho fijo de 35 bytes por cada 128 pesos (2,1875 bits por peso). El resultado empaqueta los 55,96B parametros del modelo base (35B de nucleo MoE, 20,48B de Engram y 2B de MTP) en 21,28 GB, una reduccion de 5,34x frente a los 113,60 GB del BF16 original.

La relevancia practica es que el checkpoint completo cabe en una unica GPU de 24 GB, manteniendo el tronco denso, los routers y los embeddings en BF16 y cuantizando solo los expertos MoE enrutados (32,21B) y los 128 shards Engram de nivel 1 y 2. El autor reporta verificacion formal en Lean 4 (334 teoremas) y proporciona kernels de referencia en C++/CUDA y CPU, aunque los pesos usan un formato safetensors propio (stc2_m, stc2_scale, stc2_s0) que no es compatible con GGUF estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos) + modulo Engram y cabeza MTP; cuantizacion en trellis tail-biting |
| Parametros totales | 55,96B (35B nucleo MoE + 20,48B Engram + 2B MTP) |
| Parametros activos | 2,328B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STC2 fijo a 2,1875 bpw (tronco denso, routers y embeddings en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors con claves STCQuant (stc2_m, stc2_scale, stc2_s0); no compatible con GGUF estandar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 35B de nucleo, 2,328B parametros activos por token y un enrutado de 8/256 expertos. Sobre ese nucleo, el autor anade 20,48B parametros en 128 shards Engram de nivel 1 y 2 (n-gramas) y una cabeza MTP de 2B. La cuantizacion STCQuant rota cada bloque de D=128 pesos mediante FWHT-128 aleatorizado y codifica el resultado sobre un trellis tail-biting de 16 estados con nu=4, emitiendo 35 bytes por cada 128 pesos. El tronco denso, los routers y los embeddings de tokens se mantienen en BF16, lo que el autor justifica con un margen KKT de +2,50 bpw para el enrutado 8/256.

No se dispone de informacion sobre los datos de entrenamiento del modelo base ni sobre si la cuantizacion se calibro con un conjunto de datos. El autor indica que la medicion se realizo sobre el BF16 crudo con H_self autogenerado sin dataset y con water-filling KKT en el enrutado. La verificacion formal en Lean 4 cubre 334 teoremas, segun la model card.

## Capacidades

- Generacion de texto autoregresiva con enrutado MoE disperso (8/256 expertos).
- Razonamiento de multiples pasos y resolucion de problemas matematicos (GSM8K reportado en la model card).
- Generacion de codigo y tareas de lenguaje natural, heredadas del modelo base.
- Cabeza MTP (Multi-Token Prediction) que permite decodificacion especulativa con hasta 4 tokens adicionales, segun los resultados de rendimiento del autor.
- Modulo Engram de n-gramas para memoria de contexto extendida (128 shards de nivel 1 y 2).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking o etiquetas think: no disponible.

## Casos de uso

- Despliegue en GPU de consumo de 24 GB: el checkpoint completo ocupa 21,28 GB, por lo que cabe en una RTX 3090, RTX 4090 o similar y permite ejecutar el modelo Qwen4-35B-A3B sin infraestructura de centro de datos.
- Inferencia de bajo coste en produccion: con 2,328B parametros activos por token y 209 tok/s en RTX 3090 (B=1), es adecuado para servicios de generacion de texto con requisitos de latencia moderados.
- Procesamiento por lotes en CPU: los kernels SSSE3 reportan 26,4 tok/s con 4 hilos y 47,3 tok/s con 8 hilos en un Ryzen 7 5700X, lo que permite ejecutar el modelo en entornos sin GPU para tareas offline.
- Investigacion sobre cuantizacion de MoE: el checkpoint sirve como referencia reproducible de la tecnica STCQuant, con frontera Pareto y metricas de NMSE por experto y por shard Engram.
- Evaluacion de decodificacion especulativa con MTP: la cabeza MTP de 2B permite medir ganancias de throughput (743 tok/s en B=4 con MTP-4 frente a 650 tok/s sin MTP en RTX 3090).
- Razonamiento matematico en entornos con memoria limitada: el modelo mantiene un 94,82% de Top-1 en GSM8K a tasa R2.00 con 16,89 GB totales, lo que lo hace viable para tareas de matematicas en una sola GPU.
- Servicio multiusuario con batching: el throughput escala a 1.287 tok/s con B=8 en RTX 3090, adecuado para servir a varios usuarios concurrentes en una unica tarjeta.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre el BF16 crudo de Qwen/Qwen4-35B-A3B con H_self autogenerado y water-filling KKT en el enrutado:

| Tasa | Nucleo | Total | WT103 PPL | WT103 KL | WT103 Top-1 | WT103 Top-p | GSM8K Top-1 | GSM8K Top-p |
|---|---|---|---|---|---|---|---|---|
| BF16 | 70,0 GB | 113,6 GB | 5,445 | 0,000 | 100,0% | 100,0% | 100,0% | 100,0% |
| R1.50 | 8,99 GB | 13,81 GB | 8,542 | 0,673 | 69,91% | 86,32% | 92,18% | 93,71% |
| R2.00 | 10,79 GB | 16,89 GB | 6,895 | 0,397 | 77,09% | 91,30% | 94,82% | 96,91% |
| R2.50 | 12,59 GB | 19,34 GB | 6,164 | 0,263 | 80,51% | 94,50% | 95,31% | 97,60% |
| R3.00 | 14,48 GB | 21,86 GB | 5,886 | 0,162 | 83,63% | 96,46% | 97,02% | 98,72% |
| R3.50 | 16,44 GB | 25,10 GB | 5,652 | 0,106 | 87,93% | 97,60% | 97,41% | 99,04% |

El build publicado (stc2-2.19, 21,28 GB) se situa entre las tasas R2.00 y R2.50 en calidad. El autor indica que los benchmarks de razonamiento (AIME25, GPQA-Diamond, LiveCodeBench v6) no se han ejecutado todavia sobre estos checkpoints.

Throughput medido:

| Plataforma | Configuracion | Throughput |
|---|---|---|
| RTX 3090 (SWAR-DP4A) | B=1 | 209 tok/s |
| RTX 3090 (SWAR-DP4A) | B=4 | 743 tok/s (650 tok/s con MTP-4) |
| RTX 3090 (SWAR-DP4A) | B=8 | 1.287 tok/s |
| CPU SSSE3 (Ryzen 7 5700X) | 4 hilos, B=1 | 26,4 tok/s |
| CPU SSSE3 (Ryzen 7 5700X) | 8 hilos, B=1 | 47,3 tok/s |
| CPU SSSE3 (Ryzen 7 5700X) | 8 hilos, MTP-4 | 68,3 tok/s |

## Requisitos de hardware

- VRAM estimada: 21,28 GB para el checkpoint completo en STC2; el tronco denso en BF16 ocupa aproximadamente 15,68 GB y los shards Engram en STC2 unos 5,60 GB.
- GPU recomendadas: RTX 3090, RTX 4090 o cualquier GPU con 24 GB o mas; el autor reporta mediciones en RTX 3090.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 3090, RTX 4090, RTX A5000). No cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: el formato safetensors STCQuant no es compatible con GGUF estandar, por lo que no funciona directamente con llama.cpp, Ollama o vLLM sin adaptacion. El autor proporciona kernels de referencia en C++/CUDA (SWAR-DP4A), CPU (SSSE3) y una integracion GGML_TYPE_STC2 (block_stc2) en el repositorio OhRats-Technologies/stcquant.
- Latencia y throughput: 209 tok/s (B=1) y 1.287 tok/s (B=8) en RTX 3090; 26,4 a 68,3 tok/s en CPU de 8 hilos segun configuracion.

## Comparativa con modelos similares

Comparativa de tamano de checkpoint del mismo modelo base Qwen4-35B-A3B:

| Release | Nucleo | Engram | Total | Licencia |
|---|---|---|---|---|
| Base BF16 (Qwen/Qwen4-35B-A3B) | 72,64 GB | 40,96 GB (BF16) | 113,60 GB | Apache 2.0 |
| ISTA-DASLab GSQ-RCO IQ2_S (Engram BF16) | 13,39 GB | 40,96 GB (BF16) | 54,35 GB | no disponible |
| ISTA-DASLab GSQ-RCO IQ2_S (Engram Q8_0) | 13,39 GB | 21,76 GB (Q8_0) | 35,15 GB | no disponible |
| Unsloth Dynamic GGUF UD-IQ1_S | 9,78 GB | 11,52 GB (IQ4_NL) | 21,30 GB | no disponible |
| OhRats STCQuant stc2-2.19 | ~15,68 GB (tronco BF16) | ~5,60 GB (STC2) | 21,28 GB | Apache 2.0 |

Frente a UD-IQ1_S, STCQuant ocupa practicamente el mismo espacio total (21,28 frente a 21,30 GB) pero mantiene el tronco denso en BF16 y reporta NMSE de 0,0829 en expertos y 0,0854 en Engram. No se dispone de comparativas de calidad (PPL, GSM8K) para los otros releases en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: los pesos usan un safetensors con claves STCQuant (stc2_m, stc2_scale, stc2_s0) y no son compatibles con GGUF estandar; requieren los kernels del repositorio OhRats-Technologies/stcquant o una integracion GGML_TYPE_STC2.
- Sin benchmarks de razonamiento: AIME25, GPQA-Diamond y LiveCodeBench v6 no se han medido sobre estos checkpoints, por lo que no hay evidencia publicada de su rendimiento en tareas de razonamiento complejo.
- Perdida de calidad medible: a tasa R2.00 el WT103 Top-1 cae al 77,09% frente al 100% del BF16; el build publicado se situa en ese rango, con un KL de 0,397.
- Idiomas soportados no disponibles: la model card no documenta la cobertura linguistica del modelo base.
- Longitud de contexto no disponible: no se especifica la ventana de contexto del modelo base ni del checkpoint cuantizado.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion agresiva (2,1875 bpw) puede amplificarlo en tareas de conocimiento factual.
- Licencia Apache 2.0: permite uso comercial, pero hereda las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, y publicado en diciembre de 2026: no hay validacion independiente de la comunidad.
- Dependencia de kernels especificos: el rendimiento reportado se obtiene con los kernels SWAR-DP4A (CUDA) y SSSE3 (CPU) del autor; sin ellos, la inferencia puede ser inviable o muy lenta.

## Enlaces

- Hugging Face: https://huggingface.co/OhRats/Qwen4-35B-A3B-STCQuant
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub (kernels y verificacion Lean 4): https://github.com/OhRats-Technologies/stcquant
- Repositorio de teoremas Lean 4: https://github.com/OhRats-Technologies/stcquant
