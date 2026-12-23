# Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4 es una cuantizacion de los pesos del modelo de texto ornith-ai/Ornith-1.5-35B-A3B realizada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (chips Blackhole p300c, plataforma TT-QuietBox 2). El paquete contiene unicamente el decodificador de texto, con los expertos enrutados en formato bloque flotante `bfloat4_b` y la atencion, los expertos compartidos y la cabeza LM en `bfloat8_b`, todo almacenado como tiles Tensix.

El modelo base es un Mixture-of-Experts (MoE) de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, segun la nomenclatura A3B. El repo ocupa 21,2 GB en formato empaquetado y la cuantizacion se ha validado con una KL media de 0,058006 frente a BF16 sobre 8.188 posiciones de texto en ingles y coreano.

Su relevancia radica en que permite desplegar un modelo MoE de 35B en hardware de inferencia no GPU con una degradacion numerica acotada y con throughput medido (hasta 107,85 tok/s en decodificacion sostenida con 4 chips). Es un proyecto de comunidad, sin afiliacion con Tenstorrent, y la licencia MIT del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), decodificador de texto |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Bloque flotante: `bfloat4_b` (expertos enrutados), `bfloat8_b` (atencion, expertos compartidos y LM head), BF16 para el resto de tensores |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | MIT (upstream); componentes Qwen3.5 heredados bajo Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`text-bfp4-packed/`), safetensors |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura Mixture-of-Experts con 35B de parametros totales y 3B activos por token, coherente con la nomenclatura A3B. La model card indica que hereda componentes de Qwen3.5 (Apache 2.0, Copyright 2026 Alibaba Cloud), lo que sugiere que la atencion y partes del bloque transformer provienen de esa familia. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion de esta version es la cuantizacion por bloques para el formato nativo de Tensix: los expertos enrutados usan `bfloat4_b` (4 bits con escala por bloque), mientras que las capas mas sensibles (atencion, expertos compartidos y LM head) se mantienen en `bfloat8_b` y el resto en BF16. Los tensores se almacenan como tiles Tensix y se pueden desempaquetar a BF16 con `python -m tensix_bfp.packed unpack` del repositorio tensix-bfp-gptq. La decodificacion trazada (traced decode) coincide con decodificacion eager en 32 de 32 tokens greedy, y el soporte de MTP (multi-token prediction) esta desactivado en las mediciones.

## Capacidades

- Generacion de texto en ingles y coreano.
- Razonamiento y generacion de codigo por herencia del modelo base (no documentado en la ficha del cuantizado).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a los idiomas declarados (en, ko).
- Capacidades de vision o audio: no disponibles (el paquete es solo decodificador de texto).
- Modo de razonamiento tipo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de texto en aceleradores Tenstorrent: el modelo esta empaquetado para ejecutarse con `tensix-runner` sobre chips Blackhole p300c (1, 2 o 4 chips), lo que permite desplegar un MoE de 35B en hardware no GPU con hasta 107,85 tok/s de decodificacion sostenida.
- Servicio de generacion de texto en ingles y coreano: el modelo declara soporte para ambos idiomas y la cuantizacion se ha validado con KL sobre texto crudo en esas dos lenguas, por lo que es adecuado para aplicaciones bilingues en, por ejemplo, atencion al cliente o generacion de contenido.
- Evaluacion de cuantizacion BFP4/BFP8: el repositorio incluye BENCHMARKS.md con KL frente a BF16 por posicion, util para investigadores que estudian el impacto de la cuantizacion por bloques en modelos MoE.
- Prototipado en entornos con restricciones de memoria: 21,2 GB empaquetados permiten cargar el modelo en un nodo de 4 chips con menor huella que la version BF16, manteniendo una KL media de 0,058.
- Investigacion sobre decodificacion trazada y MTP: la model card documenta comparativas entre decodificacion trazada y eager, util para equipos que trabajan en optimizacion de kernels en tt-metal/ttnn.
- Despliegue en edge o centros de datos con eficiencia energetica: las mediciones reportan 185,7 W y 1,722 J/token en decodificacion sostenida con 4 chips, relevante para escenarios con presupuesto energetico estricto.
- Generacion de codigo o razonamiento: aunque no se documenta explicitamente en esta ficha, el modelo base Ornith-1.5-35B-A3B puede usarse para esas tareas; conviene validar el impacto de la cuantizacion en tareas de codigo antes de produccion.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, reloj de fabrica, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `text-bfp4-packed/` | 1 | 1.441,02 | 76,14 | 75,35 | - | - | - |
| `text-bfp4-packed/` | 2 | 2.219,78 | 105,12 | 104,16 | - | - | - |
| `text-bfp4-packed/` | 4 | 2.837,61 | 95,27 | 93,54 | 107,85 | 185,7 | 1,722 |

Calidad de cuantizacion: KL media de 0,058006 frente a BF16 sobre 8.188 posiciones de texto en ingles y coreano. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: no aplica; el modelo esta disenado para NPUs Tenstorrent Tensix, no para GPU NVIDIA/AMD.
- Hardware objetivo: chips Tenstorrent Blackhole p300c en configuracion de 1, 2 o 4 chips (TT-QuietBox 2). Mediciones con TP2 (1c/TP2) y TP4 con `FABRIC_1D_RING`.
- Tamano en disco: 21,242 GB en formato empaquetado (`text-bfp4-packed/`).
- Despliegue: `tensix-runner` v0.2.0 o superior, o desempaquetado a BF16 con `python -m tensix_bfp.packed unpack` de tensix-bfp-gptq.
- Throughput: 76,14 tok/s con 1 chip, 105,12 tok/s con 2 chips y 107,85 tok/s sostenidos con 4 chips en decodificacion; prefill de 1.441 a 2.837 tok/s segun numero de chips.
- No cabe en GPU de consumo: el formato de pesos es especifico de Tensix y requiere el runtime de Tenstorrent.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4 | 35B totales / 3B activos | No disponible | MIT | Tenstorrent Blackhole | Hugging Face (este repo) |
| ornith-ai/Ornith-1.5-35B-A3B (BF16) | 35B totales / 3B activos | No disponible | MIT | GPU (BF16) | Hugging Face |
| Qwen3.5 (componentes heredados) | No disponible | No disponible | Apache 2.0 | GPU | Hugging Face |

La comparativa con modelos de la misma categoria (MoE de ~35B) no esta disponible en la informacion proporcionada; solo se conocen el modelo base BF16 y los componentes Qwen3.5 heredados.

## Limitaciones y advertencias

- Solo decodificador de texto: no incluye vision, audio ni otras modalidades.
- Idiomas limitados a ingles y coreano; el rendimiento en castellano no esta validado.
- Cuantizacion agresiva en expertos enrutados (`bfloat4_b`): aunque la KL media es 0,058, puede degradar tareas sensibles como codigo o matematicas; conviene evaluar antes de produccion.
- Sin datos de sesgos, alucinacion ni evaluaciones de seguridad publicados en la informacion disponible.
- Restricciones de licencia: MIT para el modelo, pero los componentes Qwen3.5 heredados mantienen Apache 2.0 y Copyright 2026 Alibaba Cloud; revisar `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de uso comercial.
- Dependencia de hardware Tenstorrent: no es portable a GPU sin desempaquetar a BF16, lo que aumenta el requisito de memoria.
- Proyecto de comunidad sin afiliacion ni soporte de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en contextos largos.
- MTP desactivado en las mediciones reportadas; el rendimiento con MTP activo no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
