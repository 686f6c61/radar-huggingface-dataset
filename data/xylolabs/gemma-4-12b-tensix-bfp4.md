# Xylolabs/gemma-4-12B-Tensix-BFP4

## Resumen

`Xylolabs/gemma-4-12B-Tensix-BFP4` es una cuantizacion de `google/gemma-4-12B` empaquetada en formatos de bloque flotante (`bfloat4_b` y `bfloat8_b`) para el acelerador Tensix de Tenstorrent. El modelo lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y se distribuye bajo licencia Apache 2.0 heredada del modelo base. El objetivo es ejecutar un modelo de 12B parametros sobre hardware Blackhole (TT-QuietBox 2) con el runtime `tensix-runner` en lugar de GPUs convencionales.

La relevancia practica esta en la eficiencia energetica y de memoria: los pesos empaquetados ocupan 10,297 GB en la variante BFP4 y 15,746 GB en BFP8, frente al peso en BF16 del modelo base, lo que permite servir el modelo en 1, 2 o 4 chips Blackhole `p300c` con consumos medidos entre 81,9 W y 251,9 W segun configuracion. El pipeline declarado es `any-to-any`, y la model card confirma soporte de entrada de imagen y texto (`--image`) con `tensix-runner` v0.2.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `google/gemma-4-12B`); cuantizacion en bloque flotante Tensix (`bfloat4_b`, `bfloat8_b`) |
| Parametros totales | 12B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4, atencion y MLP), `bfloat8_b` (BFP8, atencion y MLP); resto de capas en BF16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre posiciones de texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; descomprimibles a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B`, una arquitectura transformer de 12B parametros. Esta publicacion no reentrena el modelo: aplica una cuantizacion post-entrenamiento de tipo GPTQ sobre las capas de atencion y MLP, codificando los pesos en formatos de bloque flotante propios del silicio Tensix (`bfloat4_b` y `bfloat8_b`) y dejando el resto de capas en BF16. El proceso se implementa en el repositorio `XylolabsInc/tensix-bfp-gptq`.

La calidad de la cuantizacion se documenta con divergencia KL sobre 8.184 posiciones de texto plano en ingles y coreano: 0,07334 para `bfp4-packed/` y 0,00201 para `bfp8-packed/`, lo que muestra que la variante BFP8 es practicamente indistinguible del original y que BFP4 introduce una perdida medible pero acotada. La decodificacion greedy reproduce exactamente la salida de Transformers (32/32 coincidencias) en todas las filas evaluadas, con una PCC minima por capa de al menos 0,999982, lo que indica una fidelidad numerica muy alta en la ruta de inferencia.

## Capacidades

- Generacion de texto autoregresiva en modo greedy, con coincidencia exacta respecto a Transformers en las pruebas publicadas.
- Entrada multimodal imagen + texto (`--image`) sobre Blackhole con `tensix-runner` v0.2.0 o superior, coherente con el pipeline `any-to-any`.
- Razonamiento y generacion de codigo heredados del modelo base `gemma-4-12B` (no se detallan capacidades especificas en la informacion disponible).
- Multilingue: la evaluacion KL cubre ingles y coreano; el resto de idiomas no esta documentado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Decodificacion especulativa (MTP): desactivada en los benchmarks publicados (`MTP off`).

## Casos de uso

- Inferencia en hardware Tenstorrent Blackhole: despliegue del modelo en TT-QuietBox 2 con 1, 2 o 4 chips `p300c`, usando `tensix-runner` como runtime. Es el caso de uso principal y el unico con metricas publicadas.
- Servicio de texto con restriccion energetica: con 81,9 W y 1,687 J/token en configuracion de 1 chip BFP4, el modelo encaja en entornos donde el consumo por token es un requisito duro (edge, laboratorio, racks de baja potencia).
- Evaluacion comparativa de cuantizacion: la pareja BFP4/BFP8 con KL documentada permite estudiar el compromiso entre tamano de pesos (10,297 GB frente a 15,746 GB) y fidelidad numerica en un modelo de 12B.
- Procesamiento multimodal de imagen y texto: la ruta `--image` habilita tareas de descripcion, extraccion de informacion o pregunta-respuesta sobre imagenes en el mismo runtime.
- Escalado horizontal en 4 chips: con 4,836 tokens/s de prefill (pp512) y 79,56 tokens/s en regimen estable en BFP4, es adecuado para cargas de generacion concurrente en un nodo de 4 chips.
- Investigacion en formatos de bloque flotante: el repositorio `tensix-bfp-gptq` y las utilidades de empaquetado/desempaquetado sirven como referencia para portar otros modelos al formato Tensix.

## Benchmarks y rendimiento

Rendimiento medido en Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decodificacion de texto trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.475,90 | 46,30 | 42,04 | 48,56 | 81,9 | 1,687 |
| `bfp4-packed/` | 2 | 3.402,06 | 69,77 | 65,35 | 75,61 | 145,0 | 1,917 |
| `bfp4-packed/` | 4 | 4.836,00 | 72,02 | 58,81 | 79,56 | 235,2 | 2,957 |
| `bfp8-packed/` | 1 | 1.764,55 | 31,26 | 30,39 | 32,80 | 82,1 | 2,504 |
| `bfp8-packed/` | 2 | 3.258,12 | 52,48 | 50,02 | 55,52 | 148,1 | 2,667 |
| `bfp8-packed/` | 4 | 3.748,29 | 62,18 | 60,67 | 70,58 | 251,9 | 3,569 |

Metricas de calidad de cuantizacion:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`; resto BF16 | 10,297 | 0,07334 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto BF16 | 15,746 | 0,00201 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Blackhole `p300c`, en configuraciones de 1, 2 o 4 chips (TT-QuietBox 2).
- Consumo medido: 81,9 W (BFP4, 1 chip), 145,0 W (BFP4, 2 chips), 235,2 W (BFP4, 4 chips); 82,1 W, 148,1 W y 251,9 W en las mismas configuraciones con BFP8.
- Eficiencia energetica: 1,687 J/token en el mejor caso (BFP4, 1 chip); 3,569 J/token en el peor (BFP8, 4 chips).
- Tamano de pesos empaquetados: 10,297 GB (BFP4) y 15,746 GB (BFP8); el repo completo ocupa 21,9 GB.
- GPU consumer (RTX 4090 y similares): no soportado por la ruta publicada; el runtime es `tensix-runner` sobre Tensix. No se documenta despliegue en CUDA.
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior (https://github.com/XylolabsInc/tensix-runner); descarga con `hf download`; desempaquetado a BF16 con `tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: prefill pp512 entre 1.764,55 y 4.836,00 tokens/s; decodificacion en regimen estable entre 32,80 y 79,56 tokens/s segun carpeta y numero de chips.
- VRAM estimada: no disponible (no aplica a la ruta Tensix publicada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-12B-Tensix-BFP4` | 12B | no disponible | BFP4/BFP8 empaquetado, Tenstorrent Blackhole | Apache 2.0 | Hugging Face (37 descargas, 1 like) |
| `google/gemma-4-12B` | 12B | no disponible | BF16, GPU/TPU | Apache 2.0 (segun la model card de esta publicacion) | Hugging Face |
| `Xylolabs/gemma-4-12B-Tenstorrent-Tensix` | 12B | no disponible | Tensix, referenciado en los comandos de descarga | Apache 2.0 | Hugging Face (referenciado) |

No se dispone de datos de rendimiento de tareas para establecer una comparativa cuantitativa con alternativas de la misma categoria; la unica comparacion publicada es interna entre las variantes BFP4 y BFP8 de este mismo repositorio.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,07334 frente al modelo base, notablemente superior a la de BFP8 (0,00201); para tareas sensibles a la precision conviene usar `bfp8-packed/`.
- El modelo esta empaquetado exclusivamente para Tensix: no es directamente cargable en transformers sin desempaquetar a BF16, y no hay ruta CUDA documentada.
- El pipeline `any-to-any` sugiere capacidades multimodales, pero la model card solo documenta entrada de imagen y texto; no se detallan otras modalidades.
- Los idiomas soportados no estan declarados; la evaluacion de calidad solo cubre ingles y coreano, por lo que el comportamiento en castellano no esta verificado.
- La licencia Apache 2.0 se declara "as declared by the base model"; conviene revisar `LICENSE` y `NOTICE` del repositorio antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El recuento de parametros de 12B procede del nombre del modelo base y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- El comando de descarga de la model card apunta a `Xylolabs/gemma-4-12B-Tenstorrent-Tensix`, distinto del ID de este repositorio (`Xylolabs/gemma-4-12B-Tensix-BFP4`); verificar el identificador antes de automatizar descargas.
- No se han publicado evaluaciones de sesgo, alucinacion ni seguridad para esta cuantizacion concreta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Tensix-BFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Repositorio de runtime: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-12b-tenstorrent-tensix/
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
