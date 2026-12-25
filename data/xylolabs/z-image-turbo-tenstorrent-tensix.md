# Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix

## Resumen

Z-Image-Turbo-Tenstorrent-Tensix es un paquete cuantizado en formato BFP8 (`bfloat8_b`) del modelo de generacion de imagenes Tongyi-MAI/Z-Image-Turbo, preparado por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole). Incluye tokenizador, scheduler, codificador de texto Qwen3, transformer de difusion y decodificador VAE, todo empaquetado en safetensors y consumido mediante la herramienta `tensix-runner`.

El modelo base Z-Image-Turbo es un transformer de difusion de flujo único (single-stream DiT) de 6.000 millones de parametros, destilado para funcionar con solo 8 evaluaciones de funcion (NFE), lo que permite generacion de imagenes en menos de un segundo en GPU de gama empresarial y dentro de 16 GB de VRAM en hardware de consumo. Esta variante concreta traslada esa eficiencia al ecosistema Tenstorrent: 490 matrices de atencion y MLP usan mosaicos nativos `bfloat8_b`, mientras que embeddings, normas, proyecciones de condicionamiento y el VAE permanecen en BF16.

Es relevante ahora porque demuestra que un modelo de difusion de 6B puede ejecutarse en hardware no-GPU con cuantizacion de 8,92 bits por peso, manteniendo una correlacion de latentes de 0,9750 y un PSNR RGB mediano de 23,25 dB frente al pipeline BF16 de Diffusers, con un throughput medido de hasta 237,2 imagenes por minuto a 256x256 en un chip Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion de flujo unico (single-stream DiT) con codificador de texto Qwen3 y VAE |
| Parametros totales | 6B (modelo base Z-Image-Turbo); no disponible desglose del bundle cuantizado |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`) en 490 matrices de atencion y MLP; BF16 en embeddings, normas, proyecciones de condicionamiento y VAE |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carpeta `bfp8/`, 11,425 GB, 8,92 bits/peso) |

## Arquitectura y entrenamiento

El modelo base Z-Image-Turbo emplea un transformer de difusion de flujo unico (single-stream DiT) que procesa de forma conjunta las representaciones de la imagen y la condicion textual en una sola secuencia, en lugar de mantener dos torres separadas. La generacion se condiciona mediante un codificador de texto Qwen3 y la imagen se reconstruye con un VAE. El modelo es una version destilada del Z-Image original que consigue resultados comparables o superiores a la competencia con solo 8 NFEs, lo que reduce drasticamente el coste de inferencia. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

Esta variante de Xylolabs no reentrena el modelo, sino que cuantiza los pesos para el formato nativo de Tenstorrent Tensix. Concretamente, 490 matrices de atencion y MLP se convierten a mosaicos `bfloat8_b`, mientras que las capas sensibles a la precision (embeddings, normas, proyecciones de condicionamiento y el VAE completo) se mantienen en BF16. El paquete se distribuye con tokenizador, scheduler, codificador Qwen3, DiT y VAE en safetensors, y se ejecuta con `tensix-runner` v0.2.0 o superior sobre `ttnn 0.83.0`.

## Capacidades

- Generacion de imagenes texto-a-imagen a resoluciones de 256x256 y 1024x1024 (y otras configuradas por el runner).
- Generacion rapida con destilacion a 4, 8 y 9 pasos (NFE), incluyendo modo sub-segundo en hardware empresarial.
- Prompts bilingues en ingles y chino.
- Fotorrealismo y generacion de imagenes de alta calidad segun la documentacion del modelo base.
- Ejecucion completa de la pipeline (texto + DiT + VAE) en un unico chip Tenstorrent Blackhole p300c.
- Soporte de cuantizacion BFP8 con degradacion medida y documentada frente a BF16.
- No dispone de tool calling, agentes ni modo de razonamiento: es un modelo puramente de generacion de imagenes.

## Casos de uso

- **Generacion de imagenes en servidores con aceleradores Tenstorrent**: el modelo se ejecuta con `tensix-runner image` sobre un chip Blackhole p300c, permitiendo producir imagenes 1024x1024 en 9,56 s (6,3 img/min) sin GPU NVIDIA. Es adecuado cuando la infraestructura ya es Tenstorrent.
- **Prototipado rapido de prompts**: a 256x256 y 4 pasos el modelo genera 237,2 imagenes por minuto, lo que permite barrer decenas de prompts y semillas en segundos para elegir la mejor variante antes de renderizar a resolucion final.
- **Generacion de miniaturas y assets a bajo coste energetico**: el consumo medido es de 20,3 J por imagen a 256x256 y 4 pasos, util para pipelines que generan muchos assets pequenos donde el coste energetico importa.
- **Contenido bilingue ingles/chino**: el codificador Qwen3 y el modelo soportan prompts en ambos idiomas, adecuado para equipos que generan contenido para mercados angloparlantes y chinos con la misma pipeline.
- **Integracion en pipelines de investigacion sobre cuantizacion**: el paquete incluye metricas de paridad (PCC de latentes, PSNR RGB, CLIP gap) frente a Diffusers BF16, lo que lo hace util como referencia reproducible para estudiar el impacto de BFP8 en modelos de difusion.
- **Generacion de imagenes en entornos de borde o sin GPU**: al ejecutarse en Tensix con 11,4 GB de pesos, es una alternativa para despliegues donde no hay GPU disponible o se quiere evitar la dependencia de CUDA.
- **Evaluacion de calidad con comparativas controladas**: el repositorio documenta comparaciones sobre 64 prompts retenidos en ingles y chino con semillas fijas, util para validar cambios en el pipeline de inferencia.

## Benchmarks y rendimiento

Paridad frente al pipeline BF16 de Diffusers (misma latente FP32, 64 prompts retenidos en ingles y chino, semillas 0, 42 y 4294967295, 256x256 y 1024x1024, 9 pasos):

| Metrica | Valor |
|---|---|
| Tamano | 11,425 GB |
| Bits por peso | 8,92 |
| PCC mediano de latentes | 0,9750 |
| PSNR RGB mediano | 23,25 dB |
| CLIP gap medio (BF16 menos BFP8, ViT-L/14, 30 prompts en ingles) | -0,0009 (favorece a BFP8) |
| Check | PASS |

Rendimiento en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, pipeline completa texto+DiT+VAE, `tensix-runner` v0.2.0 o superior, `ttnn 0.83.0`):

| Resolucion | Pasos | Mediana en caliente (s) | Throughput (img/min) | Potencia (W) | Energia (J/img) | Paridad vs referencia |
|---|---:|---:|---:|---:|---:|---|
| 256 x 256 | 4 | 0,253 | 237,2 | 80,3 | 20,3 | RGB finito |
| 256 x 256 | 8 | 0,524 | 114,5 | 115,3 | 60,4 | RGB finito |
| 256 x 256 | 9 | 0,569 | 105,4 | 80,8 | 46,0 | PSNR 23,80 dB vs BF16 |
| 1024 x 1024 | 4 | 3,993 | 15,0 | 117,3 | 468,4 | RGB finito |
| 1024 x 1024 | 8 | 8,458 | 7,1 | 126,0 | 1.065,9 | RGB finito |
| 1024 x 1024 | 9 | 9,559 | 6,3 | 119,5 | 1.142,6 | PSNR 24,84 dB; 136 etapas del VAE con PCC >= 0,9999 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo de generacion de imagenes y no de texto.

## Requisitos de hardware

- **Acelerador objetivo**: Tenstorrent Blackhole p300c (medido en TT-QuietBox 2). El paquete esta etiquetado para Tenstorrent Tensix, que incluye Blackhole y Wormhole.
- **Memoria**: el repo ocupa 11,4 GB en disco; la model card no indica el requisito exacto de memoria del acelerador, aunque el modelo base Z-Image-Turbo cabe en 16 GB de VRAM en dispositivos de consumo.
- **GPU de consumo**: no aplica para esta variante, que esta preparada para Tensix; el modelo base Z-Image-Turbo si cabe en 16 GB de VRAM.
- **Despliegue**: `tensix-runner` v0.2.0 o superior con `ttnn 0.83.0`; descarga con `hf download Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix --include "bfp8/*"`.
- **Latencia y throughput medidos**: 0,253 s (4 pasos) y 0,569 s (9 pasos) a 256x256; 3,993 s (4 pasos) y 9,559 s (9 pasos) a 1024x1024 en un chip Blackhole p300c.
- **Eficiencia energetica**: entre 20,3 J/img (256x256, 4 pasos) y 1.142,6 J/img (1024x1024, 9 pasos), con potencias de 80,3 W a 126,0 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo-Tenstorrent-Tensix (este) | 6B | 256x256 y 1024x1024; 9 pasos | 237,2 img/min a 256x256 en Blackhole p300c; PSNR 23,25 dB vs BF16 | Apache 2.0 | Hugging Face, via tensix-runner |
| Tongyi-MAI/Z-Image-Turbo (base) | 6B | 8 NFEs; sub-segundo en H800; 16 GB VRAM en consumo | Referencia BF16; no se detallan cifras exactas en la informacion disponible | Apache 2.0 | Hugging Face, ModelScope, demos |
| Otros modelos de difusion de ~6B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no puede completarse con datos de la informacion proporcionada, salvo la comparacion directa con el modelo base Z-Image-Turbo, del que esta variante es una cuantizacion BFP8.

## Limitaciones y advertencias

- **Sesgos**: la model card no documenta sesgos conocidos; como todo modelo de difusion entrenado con datos web, es probable que reproduzca sesgos de genero, etnia y estilo, pero no hay datos especificos.
- **Riesgo de alucinacion visual**: no se documenta; en generacion de imagenes el riesgo se manifiesta como artefactos o incoherencias, y la cuantizacion BFP8 introduce una degradacion medible (PSNR 23,25 dB, PCC 0,9750 frente a BF16).
- **Idiomas**: solo ingles y chino; no hay soporte documentado para castellano.
- **Restricciones de licencia**: Apache 2.0, permite uso comercial con atribucion y conservacion de LICENSE y NOTICE. El proyecto es independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- **Dependencia de hardware**: el bundle esta pensado para Tenstorrent Tensix y requiere `tensix-runner` v0.2.0 o superior y `ttnn 0.83.0`; no es directamente ejecutable en GPU NVIDIA o CPU sin reconvertir.
- **Reputacion del repo**: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula.
- **Resoluciones**: las mediciones solo cubren 256x256 y 1024x1024; el comportamiento a otras resoluciones no esta documentado.
- **Caveat de produccion**: el check de paridad se realizo sobre 64 prompts retenidos y 30 prompts para CLIP gap; no hay evaluacion a gran escala ni estudios de robustez adversarial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix
- Carpeta de pesos BFP8: https://huggingface.co/Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix/tree/main/bfp8
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/z-image-turbo-tenstorrent-tensix/
- Modelo base Tongyi-MAI/Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Repositorio GitHub de Z-Image: https://github.com/Tongyi-MAI/Z-Image
- Blog oficial de Z-Image: https://tongyi-mai.github.io/Z-Image-blog/
- Demo online en Hugging Face Spaces: https://huggingface.co/spaces/Tongyi-MAI/Z-Image-Turbo
- Demo movil: https://huggingface.co/spaces/akhaliq/Z-Image-Turbo
- Checkpoint en ModelScope: https://www.modelscope.cn/models/Tongyi-MAI/Z-Image-Turbo
- Demo en ModelScope: https://www.modelscope.cn/aigc/imageGeneration
- Galeria web: https://modelscope.cn/studios/Tongyi-MAI/Z-Image-Gallery/summary
- Paper (arXiv 2511.22699): https://arxiv.org/abs/2511.22699
- Paper (arXiv 2511.22677): https://arxiv.org/abs/2511.22677
- Paper (arXiv 2511.13649): https://arxiv.org/abs/2511.13649
