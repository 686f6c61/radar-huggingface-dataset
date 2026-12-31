# Xylolabs/AREX-2-Tenstorrent-Tensix-BFP4

## Resumen

AREX-2-Tenstorrent-Tensix-BFP4 es una cuantizacion de BAAI/AREX-2, un ajuste fino orientado a agentes derivado de Qwen/Qwen3.8-27B, empaquetada en tiles Tensix para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El trabajo lo publica Xylolabs y se distribuye como proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc. El problema que resuelve es llevar un modelo de ~27.000 millones de parametros con capacidad de entrada imagen y texto a aceleradores Tensix, donde el formato nativo es block floating point (`bfloat4_b`/`bfloat8_b`) en lugar de los formatos habituales de GPU.

El repositorio ofrece dos precisiones: `bfp4-packed/` (atención, DeltaNet y MLP en `bfloat4_b`, LM head en `bfloat8_b`, resto en `bf16`), con 18,572 GB empaquetados, y `bfp8-packed/` (atención, DeltaNet y MLP en `bfloat8_b`, resto en `bf16`), con 31,927 GB. La variante BFP4 cabe en un unico chip Blackhole de 32 GB con caché de contexto de 32K (20,7 GB totales), mientras que BFP8 necesita al menos dos chips (34,1 GB).

