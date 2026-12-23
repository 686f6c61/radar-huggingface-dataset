# Xylolabs/granite-4.2-30b-Tensix-BFP4

## Resumen

Xylolabs/granite-4.2-30b-Tensix-BFP4 es una cuantizacion de ibm-granite/granite-4.2-30b publicada por Xylolabs, orientada especificamente a aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura y el comportamiento del modelo base de IBM, pero almacena las capas de atencion y MLP en formato block floating point `bfloat4_b` (BFP4), mientras que el resto de pesos permanece en BF16. El repositorio ocupa 17,7 GB en su version empaquetada (`bfp4-packed/`).

La relevancia de esta ficha es que representa un caso poco comun de cuantizacion de 4 bits por bloques disenada para hardware no GPU, con metricas de fidelidad publicadas (KL medio de 0,09391 frente a BF16 sobre 16.216 posiciones de texto en ingles y coreano) y datos de rendimiento medidos en chips Blackhole `p300c`, tanto en un solo chip como en configuraciones TP2 y TP4. El modelo hereda el soporte multilingue del base (12 idiomas, incluidos espanol, aleman, frances, japones, arabe, checo, coreano y chino) y la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de ibm-granite/granite-4.2-30b); no se detalla en la informacion disponible si es densa o MoE |
| Parametros totales | 30B (segun el identificador del modelo base; no disponible el desglose exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point `bfloat4_b` (BFP4) en atencion y MLP; resto en BF16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/` (formato Tensix, descomprimible a BF16 con `tensix_bfp.packed unpack`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mas alla de su identificador (granite-4.2-30b) y su etiqueta de pipeline `text-generation`. Tampoco se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion posterior: las matrices de atencion y MLP se convierten a `bfloat4_b` mediante un esquema de block floating point implementado en el repositorio `tensix-bfp-gptq`, y el resto de pesos se mantiene en BF16. El resultado se empaqueta en el formato que consume `tensix-runner` sobre TT-Metal/TTNN.

La innovacion tecnica destacable es el uso de block floating point de 4 bits como alternativa a INT4 o FP4 convencionales, pensado para aprovechar los bloques de calculo de los Tensix cores. La fidelidad de la cuantizacion se mide con KL divergence frente a BF16 (0,09391 de media sobre 16.216 posiciones de WikiText-2 y Wikipedia en coreano, con y sin plantilla de chat). El autor declara paridad eager-traced de 32/32 en TP2/TP4 y 31+1/32 en pre-pack de un chip.

## Capacidades

- Generacion de texto en 12 idiomas, con soporte explicito de espanol, aleman, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino.
- Razonamiento y conversacion multi-turno (el modelo base se distribuye con plantilla de chat, segun la evaluacion KL en modo chat-templated).
- Capacidades de codigo y matematicas: no se documentan explicitamente en esta ficha; dependen del modelo base granite-4.2-30b.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles; el pipeline es exclusivamente `text-generation`.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal es ejecutar un modelo de 30B en NPUs Wormhole o Blackhole mediante `tensix-runner` u `oTensix` (que lo sirve como `granite4.2:30b`), aprovechando el bajo consumo medido (65,2 W en un chip, 103,4 W en dos, 183,7 W en cuatro).
- Inferencia en entornos con restricciones de consumo energetico: con 6,41 J/token en un solo chip Blackhole, resulta adecuado para servidores edge o despliegues donde la eficiencia energetica es el criterio dominante.
- Procesamiento multilingue en produccion: al cubrir 12 idiomas, puede emplearse en pipelines de traduccion, resumen o clasificacion de documentos para mercados europeos, asiaticos y de Oriente Medio.
- Evaluacion comparativa de cuantizacion BFP4: util para investigadores que quieran medir el impacto de block floating point de 4 bits frente a BF16 (KL de 0,09391) o frente a otras tecnicas de cuantizacion.
- Servicio de chat conversacional con plantilla de chat: el modelo se ha evaluado en modo chat-templated, por lo que es apto para asistentes conversacionales desplegados en infraestructura Tenstorrent.
- Integracion en pipelines de generacion de texto por lotes: con `pp512` de 1.338 tok/s en un chip y 1.924,94 tok/s en cuatro, es viable para tareas de prefill masivo como indexacion o generacion de resumenes a gran escala.

## Benchmarks y rendimiento

Rendimiento medido en chips Tenstorrent Blackhole `p300c` (batch 1, decodificacion traced simple, MTP desactivado, `ttnn 0.83.0`; TP2/TP4 con `tensix-runner` de 2026-12-19 a 180 W TDP; un chip con pre-pack de 2026-12-12 a 125 W TDP):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.338,00 | 10,20 | 9,80 | 10,17 | 65,2 | 6,410 |
| `bfp4-packed/` | 2 | 1.905,20 | 13,38 | 12,73 | 13,31 | 103,4 | 7,772 |
| `bfp4-packed/` | 4 | 1.924,94 | 14,16 | 13,44 | 14,09 | 183,7 | 13,030 |

Fidelidad de cuantizacion: KL medio de 0,09391 frente a BF16 sobre 16.216 posiciones de ingles (WikiText-2 test) y coreano (Wikipedia), en modo plano y con plantilla de chat. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (chips `p300c` en las mediciones). No se documenta ejecucion en GPU.
- VRAM: no aplica en el sentido habitual; el modelo se ejecuta sobre memoria de los Tensix cores. El tamano empaquetado es de 17,658 GB y se descomprime a BF16 para su carga.
- Configuraciones soportadas: 1, 2 y 4 chips (TP2/TP4 con `FABRIC_1D_RING` en TP4).
- Despliegue: `tensix-runner` (v0.2.0 o posterior) y `oTensix` (sirve el modelo como `granite4.2:30b`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el throughput de generacion oscila entre 10,17 y 14,09 tok/s sostenidos segun el numero de chips.
- Consumo: 65,2 W (1 chip), 103,4 W (2 chips), 183,7 W (4 chips) a 180 W TDP en las configuraciones multi-chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-30b-Tensix-BFP4 | 30B (base) | no disponible | BFP4 + BF16 | Tenstorrent Wormhole/Blackhole | Apache 2.0 |
| ibm-granite/granite-4.2-30b | 30B | no disponible | BF16 | GPU/CPU | Apache 2.0 |
| Otras cuantizaciones de granite-4.2-30b (INT4/FP4 para GPU) | 30B | no disponible | no disponible | GPU | Apache 2.0 (heredada) |

La comparativa se limita al modelo base y a cuantizaciones genericas, ya que la informacion disponible no incluye datos de otros modelos comparables en hardware Tenstorrent ni metricas de calidad frente a ellos.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible frente a BF16 (KL medio de 0,09391), que puede afectar a tareas sensibles a la precision.
- El modelo esta empaquetado para Tensix y requiere descompresion a BF16 o el runtime `tensix-runner`; no es directamente consumible por transformers estandar pese a la etiqueta de libreria.
- No se documentan capacidades de tool calling, agentes ni modo thinking; no deben asumirse.
- No hay datos publicados de benchmarks de calidad (MMLU, HumanEval, GSM8K), por lo que el rendimiento en tareas especificas no esta verificado.
- El rendimiento en generacion es bajo en terminos absolutos (10-14 tok/s), adecuado para cargas no interactivas o de baja concurrencia.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de licencia y el archivo `NOTICE` con los cambios realizados.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; heredados del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-Tensix-BFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/granite-4.2-30b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Servidor oTensix: https://github.com/XylolabsInc/oTensix
- BENCHMARKS.md: https://huggingface.co/Xylolabs/granite-4.2-30b-Tensix-BFP4/blob/main/BENCHMARKS.md
