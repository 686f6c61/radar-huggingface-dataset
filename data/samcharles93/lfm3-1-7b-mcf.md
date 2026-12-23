# samcharles93/LFM3-1.7B-MCF

## Resumen

LFM3-1.7B-MCF es una version cuantizada en formato MCF (Model Container Format) del modelo LiquidAI/LFM3-1.7B, publicada por el usuario samcharles93 para su uso con el runtime Mantle. El modelo base es un transformer de 1.700 millones de parametros desarrollado por Liquid AI, disenado para despliegue en dispositivos edge y entornos con recursos limitados. Esta variante aplica cuantizacion GPTQ calibrada sobre los pesos originales en BF16, reduciendo el tamano del repositorio a 2,2 GB y ofreciendo dos contenedores: uno uniforme en `nq4-32` (945 MiB) y otro mixto `nq4-32`/`q8` (1,09 GiB) con mayor fidelidad en proyecciones sensibles.

La relevancia de esta publicacion radica en que permite ejecutar un modelo conversacional multilingue de 1,7B en GPUs de consumo con 4 GiB de VRAM, manteniendo una fidelidad respecto al modelo BF16 de referencia medida en KL divergence y acuerdo top-1. El modelo soporta 16 idiomas, incluyendo espanol, y esta orientado a generacion de texto y conversacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM3-1.7B; detalles de atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 1,7B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ `nq4-32` (4 bits no uniforme, tabla de 16 niveles, escalas BF16 por grupo de 32), `q8` (8 bits simetrico por bloques), `bf16` keep para RMSNorms y convoluciones depthwise |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | MCF v1.4 (`aligned64`), contenedores `.mcf` con manifiestos `integrity.v1` embebidos |

Variantes disponibles:

| Archivo | Tamano | Bytes | bpw medio | Asignacion |
|---|---:|---:|---:|---|
| `LFM3-1.7B.nq4-32-gptq.mcf` | 945,06 MiB | 990.968.496 | 4,59 | GPTQ `nq4-32` uniforme |
| `LFM3-1.7B.nq4-32-q8.mcf` | 1,09 GiB | 1.171.504.528 | 5,42 | GPTQ `nq4-32` en FFN/conv + `q8` en embed/head y atencion sensible |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-1.7B, un transformer de 1,7B parametros de Liquid AI. La informacion disponible no detalla la arquitectura interna del modelo base (tipo de atencion, capas, dimensiones), aunque la presencia de kernels de convolucion depthwise y "short-convolution" en el mapa de precision sugiere un diseno hibrido con componentes convolucionales junto a la atencion estandar. El modelo original fue entrenado por Liquid AI; los datos de entrenamiento, numero de tokens y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

La cuantizacion de esta variante se realizo con GPTQ calibrado sobre 8.192 tokens de un conjunto mixto de matematicas, chat, codigo Go y documentacion tecnica, usando `--damp 0.3` y `--act-order`. Se conservan en BF16 los 132 tensores de normalizacion (RMSNorm) y los kernels de convolucion depthwise (757,50 KiB). En la variante mixta, los tensores `q8` incluyen el embedding/output head con pesos atados, todas las proyecciones `k_proj`, `v_proj` y `gate_proj` de las 11 capas de atencion, 10 de 11 `o_proj`, 6 de 11 `q_proj` y 2 `conv.out_proj` sensibles. Los pesos FFN `w1`/`w3` se mantienen emparejados en `nq4-32` para preservar la ruta rapida de tile MMA fusionada `gate+up+act+quant`.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo (la calibracion incluye codigo Go y documentacion tecnica, lo que indica soporte general de codigo).
- Matematicas (presente en el conjunto de calibracion).
- Capacidades multilingues en 16 idiomas: ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso y polaco.
- Orientado a despliegue edge por su tamano reducido y su cuantizacion a 4/8 bits.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en edge: el modelo puede ejecutarse en GPUs de portatil con 4 GiB de VRAM (medido en una RTX 3050 Laptop), lo que permite desplegar un chatbot local sin depender de la nube, con soporte de 16 idiomas.
- Generacion de codigo en entornos con recursos limitados: la calibracion incluyo codigo Go y documentacion tecnica, y el modelo cabe en 945 MiB, por lo que es adecuado para autocompletado o generacion de fragmentos en estaciones de trabajo modestas.
- Traduccion y atencion multilingue: al cubrir 16 idiomas, puede usarse para tareas de traduccion o atencion al cliente en varios idiomas desde un unico despliegue.
- Prototipado rapido de aplicaciones de IA generativa: el formato MCF con manifiestos de integridad BLAKE3 permite verificar la integridad de los pesos en pipelines de despliegue, util en entornos de investigacion reproducibles.
- Inferencia con batching en servidor modesto: con batching continuo a B=16 alcanza 1.073 tok/s en decode sobre una RTX 3050 Laptop, lo que permite servir a varios usuarios concurrentes en hardware de gama baja.
- Educacion e investigacion: el modelo y sus variantes cuantizadas sirven para estudiar tecnicas de cuantizacion GPTQ y comparar fidelidad (KL, acuerdo top-1) frente al modelo BF16 de referencia.
- Despliegue offline en dispositivos: el tamano de 945 MiB y el bajo consumo de VRAM (1,11 GiB a B=1) lo hacen apto para equipos sin conexion o con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

Calidad medida con `mantle compare --backend cuda` frente al contenedor BF16 `LFM3-1.7B.mcf` en dos benchmarks completamente fuera de la calibracion.

Conjunto mixto de matematicas, codigo, documentacion y chat (1.023 posiciones, PPL de referencia 4,5015):

