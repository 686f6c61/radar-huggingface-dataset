# Xylolabs/Mistral-7B-v0.3-Tensix-BFP4

## Resumen

Mistral-7B-v0.3-Tensix-BFP4 es una cuantizacion del modelo base mistralai/Mistral-7B-v0.3 realizada por Xylolabs para el acelerador Tensix de Tenstorrent. El modelo transforma los pesos originales en BF16 a formatos de punto flotante por bloques (block-floating-point) propietarios del hardware Tensix: `bfloat4_b` y `bfloat8_b`, almacenados como tiles nativos del acelerador. Se distribuye en dos carpetas separadas, `bfp4-packed/` y `bfp8-packed/`, cada una con su propio nivel de precision y tamano.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 7.000 millones de parametros sobre hardware de Tenstorrent (Blackhole p300c, con configuraciones de 1, 2 y 4 chips) con decodificacion trazada y metricas de rendimiento y consumo energetico publicadas. El autor reporta una coincidencia de decodificacion greedy de 32/32 con Transformers y una PCC minima por capa de 0,999990, lo que indica una fidelidad numerica alta frente al modelo en BF16.

El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc., y hereda la licencia Apache 2.0 del modelo base. No se proporcionan datos sobre el numero de parametros activos ni sobre la longitud de contexto en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral-7B-v0.3); cuantizacion block-floating-point sobre tiles Tensix |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (atención y MLP) y `bfloat8_b` (atención y MLP); resto de tensores en BF16 |
| Idiomas soportados | No disponible (la evaluacion KL cubre 8.184 posiciones en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`); safetensors en el repo |

## Arquitectura y entrenamiento

El modelo parte de Mistral-7B-v0.3, un transformer decoder-only de 7.000 millones de parametros. Xylolabs aplica una cuantizacion post-entrenamiento (GPTQ, segun el repositorio `tensix-bfp-gptq`) que convierte las matrices de atencion y MLP a formatos `bfloat4_b` y `bfloat8_b` con bloques de precision compartida, mientras que el resto de tensores permanece en BF16. Los pesos resultantes se almacenan como tiles nativos del acelerador Tensix para su carga directa mediante `ttnn` y `tt-metal`.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, ya que el modelo es una cuantizacion del base y no un reentrenamiento. La innovacion tecnica destacable es el uso de block-floating-point especifico para el hardware Tensix, con dos niveles de precision que permiten elegir entre menor huella de memoria (4,466 GB empaquetados en BFP4) y mayor fidelidad numerica (7,956 GB en BFP8).

## Capacidades

- Generacion de texto autoregresiva en modo greedy, con coincidencia verificada de 32/32 frente a Transformers en el conjunto de prueba.
- Razonamiento y generacion de codigo heredados del modelo base Mistral-7B-v0.3 (no se documentan capacidades especificas adicionales en la informacion disponible).
- Ejecucion en hardware Tenstorrent Tensix mediante `tensix-runner`, con soporte de decodificacion trazada y tensor parallelism (TP2 y TP4).
- Soporte de dos formatos de cuantizacion seleccionables por carpeta (`bfp4-packed/` y `bfp8-packed/`).
- Capacidades multilingues: la evaluacion KL cubre posiciones en ingles y coreano, pero no se declara una lista oficial de idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia de bajo consumo en hardware Tenstorrent: el modelo permite desplegar un LLM de 7.000 millones de parametros en Blackhole p300c con 86,4 W de consumo en BFP4 a un chip, lo que resulta adecuado para entornos con restricciones energeticas.
- Evaluacion de cuantizacion block-floating-point: investigadores pueden comparar `bfp4-packed/` (KL medio 0,01882) frente a `bfp8-packed/` (KL medio 0,00040) para medir el impacto de la precision en tareas downstream.
- Despliegue en configuraciones multi-chip: con TP2 y TP4 se alcanzan 133,35 y 134,58 tok/s sostenidos en BFP4, util para servicios que requieren mayor throughput por instancia.
- Prototipado de pipelines de generacion de texto con `tensix-runner`: la CLI permite ejecutar el modelo con una unica orden, adecuada para validacion rapida de prompts.
- Integracion en flujos de investigacion sobre formatos Tensix: el comando `python -m tensix_bfp.packed unpack` permite desempaquetar los tiles a BF16 para analisis numerico o conversion a otros formatos.
- Benchmarking de eficiencia energetica: las metricas de energia por token (0,969 J/tok en BFP4 a un chip) permiten comparar el coste energetico frente a GPUs convencionales en tareas de generacion de texto.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP, relojes de stock, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.008,45 | 80,51 | 70,43 | 89,21 | 86,4 | 0,969 |
| `bfp4-packed/` | 2 | 5.715,76 | 125,72 | 107,63 | 133,35 | 151,3 | 1,135 |
| `bfp4-packed/` | 4 | 8.946,90 | 125,83 | 111,72 | 134,58 | 227,7 | 1,692 |
| `bfp8-packed/` | 1 | 3.721,26 | 53,23 | 49,45 | 57,57 | 78,7 | 1,367 |
| `bfp8-packed/` | 2 | 4.988,53 | 90,56 | 80,93 | 94,26 | 155,7 | 1,652 |
| `bfp8-packed/` | 4 | 7.214,97 | 106,16 | 95,27 | 113,33 | 249,5 | 2,201 |

Metricas de fidelidad de cuantizacion (KL medio frente a BF16 sobre 8.184 posiciones en ingles y coreano):

| Carpeta | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 4,466 | 0,01882 |
| `bfp8-packed/` | 7,956 | 0,00040 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c, TT-QuietBox 2); no se documenta ejecucion en GPU convencional.
- Memoria: los pesos empaquetados ocupan 4,466 GB en BFP4 y 7,956 GB en BFP8; el tamano total del repo es de 11,9 GB.
- Configuraciones validadas: 1, 2 y 4 chips con tensor parallelism (TP2/TP4) y `FABRIC_1D_RING` en BFP8.
- Consumo: entre 78,7 W (BFP8, 1 chip) y 249,5 W (BFP8, 4 chips) en las pruebas publicadas.
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) para carga directa; `tensix-bfp-gptq` para desempaquetar tiles a BF16.
- No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, ni requisitos de VRAM en GPU.
- Latencia y throughput: ver tabla de benchmarks (hasta 134,58 tok/s sostenidos en BFP4 con 4 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Mistral-7B-v0.3-Tensix-BFP4 | No disponible (base 7B) | No disponible | BFP4/BFP8 block-floating-point | Apache 2.0 | Tenstorrent Tensix |
| mistralai/Mistral-7B-v0.3 | 7B | No disponible en esta ficha | BF16 | Apache 2.0 | GPU/CPU |
| Otras cuantizaciones de Mistral-7B-v0.3 (GPTQ, AWQ, GGUF) | 7B | No disponible | 4/8 bits enteros | Apache 2.0 | GPU/CPU |

La comparativa se limita al modelo base y a cuantizaciones genericas, ya que no se dispone de datos de benchmarks estandar para comparar el rendimiento en tareas downstream. La diferencia clave frente a cuantizaciones convencionales es el formato block-floating-point especifico de Tensix y la orientacion exclusiva a hardware Tenstorrent.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para hardware Tenstorrent Tensix; no se documenta ejecucion en GPU ni CPU.
- La cuantizacion BFP4 introduce una degradacion numerica medible (KL medio 0,01882 frente a 0,00040 en BFP8); para tareas sensibles a la precision conviene usar `bfp8-packed/`.
- No se dispone de datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo cuantizado.
- La lista oficial de idiomas soportados no esta disponible; la evaluacion KL solo cubre ingles y coreano.
- La longitud de contexto no se documenta en la informacion disponible.
- El proyecto es comunitario e independiente; no cuenta con respaldo ni soporte de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda citar el modelo base mistralai/Mistral-7B-v0.3 segun indica el autor.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tensix-BFP4/blob/main/BENCHMARKS.md
