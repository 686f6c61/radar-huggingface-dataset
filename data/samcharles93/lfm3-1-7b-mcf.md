# samcharles93/LFM3-1.7B-MCF

## Resumen

LFM3-1.7B-MCF es un paquete de cuantizacion del modelo LiquidAI/LFM3-1.7B, publicado por el usuario samcharles93 en un formato propietario denominado Model Container Format (MCF) v1.4, pensado para su uso con el runtime Mantle. Se trata de un modelo de 1.700 millones de parametros orientado a generacion de texto conversacional y despliegue en el borde (edge), con soporte para 16 idiomas. El paquete ofrece dos variantes cuantizadas: una uniforme GPTQ de 4 bits (nq4-32) de 945,06 MiB y una mixta que combina nq4-32 con capas en 8 bits (q8) de 1,09 GiB.

La relevancia de esta publicacion radica en que demuestra una metodologia de cuantizacion calibrada con GPTQ sobre un modelo compacto, midiendo la degradacion respecto al BF16 original mediante divergencia KL y acuerdo top-1 en benchmarks retenidos. El resultado es un modelo que cabe en GPU de consumo (por ejemplo, una RTX 3050 Laptop de 4 GiB) con un consumo de VRAM de entre 1,11 y 1,33 GiB y velocidades de decodificacion de 146,6 tok/s en B=1 y 1.073 tok/s en B=16 para la variante uniforme.

