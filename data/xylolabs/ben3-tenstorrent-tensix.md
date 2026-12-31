# Xylolabs/BEN3-Tenstorrent-Tensix

## Resumen

BEN3-Tenstorrent-Tensix es una redistribucion cuantizada de PramaLLC/BEN3, un modelo de segmentacion de imagen especializado en eliminacion de fondos (background removal), empaquetada en formato `bfloat8_b` con tiles optimizados para el acelerador Tensix de Tenstorrent. El modelo original combina un backbone DINOv3 ViT-B/16 con un generador de hipotesis de mascaras que produce tres propuestas de recorte por imagen.

La publicacion la realiza Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc. Su relevancia radica en que permite ejecutar un segmentador de alta calidad (IoU de 0,9446 frente a ground truth en Oxford-IIIT Pet) sobre hardware Tensix (Blackhole p300c) con un peso empaquetado de 0,139 GB y una degradacion minima respecto al FP32 original (IoU 0,9990, MAE 0,00035).

El modelo esta pensado para pipelines de inferencia en aceleradores Tenstorrent mediante la herramienta `tensix-runner v0.5.4`, no para despliegue generico en GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv3 ViT-B/16 con generador de hipotesis de mascaras (segmentacion de imagen) |
| Parametros totales | 113.132.230 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; inferencia a 1024 x 1024 px) |
| Tipos de cuantizacion | `bfloat8_b` empaquetado en tiles (8-bit), con activaciones BF16 |
| Idiomas soportados | No disponible (modelo de vision, sin interfaz textual) |
| Licencia | `mit-and-dinov3-license` (MIT para la implementacion BEN3; DINOv3 License para los pesos derivados de Meta) |
| Formato de pesos | safetensors empaquetado en tiles (tamano del repo: 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada de BEN3, cuya arquitectura se apoya en un backbone DINOv3 ViT-B/16 (derivado de los pesos de Meta) y un generador de hipotesis que devuelve tres mascaras candidatas por imagen. La inferencia se realiza sobre imagenes de 1024 x 1024 px y produce una mascara de recorte (plano alfa) que puede guardarse con `--mask`.

La version de Xylolabs no reentrena el modelo: convierte los pesos FP32 de PramaLLC/BEN3 (commit `65375e59`) a `bfloat8_b` empaquetado en tiles para el formato nativo de Tensix/tt-metal, manteniendo activaciones en BF16. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens ni si hubo fases de RLHF/DPO (no son aplicables a un modelo de segmentacion de este tipo).

## Capacidades

- Eliminacion de fondo en fotografias mediante segmentacion de imagen.
- Generacion de tres mascaras candidatas por imagen (hipotesis 0, 1 y 2), seleccionables con `--hypothesis`.
- Exportacion del plano alfa de la mascara (`--mask mask.png`).
- Inferencia a resolucion 1024 x 1024 px.
- Ejecucion nativa en aceleradores Tensix (Blackhole p300c) mediante `tensix-runner`.
- No dispone de capacidades de texto, codigo, tool calling, agentes ni multilingues.

## Casos de uso

- Eliminacion de fondo por lotes en fotografia de producto: el modelo procesa imagenes a 1024 x 1024 y devuelve un recorte con mascara alfa; en Blackhole p300c rinde 3,95 imagenes por segundo en modo por defecto, adecuado para catalogos grandes.
- Automatizacion de recortes para e-commerce sobre hardware Tenstorrent: al ejecutarse en Tensix con `tensix-runner`, permite desplegar el pipeline en equipos TT-QuietBox 2 sin depender de GPU.
- Generacion de mascaras para edicion grafica: las tres hipotesis permiten al usuario escoger la segmentacion mas adecuada sin reejecutar el modelo, reduciendo latencia en herramientas interactivas.
- Preprocesado de datasets de vision: producir mascaras de primer plano para tareas posteriores (recomposicion, aumentacion de datos, matting) con IoU cercano al FP32 (0,9990 respecto al original).
- Evaluacion de cuantizacion en Tenstorrent: el paquete incluye comparativas FP32 frente a BFP8 (IoU y MAE) que sirven como referencia para validar nuevos modelos cuantizados en la misma plataforma.
- Prototipado en investigacion de segmentacion: al ser un paquete pequeno (0,139 GB) con licencia MIT en la implementacion, facilita pruebas reproducibles en entornos con aceleradores Tensix.

## Benchmarks y rendimiento

Precision (medias de 64 fotos de Oxford-IIIT Pet, evaluadas en PyTorch CPU a 1024 x 1024):

| Pesos | Tamano (GB) | IoU vs FP32 | MAE vs FP32 | IoU vs ground truth |
|---|---:|---:|---:|---:|
| PramaLLC/BEN3 FP32 | 0,464 | 1 | 0 | 0,9446 |
| Xylolabs BFP8 | 0,139 | 0,9990 | 0,00035 | 0,9446 |

Rendimiento en Blackhole p300c (TT-QuietBox 2, 31 de diciembre de 2026, foto de 1000 x 842 redimensionada a 1024 x 1024, una pasada de calentamiento y diez medidas):

| Modo | Segundos por imagen | Imagenes por segundo |
|---|---:|---:|
| Por defecto | 0,2532 | 3,95 |
| `--trace` | 0,2509 | 3,99 |

Notas adicionales: la primera ejecucion tardo 54,719 s para la primera imagen tras 0,81 s de carga del modelo. Una ejecucion separada de 100 imagenes con `--trace` promedio 73,52 W en el chip y 19,17 J por imagen. Ambos modos alcanzaron IoU de 0,99914 frente a la mascara FP32 original y 0,99906 frente a la referencia empaquetada en CPU sobre esa foto.

## Requisitos de hardware

- Acelerador objetivo: Tensix de Tenstorrent (medido en Blackhole p300c dentro de TT-QuietBox 2).
- VRAM/memoria: no disponible; el peso empaquetado ocupa 0,139 GB y el repo completo 0,1 GB.
- GPU convencionales: el paquete esta pensado para Tensix; no se documenta ejecucion en A100, H100 ni RTX 4090.
- Despliegue: `tensix-runner v0.5.4` (comando `tensix-runner remove-background`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,2532 s/imagen (3,95 img/s) por defecto y 0,2509 s/imagen (3,99 img/s) con `--trace` en Blackhole p300c; consumo medio de 73,52 W y 19,17 J por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | IoU vs ground truth | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| PramaLLC/BEN3 (FP32) | 113.132.230 | 1024 x 1024 | 0,9446 | MIT (implementacion) + DINOv3 | Hugging Face |
| Xylolabs/BEN3-Tenstorrent-Tensix (BFP8) | 113.132.230 | 1024 x 1024 | 0,9446 | MIT + DINOv3 | Hugging Face |
| Otros segmentadores de fondo (p. ej. modelos de matting/segmentacion genericos) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de terceros para construir una comparativa mas amplia.

## Limitaciones y advertencias

- La licencia es mixta (`mit-and-dinov3-license`): la implementacion BEN3 es MIT, pero los pesos derivados de DINOv3 ViT-B/16 estan sujetos a la DINOv3 License de Meta. Revisar los terminos antes de uso comercial.
- El modelo esta empaquetado especificamente para Tensix (`bfloat8_b` en tiles); no es directamente portable a otros aceleradores sin conversion.
- Las metricas de precision se han medido sobre 64 fotos de Oxford-IIIT Pet; el rendimiento en dominios muy distintos (personas, pelo fino, objetos translucidos) no esta documentado.
- Riesgo de mascaras imprecisas en imagenes fuera de la distribucion de entrenamiento; el propio modelo genera tres hipotesis, lo que sugiere variabilidad entre las mascaras candidatas.
- No hay informacion sobre sesgos demograficos ni sobre comportamiento con imagenes multiespecie, fondos complejos o baja resolucion.
- El proyecto es comunitario e independiente: no cuenta con soporte ni respaldo de Tenstorrent Inc.
- Se recomienda validar la cuantizacion BFP8 frente al FP32 original en el dominio de produccion concreto, aunque la perdida reportada es minima (IoU 0,9990, MAE 0,00035).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/BEN3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/PramaLLC/BEN3
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/ben3-tenstorrent-tensix/
- `tensix-runner v0.5.4`: https://github.com/XylolabsInc/tensix-runner/releases/tag/v0.5.4
- Dataset de evaluacion Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
- Nota de licencias y conversion: https://huggingface.co/Xylolabs/BEN3-Tenstorrent-Tensix/blob/main/NOTICE
- Metodologia de benchmarks: https://huggingface.co/Xylolabs/BEN3-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia DINOv3 (texto en el repo): https://huggingface.co/Xylolabs/BEN3-Tenstorrent-Tensix/blob/main/LICENSE-DINOv3.md
