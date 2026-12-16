# Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.6-27B-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo base Qwen/Qwen3.6-27B, desarrollada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo se distribuye como tiles Tensix empaquetados con una precision por carpeta, empleando formatos de bloque de coma flotante (`bfloat4_b` y `bfloat8_b`) para las capas de atencion, DeltaNet y MLP, mientras el resto de pesos permanece en `bf16`.

La relevancia de esta variante radica en que permite desplegar un modelo de 27.000 millones de parametros en hardware NPU de Tenstorrent con un consumo energetico medido de 3,561 J/token en configuracion monocanal, y de 5,257 J/token en TP4, segun los datos del autor. La carpeta `bfp4-packed` ocupa 20,606 GB y presenta una divergencia media KL de 0,03097 frente a BF16, mientras que `bfp8-packed` ocupa 32,770 GB con una KL media de 0,00081.

El pipeline declarado es `image-text-to-text`, lo que indica soporte multimodal de imagen y texto. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Qwen/Qwen3.6-27B; la model card menciona capas de atencion, DeltaNet y MLP) |
| Parametros totales | 27B (segun el identificador del modelo base Qwen3.6-27B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8); resto de capas en `bf16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base, mas alla de identificar capas de atencion, DeltaNet y MLP como las que se cuantizan a `bfloat4_b` o `bfloat8_b` en las carpetas empaquetadas. El resto de los pesos permanece en `bf16`. El proceso de cuantizacion se realiza mediante la herramienta `tensix-bfp-gptq` del propio autor, que empaqueta los pesos en tiles Tensix y permite desempaquetarlos de vuelta a BF16.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La evaluacion de la cuantizacion se realizo midiendo la divergencia KL media frente a BF16 sobre 16.240 posiciones distribuidas entre el conjunto de test de WikiText-2 y Wikipedia en coreano, tanto en formato plano como con plantilla de chat. Los resultados son 0,03097 para BFP4 y 0,00081 para BFP8.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat soportada segun la evaluacion del autor.
- Procesamiento de imagen y texto (`image-text-to-text`), con soporte de entrada `--image` en `tensix-runner` a partir del commit `75a66da`.
- Razonamiento y generacion de codigo: no se detallan capacidades especificas en la model card, pero el modelo base Qwen3.6-27B es un modelo de proposito general.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la evaluacion incluye Wikipedia en coreano, lo que sugiere cobertura multilingue, pero no se detalla la lista de idiomas.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Decodificacion especulativa MTP: la model card indica que las mediciones se realizaron con MTP desactivado (`MTP off`).

## Casos de uso

- Despliegue en NPU Tenstorrent Blackhole y Wormhole: el modelo esta empaquetado como tiles Tensix y se ejecuta con `tensix-runner` y `tensix-kernels`, lo que permite inferencia local en hardware de Tenstorrent sin GPU convencional. La carpeta `bfp4-packed` reduce el peso a 20,606 GB, adecuada para configuraciones con memoria limitada.
- Inferencia multimodal imagen-texto: el pipeline `image-text-to-text` y el soporte `--image` en `tensix-runner` permiten tareas de descripcion de imagenes, respuesta a preguntas visuales y analisis de documentos con imagenes.
- Servicio de chat con contexto multilingue: la evaluacion sobre Wikipedia en coreano y WikiText-2 indica que el modelo mantiene calidad en al menos ingles y coreano tras la cuantizacion, lo que lo hace apto para asistentes conversacionales en esos idiomas.
- Escalado horizontal con tensor parallelism: la model card reporta throughput de decodificacion de 21,10 tok/s en 1 chip, 31,32 tok/s en TP2 y 45,28 tok/s en TP4, lo que permite dimensionar el despliegue segun el SLA de latencia requerido.
- Entornos con restricciones energeticas: el consumo medido de 3,561 J/token en monocanal y 78,0 W de potencia hace al modelo adecuado para despliegues en edge o en centros de datos con presupuesto termico ajustado.
- Prototipado e investigacion en cuantizacion de bajo bit: las dos carpetas (BFP4 y BFP8) con metricas KL publicadas permiten comparar el impacto de la precision en la calidad de salida, util para estudiar tecnicas de block floating point.
- Integracion en pipelines de transformacion de pesos: la herramienta `tensix-bfp-gptq` permite desempaquetar a BF16, lo que facilita flujos de validacion y comparacion contra el modelo base.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.005,91 | 21,10 | 20,71 | 21,91 | 78,0 | 3,561 |
| `bfp4-packed/` | 2 (TP2) | 1.166,74 | 31,32 | 30,68 | 33,15 | 143,0 | 4,314 |
| `bfp4-packed/` | 4 (TP4) | 1.221,09 | 45,28 | 43,72 | 49,86 | 262,1 | 5,257 |

Calidad de la cuantizacion (KL media frente a BF16 sobre 16.240 posiciones en WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion, DeltaNet y MLP en `bfloat4_b`; resto en `bf16` | 20,606 | 0,03097 |
| `bfp8-packed/` | Atencion, DeltaNet y MLP en `bfloat8_b`; resto en `bf16` | 32,770 | 0,00081 |

Fidelidad numerica reportada: coincidencia greedy-32 con transformers de 31+1/32 en 1 chip (PCC por capa >= 0,999995), 31+1/32 en TP2 sobre el commit `fd4b99b` (PCC >= 0,999985) y 32/32 en TP4 sobre `fd4b99b` (PCC >= 0,999976).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole. La model card no contempla ejecucion en GPU convencional.
- Memoria: la carpeta `bfp4-packed` ocupa 20,606 GB empaquetada y `bfp8-packed` 32,770 GB; el repositorio completo mide 46,5 GB. No se especifica la VRAM o memoria de dispositivo necesaria para inferencia.
- Configuraciones validadas: Blackhole p300c en 1 chip, TP2 y TP4 sobre TT-QuietBox 2, con limite de placa de 180 W.
- Potencia y energia: 78,0 W y 3,561 J/token en monocanal; 143,0 W y 4,314 J/token en TP2; 262,1 W y 5,257 J/token en TP4.
- No cabe en GPU consumer (RTX 4090, etc.) porque el formato de pesos esta empaquetado para Tensix y no es compatible con CUDA.
- Despliegue: `tensix-runner` (commit `ce67aea`) con `tensix-kernels` (commit `02d7470`) sobre TT-NN 0.83.0. Para entrada de imagen se requiere `tensix-runner` en commit `75a66da` o posterior.
- Desempaquetado a BF16: `python -m tensix_bfp.packed unpack <carpeta> <salida>` mediante `tensix-bfp-gptq`.
- Descarga selectiva: `hf download Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix --include "bfp4-packed/*" --local-dir <ruta>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix-BFP4 | 27B | No disponible | BFP4 / BFP8 + BF16 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen3.6-27B (base) | 27B | No disponible | BF16 | Apache 2.0 | GPU / CPU |
| Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix (BFP8) | 27B | No disponible | BFP8 + BF16 | Apache 2.0 | Tenstorrent Tensix |

No se dispone de datos de benchmarks comparativos frente a modelos de otros fabricantes en la informacion proporcionada. La unica comparativa cuantitativa disponible es frente al propio modelo base en BF16 (divergencia KL) y entre las dos variantes BFP4 y BFP8 del mismo autor.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media KL de 0,03097 frente a BF16, sustancialmente mayor que la de BFP8 (0,00081); para tareas sensibles a la precision numerica conviene evaluar BFP8 o el modelo base.
- El modelo esta empaquetado exclusivamente para Tensix (Wormhole y Blackhole) y no es ejecutable directamente en GPU CUDA ni en CPU sin desempaquetar a BF16.
- La model card no detalla sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma.
- No se especifica la longitud de contexto soportada, dato critico para planificar cargas de trabajo de contexto largo.
- El proyecto es comunitario y no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Las mediciones de rendimiento se realizaron con batch 1 y MTP desactivado, por lo que el throughput en produccion con batching o decodificacion especulativa puede diferir.
- El recuento de parametros no esta verificado por la plataforma; el tamano de 27B proviene del identificador del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse (el autor indica que se registran en `NOTICE`).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
