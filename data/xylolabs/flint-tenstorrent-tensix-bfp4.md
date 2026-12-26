# Xylolabs/flint-Tenstorrent-Tensix-BFP4

## Resumen

flint para Tenstorrent Tensix es una version cuantizada en BFP4 (block floating point de 4 bits, formato `bfloat4_b`) del modelo de generacion de texto RecursiveSI/flint, publicada por Xylolabs. El objetivo es ejecutar el modelo sobre las NPU de Tenstorrent (Wormhole y Blackhole, microarquitectura Tensix) mediante la pila de software `tt-metal`, `ttnn` y `tt-forge`, reduciendo el peso en disco a 23,3 GB en formato empaquetado por tiles.

La cuantizacion afecta a las capas de atencion, MLP y a los expertos enrutados y compartidos, lo que indica que el modelo base emplea una arquitectura con mezcla de expertos (MoE); el resto de tensores permanece en bf16. El autor reporta una divergencia media de 0,374 en KL frente al modelo BF16 sobre 16.320 posiciones de texto en ingles y coreano, con un limite de referencia de 1,5 veces el Q4_K_M.

El interes inmediato es que permite desplegar un modelo de la familia flint en hardware de aceleracion alternativo al de las GPU convencionales, con un repositorio de safetensors empaquetados y un flujo de desempaquetado a una rejilla safetensors BF16 para Transformers 5.22.2 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la referencia a expertos enrutados y compartidos en la model card |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado y no debe inferirse de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en atencion, MLP y expertos enrutados/compartidos; resto en BF16 |
| Idiomas soportados | no disponible (la evaluacion de KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados por tiles (`bfp4-packed/`); desempaquetables a rejilla safetensors BF16 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion postentrenamiento del modelo base RecursiveSI/flint, no un modelo entrenado desde cero. La model card indica que los tensores correspondientes a atencion, MLP y expertos enrutados y compartidos se almacenan en `bfloat4_b`, un formato de punto flotante en bloques de 4 bits, mientras que el resto de parametros se mantiene en bf16. El empaquetado se realiza por tiles con el fin de encajar con la disposicion de memoria de las NPU Tensix.

La metodologia de cuantizacion se publica en el repositorio `XylolabsInc/tensix-bfp-gptq`, que sugiere un esquema de cuantizacion guiada por gradiente (tipo GPTQ) adaptado a formatos de bloque. El autor publica una verificacion de calidad: KL media de 0,374 frente a BF16 sobre 16.320 posiciones de WikiText-2 y Wikipedia en coreano, en texto plano y con plantilla de chat. No se proporcionan datos sobre el corpus de entrenamiento, el numero de tokens, ni sobre si el modelo base utilizo RLHF o DPO.

Las herramientas de empaquetado y verificacion (`pack_tensix.py` y `verify_grid.py`) se distribuyen bajo la misma licencia Apache 2.0.

## Capacidades

- Generacion de texto autoregresiva con `pipeline: text-generation`.
- Inferencia en NPU de Tenstorrent Tensix (Wormhole y Blackhole) mediante `tt-metal`, `ttnn` y `tt-forge`.
- Ejecucion alternativa en Transformers tras desempaquetar a BF16 (Transformers 5.22.2 o superior).
- Soporte de plantilla de chat en la evaluacion publicada (se evaluo texto plano y con plantilla de chat).
- Capacidades de expertos enrutados y compartidos, propias de una arquitectura MoE.
- Tool calling, agentes, vision, audio, modo pensamiento y multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia sobre NPU Tenstorrent: despliegue del modelo en tarjetas Wormhole o Blackhole para servidores que no usan GPU, aprovechando el formato `bfp4-packed/` y la pila `tt-forge`/`ttnn`.
- Prototipado y evaluacion en Transformers: desempaquetado del paquete a BF16 con `tensix_bfp.packed unpack` para probar el modelo con el ecosistema Hugging Face antes de moverlo al hardware Tensix.
- Servicio de generacion de texto con huella de memoria reducida: la cuantizacion BFP4 de atencion, MLP y expertos recorta el peso a 23,3 GB empaquetados, lo que facilita instalar el modelo en nodos con memoria HBM limitada.
- Generacion asistida de codigo dentro de un agente: la model card incluye un flujo pensado para agentes de programacion con instrucciones de descarga y desempaquetado, lo que permite automatizar la puesta en marcha del modelo en entornos de desarrollo.
- Investigacion sobre cuantizacion en bloques: uso del modelo y de los scripts de verificacion para reproducir la metricas de KL frente a BF16 en distintos corpus.
- Evaluacion multicentrica de modelos en ingles y coreano: la verificacion publicada cubre WikiText-2 y Wikipedia en coreano, por lo que sirve como base para comparar degradaciones de cuantizacion entre idiomas.
- Integracion en repositorios de modelos propietarios: la licencia Apache 2.0 y el fichero `NOTICE` permiten redistribuir pesos modificados citando los cambios.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL media frente a BF16 (16.320 posiciones, ingles y coreano) | 0,374 |
| Limite de referencia declarado | 1,5 veces el Q4_K_M |
| Tamano empaquetado | 23,330 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix, en concreto Wormhole y Blackhole.
- VRAM: no disponible. Como referencia, el repositorio ocupa 23,3 GB empaquetados; el requisito real de memoria depende del desempaquetado a BF16, que no se especifica.
- GPU recomendadas: no disponible; el modelo esta orientado a NPU Tenstorrent.
- Cabe en GPU consumer: no se puede afirmar con los datos proporcionados; el tamaño de 23,3 GB empaquetado y el desempaquetado a BF16 sugieren un consumo superior al de una GPU consumer de 24 GB en muchas configuraciones, pero no hay cifras confirmadas.
- Opciones de despliegue: `tensix-runner` de Xylolabs, pila `tt-metal`/`ttnn`/`tt-forge`, y Transformers 5.22.2 o superior tras desempaquetar a BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs/flint-Tenstorrent-Tensix-BFP4 | no disponible | no disponible | BFP4 + BF16 | Apache 2.0 | Tenstorrent Tensix (Wormhole, Blackhole) |
| RecursiveSI/flint | no disponible | no disponible | BF16 | no disponible | GPU generica |
| Xylolabs/flint-Tenstorrent-Tensix | no disponible | no disponible | BF16 (desempaquetado) | Apache 2.0 | Tenstorrent Tensix |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no disponibles; el modelo no publica analisis de sesgos.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Calidad tras cuantizacion: la KL media de 0,374 indica divergencia frente al BF16; el autor fija como limite 1,5 veces el Q4_K_M, por lo que la degradacion existe y debe validarse en la tarea concreta.
- Idiomas: solo se documenta evaluacion en ingles y coreano; el soporte real multilingue no esta confirmado.
- Licencia: Apache 2.0, con cambios listados en `NOTICE`; se permite uso comercial siempre que se respeten las obligaciones de atribucion de Apache 2.0.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Dependencia de version: el flujo de Transformers requiere la version 5.22.2 o superior.
- Empaquetado por tiles: el repositorio no es directamente consumible por Transformers sin desempaquetar; requiere el paso `tensix_bfp.packed unpack`.
- Recuento de parametros no verificado: no se debe inferir el tamano del modelo a partir del recuento del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de Tenstorrent: https://github.com/XylolabsInc/tensix-runner
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/flint-tenstorrent-tensix/