Es relevante porque demuestra inferencia de un modelo híbrido de escala 27B sobre NPU con formato de cuantizacion propietario del acelerador, incluida la ruta multimodal (`--image`), y publica mediciones de latencia, consumo y energia (J/tok) bajo trazas estáticas de `tensix-runner`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas DeltaNet (lineal) y atencion (derivado de Qwen3.8-27B, segun la model card) |
| Parametros totales | No disponible (la model card no indica el recuento; el nombre corto `arex-2:27b` sugiere ~27B, dato no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (se menciona una cache de 2,1 GB para un contexto de 32K en Blackhole) |
| Tipos de cuantizacion | Block floating point Tensix: `bfp4-packed` (`bfloat4_b` + `bfloat8_b`) y `bfp8-packed` (`bfloat8_b`), resto en `bf16`; desempaquetado a BF16 mediante `tensix-bfp-gptq` |
| Idiomas soportados | No disponible (la evaluacion KL incluye WikiText-2 en ingles y Wikipedia en coreano) |
| Licencia | Apache 2.0 (con modificaciones anotadas en `NOTICE`) |
| Formato de pesos | Safetensors empaquetados como tiles Tensix, un directorio por precision (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base es BAAI/AREX-2, descrito en la model card como un ajuste fino para agentes de Qwen/Qwen3.8-27B. La cuantizacion actua sobre los bloques de atencion, las capas DeltaNet y las MLP, que se almacenan en `bfloat4_b` o `bfloat8_b`; el LM head se mantiene en `bfloat8_b` en ambos casos y el resto de tensores permanece en `bf16`. Los pesos se empaquetan como tiles Tensix y se ejecutan mediante kernel especificos (`tensix-kernels`, rama `v0.4.0`, sobre TT-NN 0.83.0).

La cuantizacion se calibra y evalua por divergencia KL frente a BF16 sobre 16.240 posiciones, combinando el conjunto de test de WikiText-2 y Wikipedia en coreano, con y sin plantilla de chat. La perdida media es de 0,03640 para BFP4 y 0,00082 para BFP8. No se detallan en la informacion disponible el numero de tokens de preentrenamiento del modelo base ni el pipeline de RLHF/DPO; si se indica que AREX-2 es un fine-tune para agentes, pero sin describir el dataset empleado.

## Capacidades

- Generacion de texto y razonamiento conversacional con plantilla de chat.
- Entrada multimodal imagen-texto: el pipeline declarado es `image-text-to-text` y la model card indica que la ruta `--image` funciona en Blackhole con `tensix-runner` v0.4.0 o superior.
- Ejecucion en NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante `tensix-runner`, `tt-metal`/`ttnn` y `tt-forge`.
- Decodificacion especulativa con MTP: existe soporte en la infraestructura, pero las mediciones publicadas desactivan MTP.
- Capacidades de agente heredadas de la familia AREX-2 (fine-tune agente de Qwen3.8-27B); no se detallan en la informacion disponible el tool calling ni el razonamiento multi-paso mas alla de esa ascendencia.
- Desempaquetado y reempaquetado de tiles a BF16 con `tensix-bfp-gptq` para inspeccion o reutilizacion.
- Integracion con oTensix bajo el nombre corto `arex-2:27b`.

## Casos de uso

- Despliegue en un unico Blackhole de 32 GB: `bfp4-packed/` ocupa 20,7 GB con cache de 32K, de modo que permite servir un modelo de escala 27B en una sola NPU en lugar de obligar a multiproceso.
- Analisis de documentos con imagenes en entornos de baja energia: la ruta `--image` de `tensix-runner` permite procesar capturas o escaneos con un consumo medido de 3,529 J/token en un chip, adecuado para implantaciones con presupuesto termico.
- Escalado por rendimiento con 2 o 4 chips: con `bfp4-packed/` y 4 chips se miden 45,73 tok/s de generacion y 1.785,25 tok/s de prefill, util para servir varios turnos de chat en paralelo con batching si se relaja el batch 1.
- Evaluacion comparativa de cuantizacion: los datos de KL (0,03640 en BFP4 frente a 0,00082 en BFP8) permiten elegir precision segun el requisito de calidad y la memoria disponible por chip.
- Integracion en pipelines de agentes con `oTensix`: el nombre corto `arex-2:27b` y las plantillas de chat permiten sustituir un backend de GPU en un orquestador de agentes por un backend Tensix.
- Investigacion en formatos block floating point: el repositorio sirve de referencia para reproducir el empaquetado, unpack a BF16 y la validacion greedy-32 frente a transformers (32/32 coincidencias, `layer PCC >= 0,999972`).
- Prototipado de inferencia multimodal en Wormhole/Blackhole con trazado estatico (`--trace`) para medir latencia y consumo antes de pasar a produccion.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W), batch 1, decodificacion trazada sin MTP, `tensix-runner` de 2026-12-15 a 2026-12-18 con `tensix-kernels` sobre TT-NN 0.83.0:

| Carpeta | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | Vatios | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.008,12 | 21,45 | 20,99 | 22,08 | 77,9 | 3,529 |
| `bfp4-packed/` | 2 | 1.599,82 | 31,85 | 31,36 | 33,58 | 143,4 | 4,270 |
| `bfp4-packed/` | 4 | 1.785,25 | 45,73 | 45,41 | 52,70 | 264,6 | 5,020 |
| `bfp8-packed/` | 2 | 1.348,05 | 23,17 | 22,89 | 24,03 | 148,3 | 6,171 |
| `bfp8-packed/` | 4 | 2.017,04 | 37,83 | 36,58 | 40,35 | 277,1 | 6,869 |

Metricas de calidad de cuantizacion (KL medio frente a BF16 sobre 16.240 posiciones, WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | `bfloat4_b` en atencion, DeltaNet y MLP; `bfloat8_b` en LM head; resto `bf16` | 18,572 | 0,03640 |
| `bfp8-packed/` | `bfloat8_b` en atencion, DeltaNet y MLP; resto `bf16` | 31,927 | 0,00082 |

No se han publicado en la informacion disponible resultados de benchmarks de tarea final (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- Un chip Blackhole dispone de 32 GB. Con cache para contexto de 32K (2,1 GB), `bfp4-packed/` consume 20,7 GB y cabe en un solo chip; `bfp8-packed/` consume 34,1 GB y requiere al menos dos chips.
- `bfp4-packed/` escala de 1 a 2 y 4 chips con 21,45, 31,85 y 45,73 tok/s en decodificacion (tg128).
- `bfp8-packed/` se midio con 2 y 4 chips, con 23,17 y 37,83 tok/s en tg128.
- Consumo: 77,9 W con un chip en BFP4; 143,4 W con dos; 264,6 W con cuatro. BFP8 sube a 148,3 W (2 chips) y 277,1 W (4 chips).
- Eficiencia energetica: 3,529 J/token es el mejor valor registrado (BFP4, un chip); BFP8 empeora hasta 6,171 y 6,869 J/token.
- Prefill: 1.008,12 tok/s (pp512) con un chip en BFP4 y 2.017,04 tok/s con cuatro chips en BFP8.
- No cabe en GPU de consumo (RTX 4090, etc.): los pesos estan empaquetados en tiles Tensix y el runtime es `tensix-runner` sobre TT-NN; no se documenta ruta de ejecucion en CUDA. Como referencia, el modelo base en BF16 puede cargarse con transformers, pero no hay datos de VRAM publicados en la informacion disponible.
- Opciones de despliegue: `tensix-runner` v0.4.0 o superior con `tensix-kernels` (rama v0.4.0) y TT-NN 0.83.0; `oTensix` con el nombre corto `arex-2:27b`; `tensix-bfp-gptq` para desempaquetar a BF16.
- La primera ejecucion compila los kernel y tarda mas que las posteriores.
- Latencia y throughput solo estan publicados para batch 1; no hay cifras de batching concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AREX-2-Tenstorrent-Tensix-BFP4 (este) | No disponible (~27B segun nombre corto) | No disponible (cache para 32K documentada) | NPU Tenstorrent Blackhole/Wormhole | Apache 2.0 | Hugging Face (14 descargas), `tensix-runner` |
| BAAI/AREX-2 (modelo base) | No disponible | No disponible | GPU (transformers) | No disponible en esta ficha | Hugging Face |
| Qwen/Qwen3.8-27B (ascendente) | ~27B (segun identificador) | No disponible | GPU | No disponible en esta ficha | Hugging Face |
| AREX-2-Tenstorrent-Tensix (BFP8) | No disponible | No disponible | NPU Tenstorrent, 2+ chips | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de 0,03640 en KL frente a BF16, unas 44 veces mayor que BFP8 (0,00082); para tareas sensibles a la precision conviene evaluar BFP8 o el modelo base.
- Las mediciones publicadas son con batch 1 y decodificacion sin MTP; el throughput real con batching o con MTP activado no esta documentado.
- La ruta multimodal (`--image`) requiere `tensix-runner` v0.4.0 o superior; en versiones anteriores solo hay texto.
- Los pesos estan empaquetados en tiles Tensix y dependen de `tensix-kernels` y TT-NN 0.83.0; versiones distintas de la pila pueden romper la compatibilidad.
- Requiere hardware Tenstorrent; no hay soporte documentado para GPU NVIDIA/AMD ni para Apple Silicon en esta distribucion.
- La primera ejecucion compila kernel y presenta una latencia inicial alta.
- Los idiomas soportados no estan declarados; la evaluacion de KL cubre ingles y coreano, por lo que el comportamiento en castellano no esta verificado.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones de seguridad para esta cuantizacion.
- Licencia Apache 2.0 heredada del modelo base, con modificaciones registradas en `NOTICE`; conviene revisar ese fichero antes de redistribuir.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos o VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Ascendente Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/arex-2-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernel: https://github.com/XylolabsInc/tensix-kernels (rama v0.4.0)
- Herramienta de cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio del modelo
- Assets de marca: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
