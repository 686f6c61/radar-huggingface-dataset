# Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP es una cuantizacion del modelo Qwen/Qwen2.5-7B-Instruct publicada por Xylolabs, empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante los formatos de bloque flotante bfloat4_b y bfloat8_b, con pesos organizados en tiles Tensix y una precision por carpeta. No es un modelo nuevo: es una reempaquetacion de inferencia del Qwen2.5-7B-Instruct original, orientada a ejecutar el modelo sobre aceleradores Tenstorrent en lugar de GPU convencionales.

La relevancia de esta publicacion es la combinacion de cuantizacion agresiva a 4 bits en el bloque MLP (bfloat4_b) con atencion en bfloat8_b y el resto en bf16, lo que reduce el peso empaquetado a 6,269 GB frente a los 9,121 GB de la variante BFP8, con una divergencia KL media de 0,0470 frente a BF16 en 16.104 posiciones de texto en ingles y coreano. El autor documenta resultados de throughput y consumo energetico en Blackhole (TT-QuietBox 2) con 1, 2 y 4 chips, lo que permite estimar la eficiencia de despliegue en hardware Tenstorrent.

El repositorio tiene 13,2 GB en total (incluye ambas variantes empaquetadas), licencia Apache 2.0 heredada del modelo base y una adopcion muy baja en el momento de la consulta (50 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct base), empaquetado en tiles Tensix |
| Parametros totales | No disponible en la informacion proporcionada (modelo base: Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16`) y BFP8 (atencion y MLP `bfloat8_b`, resto `bf16`) |
| Idiomas soportados | Ingles (etiqueta `language: [en]` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-7B-Instruct, un transformer decoder-only de la familia Qwen2.5 con 7.000 millones de parametros y ajuste por instrucciones. Esta publicacion no reentrena el modelo: aplica cuantizacion post-entrenamiento (GPTQ con precisiones de bloque flotante, segun el nombre del repositorio `tensix-bfp-gptq`) y reempaqueta los pesos en el formato nativo de las NPU Tensix de Tenstorrent, con una precision distinta por bloque: en la variante BFP4 el MLP usa `bfloat4_b`, la atencion usa `bfloat8_b` y el resto permanece en `bf16`; en la variante BFP8 tanto atencion como MLP usan `bfloat8_b` y el resto queda en `bf16`.

La innovacion tecnica principal es el empaquetado en tiles Tensix con precisiones mixtas por bloque, pensado para los aceleradores Wormhole y Blackhole mediante el stack `tt-metal`/`ttnn`/`tt-forge` y el runtime `tensix-runner`. El autor reporta que la decodificacion greedy de 32 tokens coincide con la implementacion de transformers en el modelo base (`31+1/32` en BFP4 con 1, 2 y 4 chips; `32/32` en BFP8 con 1, 2 y 4 chips) y que la PCC minima por capa es >= 0,999813, lo que indica que la cuantizacion preserva la fidelidad numerica de forma controlada. La divergencia KL media frente a BF16 se mide sobre 16.104 posiciones de WikiText-2 y Wikipedia en coreano.

## Capacidades

- Generacion de texto en ingles, heredada del Qwen2.5-7B-Instruct base.
- Razonamiento, codigo y matematicas: capacidades del modelo base, no reevaluadas en esta publicacion.
- Ajuste por instrucciones y formato conversacional del Qwen2.5-7B-Instruct.
- Inferencia sobre NPU Tenstorrent Wormhole y Blackhole mediante `tensix-runner`.
- Desempaquetado a BF16 para inspeccion o reutilizacion con `tensix-bfp-gptq`.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar Qwen2.5-7B-Instruct en Wormhole o Blackhole con `tensix-runner` cuando no se dispone de GPU NVIDIA o se busca eficiencia energetica; el autor reporta 57,98 tok/s sostenidos con 1 chip Blackhole y 1,305 J/token en BFP4.
- Servicio de chat en ingles de baja latencia: la variante BFP4 alcanza 4.277,98 tok/s de prefill (pp512) y 57,32 tok/s de decode (tg128) en un solo chip Blackhole, adecuado para asistencia conversacional en ingles con cargas moderadas.
- Escalado horizontal en TT-QuietBox 2: con 4 chips Blackhole la variante BFP4 llega a 9.213,78 tok/s de prefill y 99,10 tok/s de decode, util para servir varios usuarios concurrentes en un mismo nodo.
- Evaluacion de cuantizacion BFP4 frente a BFP8: comparar la divergencia KL (0,0470 frente a 0,00158) y el throughput para decidir el equilibrio precision/coste en una aplicacion concreta.
- Prototipado de pipelines de inferencia en entornos Tenstorrent: usar `tensix-runner` y `tensix-kernels` para validar kernels y flujos de decodificacion antes de pasar a produccion.
- Investigacion sobre cuantizacion de bloque flotante: el repositorio `tensix-bfp-gptq` permite desempaquetar a BF16 y estudiar el impacto de `bfloat4_b`/`bfloat8_b` en capas concretas.
- Inferencia en entornos con restricciones de memoria: la variante BFP4 empaquetada ocupa 6,269 GB, frente a 9,121 GB de BFP8, lo que facilita su ajuste en memoria de dispositivo limitada.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c 180 W TDP, batch 1, decode trazado sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 |
| `bfp4-packed/` | 2 | 6.781,93 | 77,46 | 71,05 | 79,50 | 122,5 | 1,540 |
| `bfp4-packed/` | 4 | 9.213,78 | 99,10 | 88,21 | 102,11 | 214,9 | 2,104 |
| `bfp8-packed/` | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 |
| `bfp8-packed/` | 2 | 6.129,51 | 62,56 | 58,91 | 65,72 | 132,7 | 2,019 |
| `bfp8-packed/` | 4 | 7.534,28 | 86,60 | 76,21 | 87,88 | 225,2 | 2,562 |

Fidelidad frente a BF16:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16` | 6,269 | 0,0470 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`, resto `bf16` | 9,121 | 0,00158 |

La KL se calcula sobre 16.104 posiciones de WikiText-2 (ingles) y Wikipedia en coreano. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole; las mediciones publicadas usan Blackhole p300c (180 W TDP) en configuraciones de 1, 2 y 4 chips.
- Memoria: el peso empaquetado ocupa 6,269 GB en BFP4 y 9,121 GB en BFP8; el repositorio completo ocupa 13,2 GB. No se dispone de estimacion de VRAM para GPU porque los pesos estan en formato Tensix, no en safetensors estandar.
- GPU consumer: no aplica directamente; para ejecutar en GPU seria necesario desempaquetar a BF16 con `tensix-bfp-gptq`, lo que devuelve el modelo a un tamano de ~7B en BF16.
- Opciones de despliegue: `tensix-runner` (runtime de Xylolabs) con `tensix-kernels` sobre TT-NN 0.83.0; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; con 1 chip Blackhole BFP4 se obtienen 57,98 tok/s sostenidos y 1,305 J/token; con 4 chips, 102,11 tok/s sostenidos y 2,104 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP | Base 7B (no especificado en la ficha) | No disponible | Tiles Tensix, NPU Tenstorrent | Apache 2.0 | Hugging Face, 50 descargas |
| Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP8 | Base 7B | No disponible | Tiles Tensix, NPU Tenstorrent | Apache 2.0 | Misma publicacion (carpeta `bfp8-packed/`) |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | No disponible en la informacion proporcionada | Safetensors BF16, GPU | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a otras cuantizaciones (GPTQ, AWQ, GGUF) del mismo modelo base.

## Limitaciones y advertencias

- La model card declara unicamente ingles como idioma soportado, aunque la evaluacion KL incluye texto en coreano; no se garantiza calidad multilingue.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,0470 frente a BF16, notablemente mayor que la de BFP8 (0,00158); en tareas sensibles a la precision puede ser preferible BFP8.
- El modelo esta empaquetado para NPU Tenstorrent; no es ejecutable directamente en GPU ni en CPU sin desempaquetar a BF16.
- No se documentan resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) ni evaluaciones de sesgo o alucinacion en la informacion proporcionada.
- No se documenta soporte de tool calling, agentes, vision ni modo de razonamiento extendido.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La adopcion es muy baja (50 descargas, 0 likes), por lo que la validacion por parte de la comunidad es limitada.
- Licencia Apache 2.0: permite uso comercial, pero las modificaciones deben documentarse en `NOTICE` segun indica el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desempaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
