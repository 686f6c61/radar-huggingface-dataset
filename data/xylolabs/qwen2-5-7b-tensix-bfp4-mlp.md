# Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Tensix-BFP4-MLP es una cuantizacion de Qwen/Qwen2.5-7B realizada por Xylolabs para aceleradores Tensix de Tenstorrent (Wormhole y Blackhole). El modelo empaqueta los pesos en tiles Tensix con formatos de punto flotante en bloque (block floating point): el bloque MLP en `bfloat4_b`, la atencion en `bfloat8_b` y el resto en `bf16`, lo que reduce el peso empaquetado a 6,269 GB frente a los 9,121 GB de la variante BFP8.

El objetivo es ejecutar un modelo de 7.000 millones de parametros en NPUs Tenstorrent con baja perdida de calidad: la divergencia KL media frente a BF16 es de 0,05152 en BFP4 y 0,00133 en BFP8, medida sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano. Es relevante ahora porque demuestra que la cuantizacion a 4 bits en bloque, aplicada solo al MLP, mantiene la fidelidad de la salida (coincidencia greedy 32/32 con transformers) mientras mejora el rendimiento en decodificacion.

La ficha se centra en la variante BFP4 (`bfp4-packed/`), aunque se incluyen datos de la BFP8 cuando el autor los proporciona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen2.5 (pesos empaquetados en tiles Tensix) |
| Parametros totales | 7B (modelo base Qwen/Qwen2.5-7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16` (variante BFP4); variante BFP8 con atencion y MLP en `bfloat8_b` |
| Idiomas soportados | en (segun metadatos del modelo) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (carpetas `bfp4-packed/` y `bfp8-packed/`); repo con safetensors; conversion a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer decoder-only denso de 7.000 millones de parametros. Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento a punto flotante en bloque (BFP) orientada a los formatos nativos de Tensix (`bfloat4_b` y `bfloat8_b`), empaquetando los pesos en tiles con una precision por carpeta. En la variante BFP4 solo el bloque MLP se degrada a 4 bits; la atencion se mantiene en `bfloat8_b` y el resto en `bf16`, una eleccion que preserva la calidad de atencion y reduce el impacto en la perplejidad.

La evaluacion de fidelidad se realiza con divergencia KL sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano, y con coincidencia greedy de 32 tokens frente a transformers (32/32, PCC por capa >= 0,999813). El despliegue se hace con `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0, con decodificacion trazada simple y MTP desactivado.

## Capacidades

- Generacion de texto en ingles (idioma declarado en los metadatos).
- Razonamiento, codigo y matematicas heredados del modelo base Qwen2.5-7B.
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante tiles Tensix empaquetados.
- Conversion a BF16 para inspeccion o uso alternativo con `tensix-bfp-gptq`.
- Coincidencia greedy verificada con la implementacion de referencia en transformers (32/32).
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada (depende del modelo base y no se documenta aqui).

## Casos de uso

- Inferencia en NPUs Tenstorrent: despliegue de un LLM de 7B en Wormhole o Blackhole usando `tensix-runner`, aprovechando el empaquetado nativo en tiles y la precision BFP4 para reducir el peso a 6,269 GB.
- Servicio de generacion de texto en ingles con restricciones de memoria: la variante BFP4 ocupa un 31 % menos que BFP8 (6,269 GB frente a 9,121 GB), util en dispositivos con presupuesto de memoria ajustado.
- Evaluacion de cuantizacion en bloque: usar las metricas KL publicadas (0,05152 en BFP4, 0,00133 en BFP8) como referencia para comparar esquemas de cuantizacion en hardware Tenstorrent.
- Prototipado de pipelines de decodificacion de baja latencia: con 57,82 tok/s en tg128 y 53,67 tok/s en d4096 en un Blackhole p300c, adecuado para tareas interactivas de batch 1.
- Flujos de eficiencia energetica: 1,206 J/token en BFP4 frente a 1,686 J/token en BFP8, relevante para despliegues con limites de potencia (180 W de placa).
- Conversion y auditoria de pesos: desempaquetar a BF16 con `tensix-bfp-gptq` para validar la fidelidad frente al modelo base antes de desplegar.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c con limite de 180 W, batch 1, decodificacion trazada simple (MTP off):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.296,26 | 57,82 | 53,67 | 58,27 | 70,3 | 1,206 |
| `bfp8-packed/` | 1 | 3.811,71 | 43,33 | 41,24 | 44,02 | 74,2 | 1,686 |

Calidad frente a BF16:

| Carpeta | Formato MLP | Formato atencion | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---:|---:|
| `bfp4-packed/` | `bfloat4_b` | `bfloat8_b` | 6,269 | 0,05152 |
| `bfp8-packed/` | `bfloat8_b` | `bfloat8_b` | 9,121 | 0,00133 |

La KL se calcula sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole (probado en Blackhole p300c, TT-QuietBox 2, 1 chip, limite de 180 W).
- Peso empaquetado BFP4: 6,269 GB; BFP8: 9,121 GB (tamano del repo: 13,2 GB, incluye ambas variantes).
- VRAM estimada para inferencia en GPU convencional: no disponible; el formato esta pensado para tiles Tensix, no para CUDA.
- GPU recomendadas: no aplica; no se documenta soporte para A100, H100 ni RTX 4090.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; desempaquetado a BF16 con `tensix-bfp-gptq`.
- Rendimiento medido: prefill pp512 de 4.296,26 tok/s y decodificacion tg128 de 57,82 tok/s en BFP4 con un chip Blackhole.
- Latencia: no disponible de forma explicita; puede derivarse de los valores de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Tensix-BFP4-MLP | 7B | No disponible | Tiles Tensix, MLP `bfloat4_b`, atencion `bfloat8_b` | Apache 2.0 | Hugging Face, 119 descargas |
| Xylolabs Qwen2.5-7B-Tensix-BFP8 | 7B | No disponible | Tiles Tensix, atencion y MLP `bfloat8_b` | Apache 2.0 | Hugging Face (mismo repo) |
| Qwen/Qwen2.5-7B | 7B | No disponible en la informacion | BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes publicadas por el mismo autor y al modelo base; no se dispone de datos de otros modelos cuantizados para NPUs Tenstorrent.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,05152 frente a BF16, unas 38 veces mayor que la BFP8 (0,00133); puede degradar tareas sensibles a precision.
- Idioma declarado: solo ingles; el rendimiento en otros idiomas no esta documentado.
- Solo se documenta ejecucion en NPUs Tenstorrent; no hay soporte publicado para GPU CUDA ni para vLLM, llama.cpp u Ollama.
- El autor indica que es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.
- Los datos de rendimiento corresponden a una configuracion concreta (Blackhole p300c, batch 1, MTP off, versiones especificas de `tensix-runner` y `tensix-kernels`); otros entornos pueden variar.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; heredados del modelo base Qwen2.5-7B.
- Licencia Apache 2.0 permite uso comercial; las modificaciones se anotan en el fichero `NOTICE`.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Documento de benchmarks (BENCHMARKS.md, referenciado en la model card): https://huggingface.co/Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
