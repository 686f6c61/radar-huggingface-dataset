# Xylolabs/Ling-3.0-tiny-Tensix-BFP4

## Resumen

Ling-3.0-tiny-Tensix-BFP4 es una cuantizacion en bloque de punto flotante (block floating point, formato `bfloat4_b`) del modelo base inclusionAI/Ling-3.0-tiny, publicada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo nuevo: es un checkpoint derivado que conserva la arquitectura híbrida original (`bailing_hybrid`, con atencion KDA y MLA) y sustituye los pesos de mayor coste por versiones de 4 bits empaquetadas, dejando el resto en bf16/float32.

El problema que resuelve es la falta de formatos de cuantizacion nativos para las NPU de Tenstorrent: el repo empaqueta los pesos en un layout especifico (con permutaciones even/odd en las cabezas rotatorias de ciertas capas) y aporta scripts de empaquetado y verificacion que permiten ejecutar el modelo con `ttnn`/`tt-metal` en lugar de CUDA. El checkpoint ocupa 4,794 GB empaquetado frente a los 15,8 GB del repo completo, y reporta una divergencia media de KL de 0,0903 frente a BF16 sobre 16.276 posiciones de texto en ingles y coreano.

Su relevancia ahora es de nicho pero concreta: para equipos que evaluan o despliegan modelos en hardware Tenstorrent (por ejemplo, un chip Blackhole p300c en un TT-QuietBox 2), este repo ofrece una ruta reproducible con metricas de calidad y de rendimiento publicadas, en lugar de obligar a cuantizar manualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (`bailing_hybrid`), con atencion KDA y MLA |
| Parametros totales | no disponible (el recuento del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en KDA, MLA, MLP denso, expertos y LM head; resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluacion de KL cubre ingles y coreano) |
| Licencia | MIT (codigo del modelo original con cabecera Apache-2.0) |
| Formato de pesos | safetensors empaquetados para Tensix (`bfp4/`) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de la familia `bailing_hybrid`, que combina capas de atencion lineal (KDA, Kimi Delta Attention) con atencion multi-head latente (MLA). La cuantizacion de Xylolabs aplica `bfloat4_b` (block floating point de 4 bits con exponente compartido por bloque) a las proyecciones KDA y MLA, al MLP denso, a los expertos y al LM head; el resto de tensores permanece en bf16 o float32. El empaquetado no es transparente: en las capas 3, 7, 11, 15, 19 y 23, `q_b_proj` y `kv_a_proj_with_mqa` requieren conservar las primeras 128 y 512 filas respectivamente y reordenar las ultimas 64 filas en pares even/odd, de modo que cualquier implementacion debe alinear sus pares rotatorios con ese orden.

No se dispone de datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. La unica innovacion tecnica documentada en este repo es el propio esquema de cuantizacion BFP4 para Tensix y los scripts `pack_tensix.py` y `verify_grid.py` que validan el layout empaquetado.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Razonamiento y conversacion multi-turno mediante plantilla de chat (la evaluacion de KL incluye texto plano y texto dentro de la plantilla de chat).
- Capacidades multilingues limitadas y no documentadas: la validacion cubre ingles y coreano, sin lista oficial de idiomas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no documentado en la informacion disponible.

## Casos de uso

- Inferencia sobre NPU Tenstorrent en produccion interna: el checkpoint esta empaquetado para Wormhole y Blackhole, de modo que puede cargarse directamente con `ttnn`/`tt-metal` sin recompilar el modelo ni reescribir el layout de pesos.
- Evaluacion de hardware Blackhole p300c: con 18 tok/s de decodificacion y 286 tok/s de prefill en un solo chip a 38,3 W, sirve para medir rendimiento y eficiencia energetica (2,102 J/tok) de cargas de trabajo LLM en ese acelerador.
- Despliegue con restricciones de memoria: los 4,794 GB empaquetados permiten alojar el modelo en dispositivos con poca memoria frente a los 15,8 GB del repo completo, manteniendo una divergencia de KL de 0,0903 respecto a BF16.
- Prototipado de pipelines de cuantizacion: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y comprobar la rejilla de cuantizacion, utiles como referencia para cuantizar otros modelos de la familia Ling.
- Chat y generacion de texto en ingles y coreano: la validacion de calidad se realizo sobre WikiText-2 y Wikipedia en coreano, ambos en plantilla de chat, por lo que esos dos idiomas son los mejor caracterizados.
- Comparacion de formatos de cuantizacion: el repo publica una tabla de KL medio frente a BF16 y referencias Q4_K_M en `BENCHMARKS.md`, lo que permite usar el checkpoint como punto de comparacion frente a GGUF de 4 bits en tareas de evaluacion de degradacion.

