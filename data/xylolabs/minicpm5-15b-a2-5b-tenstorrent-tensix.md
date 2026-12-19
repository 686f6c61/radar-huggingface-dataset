# Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix

## Resumen

MiniCPM5-15B-A2.5B-Tenstorrent-Tensix es una exportación cuantizada en BFP8 del modelo openbmb/MiniCPM5-15B-A2.5B, empaquetada en tiles nativos de 32x32 para los aceleradores Blackhole y Wormhole de Tenstorrent. El proyecto lo mantiene Xylolabs como iniciativa comunitaria independiente, sin afiliación con Tenstorrent Inc.

El modelo base es un transformer de mezcla de expertos (MoE) con 15.000 millones de parámetros totales y 2.500 millones activos por token, lo que permite una inferencia mucho más económica que un modelo denso del mismo tamaño. Esta versión concreta resuelve el problema de ejecutar ese modelo sobre hardware Tensix: el formato BFP8 reduce el peso a 8,64 bits por parámetro (16,2 GB en total) manteniendo una fidelidad muy alta respecto al BF16 original (KL media de 0,0074 y 95,8% de acuerdo top-1).

Es relevante porque demuestra que los modelos MoE de nueva generación pueden desplegarse en aceleradores alternativos a GPU con un consumo medido de 39,9 W en decodificación y 3,37 J por token en un chip Blackhole p300c, abriendo la puerta a inferencia en entornos de borde y a arquitecturas no CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 15B |
| Parametros activos | 2,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b, tiles 32x32); embeddings, routers y normalizacion en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tiles Tensix nativos) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer con arquitectura MoE: de los 15.000 millones de parámetros totales, solo 2.500 millones se activan por token, lo que reduce el coste computacional de la inferencia sin sacrificar la capacidad de representación de un modelo grande. No se dispone de información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La contribución técnica de esta exportación es la cuantización BFP8 (bfloat8_b) empaquetada en tiles de 32x32 nativos de Tensix, compatible con los chips Blackhole y Wormhole. Las capas de embedding de tokens, los routers del MoE y las capas de normalización se mantienen en BF16 para preservar la precisión en los puntos críticos del modelo. El resultado ocupa 16,201 GB con 8,64 bits por peso (contando el embedding en BF16), y la validación frente al BF16 original reporta una KL media de 0,007404, un 95,8% de acuerdo top-1 y 38/40 respuestas correctas en un conjunto de 40 elementos, idéntico al BF16.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y respuesta a preguntas de conocimiento general (el ejemplo de la model card es "How do tides work?").
- Capacidad de mezcla de expertos con enrutamiento dinámico, lo que permite un rendimiento por token propio de un modelo de 2,5B activos.
- Ejecución en hardware Tensix mediante `tensix-runner` con trazado de decodificación (`--trace`).
- Inferencia con cuantización BFP8 de alta fidelidad (mínimo PCC por capa de 0,99998 en la validación publicada).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: el formato de tiles 32x32 está pensado para ejecutarse directamente sobre chips Blackhole y Wormhole con `tensix-runner`, evitando la dependencia de CUDA y aprovechando el bajo consumo del chip (39,9 W en decodificación).
- Despliegue en entornos de borde con restricciones energéticas: los 3,37 J por token medidos en un Blackhole p300c lo hacen adecuado para aplicaciones donde el presupuesto de energía es crítico, como dispositivos embebidos o servidores de baja potencia.
- Servicio de generación de texto bilingüe inglés-chino: el modelo soporta ambos idiomas, por lo que puede usarse en asistentes o pipelines de contenido que requieran alternar entre inglés y chino.
- Evaluación de cuantización en producción: al publicarse métricas de KL, acuerdo top-1 y PCC por capa, este checkpoint sirve como referencia para validar pipelines de cuantización BFP8 sobre modelos MoE antes de desplegarlos.
- Investigación en arquitecturas alternativas a GPU: permite comparar el rendimiento de un MoE de 15B activando 2,5B sobre Tensix frente a GPU, con datos medidos de throughput (133 tok/s en prefill pp512 y 11,4-11,6 tok/s en decodificación tg128).
- Prototipado de aplicaciones de razonamiento ligero: con 2,5B parámetros activos y un peso total de 16,2 GB, cabe en memoria de un único chip Blackhole p300c y permite iterar sobre prompts y flujos de generación sin grandes clústeres.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (batch 1, decodificación trazada, relojes de fábrica, `ttnn 0.83.0`, media de 3 ejecuciones):

| Metrica | Valor |
|---|---|
| Prefill pp512 | 133 tok/s |
| Decodificación tg128 d0 | 11,4 tok/s |
| Decodificación tg128 d4096 | 11,6 tok/s |
| Potencia en decodificación | 39,9 W |
| Energía por token | 3,37 J/token |
| Greedy-32 | 31+1/32 |
| PCC mínimo por capa | 0,99998 |

Calidad de la cuantización frente al BF16 original:

| Metrica | Valor |
|---|---|
| KL media a BF16 | 0,007404 |
| Acuerdo top-1 | 95,8% |
| Respuestas correctas (40 items) | 38/40 (BF16: 38/40) |
| Bits por peso | 8,64 |
| Tamano | 16,201 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM equivalente: 16,2 GB de pesos en BFP8; al ejecutarse sobre Tensix, la memoria se gestiona en la memoria del chip, no en VRAM de GPU.
- GPU recomendadas: no aplica; el checkpoint está empaquetado para aceleradores Tenstorrent Blackhole y Wormhole, no para GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: no disponible; el formato de tiles 32x32 de Tensix no es directamente ejecutable en GPU convencionales.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre `ttnn 0.83.0`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 133 tok/s en prefill pp512 y 11,4-11,6 tok/s en decodificación tg128 sobre un Blackhole p300c, con 39,9 W de consumo y 3,37 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Tenstorrent-Tensix (BFP8) | 15B | 2,5B | no disponible | Apache 2.0 | Tensix (Blackhole, Wormhole) |
| openbmb/MiniCPM5-15B-A2.5B (BF16) | 15B | 2,5B | no disponible | Apache 2.0 | GPU / CPU |
| Otros MoE de ~15B con ~2-3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más relevante es con el modelo base en BF16: misma arquitectura y parámetros, pero esta versión reduce el peso a 8,64 bits por parámetro con una pérdida mínima de calidad (KL 0,0074, 95,8% de acuerdo top-1) y habilita la ejecución en hardware Tensix. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint está empaquetado específicamente para Tensix (Blackhole y Wormhole); no es ejecutable en GPU o CPU sin reconversión.
- Solo soporta inglés y chino; no hay evidencia de capacidades multilingües adicionales.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento; no deben asumirse.
- La cuantización BFP8 introduce una pérdida pequeña pero no nula frente al BF16 (KL media 0,0074); en aplicaciones sensibles a la precisión conviene validar con el conjunto de evaluación propio.
- El proyecto es una iniciativa comunitaria independiente de Xylolabs, no afiliada ni respaldada por Tenstorrent Inc.; el soporte y mantenimiento dependen del autor.
- No se dispone de información sobre sesgos, riesgo de alucinación ni longitud de contexto máxima en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribución y el archivo NOTICE incluido en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix/blob/main/accuracy-by-size.csv
