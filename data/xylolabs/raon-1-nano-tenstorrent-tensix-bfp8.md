# Xylolabs/Raon-1-nano-Tenstorrent-Tensix-BFP8

## Resumen

Raon-1-nano-Tenstorrent-Tensix-BFP8 es una cuantizacion del modelo KRAFTON/Raon-1-nano (revision `fcf2d1d`) preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Wormhole y Blackhole mediante el stack TT-Metal/TT-NN. El paquete no contiene pesos en formato estandar de PyTorch: los tensores se almacenan como tiles Tensix en punto flotante de bloque de 8 bits (`bfloat8_b`), lo que reduce el peso total del repositorio a 5,66 GB empaquetados.

La cuantizacion cubre las proyecciones MLP, la atencion delta, la atencion MLA con compuerta (excepto `kv_b_proj`), las entradas por capa y la cabeza LM; el resto de tensores permanece en bf16. El autor reporta una divergencia media de KL frente al modelo BF16 de 0,0019, un valor muy bajo que indica una perdida de calidad marginal en la distribucion de salida. La capa de prediccion multi-token del modelo base no se incluye en este paquete.

Es relevante porque permite desplegar un modelo coreano-ingles sobre hardware Tenstorrent sin pasar por GPU NVIDIA, usando `tensix-runner` para inferencia directa o desempaquetando a bf16 para cargarlo en Transformers. El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc., y se distribuye bajo licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion MLA con compuerta y atencion delta (segun la model card del autor); capa de prediccion multi-token eliminada en este paquete |
| Parametros totales | no disponible (el recuento de parametros de HF no esta verificado; el tamano del repo es de 5,7 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`) en MLP, atencion delta, MLA con compuerta excepto `kv_b_proj`, entradas por capa y cabeza LM; bf16 en el resto |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`) en `bfp8-packed/`; convertible a bf16 safetensors mediante `tensix_bfp.packed` |

## Arquitectura y entrenamiento

El modelo base Raon-1-nano emplea una arquitectura transformer con atencion multi-head latente (MLA) con compuerta y un mecanismo de atencion delta, segun la documentacion del paquete. La cuantizacion de Xylolabs aplica formato de bloque `bfloat8_b` de Tenstorrent (bloques de punto flotante con exponente compartido y mantisa de 8 bits) a las proyecciones de mayor coste computacional, dejando en bf16 las capas mas sensibles, en particular `kv_b_proj`.

Los pesos cuantizados se almacenan directamente como bytes de tiles Tensix, lo que evita la conversion en tiempo de carga en hardware Wormhole y Blackhole. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO; estos datos corresponden a la model card de KRAFTON/Raon-1-nano, no incluida en la informacion proporcionada.

## Capacidades

- Generacion de texto en coreano e ingles.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base, no verificadas en esta ficha).
- Ejecucion nativa sobre aceleradores Tenstorrent Wormhole y Blackhole mediante `tensix-runner`.
- Desempaquetado a bf16 para su uso en Transformers 5.22.1 o superior con `trust_remote_code=True`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia en hardware Tenstorrent: el paquete esta disenado para ejecutarse directamente sobre Wormhole y Blackhole con `tensix-runner`, evitando GPU NVIDIA en entornos con aceleradores Tenstorrent desplegados.
- Evaluacion de cuantizacion BFP8: util para investigar la perdida de calidad de `bfloat8_b` frente a bf16 en un modelo real, con una referencia publicada de KL medio de 0,0019.
- Prototipado de pipelines coreano-ingles: el modelo soporta ambos idiomas, adecuado para tareas de generacion de texto en esos dos idiomas.
- Desempaquetado a bf16 para Transformers: mediante `tensix_bfp.packed unpack` se obtiene un checkpoint bf16 que se carga con Transformers 5.22.1+, util para entornos sin hardware Tenstorrent.
- Investigacion en formatos de bloque: el repositorio incluye `tensix_pack.json` y `quant4.json`, utiles para estudiar la serializacion de tiles Tensix.
- Base para futuras cuantizaciones: al ser un proyecto comunitario con codigo abierto (`tensix-bfp-gptq`), sirve como referencia para aplicar el mismo esquema a otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la divergencia media de KL frente al modelo BF16: 0,0019 para el paquete `bfp8-packed/`.

## Requisitos de hardware

- VRAM/espacio: el repositorio ocupa 5,7 GB en disco (5,66 GB empaquetados). No se dispone de estimacion de VRAM por no estar verificado el numero de parametros.
- GPU recomendadas: no aplica; el paquete esta orientado a aceleradores Tenstorrent Wormhole y Blackhole.
- Compatibilidad con GPU consumer: no disponible para el formato empaquetado; tras desempaquetar a bf16 podria cargarse en GPU, pero no se especifican requisitos.
- Opciones de despliegue: `tensix-runner` (version `e4361257` o posterior) para inferencia nativa; Transformers 5.22.1+ tras desempaquetar a bf16 con `tensix_bfp.packed`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-nano-Tenstorrent-Tensix-BFP8 | no disponible | no disponible | Apache 2.0 | Tenstorrent Wormhole/Blackhole | Hugging Face (13 descargas) |
| KRAFTON/Raon-1-nano | no disponible | no disponible | Apache 2.0 | GPU generica (bf16) | Hugging Face |
| Otras cuantizaciones BFP8 para Tensix | no disponible | no disponible | no disponible | Tenstorrent | no disponible |

La unica alternativa directamente comparable en la informacion disponible es el modelo base KRAFTON/Raon-1-nano, del que este paquete es una cuantizacion. No se han identificado otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano e ingles; no se documentan otros idiomas.
- La capa de prediccion multi-token del modelo base no esta incluida, por lo que el comportamiento puede diferir del original en tareas que la aprovechen.
- El formato empaquetado requiere `tensix-runner` `e4361257` o posterior; versiones anteriores no son compatibles.
- El desempaquetado a bf16 requiere Transformers 5.22.1+ y `trust_remote_code=True`, lo que implica ejecutar codigo del modelo base; el autor recomienda revisarlo antes.
- El proyecto es comunitario e independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto del modelo base en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el fichero `NOTICE` segun el autor.
- El recuento de parametros de Hugging Face no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