| Variante | Tamano | Mean KL | Median KL | p99 KL | Max KL | Top-1 agree | Model PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| `nq4-32-q8` (GPTQ mixto) | 1,09 GiB | 0,02128 | 0,00631 | 0,15483 | 2,68194 | 95,99% | 4,5554 |
| `nq4-32-gptq` (GPTQ uniforme) | 945,06 MiB | 0,02348 | 0,00872 | 0,22103 | 0,63261 | 94,53% | 4,5636 |
| `nq4-32` sin calibrar (ref) | 945,06 MiB | 0,06468 | 0,02167 | 0,46901 | 5,58170 | 90,71% | 4,5444 |
| `k4` sin calibrar (ref) | 906,42 MiB | 0,09454 | 0,03733 | 0,84211 | 4,30940 | 87,78% | 4,6505 |

Prosa literaria fuera de calibracion (`eval.txt`, 511 posiciones, PPL de referencia 14,9165):

| Variante | Tamano | Mean KL | Median KL | p99 KL | Max KL | Top-1 agree | Model PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| `nq4-32-q8` (GPTQ mixto) | 1,09 GiB | 0,03821 | 0,02732 | 0,22112 | 0,91157 | 90,02% | 15,2322 |
| `nq4-32-gptq` (GPTQ uniforme) | 945,06 MiB | 0,06297 | 0,04688 | 0,27902 | 1,69237 | 84,34% | 15,6782 |
| `nq4-32` sin calibrar (ref) | 945,06 MiB | 0,09488 | 0,06817 | 0,47905 | 2,10091 | 82,39% | 15,1700 |
| `k4` sin calibrar (ref) | 906,42 MiB | 0,20241 | 0,15850 | 0,85052 | 2,07527 | 74,17% | 18,0352 |

Rendimiento medido en una NVIDIA RTX 3050 Laptop de 4 GiB con Mantle v1.3.0 (`--backend cuda`, `chat-2k --cold` para B=1 y batching continuo a B=16):

| Variante | Prefill (`chat-2k --cold`) | Decode (B=1) | Decode (B=16) | VRAM (B=1 / B=16) |
|---|---:|---:|---:|---:|
| `LFM3-1.7B.nq4-32-gptq.mcf` | 4.394 tok/s | 146,6 tok/s | 1.073 tok/s | 1,11 / 1,14 GiB |
| `LFM3-1.7B.nq4-32-q8.mcf` | 4.068 tok/s | 124,6 tok/s (valor truncado en la informacion disponible) | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,11 GiB a B=1 y 1,14 GiB a B=16 para la variante `nq4-32-gptq` en una RTX 3050 Laptop (medicion real con Mantle v1.3.0). La variante `nq4-32-q8` ocupa aproximadamente 172 MiB mas (presupuesto de 1.100 MiB en el barrido de asignacion).
- GPU recomendadas: cualquier GPU NVIDIA con al menos 2 GiB de VRAM para la variante uniforme; la medicion oficial se realizo en una RTX 3050 Laptop de 4 GiB. No se dispone de datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con 2-4 GiB de VRAM como la RTX 3050 Laptop.
- Opciones de despliegue: runtime Mantle (libreria `mantle`, backend CUDA). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: prefill de 4.394 tok/s (`nq4-32-gptq`) y 4.068 tok/s (`nq4-32-q8`); decode de 146,6 tok/s a B=1 y 1.073 tok/s a B=16 para la variante uniforme, sobre RTX 3050 Laptop.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-MCF (`nq4-32-gptq`) | 1,7B | no disponible | lfm1.0 | MCF (GPTQ 4 bits) | Hugging Face, runtime Mantle |
| LFM3-1.7B-MCF (`nq4-32-q8`) | 1,7B | no disponible | lfm1.0 | MCF (GPTQ 4/8 bits mixto) | Hugging Face, runtime Mantle |
| LiquidAI/LFM3-1.7B (BF16) | 1,7B | no disponible | lfm1.0 | BF16 (3,18 GiB, 286 tensores) | Hugging Face |
| `k4` sin calibrar (referencia interna) | 1,7B | no disponible | lfm1.0 | MCF (4 bits) | Referencia del autor |

La comparativa con modelos de otros fabricantes (por ejemplo, Llama o Qwen de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion respecto al BF16: en prosa literaria, la variante uniforme baja del 100% al 84,34% de acuerdo top-1 y el Mean KL sube a 0,06297; en el conjunto mixto, el acuerdo top-1 es del 94,53%.
- La variante `nq4-32-gptq` presenta un Max KL de 2,68194 en el conjunto mixto, superior al de la variante mixta (0,91157 en prosa), lo que indica casos puntuales de mayor divergencia.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad o alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; el modelo cubre 16 idiomas, pero no se detalla la calidad por idioma.
- Restricciones de licencia: el modelo se distribuye bajo LFM Open License v1.0 (licencia "other" en Hugging Face). Es necesario revisar los terminos de la licencia antes de uso comercial.
- Caveat de produccion: el formato MCF solo es compatible con el runtime Mantle; no es un formato estandar como GGUF o safetensors, lo que limita la portabilidad a otros motores de inferencia.
- El repositorio tiene 18 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validacion comunitaria.
- La model card no documenta el proceso de entrenamiento del modelo base ni sus datos, por lo que no se puede evaluar la composicion del dataset original.

## Enlaces

- Hugging Face: https://huggingface.co/samcharles93/LFM3-1.7B-MCF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio Mantle: https://github.com/samcharles93/mantle
- Especificacion del formato MCF: https://github.com/samcharles93/mantle/blob/main/model-container-file.md
