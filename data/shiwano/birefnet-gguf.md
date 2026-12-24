# shiwano/birefnet-gguf

## Resumen

`shiwano/birefnet-gguf` es un repositorio de conversiones a GGUF de la familia BiRefNet (Bilateral Reference Network), un modelo de segmentación dicotómica de imágenes de alta resolución orientado a eliminación de fondos y alpha matting. Lo publica el usuario shiwano y deriva de los pesos oficiales de ZhengPeng7 (BiRefNet, BiRefNet_lite y BiRefNet-matting), bajo licencia MIT.

El problema que resuelve es la segmentación fina de primer plano frente a fondo en imágenes de alta resolución, incluyendo bordes semitransparentes (pelo, cristal, vegetación) cuando se usa la variante de matting. Su relevancia ahora radica en que permite ejecutar estos modelos fuera de PyTorch mediante el runtime `imaging.cpp`, con pesos F16 en GGUF y un binario `imaging-cli` que devuelve tanto la imagen con canal alfa como una máscara en escala de grises de la misma resolución que la entrada.

El repositorio contiene tres ficheros: `birefnet-f16.gguf` (464,6 MiB, backbone Swin-L), `birefnet-lite-f16.gguf` (85,9 MiB, backbone Swin-T) y `birefnet-matting-f16.gguf` (464,6 MiB, Swin-L). No es un modelo de lenguaje: no genera texto ni procesa instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet (red de segmentacion con referencia bilateral; backbone Swin-L en las variantes estandar y matting, Swin-T en lite) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | F16 (unico formato publicado en el repo) |
| Idiomas soportados | no disponible (modelo de imagen sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | GGUF (generado con el conversor `scripts/convert/birefnet.py` de imaging.cpp) |

Detalle de ficheros publicados:

| Fichero | Tamano | Arquitectura | Backbone |
|---|---:|---|---|
| `birefnet-f16.gguf` | 464,6 MiB | `birefnet` | Swin-L |
| `birefnet-lite-f16.gguf` | 85,9 MiB | `birefnet-lite` | Swin-T |
| `birefnet-matting-f16.gguf` | 464,6 MiB | `birefnet-matting` | Swin-L |

## Arquitectura y entrenamiento

BiRefNet es una arquitectura de segmentacion dicotomica de imagen completa basada en un backbone Swin Transformer con modulos de referencia bilateral: un modulo de referencia bilateral (BiRef) que compara caracteristicas de alto y bajo nivel entre ramas para refinar los mapas de segmentacion, combinado con modulos de fusion multiescala. Las variantes publicadas difieren en el backbone: Swin-L para `birefnet` y `birefnet-matting`, y Swin-T para `birefnet-lite`, lo que explica la diferencia de tamano (464,6 MiB frente a 85,9 MiB en F16).

En cuanto al entrenamiento, la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de ajuste por preferencias, ya que no corresponde a un modelo de lenguaje. Si se conoce el articulo de referencia: Peng Zheng et al., «Bilateral Reference for High-Resolution Dichotomous Image Segmentation», CAAI Artificial Intelligence Research, 3:9150038, 2024 (arXiv:2401.03407). La conversion a GGUF redondea a F16 los pesos de capas lineales y convolucionales, mientras que sesgos, parametros de normalizacion y embeddings posicionales se mantienen en F32.

## Capacidades

- Segmentacion dicotomica de imagen completa: separa primer plano y fondo en imagenes de alta resolucion.
- Eliminacion de fondos: genera un canal alfa que conserva el RGB original.
- Alpha matting: la variante `birefnet-matting` produce alfas con bordes finos y semitransparencias.
- Salida de mascara: `mask.png` con el alfa como escala de grises de 8 bits, a la misma resolucion que la entrada.
- Variante ligera: `birefnet-lite` reduce el tamano a 85,9 MiB (Swin-T) para entornos con recursos limitados.
- Ejecucion sin PyTorch: inferencia mediante `imaging-cli` de imaging.cpp.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes; estas capacidades no aplican a un modelo de segmentacion de imagen.

## Casos de uso

- Eliminacion de fondos en comercio electronico: procesar lotes de fotos de producto con `imaging-cli` y obtener PNG con canal alfa, usando `birefnet-f16.gguf` para objetos con contornos complejos y `birefnet-lite-f16.gguf` cuando el volumen exige menor coste por imagen.
- Recorte de retratos y contenido para redes sociales: con `birefnet-matting-f16.gguf` se obtienen bordes de pelo y semitransparencias adecuados para recomponer sobre nuevos fondos.
- Edicion de video cuadro a cuadro: integrar la CLI en un pipeline de extraccion de frames, manteniendo la resolucion original de cada fotograma para evitar perdidas por escalado.
- Creacion de assets para diseno y videojuegos: generar mascaras de alta resolucion para sprites, texturas y capas de composicion, aprovechando la salida en escala de grises.
- Edicion fotografica local en escritorio: distribuir el GGUF con la aplicacion y ejecutar la inferencia en local sin dependencias de nube ni de entornos PyTorch.
- Aplicaciones sin GPU dedicada: usar `birefnet-lite-f16.gguf` (85,9 MiB) en entornos con memoria muy limitada donde las variantes Swin-L no serian viables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano de pesos en disco: 464,6 MiB por variante Swin-L (`birefnet-f16.gguf`, `birefnet-matting-f16.gguf`) y 85,9 MiB para `birefnet-lite-f16.gguf`; el repositorio completo ocupa 1,1 GB.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como cota inferior, el modelo debe residir en memoria al tamano del fichero mas las activaciones, que no se detallan.
- GPU recomendadas: no disponible. Una GPU consumer es suficiente en terminos de capacidad de memoria para cualquiera de las tres variantes, dado que los pesos F16 caben por debajo de 1 GB, pero no se publican requisitos oficiales.
- Cabe en GPU consumer: si, en principio, para las tres variantes por tamano de pesos; no hay datos oficiales de VRAM minima.
- Opciones de despliegue: `imaging-cli` de imaging.cpp, invocado como `imaging-cli -m birefnet-matting-f16.gguf -i input.png -o output`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Variante | Tamano en disco | Backbone | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| shiwano/birefnet-gguf (este repo) | `birefnet-f16.gguf` | 464,6 MiB | Swin-L | MIT | GGUF para imaging.cpp |
| shiwano/birefnet-gguf (este repo) | `birefnet-lite-f16.gguf` | 85,9 MiB | Swin-T | MIT | GGUF para imaging.cpp |
| shiwano/birefnet-gguf (este repo) | `birefnet-matting-f16.gguf` | 464,6 MiB | Swin-L | MIT | GGUF para imaging.cpp |
| ZhengPeng7/BiRefNet | pesos originales | no disponible | Swin-L | MIT | safetensors en Hugging Face |
| ZhengPeng7/BiRefNet_lite | pesos originales | no disponible | Swin-T | no disponible en la informacion | safetensors en Hugging Face |
| ZhengPeng7/BiRefNet-matting | pesos originales | no disponible | Swin-L | no disponible en la informacion | safetensors en Hugging Face |

La comparativa relevante es frente a los pesos originales de los que derivan: las diferencias son el formato (GGUF frente a safetensors) y el runtime (imaging.cpp frente a PyTorch). No se dispone de datos de otros modelos de segmentacion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no es aplicable en el sentido de generacion de texto; en segmentacion, el riesgo equivalente es una mascara incorrecta en escenas ambiguas, sin datos cuantitativos publicados aqui.
- Limitaciones de contexto o idioma: no aplica el concepto de contexto; no se documentan limites de resolucion de entrada mas alla de que la salida conserva la resolucion del original.
- Restricciones de licencia: los pesos estan bajo MIT (Copyright (c) 2024 ZhengPeng), por lo que permiten uso comercial, modificacion y redistribucion manteniendo el aviso de copyright. No se documentan restricciones adicionales en la informacion disponible.
- Requiere un build de imaging.cpp que soporte la arquitectura correspondiente (`birefnet`, `birefnet-lite` o `birefnet-matting`); usar un binario sin soporte fallara.
- Los parametros totales no estan verificados por el autor del repositorio, por lo que no deben inferirse de los tamanos de fichero.
- Solo se publica cuantizacion F16; no hay versiones de menor precision en el repositorio.
- No hay resultados de benchmarks ni mediciones de latencia publicadas en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/shiwano/birefnet-gguf
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet (revision `ee8863f3d5a45cee9a24359528309b5b8b8ced06`)
- Modelo base lite: https://huggingface.co/ZhengPeng7/BiRefNet_lite (revision `2ae66b9b0d60c56f52edeb37328a1fa5e425bfcc`)
- Modelo base matting: https://huggingface.co/ZhengPeng7/BiRefNet-matting (revision `8f8a4ff740900da6d8115ebff754bb4daae2e4cd`)
- Repositorio BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- Runtime imaging.cpp: https://github.com/shiwano/imaging.cpp
- Articulo: https://arxiv.org/abs/2401.03407
