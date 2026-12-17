# Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix

## Resumen

Hy-MT3-7B-Tenstorrent-Tensix es una cuantizacion en formato block-floating-point (BFP) del modelo base tencent/Hy-MT3-7B (commit `769b1a2c`), publicada por Xylolabs para su ejecucion directa sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole, chip `p300c`). El repositorio no distribuye pesos en safetensors convencionales para GPU, sino tiles empaquetados en los tipos nativos de TTNN (`ttnn.bfloat4_b` y `ttnn.bfloat8_b`) listos para carga directa en dispositivo mediante `tensix-runner` y `tensix-kernels`.

El interes de esta ficha radica en que documenta una ruta de despliegue alternativa para un modelo de 7B fuera del ecosistema CUDA: cuantizacion BFP4/BFP8 especifica para el bloque de matriz Tensix, con metricas de fidelidad frente a BF16 (KL media y Top-1) y benchmarks de decodificacion trazada en un unico chip Blackhole a 180 W TDP. El modelo base es un modelo de traduccion y generacion de texto de 7B parametros; el repo ocupa 14,1 GB en total y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de tencent/Hy-MT3-7B); pesos cuantizados en tiles Tensix BFP |
| Parametros totales | 7B (segun nombre del modelo base; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los benchmarks se ejecutan con `max_seq=4224`) |
| Tipos de cuantizacion | `bfloat4_b` (4 bits, block-floating-point) y `bfloat8_b` (8 bits, block-floating-point); normas y embeddings en `bf16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles TTNN empaquetados (`ttnn.bfloat4_b` / `ttnn.bfloat8_b`), no safetensors estandar; repo con tags `safetensors`, `quantized` |

## Arquitectura y entrenamiento

La informacion disponible no describe el entrenamiento del modelo base tencent/Hy-MT3-7B (datos, numero de tokens, RLHF/DPO), por lo que esos datos deben considerarse no disponibles en esta ficha. Lo que si se documenta es el proceso de cuantizacion posterior realizado por Xylolabs sobre el checkpoint `769b1a2c`:

- **Xylolabs BFP4** (`bfp4-packed/`): capas MLP en `bfloat4_b`, capas de atencion en `bfloat8_b`, normas y embeddings en `bf16`. Tamano 5,664 GB. Fidelidad frente a BF16: KL media 0,079170 y Top-1 del 88,83 %.
- **Xylolabs BFP8** (`bfp8-packed/`): capas lineales del decoder en `bfloat8_b`, normas y embeddings en `bf16`. Tamano 8,483 GB. Fidelidad frente a BF16: KL media 0,002095 y Top-1 del 98,45 %.

La innovacion tecnica destacable es el uso de block-floating-point nativo de Tensix, que comparte exponente por bloque de valores y permite comprimir pesos a 4 u 8 bits manteniendo precision relativa dentro del bloque. Las metricas de paridad reportadas (32/32 coincidencias greedy y PCC minimo por capa de 0,999994 en BFP4 y 0,999996 en BFP8) indican que la cuantizacion preserva el comportamiento del modelo con muy baja deriva.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Traduccion entre idiomas: el ejemplo de la model card es una instruccion de traduccion al coreano ("Translate into Korean: Good morning."), lo que sugiere capacidad multilingue de traduccion, aunque no se enumeran los idiomas soportados.
- Ejecucion en modo decode trazado (`--kernels`) sobre un unico chip Blackhole `p300c`.
- Carga directa de tiles cuantizados en dispositivo sin conversion previa en host.
- Soporte de dos niveles de precision seleccionables (BFP4 y BFP8) con distinto compromiso entre tamano, velocidad y fidelidad.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- **Traduccion automatica en el borde (edge)**: el modelo base esta orientado a traduccion y el ejemplo de la model card es una instruccion de traduccion; con BFP4 en 5,664 GB cabe en un unico chip Blackhole y permite servir traduccion multilingue en entornos con restricciones de memoria y potencia (59,8 W medidos en decodificacion).
- **Despliegue en hardware Tenstorrent sin GPU NVIDIA**: el repositorio ofrece pesos listos para `tensix-runner run bfp4-packed --kernels`, evitando la conversion manual de checkpoints y facilitando la integracion en servidores con aceleradores Blackhole o TT-QuietBox 2.
- **Generacion de texto de baja latencia en un solo chip**: con 35,89 tok/s en `tg128 d0` y 37,50 tok/s sostenidos en `tg512` (BFP4), el modelo es adecuado para aplicaciones interactivas de un solo usuario donde la simplicidad de despliegue prima sobre el throughput agregado.
- **Pipelines de preprocesado o postprocesado de texto en lotes pequenos**: la fase de prefill alcanza 1.767,63 tok/s en `pp512` (BFP4), lo que permite procesar prompts de entrada relativamente largos con rapidez antes de una decodificacion moderada.
- **Evaluacion de cuantizacion BFP en investigacion**: las metricas KL y Top-1 frente a BF16 permiten usar el repo como referencia para estudiar el impacto de la cuantizacion block-floating-point en modelos de 7B.
- **Prototipado de modelos de traduccion en entornos de bajo consumo**: con 1,594 J/tok en BFP4 y 1,868 J/tok en BFP8, el modelo es util en escenarios donde la eficiencia energetica es un criterio de diseno, como dispositivos alimentados por bateria o nodos remotos.
- **Comparativa de precisiones en produccion**: disponer de BFP4 y BFP8 permite elegir BFP8 (98,45 % Top-1) cuando la fidelidad es critica o BFP4 (88,83 % Top-1) cuando el limite de memoria o latencia manda.

## Benchmarks y rendimiento

Rendimiento medido en un unico chip Tenstorrent Blackhole `p300c` a 180 W TDP, decode trazado con `--kernels` (`tensix-runner` `ce67aea`, `max_seq=4224`, decode plano, un solo usuario):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) | Paridad vs CPU ref |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp4-packed/` | 1 | 1.767,63 | 35,89 | 33,39 | 37,50 | 59,8 | 1,594 | 32/32 greedy (PCC min por capa 0,999994) |
| `bfp8-packed/` | 1 | 1.622,61 | 28,07 | 25,88 | 28,47 | 53,2 | 1,868 | 32/32 greedy (PCC min por capa 0,999996) |

