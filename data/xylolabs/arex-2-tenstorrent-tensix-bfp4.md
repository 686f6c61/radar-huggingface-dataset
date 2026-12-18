# Xylolabs/AREX-2-Tenstorrent-Tensix-BFP4

## Resumen

AREX-2-Tenstorrent-Tensix-BFP4 es una cuantizacion de los pesos del modelo BAAI/AREX-2 (un fine-tune orientado a agentes de Qwen/Qwen3.8-27B) empaquetada en tiles Tensix para aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El modelo original es multimodal de tipo imagen-texto-a-texto, y esta version mantiene el pipeline `image-text-to-text` pero adapta los pesos a formatos de punto flotante por bloques (block floating point) propios del hardware Tensix: `bfloat4_b` y `bfloat8_b`.

El repositorio publica dos variantes empaquetadas: una BFP4 de 18,572 GB (atencion, DeltaNet y MLP en `bfloat4_b`, LM head en `bfloat8_b`, resto en `bf16`) con una divergencia media de 0,03640 KL frente a BF16, y una BFP8 de 31,927 GB con 0,00082 KL. La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B de parametros en NPUs de Tenstorrent con requisitos de memoria reducidos y metricas de rendimiento y consumo energetico publicadas.

La licencia es Apache 2.0, heredada del modelo base, y el proyecto se declara independiente de Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (hibrida atencion/DeltaNet) y MLP, segun la model card del modelo base |
| Parametros totales | 27B (heredado de Qwen/Qwen3.8-27B, segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en tiles Tensix; resto en `bf16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base BAAI/AREX-2 es un fine-tune de Qwen/Qwen3.8-27B orientado a tareas de agente, con arquitectura que combina capas de atencion con capas DeltaNet (mecanismo de atencion lineal recurrente) y capas MLP. Esta version no reentrena el modelo: aplica cuantizacion post-entrenamiento (GPTQ con punto flotante por bloques) y empaqueta los pesos en el formato de tiles que consumen las NPUs Tensix de Tenstorrent.

La cuantizacion se aplica de forma selectiva: en la variante BFP4, las capas de atencion, DeltaNet y MLP usan `bfloat4_b`, la LM head usa `bfloat8_b` y el resto permanece en `bf16`. La variante BFP8 usa `bfloat8_b` en atencion, DeltaNet y MLP. La calidad se mide con divergencia KL media sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, en modo plano y con plantilla de chat.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`); la model card indica que las ejecuciones con `--image` funcionan en Blackhole con `tensix-runner` `75a66da` o superior.
- Soporte de tareas de agente, al ser un fine-tune orientado a agentes de Qwen3.8-27B.
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner` y `tensix-kernels`.
- Desempaquetado a BF16 para inspeccion o reutilizacion con `tensix-bfp-gptq`.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en NPUs Tenstorrent: despliegue del modelo en TT-QuietBox 2 (Blackhole) usando `bfp4-packed/` con 1, 2 o 4 chips, obteniendo entre 21,45 y 45,73 tok/s en decodificacion tg128 y hasta 1.785,25 tok/s en prefill pp512 con 4 chips.
- Escenarios con restriccion energetica: la variante BFP4 en un chip Blackhole consume 77,9 W y 3,529 J/tok en decodificacion sostenida, adecuada para entornos con presupuesto de potencia limitado (board limit de 180 W en p300c).
- Procesamiento de imagenes y texto: el pipeline `image-text-to-text` permite tareas de descripcion de imagenes o respuesta a preguntas visuales sobre Blackhole con la version adecuada de `tensix-runner`.
- Flujos de agente: al ser un fine-tune de Qwen3.8-27B orientado a agentes, puede integrarse en pipelines de razonamiento multi-paso ejecutados sobre hardware Tensix.
- Evaluacion comparativa de cuantizacion: la variante BFP4 (18,572 GB, KL 0,03640) y la BFP8 (31,927 GB, KL 0,00082) permiten elegir el compromiso entre huella de memoria y fidelidad al BF16 en funcion del caso.
- Investigacion en hardware abierto: el proyecto usa `tt-metal`, `ttnn` y `tt-forge`, y sirve como referencia para estudios de cuantizacion BFP en aceleradores Tensix.

## Benchmarks y rendimiento

Rendimiento publicado para Blackhole (TT-QuietBox 2, p300c con limite de 180 W, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.008,12 | 21,45 | 20,99 | 22,08 | 77,9 | 3,529 |
| `bfp4-packed/` | 2 | 1.599,82 | 31,85 | 31,36 | 33,58 | 143,4 | 4,270 |
| `bfp4-packed/` | 4 | 1.785,25 | 45,73 | 45,41 | 52,70 | 264,6 | 5,020 |

Calidad de cuantizacion (KL media frente a BF16 sobre 16.240 posiciones):

| Variante | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| BFP4 (`bfp4-packed/`) | 18,572 | 0,03640 |
| BFP8 (`bfp8-packed/`) | 31,927 | 0,00082 |

La model card indica que la decodificacion greedy-32 coincide con `transformers` (32/32) y que la PCC por capa es >= 0,999972. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (no se menciona soporte en GPU convencionales).
- Huella de pesos empaquetados: 18,572 GB para BFP4 y 31,927 GB para BFP8; el repositorio completo ocupa 47,0 GB.
- Configuracion de referencia: TT-QuietBox 2 con 1, 2 o 4 chips Blackhole p300c (limite de placa de 180 W).
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; el repositorio declara compatibilidad con `tt-metal`, `ttnn` y `tt-forge`.
- Desempaquetado a BF16: `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Latencia y throughput: ver la tabla de benchmarks (21,45 a 45,73 tok/s en decodificacion tg128 segun numero de chips).
- VRAM en GPU: no disponible; el modelo esta orientado a NPUs Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| AREX-2-Tenstorrent-Tensix-BFP4 (esta ficha) | 27B (modelo base) | no disponible | Apache 2.0 | NPUs Tenstorrent Tensix | Hugging Face, 105 descargas |
| BAAI/AREX-2 (base) | 27B | no disponible | Apache 2.0 (heredada) | GPU convencional | Hugging Face |
| Qwen/Qwen3.8-27B (modelo origen) | 27B | no disponible | no disponible | GPU convencional | Hugging Face |

No se dispone de datos de rendimiento de los modelos base en la informacion proporcionada para una comparativa cuantitativa.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de 0,03640 KL frente a BF16, muy superior a la de BFP8 (0,00082); puede degradar tareas sensibles a precision.
- El modelo esta empaquetado exclusivamente para NPUs Tensix de Tenstorrent; no es ejecutable directamente en GPU o CPU sin desempacar a BF16.
- No se han publicado datos de sesgos, idiomas soportados ni evaluaciones de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.
- El soporte de imagen requiere versiones concretas de `tensix-runner` (`75a66da` o superior) y puede no estar disponible en todas las configuraciones.
- El proyecto es independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas mencionadas pertenecen a Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse (el repositorio incluye un archivo `NOTICE`).
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Modelo origen: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio del modelo
