# Xylolabs/clef-Tensix-BFP4-MLP

## Resumen

Clef-Tensix-BFP4-MLP es una version cuantizada de Cloudflare/clef, un modelo de decision y clasificacion de texto, empaquetada en el formato nativo de las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole) por parte de Xylolabs, un proyecto comunitario independiente. El modelo conserva la funcionalidad del original (clasificacion de texto y seleccion entre opciones permitidas) pero sustituye los pesos de la MLP por bloques en `bfloat4_b` y los de atencion y DeltaNet por `bfloat8_b`, dejando el resto en `bf16`.

La relevancia de esta ficha es que permite ejecutar el modelo sobre aceleradores Tenstorrent con un coste de memoria reducido: el paquete completo ocupa 23,371 GB en disco y alcanza una divergencia KL media de 0,00939 frente a BF16 sobre 44 registros (55 preguntas, entre 152 y 16.384 tokens). El modelo base soporta ingles y coreano, tiene licencia Apache 2.0 y se distribuye como `safetensors` con codigo personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y DeltaNet, cuantizada por bloques; no disponible el detalle completo de capas |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; los benchmarks cubren hasta 16.384 tokens |
| Tipos de cuantizacion | `bfloat4_b` (MLP), `bfloat8_b` (atencion y DeltaNet), `bf16` (resto) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` empaquetados como tiles Tensix en `bfp4-packed/` |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef es un modelo de decision y clasificacion de texto que, segun la model card, incorpora mecanismos de atencion y DeltaNet. La version de Xylolabs aplica una cuantizacion por bloques de punto flotante (block floating point, BFP) especifica para Tensix: la MLP se almacena en `bfloat4_b`, las capas de atencion y DeltaNet en `bfloat8_b` y el resto en `bf16`. Los pesos se empaquetan como tiles Tensix en el directorio `bfp4-packed/`, y pueden desempaquetarse a BF16 mediante la herramienta `tensix-bfp-gptq`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La cuantizacion se valida mediante KL media frente a BF16 (0,00939 sobre 44 registros y 55 preguntas) y mediante coincidencia greedy-32 con `transformers` (32/32) y correlacion PCC por capa mayor o igual a 0,999992 en configuraciones de 1, 2 y 4 chips.

## Capacidades

- Clasificacion de texto y seleccion entre opciones permitidas (decision model).
- Razonamiento de opcion multiple sobre contextos de hasta 16.384 tokens en los benchmarks publicados.
- Ejecucion nativa sobre NPU Tenstorrent (Wormhole y Blackhole) mediante `tt-metal` y `ttnn`.
- Desempaquetado a BF16 para ejecucion en GPU o CPU con `transformers`.
- Soporte de ingles y coreano.
- No se menciona soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Clasificacion de texto en produccion sobre NPU Tenstorrent: el modelo puede desplegarse en Wormhole o Blackhole para tareas de etiquetado y decision con bajo consumo energetico (4,116 J/token en 1 chip Blackhole).
- Evaluacion de opciones multiples en pipelines de evaluacion: la salida de distribuciones sobre opciones permitidas permite medir accuracy y KL frente a BF16 en conjuntos de hasta 16.384 tokens.
- Filtrado y enrutado de consultas en ingles y coreano: el modelo puede decidir entre categorias predefinidas en un sistema de atencion o moderacion.
- Inferencia en entornos con restricciones de memoria: el empaquetado BFP4 reduce el peso en disco a 23,371 GB, lo que facilita el despliegue en nodos con NPU de memoria limitada.
- Escalado multi-chip: con 4 chips Blackhole se alcanzan 2.094,75 tok/s en prefill (pp512) y 45,60 tok/s en decode (tg128), adecuado para cargas de clasificacion por lotes.
- Validacion de cuantizacion: sirve como referencia para comparar tecnicas de cuantizacion BFP frente a BF16 en tareas de decision.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decode trazado sin MTP:

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 972,41 | 18,39 | 18,03 | 18,86 | 77,6 | 4,116 |
| 2 | 1.426,32 | 28,48 | 28,06 | 29,81 | 143,6 | 4,819 |
| 4 | 2.094,75 | 45,60 | 44,98 | 48,42 | 271,3 | 5,602 |

Fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,00939 |
| Registros evaluados | 44 (55 preguntas, 152 a 16.384 tokens) |
| Coincidencia greedy-32 con transformers | 32/32 |
| PCC por capa (1c/2c/4c) | >= 0,999992 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible de forma verificada; el paquete empaquetado ocupa 23,371 GB en disco.
- GPU recomendadas: no aplica de forma nativa; el modelo esta pensado para NPU Tenstorrent Wormhole y Blackhole (p300c con limite de placa de 180 W en las pruebas).
- Consumer GPU: no se documenta; el desempaquetado a BF16 permitiria ejecucion en GPU, pero no se especifican requisitos.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; alternativa de desempaquetado a BF16 con `tensix-bfp-gptq` para `transformers`.
- Latencia y throughput: ver tabla de benchmarks (18,39 a 45,60 tok/s en decode segun numero de chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/clef-Tensix-BFP4-MLP | no disponible | hasta 16.384 tokens en benchmarks | Apache 2.0 | Hugging Face, formato Tensix BFP4 |
| Cloudflare/clef (base) | no disponible | no disponible | Apache 2.0 | Hugging Face, BF16 |
| Otros modelos de clasificacion | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,00939 frente a BF16; en tareas sensibles puede ser necesario validar con el conjunto de evaluacion propio.
- El modelo esta orientado a clasificacion y decision, no a generacion abierta de texto.
- Idiomas limitados a ingles y coreano.
- Requiere codigo personalizado (`custom-code`) y el stack `tensix-runner`/`tensix-kernels` para ejecucion nativa en Tensix.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache 2.0 con modificaciones documentadas en `NOTICE` y scripts auxiliares bajo `CODE_LICENSE`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Cloudflare/clef
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/clef-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: https://huggingface.co/Xylolabs/clef-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