## Benchmarks y rendimiento

Calidad de cuantizacion (KL medio frente a BF16, 16.276 posiciones de ingles y coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---:|---:|
| `bfp4/` | BFP4 en KDA/MLA/MLP/expertos/LM head, resto bf16 | 4,794 | 0,0903 |

Rendimiento en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, limite de 180 W, un usuario, decodificacion sin trazar, media de 3 ejecuciones):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4/` | 1 | 285,93 | 18,04 | 18,25 | 18,22 | 38,3 | 2,102 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint empaquetado ocupa 4,794 GB, pero esta pensado para memoria de NPU Tensix, no para GPU con CUDA.
- GPU recomendadas: no aplica para la ruta de ejecucion principal; el destino son Tenstorrent Wormhole y Blackhole. La ejecucion en CUDA requiere el codigo original del modelo base con `trust_remote_code=True`, Transformers 4.57.1 y flash-linear-attention 0.4.2.
- Cabe en GPU consumer: no disponible; no se documenta soporte para GPUs consumer.
- Opciones de despliegue: `tensix-runner` (revision `9321318`) con `ttnn 0.83.0` sobre `tt-metal`; descarga via `hf download` con el patron `bfp4/*`.
- Latencia y throughput: 285,93 tok/s de prefill (pp512), 18,04 tok/s de decodificacion a contexto 0, 18,25 tok/s a contexto 4096 y 18,22 tok/s en tg512, con 38,3 W y 2,102 J/tok en un Blackhole p300c.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.0-tiny-Tensix-BFP4 | no disponible | no disponible | BFP4 empaquetado para Tensix | MIT | Hugging Face, 51 descargas |
| inclusionAI/Ling-3.0-tiny | no disponible | no disponible | BF16 original | MIT (segun el repo derivado) | Hugging Face, modelo base |
| Referencia Q4_K_M (mencionada en la model card) | no disponible | no disponible | GGUF 4 bits | no disponible | no disponible |

La model card cita una referencia Q4_K_M como umbral de calidad (limite de KL medio de 1,5 veces la referencia), pero no se proporcionan sus datos numericos ni el modelo concreto al que corresponde.

## Limitaciones y advertencias

- Es un checkpoint cuantizado, no un modelo nuevo: hereda todas las limitaciones del modelo base inclusionAI/Ling-3.0-tiny, que no se documentan en la informacion disponible.
- La cuantizacion introduce una divergencia media de KL de 0,0903 frente a BF16; en tareas sensibles a precision (codigo, matematicas, razonamiento largo) el impacto no esta medido.
- El layout de pesos no es estandar: las capas 3, 7, 11, 15, 19 y 23 requieren permutaciones even/odd en `q_b_proj` y `kv_a_proj_with_mqa`. Una implementacion que no respete ese orden produce resultados incorrectos.
- La evaluacion de calidad solo cubre ingles y coreano; no hay datos para castellano ni para otros idiomas.
- No hay soporte documentado para tool calling, agentes, vision ni modo de razonamiento explicito.
- La licencia MIT se aplica al modelo, pero el archivo de modelado original conserva cabecera Apache-2.0 y los scripts de Xylolabs tienen su propia licencia en `LICENSE-CODE`; conviene revisar ambas antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El recuento de parametros del repo no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tensix-BFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.0-tiny-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Revision concreta de tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/9321318d563400d3d7c6b881439fbe96f6af324d