Es importante senalar que este repositorio no contiene pesos en safetensors ni GGUF, sino contenedores .mcf que requieren el runtime Mantle v1.3.0 o superior. La licencia heredada es LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con short-convolution depthwise (LFM3, segun el modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | nq4-32 (4 bits no uniforme, 16 niveles, escalas BF16 por grupo de 32, GPTQ calibrado), q8 (8 bits simetrico por bloques), bf16 (keep para RMSNorm y conv depthwise) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | MCF v1.4 (aligned64) con manifiestos integrity.v1 embebidos (BLAKE3) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-1.7B emplea una arquitectura LFM3 con capas de atencion y modulos de short-convolution depthwise, segun se desprende del mapa de precision del repositorio (que menciona proyecciones k_proj, v_proj, q_proj, o_proj, gate_proj, FFN w1/w2/w3 y kernels conv.conv, conv.in_proj y conv.out_proj). El contenedor cuantizado conserva en bf16 las 132 RMSNorm y los kernels depthwise de short-convolution (757,50 KiB en total), mientras que el resto de tensores se cuantiza.

La cuantizacion se realizo con GPTQ calibrado sobre 8.192 tokens de una mezcla de matematicas, chat, codigo Go y documentacion tecnica, con los parametros `--damp 0.3 --act-order`. La variante nq4-32-gptq aplica cuantizacion uniforme de 4 bits no uniforme (16 niveles, escalas BF16 por grupo de 32, ~4,59 bpw). La variante nq4-32-q8 mantiene en 8 bits las proyecciones mas sensibles: embedding/lm_head compartidos, todas las k_proj/v_proj/gate_proj de las 11 capas de atencion, 10/11 o_proj, 6/11 q_proj y 2 conv.out_proj sensibles; el resto (incluidos los 72 tensores FFN w1/w2/w3, 13 conv.in_proj, 11 conv.out_proj, 5 q_proj y 1 o_proj) se cuantiza en nq4-32, manteniendo w1+w3 emparejados para preservar el camino rapido de tile MMA fusionado gate+up+act+quant.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en 16 idiomas (ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso y polaco).
- Razonamiento y generacion de codigo (la calibracion incluyo codigo Go y la model card propone como ejemplo escribir una busqueda binaria iterativa en Rust).
- Matematicas y documentacion tecnica (segun la mezcla de calibracion).
- Soporte de chat con plantilla de chat heredada del modelo base.
- Capacidades de agente, tool calling o modo thinking: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en el borde: el modelo cabe en 1,11-1,33 GiB de VRAM y alcanza 146,6 tok/s en B=1 en una RTX 3050 Laptop de 4 GiB, lo que permite ejecutar un chatbot local en portatiles o dispositivos con GPU de gama baja.
- Generacion de codigo en local: la variante nq4-32-q8 mantiene un 95,99% de acuerdo top-1 con el BF16 en un benchmark mixto de matematicas, codigo, documentacion y chat, adecuada para autocompletado y generacion de funciones en entornos sin conexion.
- Servicio multiusuario con batching continuo: con B=16 la variante uniforme alcanza 1.073 tok/s de decodificacion, lo que permite atender peticiones concurrentes en un servidor pequeno con GPU de consumo.
- Traduccion y atencion multilingue: al cubrir 16 idiomas, puede emplearse para traduccion o asistencia en idiomas como arabe, hindi, tailandes o vietnamita en aplicaciones de mensajeria.
- Prototipado de agentes y pipelines de razonamiento: el modelo base LFM3 esta orientado a text-generation y conversational, por lo que puede integrarse en flujos de generacion de texto con contexto moderado; para tool calling habria que verificar capacidades no documentadas en esta ficha.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica metricas de divergencia KL y acuerdo top-1 frente al BF16, lo que lo convierte en un caso de estudio util para investigadores que comparan GPTQ calibrado frente a cuantizacion sin calibrar.
- Despliegue con verificacion de integridad: los manifiestos BLAKE3 embebidos permiten verificar la integridad de los pesos antes de cargarlos en produccion mediante `mantle verify --require-integrity`.

## Benchmarks y rendimiento

Calidad medida con `mantle compare --backend cuda` frente al contenedor BF16 de LFM3-1.7B en dos benchmarks retenidos (disjuntos de la calibracion):

Benchmark mixto de matematicas, codigo, documentacion y chat (1.023 posiciones, PPL de referencia 4,5015):

| Variante | Tamano | Mean KL | Median KL | p99 KL | Max KL | Top-1 agree | Model PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| nq4-32-q8 (GPTQ mixto) | 1,09 GiB | 0,02128 | 0,00631 | 0,15483 | 2,68194 | 95,99% | 4,5554 |
| nq4-32-gptq (GPTQ uniforme) | 945,06 MiB | 0,02348 | 0,00872 | 0,22103 | 0,63261 | 94,53% | 4,5636 |
| nq4-32 sin calibrar (ref) | 945,06 MiB | 0,06468 | 0,02167 | 0,46901 | 5,58170 | 90,71% | 4,5444 |
| k4 sin calibrar (ref) | 906,42 MiB | 0,09454 | 0,03733 | 0,84211 | 4,30940 | 87,78% | 4,6505 |

Benchmark de prosa literaria retenida (511 posiciones, PPL de referencia 14,9165):

| Variante | Tamano | Mean KL | Median KL | p99 KL | Max KL | Top-1 agree | Model PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| nq4-32-q8 (GPTQ mixto) | 1,09 GiB | 0,03821 | 0,02732 | 0,22112 | 0,91157 | 90,02% | 15,2322 |
| nq4-32-gptq (GPTQ uniforme) | 945,06 MiB | 0,06297 | 0,04688 | 0,27902 | 1,69237 | 84,34% | 15,6782 |
| nq4-32 sin calibrar (ref) | 945,06 MiB | 0,09488 | 0,06817 | 0,47905 | 2,10091 | 82,39% | 15,1700 |
| k4 sin calibrar (ref) | 906,42 MiB | 0,20241 | 0,15850 | 0,85052 | 2,07527 | 74,17% | 18,0352 |

Rendimiento medido en una NVIDIA RTX 3050 Laptop 4 GiB con Mantle v1.3.0 (`--backend cuda`, `chat-2k --cold` para B=1 y batching continuo a B=16):

| Variante | Prefill (chat-2k --cold) | Decode (B=1) | Decode (B=16) | VRAM (B=1 / B=16) |
|---|---:|---:|---:|---:|
| LFM3-1.7B.nq4-32-gptq.mcf | 4.394 tok/s | 146,6 tok/s | 1.073 tok/s | 1,11 / 1,14 GiB |
| LFM3-1.7B.nq4-32-q8.mcf | 4.068 tok/s | 124,6 tok/s | 944,4 tok/s | 1,30 / 1,33 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,11-1,14 GiB (nq4-32-gptq) y 1,30-1,33 GiB (nq4-32-q8) para B=1 y B=16 respectivamente, medidos en RTX 3050 Laptop 4 GiB.
- GPU recomendadas: cualquier GPU CUDA con al menos 2 GiB de VRAM libre; el propio autor reporta mediciones en RTX 3050 Laptop de 4 GiB. No hay datos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, con holgura en tarjetas de 4 GiB o superiores (RTX 3050, RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: Mantle v1.3.0 o superior (runtime requerido para el formato MCF). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: prefill de 4.394 tok/s (nq4-32-gptq) y 4.068 tok/s (nq4-32-q8); decodificacion de 146,6 tok/s (B=1) y 1.073 tok/s (B=16) para nq4-32-gptq; 124,6 tok/s (B=1) y 944,4 tok/s (B=16) para nq4-32-q8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-MCF (nq4-32-gptq) | 1,7B | no disponible | MCF v1.4 | LFM Open License v1.0 | Hugging Face (samcharles93) |
| LFM3-1.7B-MCF (nq4-32-q8) | 1,7B | no disponible | MCF v1.4 | LFM Open License v1.0 | Hugging Face (samcharles93) |
| LiquidAI/LFM3-1.7B (BF16, modelo base) | 1,7B | no disponible | safetensors (presumible) | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| nq4-32 sin calibrar (referencia interna) | 1,7B | no disponible | MCF v1.4 | LFM Open License v1.0 | no disponible como repositorio separado |
| k4 sin calibrar (referencia interna) | 1,7B | no disponible | MCF v1.4 | LFM Open License v1.0 | no disponible como repositorio separado |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos en safetensors ni GGUF; solo contenedores .mcf que requieren el runtime Mantle v1.3.0 o superior, lo que limita su uso a ese ecosistema.
- La cuantizacion introduce degradacion medible: en prosa literaria la variante uniforme baja a un 84,34% de acuerdo top-1 y eleva la PPL de 14,9165 a 15,6782; la variante mixta mejora hasta 90,02% y 15,2322.
- La calibracion se realizo sobre 8.192 tokens de matematicas, chat, codigo Go y documentacion tecnica; el rendimiento en dominios alejados de esa mezcla (por ejemplo, prosa literaria) es peor, como muestran los benchmarks.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de sesgos en la informacion disponible.
- Longitud de contexto: no disponible; no se puede garantizar el comportamiento en conversaciones largas.
- Licencia LFM Open License v1.0: es una licencia "other" con terminos propios; deben revisarse las restricciones de uso comercial antes de desplegar en produccion.
- El modelo es de 1,7B parametros, por lo que su capacidad de razonamiento complejo y de codigo es limitada frente a modelos de mayor tamano.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (16 de diciembre de 2026), por lo que no cuenta con validacion comunitaria.
- Los benchmarks de calidad y rendimiento proceden del propio autor del repositorio y no han sido replicados de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/samcharles93/LFM3-1.7B-MCF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Especificacion del formato MCF: https://github.com/samcharles93/mantle/blob/main/model-container-file.md
- Runtime Mantle: https://github.com/samcharles93/mantle
- Releases de Mantle: https://github.com/samcharles93/mantle/releases
- Licencia (archivo LICENSE en el repositorio): https://huggingface.co/samcharles93/LFM3-1.7B-MCF/blob/main/LICENSE
