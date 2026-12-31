# Xylolabs/gemma-4-31B-it-qat-q4_0-unquantized-Tenstorrent-Tensix

## Resumen

Este repositorio contiene pesos empaquetados en tiles para NPU de Tenstorrent (arquitecturas Wormhole y Blackhole) derivados de `google/gemma-4-31B-it-qat-q4_0-unquantized`, la variante QAT e instruction-tuned del modelo multimodal Gemma 4 de 31.000 millones de parámetros de Google. El trabajo lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent, y su objetivo es hacer que el modelo pueda ejecutarse sobre aceleradores Tensix mediante el stack `tt-metal`/`ttnn` y el runner `tensix-runner`.

La relevancia del paquete está en que aplica cuantización en bloque de punto flotante (`bfloat4_b` y `bfloat8_b`, BFP) sobre los pesos del modelo base y los preempaqueta en el layout de tiles que esperan los núcleos Tensix. Se ofrecen dos variantes: una BFP8 de 37,941 GB empaquetados con un KL medio de 0,00174 y un 98,67 % de acuerdo top-1, y una BFP4-gateup de 31,005 GB con KL de 0,02360 y 94,97 % de acuerdo top-1, que decodifica entre un 16 y un 18 % más rápido en dos chips. El pipeline declarado es `image-text-to-text`, por lo que conserva la ruta de visión en `bf16`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de `google/gemma-4-31B-it-qat-q4_0-unquantized`) |
| Parametros totales | 31B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K citada para el calculo de memoria; `max_seq=4224` en las trazas de benchmark publicadas |
| Tipos de cuantizacion | `bfloat4_b` (MLP gate/up en la variante BFP4-gateup), `bfloat8_b` (atencion y MLP down en BFP4-gateup; atencion y MLP en BFP8), `bf16` (cabeza, embeddings, normas y vision), block-floating-point (BFP) |
| Idiomas soportados | no disponible (los benchmarks cubren posiciones de chat en ingles y coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`); pesos empaquetados en tiles en `bfp4-gateup-packed/` y `bfp8-packed/`; los tiles se desempaquetan a BF16 con `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura ni de entrenamiento en la informacion disponible. Los metadatos indican que el modelo deriva de `google/gemma-4-31B-it-qat-q4_0-unquantized` (identificado como `base_model_relation: quantized`), lo que implica que la cuantizacion del original proviene de un proceso de quantisation-aware training del modelo instruct y multimodal de Google.

La contribucion de este repositorio es de formato y despliegue, no de entrenamiento: los tensores se reorganizan en tiles para los nucleos Tensix y se almacenan en precisiones de bloque BFP. Diferencias entre variantes: en `bfp4-gateup-packed/` las proyecciones gate y up del MLP van en `bfloat4_b` mientras atencion y down van en `bfloat8_b`; en `bfp8-packed/` tanto atencion como MLP van en `bfloat8_b`. En ambas la cabeza de salida, los embeddings, las normas y la torre de vision permanecen en `bf16`. Las metricas de fidelidad se midieron sobre 8.048 posiciones de chat en ingles y coreano.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla instruct (sufijo `-it`).
- Procesamiento de imagen y texto en un mismo pipeline (`image-text-to-text`), con la torre de vision en `bf16`.
- Inferencia sobre NPU de Tenstorrent Wormhole y Blackhole mediante `tensix-runner` con soporte de trazado (`--trace`) y kernels propios (`tensix-kernels`).
- Ejecucion con paralelismo de tensor: configuraciones TP2 y TP4 sobre anillo `FABRIC_1D_RING`.
- Decodificacion greedy verificada: las cuatro configuraciones de benchmark coinciden 32/32 tokens contra float32.
- Desempaquetado a BF16 para usarse en `transformers`.
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, modo thinking ni audio en la informacion disponible.

## Casos de uso

- Despliegue on-premise sobre TT-QuietBox 2: dos o cuatro chips Blackhole `p300c` ejecutan el modelo sin GPU, con un consumo de 157,9 W (TP2, BFP4) o 274,3 W (TP4, BFP4) y throughput de 27,73 a 40,03 tokens/s sostenidos.
- Asistentes visuales con ventana de 4.096 tokens en dos chips: con 4.096 tokens el paquete BFP8 cabe en dos chips según la model card, lo que permite prototipos de pregunta-respuesta sobre imagen en un nodo pequeño.
- Optimizacion energetica de inferencia: la variante BFP4 consume 5,693 J/token en TP2 frente a 6,513 J/token de BFP8, útil en despliegues con restriccion de potencia o refrigeracion.
- Evaluacion de precisiones BFP frente a BF16: las metricas de KL y acuerdo top-1 sobre 8.048 posiciones permiten decidir entre la variante de 31,005 GB y la de 37,941 GB segun tolerancia a degradacion.
- Investigacion sobre cuantizacion de bloque en aceleradores de bajo nivel: los paquetes y el runner exponen el layout real de tiles Tensix, algo que no ofrecen los repositorios de pesos genericos.
- Integracion en pipelines con `transformers`: el comando de desempaquetado convierte los tiles a BF16 para aprovechar tooling estandar de Python y no depender del hardware Tenstorrent.
- Pruebas de regresion reproducibles: los benchmarks incluyen power y energía por token con kernels versionados, util para validar cambios de kernel antes de actualizar en produccion.

## Benchmarks y rendimiento

Tenstorrent Blackhole (TT-QuietBox 2), chips `p300c`, TP2 y TP4 `FABRIC_1D_RING`, 180 W por chip, decodificacion trazada con `--kernels` (`max_seq=4224`, batch 1, ruta de texto), en tok/s. Las cuatro ejecuciones coinciden 32/32 tokens greedy contra float32.

| Folder | Chips | pp512 | tg128 d0 | tg128 d4096 | Sustained tg512 | Power (W) | Energy (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-gateup-packed/` | 2 | 1.216,98 | 26,92 | 25,46 | 27,73 | 157,9 | 5,693 |
| `bfp8-packed/` | 2 | 1.107,19 | 22,92 | 21,92 | 23,52 | 153,2 | 6,513 |
| `bfp4-gateup-packed/` | 4 | 977,50 | 34,10 | 35,08 | 40,03 | 274,3 | 6,853 |
| `bfp8-packed/` | 4 | 598,22 | 28,90 | 28,18 | 34,59 | 273,9 | 7,920 |

Metricas de fidelidad de la cuantizacion sobre 8.048 posiciones de chat en ingles y coreano:

| Folder | Formatos | Tamano empaquetado (GB) | KL media | Acuerdo top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-gateup-packed/` | MLP gate/up `bfloat4_b`; atencion y MLP down `bfloat8_b`; head, embedding, norms, vision `bf16` | 31,005 | 0,02360 | 94,97 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; head, embedding, norms, vision `bf16` | 37,941 | 0,00174 | 98,67 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- NPU Tenstorrent: cada chip dispone de 32 GB. Con una ventana de 32K (29,5 GB de huella), `bfp8-packed/` ocupa 67,5 GB y necesita al menos cuatro chips; con 4.096 tokens funciono en dos chips.
- `bfp4-gateup-packed/` ocupa 60,5 GB y requiere al menos dos chips (tambien con 32K de contexto).
- Tamanos empaquetados en disco: 31,005 GB (BFP4-gateup) y 37,941 GB (BFP8); tamanos desempaquetados en BF16 no disponibles.
- Configuraciones recomendadas: Wormhole y Blackhole de Tenstorrent; los datos de rendimiento publicados corresponden a Blackhole `p300c` en TT-QuietBox 2 con TP2 y TP4.
- No hay soporte publicado para GPU consumer (RTX 4090 y similares): el formato empaquetado es especifico de tiles Tensix.
- Opciones de despliegue: `tensix-runner` (repositorio `XylolabsInc/tensix-runner`, kernels en `XylolabsInc/tensix-kernels`, rama v0.4.0), oTensix (`otensix run gemma4-it-qat:31b`) y `transformers` tras desempaquetar a BF16 con `python -m tensix_bfp.packed unpack`.
- Rendimiento: 22,92 a 40,03 tok/s en decodificacion segun variante y numero de chips; prefilling de 512 tokens entre 598,22 y 1.216,98 tok/s.
- La primera ejecucion compila los kernels.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-31B-it-qat-q4_0-unquantized-Tenstorrent-Tensix` (BFP4-gateup) | 31B | 32K | apache-2.0 | NPU Tenstorrent Wormhole/Blackhole | 31,005 GB empaquetados, KL 0,02360, 94,97 % top-1 |
| `Xylolabs/gemma-4-31B-it-qat-q4_0-unquantized-Tenstorrent-Tensix` (BFP8) | 31B | 32K | apache-2.0 | NPU Tenstorrent Wormhole/Blackhole | 37,941 GB empaquetados, KL 0,00174, 98,67 % top-1 |
| `google/gemma-4-31B-it-qat-q4_0-unquantized` | 31B | no disponible | no disponible | GPU/servidor | Modelo base del que derivan los pesos empaquetados; sin metricas de rendimiento en la informacion disponible |
| Modelos comparables de terceros | no disponible | no disponible | no disponible | no disponible | No se han encontrado alternativas equivalentes publicadas para NPU Tensix |

## Limitaciones y advertencias

- Sesgos: no hay evaluacion de sesgos en la informacion disponible. La cuantizacion BFP4-gateup introduce una degradacion medible (KL 0,02360 frente a 0,00174 de BFP8) que puede afectar mas a dominios no representados en las 8.048 posiciones de evaluacion.
- Alucinacion: no se documentan tasas de alucinacion; la coincidencia 32/32 tokens en greedy contra float32 se limita a una ventana corta y no garantiza equivalencia en generaciones largas.
- Cobertura idiomatica de la validacion: las metricas de fidelidad solo cubren ingles y coreano; la calidad en castellano no esta medida en este repositorio.
- Restricciones de licencia: la model card declara Apache 2.0, pero el uso comercial depende de los terminos del modelo base `google/gemma-4-31B-it-qat-q4_0-unquantized`, cuya licencia no se especifica en la informacion disponible; conviene verificar el repo de Google antes de un despliegue comercial.
- Dependencia de hardware propietario: los pesos empaquetados solo se ejecutan en NPU Tensix; para otros entornos hay que desempaquetar a BF16, lo que elimina el ahorro de memoria.
- Memoria: la ventana de 32K exige cuatro chips para BFP8 y dos como minimo para BFP4-gateup, lo que restringe la aplicacion a nodos multi-chip.
- Trazas de rendimiento con `max_seq=4224`: las cifras publicadas no cubren el contexto maximo declarado de 32K.
- Compilacion de kernels en el primer arranque: la latencia inicial no es representativa del throughput en regimen.
- El proyecto es comunitario e independiente; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc. y no existe respaldo oficial publicado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-qat-q4_0-unquantized-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-qat-q4_0-unquantized-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels (rama v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Utilidades de empaquetado BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: https://huggingface.co/Xylolabs/gemma-4-31B-it-qat-q4_0-unquantized-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/gemma-4-31B-it-qat-q4_0-unquantized-Tenstorrent-Tensix/blob/main/LICENSE
