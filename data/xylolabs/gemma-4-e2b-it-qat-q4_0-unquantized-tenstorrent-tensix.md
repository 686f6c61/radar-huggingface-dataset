# Xylolabs/gemma-4-E2B-it-qat-q4_0-unquantized-Tenstorrent-Tensix

## Resumen

Gemma-4-E2B-it-qat-q4_0-unquantized empaquetado para Tenstorrent Tensix es una redistribución de los pesos del modelo instruct de Google (familia Gemma 4, variante E2B, cuantizada con QAT q4_0 y desquantizada a precisión completa) adaptados por Xylolabs para ejecutarse en aceleradores NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante kernels `tt-metal`/`ttnn` y el runner `tensix-runner`. El objetivo es ofrecer una ruta de inferencia local en hardware no-NVIDIA con pesos preempaquetados en tiles Tensix y formato block-floating-point (`bfloat4_b` y `bfloat8_b`).

Es relevante porque la familia Gemma 4 E2B está etiquetada como `any-to-any` (capacidades de texto, imagen y audio), y este paquete proporciona dos niveles de precisión empaquetados (`bfp4-mlp-packed` y `bfp8-packed`) con métricas de degradación medidas (KL y top-1) y rendimiento de prefill/decode sobre Blackhole, lo que permite evaluar el compromiso entre tamaño, calidad y velocidad en un NPU concreto. El repositorio ocupa 10,6 GB y se publica bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4 (variante E2B instruct); empaquetado en tiles Tensix con block-floating-point |
| Parametros totales | No disponible (la nomenclatura E2B indica "effective 2B", pero el numero exacto no se publica en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (MLP) y `bfloat8_b` (atencion/MLP) en formato block-floating-point empaquetado; `bf16` para head, embeddings, audio y vision |
| Idiomas soportados | No disponibles en la ficha; las metricas de calidad cubren posiciones de chat en ingles y coreano |
| Licencia | Apache 2.0 (modificaciones anotadas en `NOTICE`) |
| Formato de pesos | Safetensors y carpetas empaquetadas `bfp4-mlp-packed/` y `bfp8-packed/` (con opcion de desempaquetar a `bf16` para Transformers) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it-qat-q4_0-unquantized`, un modelo instruct de la familia Gemma 4 con cuantizacion consciente de cuantizacion (QAT) en `q4_0` que aqui se presenta en su version desquantizada y posteriormente rempaquetada por Xylolabs. La distribucion incluye dos carpetas de precision: una que mantiene atencion y MLP en `bfloat8_b`, y otra que baja el MLP a `bfloat4_b` mientras conserva la atencion en `bfloat8_b`; en ambas, head, embeddings y las torres de audio y vision permanecen en `bf16`.

La innovacion principal de este paquete no es de entrenamiento del modelo base, sino de despliegue: los pesos se reorganizan en tiles Tensix (`tt-metal`/`ttnn`, kernels de `tensix-kernels` y `tt-forge`) con precision block-floating-point por bloque, de modo que el NPU ejecuta directamente las matrices sin conversiones intermedias. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion instruct (variante `-it`).
- Entrada multimodal `any-to-any`: imagen, audio y texto, con ejecucion de imagen y audio en Blackhole mediante `tensix-runner` v0.4.0 o superior.
- Razonamiento y codigo: capacidades heredadas del modelo base Gemma 4 E2B; no hay benchmarks detallados en la informacion disponible.
- Soporte multilingue parcial: las metricas de calidad se evaluan sobre texto en ingles y coreano.
- Ejecucion en aceleradores Tenstorrent Wormhole y Blackhole a traves de `tensix-runner`.
- Flujo de trabajo orientado a agentes: la model card incluye un prompt de "quickstart with agents" para lanzar el modelo desde un agente de codigo.
- Opcion de desempaquetado a `bf16` para uso en Transformers (`python -m tensix_bfp.packed unpack`).

## Casos de uso

- Inferencia local en NPU Tenstorrent: ejecutar un modelo instruct multimodal en Wormhole o Blackhole sin GPU NVIDIA, usando las carpetas empaquetadas directamente con `tensix-runner` y los kernels `tensix-kernels`.
- Evaluacion de compromiso calidad/velocidad en hardware Tensix: comparar `bfp4-mlp-packed` (8,547 GB empaquetados, KL 0,06007) frente a `bfp8-packed` (9,326 GB, KL 0,00154) para decidir la configuracion de produccion segun tolerancia a degradacion.
- Prototipado multimodal en borde: aprovechar las entradas de imagen y audio para tareas de descripcion o respuesta a consultas sobre contenido audiovisual, ejecutando en Blackhole con soporte `--image` y `--audio`.
- Despliegue de bajo consumo energetico: en Blackhole con 1 chip, `bfp4-mlp-packed` consume 53,0 W y 0,502 J/tok en decode sostenido, lo que resulta adecuado para entornos con restricciones termicas o de energia.
- Integracion en pipelines de servidores multi-chip: escalar de 1 a 2 o 4 chips Blackhole para aumentar throughput (hasta 121,03 tok/s sostenidos con 4 chips en `bfp4-mlp-packed`).
- Investigacion en cuantizacion block-floating-point: usar los pesos y las metricas KL/top-1 publicadas (7.968 posiciones de chat en ingles y coreano) como linea base reproducible para estudiar precisiones `bfloat4_b` y `bfloat8_b`.
- Portabilidad a Transformers: desempaquetar a `bf16` y ejecutar el modelo en GPUs convencionales para depuracion o comparacion frente al despliegue en Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos publicados son metricas de fidelidad de cuantizacion y rendimiento de inferencia en Blackhole.

| Carpeta | Precision | Tamano empaquetado (GB) | KL medio | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-mlp-packed/` | MLP `bfloat4_b`, atencion `bfloat8_b`, head/embeddings/audio/vision `bf16` | 8.547 | 0.06007 | 88.34 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`, head/embeddings/audio/vision `bf16` | 9.326 | 0.00154 | 98.23 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W, batch 1, decode trazado simple con MTP desactivado, `tensix-runner` del 2026-12-15 al 2026-12-18 sobre TT-NN 0.83.0):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-mlp-packed/` | 1 | 3.984,31 | 90,61 | 89,79 | 105,68 | 53,0 | 0,502 |
| `bfp4-mlp-packed/` | 2 | 5.612,81 | 95,90 | 97,00 | 118,40 | 96,5 | 0,815 |
| `bfp4-mlp-packed/` | 4 | 5.337,40 | 104,87 | 100,74 | 121,03 | 178,2 | 1,472 |
| `bfp8-packed/` | 1 | 4.522,98 | 79,37 | 83,24 | 98,59 | 63,8 | 0,647 |
| `bfp8-packed/` | 2 | 3.525,96 | 96,60 | 82,79 | 109,60 | 101,3 | 0,924 |
| `bfp8-packed/` | 4 | 3.714,77 | 99,56 | 97,45 | 116,77 | 185,1 | 1,585 |

La model card indica que `bfp4-mlp-packed` ahorra 0,8 GB y decodifica entre un 7 y un 14 % mas rapido en un solo chip, a costa de un KL de 0,0601 frente a 0,0015. Tambien se reporta que greedy-32 coincide con Transformers (`32/32`, PCC por capa >= 0,999969).

## Requisitos de hardware

- Acelerador obligatorio para el despliegue empaquetado: Tenstorrent Tensix, arquitecturas Wormhole o Blackhole. No esta previsto ejecutar las carpetas empaquetadas en GPU NVIDIA o AMD directamente.
- Memoria: el repositorio completo ocupa 10,6 GB; cada carpeta empaquetada pesa 8,547 GB (`bfp4-mlp-packed`) o 9,326 GB (`bfp8-packed`). No se especifica la VRAM o memoria de dispositivo requerida por chip.
- Escalado: soporte medido de 1, 2 y 4 chips Blackhole (TT-QuietBox 2); el prefill maximo medido es 5.612,81 tok/s con 2 chips, y el decode sostenido maximo es 121,03 tok/s con 4 chips.
- Consumo: 53,0 W (1 chip, `bfp4-mlp-packed`) hasta 185,1 W (4 chips, `bfp8-packed`), con 0,502 a 1,585 J/tok.
- Software de despliegue: `tensix-runner` (v0.4.0 o superior para imagen y audio), `tensix-kernels` (rama v0.4.0) y TT-NN 0.83.0; el primer arranque compila los kernels. Existe un atajo `otensix run gemma4-it-qat:e2b`.
- Opcion alternativa: desempaquetar a `bf16` y ejecutar con Transformers (`tensix_bfp.packed unpack`), sin datos de rendimiento publicados para ese camino.
- Latencia y throughput: ver tabla de benchmarks (prefill pp512 de 3.525,96 a 5.612,81 tok/s; decode tg128 de 79,37 a 104,87 tok/s segun configuracion y numero de chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-qat-q4_0-unquantized-Tenstorrent-Tensix | No disponible | No disponible | bfp4-mlp / bfp8 empaquetado Tensix | Apache 2.0 | Hugging Face, repo 10,6 GB |
| google/gemma-4-E2B-it-qat-q4_0-unquantized | No disponible | No disponible | Desquantizado (base del anterior) | No disponible en la informacion proporcionada | Hugging Face |
| Otros modelos Gemma 4 E2B cuantizados | No disponible | No disponible | GGUF / safetensors | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados comparativos frente a modelos de terceros de la misma categoria; las unicas cifras publicadas son las diferencias internas entre las dos carpetas de precision (`bfp4-mlp` frente a `bfp8`).

## Limitaciones y advertencias

- El despliegue empaquetado esta atado a Tenstorrent Tensix (Wormhole/Blackhole) y a versiones concretas de software (`tensix-runner` >= v0.4.0 para imagen y audio, `tensix-kernels` v0.4.0, TT-NN 0.83.0); el primer arranque requiere compilar kernels.
- La variante `bfp4-mlp-packed` degrada notablemente la fidelidad: KL 0,06007 y top-1 de 88,34 % frente a 0,00154 y 98,23 % en `bfp8-packed`. Para tareas sensibles a precision conviene usar la carpeta `bfp8`.
- Las metricas de calidad se calcularon sobre 7.968 posiciones de chat en ingles y coreano (WikiText-2 y Wikipedia en coreano); no hay evaluacion documentada en castellano ni en otros idiomas.
- No se publican resultados de benchmarks estandar ni evaluaciones de sesgo o alucinacion en la informacion disponible.
- Riesgo de alucinacion habitual en modelos instruct de tamano efectivo pequeño (E2B); sin datos especificos publicados para esta variante.
- La licencia del paquete es Apache 2.0 con modificaciones anotadas en `NOTICE`, pero la licencia del modelo base no se detalla en la informacion proporcionada; conviene verificar las condiciones de uso del modelo Google original antes de usarlo en produccion.
- Es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El numero de descargas y likes en Hugging Face es 0, lo que indica ausencia de validacion comunitaria amplia en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-qat-q4_0-unquantized-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-qat-q4_0-unquantized-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks: https://huggingface.co/Xylolabs/gemma-4-E2B-it-qat-q4_0-unquantized-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
