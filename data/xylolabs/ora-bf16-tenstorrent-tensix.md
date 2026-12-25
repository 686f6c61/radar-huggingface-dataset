# Xylolabs/Ora-BF16-Tenstorrent-Tensix

## Resumen

Ora-BF16-Tenstorrent-Tensix es una distribucion cuantizada y empaquetada del modelo vision-language-action (VLA) Ora-BF16 de Amazon-FAR, preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent (arquitectura Tensix, stack tt-metal/ttnn). Ora es un modelo de 9B de parametros, derivado de Qwen3.5-9B, que razona en lenguaje natural y controla dos brazos roboticos a 30 Hz, con pipeline image-text-to-text.

El repositorio no contiene los pesos originales en BF16, sino checkpoints empaquetados en formatos de bloque flotante propios de Tensix (`bfloat4_b` y `bfloat8_b`), con dos variantes: `bfp4-packed` (8.941 GB) y `bfp8-packed` (12.397 GB). Todos los tensores del encoder de vision (333), `embed_tokens`, `lm_head`, las normalizaciones y los ficheros del tokenizador de acciones permanecen sin modificar respecto al modelo base.

Su relevancia es doble: por un lado, permite ejecutar un VLA de 9B en hardware Tenstorrent (Blackhole/Wormhole) sin depender de NVIDIA; por otro, documenta el impacto de la cuantizacion en la fidelidad de la politica mediante metricas KL frente al modelo de referencia, con un compromiso claro entre tamano (8.9 GB frente a 12.4 GB) y deriva de la distribucion de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y capas DeltaNet sobre base Qwen3.5-9B (encoder de vision + politica VLA) |
| Parametros totales | 9B (modelo base Ora-BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point Tensix); resto de tensores en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

Ora parte de Qwen3.5-9B y le anade capacidad de vision y de accion: el pipeline es image-text-to-text y el modelo produce tanto texto como comandos de accion para dos brazos roboticos a 30 Hz. La model card de Xylolabs menciona explicitamente capas de atencion y capas DeltaNet (con proyectores `in_proj_a`/`in_proj_b`) junto con bloques MLP, que son las secciones cuantizadas en esta distribucion. El encoder de vision tiene 333 tensores que se conservan en su precision original.

El entrenamiento original de Ora es del equipo Amazon-FAR: el paper, el codigo de entrenamiento y la infraestructura de RL estan anunciados como "proximos" y no hay detalle disponible sobre numero de tokens, composicion del dataset ni si se aplico RLHF o DPO. La cuantizacion realizada por Xylolabs es de tipo post-entrenamiento (GPTQ segun el nombre del repositorio `tensix-bfp-gptq`) y empaqueta los pesos en formatos de bloque flotante de Tensix. En la variante `bfp4-packed`, atencion, DeltaNet y MLP usan `bfloat4_b`, salvo `in_proj_a`/`in_proj_b` que usan `bfloat8_b`; en `bfp8-packed` todo se cuantiza a `bfloat8_b`. Existe una herramienta `tensix_bfp.packed unpack` para reconstruir un checkpoint BF16 estandar.

## Capacidades

- Razonamiento en lenguaje natural y generacion de texto (heredada de Qwen3.5-9B).
- Comprension de imagenes y video (pipeline image-text-to-text; encoder de vision intacto).
- Control de robots: generacion de acciones para dos brazos roboticos a 30 Hz mediante un tokenizador de acciones especifico de Ora.
- Razonamiento multimodal orientado a tareas de robotica (VLA).
- Ejecucion en aceleradores Tenstorrent Tensix mediante tt-metal/ttnn, incluida la inferencia empaquetada con `tensix-runner`.
- Reconversion a BF16 mediante `tensix_bfp.packed unpack` para usar el checkpoint en otros runtimes.
- Tool calling, modo thinking u otras capacidades de agente: no disponibles en la informacion proporcionada.

## Casos de uso

- Control de manipuladores roboticos en laboratorio: el modelo recibe imagenes de camara y una instruccion textual, y emite acciones a 30 Hz para dos brazos; la variante `bfp8-packed` (KL medio 0.001230, top-1 98.20%) es la indicada cuando se necesita maxima fidelidad al comportamiento del modelo base.
- Investigacion en hardware alternativo: permite evaluar un VLA de 9B en placas Tenstorrent (Blackhole/Wormhole) sin GPUs NVIDIA, usando la ruta `tensix-runner run Ora-BF16-Tenstorrent-Tensix/bfp4-packed` con tan solo 8.941 GB de pesos.
- Prototipado rapido de politicas en memoria limitada: `bfp4-packed` reduce el peso a 8.941 GB, util en entornos donde el presupuesto de memoria del dispositivo es restrictivo y se acepta cierta deriva (KL medio 0.051366, top-1 89.31%).
- Evaluacion comparativa de cuantizacion: el repositorio publica metricas KL (Wiki, Chat, Held) y acuerdo top-1 para cada tamano, lo que permite medir el impacto de empaquetar un VLA sin reentrenar.
- Integracion en pipelines de robotica industrial: el modelo base esta distribuido en formatos alternativos (GGUF, NVFP4, MLX 3/4/6/8 bits) que permiten desplegar la misma politica en GPU o Apple Silicon y en Tenstorrent segun la plataforma disponible.
- Docencia y reproduccion de resultados: el checkpoint en BF16 y las instrucciones de desempaquetado permiten reconstruir la referencia para experimentos academicos sobre modelos VLA.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad frente al modelo base BF16 (divergencia KL y acuerdo top-1).

