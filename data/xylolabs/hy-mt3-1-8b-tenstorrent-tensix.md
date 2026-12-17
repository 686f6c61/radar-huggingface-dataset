# Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix

## Resumen

Hy-MT3-1.8B-Tenstorrent-Tensix es una version cuantizada del modelo base tencent/Hy-MT3-1.8B, publicada por Xylolabs para ejecutarse en hardware Tenstorrent (arquitectura Tensix, en concreto chips Blackhole). El repositorio distribuye pesos en formato block-floating-point (BFP) alineados de forma bit-exacta con las rejillas `ttnn.bfloat4_b` y `ttnn.bfloat8_b`, de modo que las matrices lineales cuantizadas se cargan directamente en el stack `tt-metal`/`ttnn` sin recalculo en tiempo de carga.

El proyecto ofrece dos variantes: `bfp4/`, que cuantiza las capas MLP a `bfloat4_b` y las de atencion a `bfloat8_b` (1,531 GB empaquetados, KL media frente a BF16 de 0,090841 y top-1 del 84,73 %), y `bfp8/`, que cuantiza todas las capas lineales del decoder a `bfloat8_b` (2,135 GB, KL media de 0,001485 y top-1 del 97,98 %). El modelo base es un transformer de 1.800 millones de parametros orientado a generacion de texto y traduccion automatica, con licencia Apache 2.0.

