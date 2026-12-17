# Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix-BFP8

## Resumen

`Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix-BFP8` es una cuantizacion del modelo base `Qwen/Qwen3-8B-Base` (8,2 mil millones de parametros, arquitectura transformer densa de 36 capas con GQA) preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix mediante el formato de bloque en coma flotante `bfloat8_b` y `bfloat4_b`. No es un modelo nuevo: es un artefacto de despliegue que reempaqueta los pesos en mosaicos (tiles) nativos de Tensix para su uso con el runtime `tensix-runner` y la libreria `ttnn`.

El interes practico esta en que permite servir un modelo de 8B en hardware Tenstorrent (chips Blackhole `p300c`) con un coste de memoria muy reducido: 6,404 GB empaquetados en la variante `bfp4-packed` y 9,877 GB en `bfp8-packed`, frente a los ~16 GB en BF16. La degradacion medida es baja: KL medio frente a BF16 de 0,04163 para bfp4 y 0,00161 para bfp8 sobre 8.184 posiciones de texto en ingles y coreano.

Es relevante ahora porque el ecosistema de inferencia alternativo a GPU (Tenstorrent, con su stack `tt-metal`/`ttnn`/`tt-forge`) empieza a tener pesos cuantizados listos para produccion, con metricas de rendimiento y consumo energetico publicadas por el autor. El modelo hereda la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 KV |
| Parametros totales | 8,2B (6,95B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | `bfloat4_b` (bfp4-packed) y `bfloat8_b` (bfp8-packed) en atencion y MLP; resto de tensores en BF16 |
| Idiomas soportados | No disponible en la ficha (el modelo base Qwen3 se preentrena en 119 idiomas; la evaluacion KL de esta cuantizacion cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-8B-Base, es un transformer causal denso de 36 capas con atencion por consultas agrupadas (GQA, 32 cabezas de consulta y 8 de clave/valor), normalizacion qk-layernorm y 32.768 tokens de contexto. Qwen lo preentreno en tres fases sobre 36 billones de tokens en 119 idiomas: la fase 1 cubre modelado de lenguaje general, la fase 2 refuerza STEM, codigo y razonamiento logico, y la fase 3 extiende la longitud de secuencia hasta 32k para mejorar la comprension de contexto largo. Es un modelo base, sin ajuste de instrucciones ni RLHF/DPO, por lo que no sigue instrucciones por si mismo.

La contribucion de Xylolabs es la cuantizacion a bloque en coma flotante (`bfloat4_b`/`bfloat8_b`) con almacenamiento en mosaicos Tensix, generada con su herramienta `tensix-bfp-gptq`. Cada formato se distribuye en su propia carpeta: en `bfp4-packed/` la atencion y el MLP usan `bfloat4_b` y el resto de tensores queda en BF16; en `bfp8-packed/` ocurre lo mismo con `bfloat8_b`. Los pesos pueden cargarse directamente con `tensix-runner` o desempaquetarse a BF16 con `python -m tensix_bfp.packed unpack`. La verificacion publicada indica que las capas 0, 18 y 35 alcanzan PCC >= 0,999956 (bfp4) y >= 0,999991 (bfp8), y que la decodificacion greedy coincide con Transformers en 32/32 tokens en todas las filas medidas.

## Capacidades

- Generacion de texto autoregresiva en modo modelo base (completado, no chat ni instrucciones).
- Razonamiento, matematicas y codigo heredados del preentrenamiento de Qwen3, aunque sin alineamiento de instrucciones.
- Contexto largo de hasta 32.768 tokens, util para documentos y analisis de codigo extenso.
- Capacidades multilingues amplias heredadas del modelo base (119 idiomas en preentrenamiento); la validacion de la cuantizacion solo cubre ingles y coreano.
- No dispone de tool calling ni function calling nativo (es un modelo base).
- No dispone de modo thinking, vision ni audio.
- Inferencia optimizada para hardware Tenstorrent Tensix via `tensix-runner` y `ttnn`.

## Casos de uso

- Fine-tuning posterior sobre hardware Tenstorrent: el modelo sirve como punto de partida cuantizado para adaptar (LoRA o full fine-tuning) tareas especificas en entornos con chips Blackhole, aprovechando el bajo coste de memoria de bfp4 (6,4 GB empaquetados).
- Serving de bajo consumo energetico en borde: con 83,9 W y 1,034 J/token en un solo chip Blackhole (bfp4), es adecuado para despliegues donde la eficiencia energetica importa mas que la latencia minima.
- Completado de codigo en pipelines internos: el modelo base puede usarse para autocompletado de codigo en entornos con infraestructura Tenstorrent, con 32k de contexto para ficheros grandes.
- Evaluacion y benchmarking de cuantizacion: sirve como referencia para medir el impacto de `bfloat4_b` frente a `bfloat8_b` (KL 0,04163 frente a 0,00161) en tareas de lenguaje.
- Procesamiento de documentos largos en ingles y coreano: con 32.768 tokens de contexto y buena fidelidad en bfp8 (PCC >= 0,999991), es valido para resumen, extraccion y clasificacion de textos extensos.
- Investigacion en formatos de bloque en coma flotante: los pesos empaquetados y las herramientas `tensix-bfp-gptq` permiten estudiar el impacto de la cuantizacion por bloques en modelos de 8B.
- Despliegue multi-chip: con 2 o 4 chips Blackhole se alcanzan 106,51 y 102,73 tok/s en tg128 d=0 (bfp4), util para servir cargas concurrentes en un TT-QuietBox 2.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.960,52 | 75,26 | 64,97 | 81,09 | 83,9 | 1,034 |
| `bfp4-packed/` | 2 | 4.742,52 | 106,51 | 89,02 | 117,57 | 141,9 | 1,207 |
| `bfp4-packed/` | 4 | 5.598,44 | 102,73 | 89,45 | 116,89 | 226,4 | 1,937 |
| `bfp8-packed/` | 1 | 3.303,14 | 50,73 | 45,23 | 53,71 | 87,4 | 1,628 |

Calidad de la cuantizacion frente a BF16:

| Carpeta | Formato | Tamano empaquetado (GB) | KL medio frente a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | `bfloat4_b` en atencion y MLP | 6,404 | 0,04163 |
| `bfp8-packed/` | `bfloat8_b` en atencion y MLP | 9,877 | 0,00161 |

La KL se calcula sobre 8.184 posiciones de texto plano en ingles y coreano. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; la model card remite al blog de Qwen3 para las evaluaciones del modelo base.

## Requisitos de hardware

- VRAM/memoria: no aplica VRAM de GPU; los pesos ocupan 6,404 GB empaquetados (bfp4) y 9,877 GB (bfp8) en memoria del dispositivo Tensix, mas overhead de runtime.
- Hardware objetivo: chips Tenstorrent Blackhole `p300c` (180 W TDP); el autor menciona el sistema TT-QuietBox 2 con configuraciones de 1, 2 y 4 chips.
- No esta pensado para GPU consumer (RTX 4090, etc.) ni para ejecucion directa con llama.cpp, Ollama, vLLM o TGI: los pesos estan en formato de tiles Tensix.
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) para carga directa, o desempaquetado a BF16 con `tensix-bfp-gptq` para usar con Transformers.
- Rendimiento: 3.960,52 tok/s en pp512 y 75,26 tok/s en tg128 d=0 con un chip en bfp4; 106,51 tok/s con dos chips; 50,73 tok/s con un chip en bfp8.
- Consumo: 83,9 W en bfp4 de un chip (1,034 J/token) y 87,4 W en bfp8 de un chip (1,628 J/token).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix-BFP8 | 8,2B | 32.768 | bfloat4_b / bfloat8_b en tiles Tensix | Apache 2.0 | Tenstorrent Blackhole |
| Qwen/Qwen3-8B-Base (BF16) | 8,2B | 32.768 | BF16 | Apache 2.0 | GPU/CPU genericos |
| Qwen3-8B-Base en GGUF Q4_K_M (comunidad) | 8,2B | 32.768 | 4 bits enteros | Apache 2.0 | CPU/GPU consumer via llama.cpp |

La diferencia clave frente al modelo base BF16 es el formato de pesos y el hardware: esta version solo es directamente ejecutable en Tensix, pero reduce el espacio de 16 GB a 6,4 GB (bfp4) con una KL de 0,04163. Frente a cuantizaciones GGUF de 4 bits, no hay datos comparativos de calidad publicados en la informacion disponible. No se dispone de comparativas con otros modelos de 8B en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene formato de chat; requiere fine-tuning o prompting de completado.
- La cuantizacion bfp4 introduce una degradacion medible (KL 0,04163 frente a 0,00161 en bfp8); para tareas sensibles a la precision conviene usar bfp8.
- La evaluacion de calidad KL solo cubre ingles y coreano; el comportamiento en otros idiomas no esta verificado.
- Los pesos solo son directamente utilizables en hardware Tenstorrent Tensix con `tensix-runner`; para GPU hay que desempaquetar a BF16, perdiendo la ventaja de tamano.
- Riesgo de alucinacion habitual en modelos de lenguaje sin alineamiento; no hay filtros de seguridad aplicados.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El recuento de parametros de la ficha de Hugging Face aparece sin verificar; los datos de arquitectura provienen de la model card del modelo base.
- No hay datos publicados de latencia en otros hardwares ni de throughput con MTP activado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper referenciado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