| Variante | Tamano | Wiki KL | Chat KL | Held KL | Media KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed` | 8.941 GB | 0.055200 | 0.055810 | 0.043089 | 0.051366 | 89.31% | 5/7 |
| `bfp8-packed` | 12.397 GB | 0.001355 | 0.001091 | 0.001244 | 0.001230 | 98.20% | 5/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, tareas de robotica) en la informacion disponible.

## Requisitos de hardware

- Peso en disco/memoria: 8.941 GB para `bfp4-packed` y 12.397 GB para `bfp8-packed`; el repo completo ocupa 21.5 GB (incluye ambas variantes y ficheros auxiliares). No se han publicado presupuestos de VRAM adicionales para activaciones.
- Hardware objetivo: aceleradores Tenstorrent con nucleos Tensix (familias Blackhole y Wormhole, segun las marcas mencionadas en la card), via tt-metal/ttnn. No es un checkpoint GGUF ni safetensors estandar; requiere el runtime `tensix-runner` o desempaquetado previo.
- GPU de consumo: no disponible en la informacion proporcionada; la ruta recomendada es Tenstorrent o la conversion a otro formato publicado por el autor.
- Opciones de despliegue: `tensix-runner` (inferencia con `bfp4-packed`/`bfp8-packed`), `tensix_bfp.packed unpack` para volver a BF16 y usar runtimes estandar; formatos alternativos GGUF (llama.cpp), NVFP4 y MLX (3/4/6/8 bits) para otras plataformas.
- Latencia y throughput: no disponible. El modelo base se declara capaz de controlar dos brazos a 30 Hz, pero no se especifica la latencia en Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ora-BF16-Tenstorrent-Tensix (esta ficha) | 9B | no disponible | KL medio 0.001230 (`bfp8`) / 0.051366 (`bfp4`) frente a BF16 | Apache 2.0 | Hugging Face, solo Tensix |
| Amazon-FAR/Ora-BF16 (base) | 9B | no disponible | referencia | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | 9B | no disponible en esta ficha | no disponible | no disponible | Hugging Face |
| Ora-BF16-GGUF / NVFP4 / MLX-8bit | 9B | no disponible | no disponible | Apache 2.0 | Hugging Face (Xylolabs) |

No hay datos publicados para comparar con otros modelos VLA de robotica (por ejemplo, politicas tipo pi0) en la informacion disponible.

## Limitaciones y advertencias

- El checkpoint solo funciona, tal cual, sobre Tenstorrent Tensix; en otros entornos hay que usar los formatos alternativos o desempaquetar a BF16.
- La variante `bfp4-packed` tiene una deriva sustancial respecto al base (KL medio 0.051366, top-1 89.31%), que puede degradar el control fino de brazos roboticos; la card solo reporta 5/7 respuestas correctas en la evaluacion cualitativa.
- El campo de idiomas no esta informado; no hay garantia de comportamiento multilingue.
- No se han publicado datos de sesgos, alucinacion ni limites de contexto del modelo.
- Licencia Apache 2.0 del modelo base; revisar `LICENSE` y `NOTICE` del repo para atribuciones adicionales de la cuantizacion.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El paper, el codigo de entrenamiento y la infraestructura de RL de Ora estan pendientes de publicacion, lo que limita la reproducibilidad del entrenamiento.
- La empaquetacion en tiles Tensix y el uso de `tensix-runner` exigen conformidad exacta con la version del runtime; mezclar versiones puede impedir la carga de los pesos.
- No se dispone de presupuesto de memoria para activaciones ni de cifras de latencia que confirmen los 30 Hz en hardware Tensix.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Ora-BF16-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Revision upstream: https://huggingface.co/Amazon-FAR/Ora-BF16/tree/88b958391af7f29bcbbd166727d104d45391b713
- Repositorio GitHub de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio GitHub de Ora: https://github.com/amazon-far/Ora
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Web del proyecto: https://ora-omni.github.io
- Coleccion de checkpoints Ora: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Formatos alternativos: https://huggingface.co/Xylolabs/Ora-BF16-GGUF · https://huggingface.co/Xylolabs/Ora-BF16-NVFP4 · https://huggingface.co/Xylolabs/Ora-BF16-MLX-8bit · https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit · https://huggingface.co/Xylolabs/Ora-BF16-MLX-4bit · https://huggingface.co/Xylolabs/Ora-BF16-MLX-3bit
- Detalles de benchmarks y manifiesto: https://huggingface.co/Xylolabs/Ora-BF16-Tenstorrent-Tensix/blob/main/BENCHMARKS.md · https://huggingface.co/Xylolabs/Ora-BF16-Tenstorrent-Tensix/blob/main/MANIFEST
- Base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
