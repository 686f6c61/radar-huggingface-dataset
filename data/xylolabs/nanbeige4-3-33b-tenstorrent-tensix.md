# Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix

## Resumen

Nanbeige4.3-33B-Tenstorrent-Tensix es una version cuantizada del modelo Nanbeige/Nanbeige4.3-33B de 33.000 millones de parametros, publicada por Xylolabs y empaquetada especificamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El objetivo es ejecutar un modelo de lenguaje de gran tamano sobre NPUs de Tenstorrent con pesos en formato de bloque de punto flotante `bfloat4_b` (BFP4), reduciendo el peso del repositorio a 22,1 GB.

La cuantizacion se aplica unicamente a las capas de atencion y MLP, mientras que el resto de pesos permanece en `bf16`. Segun la model card, la divergencia media medida como KL frente al modelo en BF16 es de 0,0702 sobre 16.220 posiciones de WikiText-2 y Wikipedia en coreano. Es un proyecto de comunidad independiente, no afiliado a Tenstorrent Inc., y mantiene la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (etiqueta `llama` en el repo); detalles internos no disponibles |
| Parametros totales | 33.000 millones (heredados del modelo base Nanbeige4.3-33B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en atencion y MLP; resto en `bf16` |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`); desempaquetable a BF16 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Nanbeige4.3-33B, que segun las etiquetas del repositorio sigue una arquitectura de tipo Llama. La innovacion principal de esta version es el formato de cuantizacion BFP4 (block floating point de 4 bits) aplicado a las matrices de atencion y MLP, con el resto de componentes en BF16. Los pesos se empaquetan como tiles especificos de Tensix para su ejecucion directa sobre NPUs de Tenstorrent mediante el stack tt-metal / TT-NN y el runner `tensix-runner`.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. La cuantizacion se genero con la herramienta `tensix-bfp-gptq` de Xylolabs y la model card reporta una KL media de 0,0702 respecto a BF16 medida sobre 16.220 posiciones de WikiText-2 test y Wikipedia en coreano.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base de 33B; no se detallan en la model card).
- Ejecucion sobre hardware Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner` y kernels `tensix-kernels`.
- Desempaquetado a BF16 para inspeccion o ejecucion en otros entornos mediante `tensix-bfp-gptq`.
- Soporte de tool calling, agentes, vision o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en NPUs Tenstorrent: el formato empaquetado permite ejecutar un modelo de 33B en un unico chip Blackhole p300c con 91,1 W de consumo y 3,976 J/token, util en entornos con restricciones de potencia.
- Servicio de generacion de texto en ingles y chino: el modelo cubre tareas de redaccion, resumen y respuesta a preguntas en ambos idiomas.
- Despliegue en infraestructura Tenstorrent existente: equipos con TT-QuietBox 2 o tarjetas Wormhole/Blackhole pueden servir el modelo sin necesidad de GPUs NVIDIA.
- Evaluacion de cuantizacion BFP4: investigadores pueden comparar la calidad del modelo cuantizado frente al BF16 usando la metrica KL reportada (0,0702) como referencia.
- Prototipado de pipelines de inferencia de bajo consumo: con 22,62 tok/s en decode y 711,76 tok/s en prefill pp512 sobre un chip, es adecuado para cargas interactivas de baja concurrencia.
- Generacion de codigo y asistencia tecnica en entornos de desarrollo con hardware Tenstorrent, siempre que se valide la calidad tras la cuantizacion.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W, batch 1, decode trazado sin MTP):

| Metrica | Valor |
|---|---:|
| Prefill pp512 (tok/s) | 711,76 |
| Decode tg128 (tok/s) | 22,62 |
| Decode d4096 (tok/s) | 21,18 |
| Decode sostenido tg (tok/s) | 22,92 |
| Potencia (W) | 91,1 |
| Energia (J/token) | 3,976 |
| KL media vs BF16 | 0,0702 |

La coincidencia greedy-32 con transformers es de 30+2/32 y la PCC por capa es >= 0,999993. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole, Blackhole); probado en Blackhole p300c con limite de placa de 180 W.
- Tamano del repositorio empaquetado: 22,1 GB, lo que permite cargarlo en un unico chip Blackhole.
- No esta pensado para GPU consumer; no se reportan requisitos de VRAM para CUDA.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga via `hf download` incluyendo `bfp4-packed/*`.
- Desempaquetado a BF16 con `tensix-bfp-gptq` para otros entornos.
- Throughput medido: 711,76 tok/s en prefill pp512 y 22,62 tok/s en decode tg128 con batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-33B-Tenstorrent-Tensix | 33B (BFP4 en atencion/MLP) | no disponible | Apache 2.0 | Hugging Face (143 descargas) |
| Nanbeige/Nanbeige4.3-33B (base) | 33B | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos de 33B cuantizados para NPU | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia de KL de 0,0702 frente a BF16; puede degradar tareas sensibles a precision.
- Solo soporta ingles y chino; no hay soporte multilingue amplio declarado.
- La model card no detalla sesgos, riesgo de alucinacion ni limitaciones de contexto del modelo base.
- Requiere hardware Tenstorrent Tensix y el stack tt-metal/TT-NN 0.83.0; no es ejecutable directamente en GPU convencional sin desempaquetar a BF16.
- Proyecto de comunidad independiente, no afiliado ni respaldado por Tenstorrent Inc.
- El modelo base y esta cuantizacion usan licencia Apache 2.0, permisiva para uso comercial, pero deben respetarse las notas de modificaciones en `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