Metricas de fidelidad de la cuantizacion frente a BF16:

| Carpeta | Formato | Tamano (GB) | KL media a BF16 | Top-1 |
|---|---|---:|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`, atencion `bfloat8_b`, normas/embeddings `bf16` | 5,664 | 0,079170 | 88,83 % |
| `bfp8-packed/` | Lineales del decoder `bfloat8_b`, normas/embeddings `bf16` | 8,483 | 0,002095 | 98,45 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM/memoria**: BFP4 ocupa 5,664 GB y BFP8 8,483 GB de pesos; el repo completo ocupa 14,1 GB. La memoria efectiva requerida en dispositivo debe sumar pesos, cache KV y buffers de ejecucion (no cuantificados en la informacion disponible).
- **GPU recomendadas**: el formato esta disenado para Tenstorrent Tensix, concretamente el chip Blackhole `p300c` (probado en TT-QuietBox 2); no se documenta compatibilidad con GPU NVIDIA, AMD ni Apple.
- **Consumer GPU**: no aplica; los pesos no estan en formato safetensors estandar ni GGUF, por lo que no se pueden cargar directamente en GPUs de consumo sin conversion.
- **Opciones de despliegue**: `tensix-runner` y `tensix-kernels` de Xylolabs (`tensix-runner run bfp4-packed --kernels --prompt "..."`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 1.767,63 tok/s en prefill `pp512` y 35,89 tok/s en `tg128` a distancia 0 para BFP4; 1.622,61 tok/s y 28,07 tok/s respectivamente para BFP8. A contexto 4096 la decodificacion baja a 33,39 tok/s (BFP4) y 25,88 tok/s (BFP8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Formato | Rendimiento documentado |
|---|---|---|---|---|---|---|
| Hy-MT3-7B-Tenstorrent-Tensix (BFP4) | 7B | No disponible | Apache 2.0 | Tenstorrent Blackhole | Tiles TTNN `bfloat4_b`/`bfloat8_b` | 35,89 tok/s tg128 d0; 1.767,63 tok/s pp512 |
| Hy-MT3-7B-Tenstorrent-Tensix (BFP8) | 7B | No disponible | Apache 2.0 | Tenstorrent Blackhole | Tiles TTNN `bfloat8_b` | 28,07 tok/s tg128 d0; 1.622,61 tok/s pp512 |
| tencent/Hy-MT3-7B (base) | 7B | No disponible | No disponible en esta ficha | GPU generica | Safetensors BF16 | No disponible |

No se dispone de datos de benchmarks estandar ni de otros modelos comparables dentro de la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio modelo y su base.

## Limitaciones y advertencias

- **Dependencia de hardware propietario**: los pesos solo son cargables en aceleradores Tenstorrent Tensix mediante `ttnn` y `tt-metal`; no hay ruta documentada para GPU convencional, lo que restringe severamente la portabilidad.
- **Deriva de cuantizacion en BFP4**: la KL media de 0,079170 y el Top-1 del 88,83 % implican una perdida de fidelidad notable frente a BF16; para tareas sensibles a la precision conviene BFP8 (KL 0,002095, Top-1 98,45 %).
- **Riesgo de alucinacion**: no se documenta evaluacion de alucinacion ni de robustez; como todo modelo generativo de 7B, puede producir contenido incorrecto, especialmente en traduccion de dominios especializados.
- **Idiomas no especificados**: la model card no enumera los idiomas soportados; aunque el ejemplo usa coreano, no hay garantia de cobertura para otros idiomas.
- **Contexto maximo no documentado**: los benchmarks usan `max_seq=4224`, pero no se confirma si ese es el limite real del modelo o solo el de la prueba.
- **Licencia**: Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- **Madurez del proyecto**: 0 descargas y 0 likes en el momento de la consulta, con actualizaciones recientes (2026-12-03 y 2026-12-16); conviene validar el comportamiento en produccion antes de adoptarlo.
- **Rendimiento de un solo usuario**: los benchmarks son de decode plano con un unico usuario; no hay datos de concurrencia ni de batching que permitan extrapolar a cargas de servidor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio `tensix-bfp-gptq` (referenciado en los assets de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