Su relevancia radica en que demuestra un flujo de cuantizacion especifico para aceleradores Tenstorrent, con benchmarks trazados sobre un unico chip Blackhole p300c a 180 W de TDP y paridad codiciosa 32/32 frente a la referencia en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base tencent/Hy-MT3-1.8B); pesos cuantizados en block-floating-point para Tensix |
| Parametros totales | 1.800 millones (1.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; los benchmarks se ejecutan con `max_seq=4224` |
| Tipos de cuantizacion | `bfloat4_b` (MLP en bfp4), `bfloat8_b` (atencion en bfp4 y todas las lineales en bfp8), `bf16` para normas y embeddings |
| Idiomas soportados | no disponible (el modelo base esta orientado a traduccion; el ejemplo de la model card traduce a coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 con matrices lineales cuantizadas bit-exactas sobre rejilla `ttnn.bfloat4_b`/`bfloat8_b`) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT3-1.8B es un transformer decoder-only de 1.800 millones de parametros especializado en generacion de texto y traduccion automatica. La model card de esta version no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la ficha del modelo base y no se reproducen aqui.

La innovacion de esta publicacion es exclusivamente de cuantizacion y despliegue: Xylolabs aplica un esquema de block-floating-point (BFP) derivado de GPTQ (el repositorio asociado se llama `tensix-bfp-gptq`) para producir pesos cuyas matrices lineales caen exactamente sobre la rejilla numerica que espera `ttnn.bfloat4_b` o `ttnn.bfloat8_b`. Las normas y los embeddings se mantienen en BF16. El resultado son dos carpetas (`bfp4/` y `bfp8/`) con safetensors en BF16 que el runtime `tensix-runner` carga directamente sobre el chip Blackhole, con kernels trazados (`--kernels`) para la fase de decodificacion.

## Capacidades

- Generacion de texto autoregresiva en modo decoder-only.
- Traduccion automatica entre idiomas (el ejemplo oficial de la model card es una traduccion al coreano).
- Inferencia cuantizada en hardware Tenstorrent Tensix con soporte nativo de `bfloat4_b` y `bfloat8_b` en `ttnn`.
- Ejecucion en un unico chip Blackhole p300c con decodificacion trazada y kernels personalizados.
- Paridad funcional verificada: 32/32 salidas codiciosas identicas a la referencia en CPU, con PCC minimo por capa de 0,999983 (bfp4) y 0,999989 (bfp8).
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion automatica de baja latencia en el borde: el modelo puede servir peticiones de traduccion individuales sobre un chip Blackhole p300c con un consumo sostenido de unos 51 W y 0,542 J/token en la variante bfp4, lo que lo hace adecuado para despliegues con restricciones termicas y electricas.
- Servicio de generacion de texto en appliance Tenstorrent: con 4.187 tok/s de prefill (pp512) y 87,65 tok/s de decodificacion a distancia 0 en bfp4, el modelo puede atender cargas de un solo usuario o baja concurrencia en un nodo TT-QuietBox 2.
- Evaluacion de cuantizacion BFP en pipelines de investigacion: las dos variantes permiten medir el compromiso entre tamano (1,531 GB frente a 2,135 GB) y fidelidad (KL 0,090841 frente a 0,001485) sobre el mismo modelo base.
- Prototipado de kernels `tt-metal`/`ttnn`: al estar los pesos alineados bit-exactamente con las rejillas `bfloat4_b` y `bfloat8_b`, el repositorio sirve como caso de prueba reproducible para validar kernels de atencion y MLP en Tensix.
- Despliegue con presupuesto de memoria reducido: la variante bfp4 reduce el peso empaquetado a 1,531 GB, lo que facilita incluir el modelo junto a otros componentes en memoria del chip o en un nodo con varios chips.
- Generacion de texto en entornos aislados sin GPU: al ejecutarse sobre Blackhole con `tensix-runner`, el modelo cubre escenarios donde no se dispone de CUDA y se quiere una alternativa de aceleracion dedicada.
- Traduccion por lotes de documentos cortos: la ventana de ejecucion de 4.224 tokens (`max_seq=4224`) permite procesar parrafos o articulos breves en una sola pasada con decodificacion trazada.

## Benchmarks y rendimiento

Rendimiento medido en un unico chip Blackhole p300c a 180 W de TDP, decodificacion trazada con `--kernels` (`tensix-runner` commit `ce67aea`, `max_seq=4224`, decodificacion simple, un solo usuario):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) | Paridad vs CPU |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp4/` | 1 | 4.187,06 | 87,65 | 77,18 | 93,98 | 50,9 | 0,542 | 32/32 codicioso (PCC minimo por capa 0,999983) |
| `bfp8/` | 1 | 3.888,04 | 79,18 | 70,46 | 83,13 | 52,4 | 0,630 | 32/32 codicioso (PCC minimo por capa 0,999989) |

Metricas de fidelidad de la cuantizacion frente a BF16:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 | Top-1 |
|---|---|---:|---:|---:|
| `bfp4/` | MLP `bfloat4_b`, atencion `bfloat8_b`, normas/embeddings `bf16` | 1,531 | 0,090841 | 84,73 % |
| `bfp8/` | Capas lineales del decoder `bfloat8_b`, normas/embeddings `bf16` | 2,135 | 0,001485 | 97,98 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: no aplica GPU; el modelo se ejecuta en memoria del chip Tensix. El repo ocupa 7,2 GB en disco, con pesos empaquetados de 1,531 GB (bfp4) y 2,135 GB (bfp8).
- Hardware objetivo: un unico chip Tenstorrent Blackhole `p300c` (TT-QuietBox 2), a 180 W de TDP y con un consumo medido en inferencia de 50,9 W (bfp4) y 52,4 W (bfp8).
- GPU consumer: no disponible; el formato de pesos esta disenado para `ttnn.bfloat4_b`/`bfloat8_b` y no para CUDA.
- Opciones de despliegue: `tensix-runner` junto con `tensix-kernels`, por ejemplo `tensix-runner run bfp4 --kernels --prompt "Translate into Korean: Good morning."`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento estimado: 4.187 tok/s de prefill (pp512) y entre 70,46 y 93,98 tok/s de decodificacion segun distancia y longitud, con 0,542 J/token en bfp4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-Tenstorrent-Tensix (bfp4) | 1,8B | no disponible (`max_seq=4224` en benchmarks) | safetensors BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 0 descargas |
| Hy-MT3-1.8B-Tenstorrent-Tensix (bfp8) | 1,8B | no disponible (`max_seq=4224` en benchmarks) | safetensors BFP8 para Tensix | Apache 2.0 | Hugging Face, 0 descargas |
| tencent/Hy-MT3-1.8B (modelo base) | 1,8B | no disponible | BF16 safetensors, uso general | no disponible en esta ficha | Hugging Face |
| Alternativas de 1,8B en formato GGUF para CPU/GPU | no disponible | no disponible | GGUF | variable | no disponible |

La comparativa con modelos de terceros del mismo tamano no esta disponible en la informacion proporcionada; la unica referencia directa es el modelo base tencent/Hy-MT3-1.8B, del que esta publicacion es una cuantizacion especifica para Tensix.

## Limitaciones y advertencias

- La variante `bfp4/` pierde fidelidad de forma apreciable: top-1 del 84,73 % y KL media de 0,090841 frente a BF16, lo que puede degradar tareas sensibles a la precision numerica.
- La variante `bfp8/` conserva mejor la fidelidad (top-1 del 97,98 %, KL 0,001485) a costa de un 39 % mas de peso empaquetado (2,135 GB frente a 1,531 GB) y menor throughput.
- Los benchmarks corresponden a un unico usuario y decodificacion simple; no hay datos de concurrencia, batching ni latencias bajo carga.
- La ventana de ejecucion documentada es de 4.224 tokens (`max_seq=4224`); no se especifica la longitud de contexto nativa del modelo base.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y las condiciones del modelo base tencent/Hy-MT3-1.8B antes de redistribuir o desplegar en produccion.
- El formato de pesos esta ligado a `ttnn` y al runtime `tensix-runner`; no es portable a CUDA ni a runtimes de inferencia convencionales sin reconversion.
- No se documentan sesgos conocidos, riesgos de alucinacion ni cobertura idiomatica en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validacion de la comunidad sobre el comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Assets del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
