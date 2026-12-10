# nirokingg/sketch-to-real-pix2pix

## Resumen

`sketch-to-real-pix2pix` es una coleccion de generadores U-Net entrenados como GAN condicional (Pix2Pix) para la traduccion de bocetos a imagenes fotorrealistas, publicada por el usuario nirokingg en Hugging Face. El modelo resuelve la tarea de image-to-image condicionada: recibe un boceto de lineas oscuras sobre fondo blanco y devuelve una imagen de 128 × 128 px que imita una fotografia del objeto representado. Es relevante por su empaquetado practico en ONNX, que permite ejecucion en navegador sin dependencias de PyTorch.

La publicacion incluye tres checkpoints especializados por dominio: calzado (Edges2Shoes), bolsos (Edges2Handbags) y un tercero experimental sobre bocetos a mano alzada (Sketchy). Cada uno se entreno con 5000 pares de imagenes a resolucion 128 × 128. Los pesos se almacenan en float16 pero la computacion se realiza en float32. El repositorio ocupa 0.3 GB y la licencia es MIT.

Se trata de un modelo de investigacion y demostracion, no de un sistema de generacion de imagenes de proposito general. Su valor esta en la simplicidad del pipeline (entrada y salida tensores fijos de `[1, 3, 128, 128]`) y en la portabilidad que ofrece el formato ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net generadora dentro de una GAN condicional (Pix2Pix) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 128 × 128 px) |
| Tipos de cuantizacion | pesos almacenados en float16; computacion en float32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema Pix2Pix: un generador U-Net que transforma el boceto de entrada en una imagen de salida, entrenado de forma adversaria contra un discriminador condicional que recibe el par (boceto, imagen). La entrada es un tensor float32 de forma `[1, 3, 128, 128]` con lineas oscuras sobre fondo blanco escaladas al rango [-1, 1]; la salida es otro tensor `[1, 3, 128, 128]` en el mismo rango. La resolucion de entrenamiento es de 128 × 128 px.

Cada checkpoint se entreno con 5000 pares de imagenes del dataset correspondiente: Edges2Shoes, Edges2Handbags y Sketchy (este ultimo con bocetos a mano alzada y marcado como experimental). No se detalla en la informacion disponible el numero de epocas, la composicion exacta del dataset, ni si se aplicaron tecnicas adicionales como perceptual loss o discriminadores PatchGAN. Los pesos se exportaron a ONNX en float16 para reducir el tamano, aunque la inferencia se ejecuta en float32.

## Capacidades

- Traduccion boceto a imagen fotorrealista en el dominio del calzado (`shoes.onnx`).
- Traduccion boceto a imagen en el dominio de los bolsos (`handbags.onnx`).
- Traduccion de bocetos a mano alzada a imagen, con calidad limitada (`sketchy.onnx`, experimental).
- Entrada y salida de forma fija `[1, 3, 128, 128]` en float32, rango [-1, 1].
- Ejecucion en navegador mediante ONNX Runtime Web (formato ONNX).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No es un modelo de difusion: no admite prompts de texto ni control por lenguaje natural.

## Casos de uso

- Demostracion interactiva en navegador: el modelo puede cargarse con ONNX Runtime Web y ejecutarse en el cliente para un editor de bocetos que devuelva una imagen de calzado o bolso en tiempo real, sin backend.
- Prototipado de diseno de producto: un disenador traza un boceto de zapato o bolso y obtiene una previsualizacion fotorrealista a 128 × 128 px para iterar rapidamente sobre la forma.
- Prueba de concepto en pipelines de image-to-image: util para validar la integracion de ONNX en aplicaciones de vision antes de invertir en modelos mayores.
- Educacion y docencia: ejemplo minimo y reproducible de una GAN condicional Pix2Pix con metricas publicadas (L1, PSNR, SSIM) para ilustrar el entrenamiento adversario.
- Generacion de variantes de catalogo a baja resolucion: para miniaturas o placeholders de e-commerce a partir de bocetos de lineas.
- Investigacion comparativa: linea base ligera frente a modelos de difusion para tareas de sketch-to-image, especialmente en entornos con recursos limitados.

## Benchmarks y rendimiento

Metricas de validacion publicadas por el autor en la model card:

| Checkpoint | Dataset | Val L1 (menor mejor) | PSNR (mayor mejor) | SSIM (mayor mejor) |
|---|---|---|---|---|
| `shoes.onnx` | Edges2Shoes | 0.083 | 15.0 dB | 0.733 |
| `handbags.onnx` | Edges2Handbags | 0.112 | 13.5 dB | 0.627 |
| `sketchy.onnx` | Sketchy (experimental) | 0.239 | 10.8 dB | 0.204 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repositorio (0.3 GB) y la resolucion fija de 128 × 128 px, la huella de inferencia es muy reducida y cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (incluidas GTX 1050, RTX 3050, RTX 4090); tambien ejecutable en CPU.
- Cabe en GPU consumer: si, practicamente en cualquiera; incluso en CPU y en navegador.
- Opciones de despliegue: ONNX Runtime (Python, C++, Web), ONNX Runtime Web para navegador. No se distribuyen pesos en PyTorch en este repositorio, aunque el autor enlaza los pesos PyTorch en GitHub.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la resolucion y el tamano, se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sketch-to-real-pix2pix` | no disponible | 128 × 128 px | Pix2Pix (GAN condicional) | MIT | ONNX en Hugging Face |
| Pix2Pix original (Isola et al.) | no disponible | 256 × 256 px tipico | GAN condicional | BSD (referencia) | Codigo y pesos en repos publicos |
| Stable Diffusion + ControlNet (sketch) | ~1.000 M (UNet) | 512 × 512 px o superior | Difusion latente condicionada | CreativeML OpenRAIL-M | Hugging Face / diffusers |
| CycleGAN | no disponible | variable | GAN no apareada | BSD (referencia) | Repos publicos |

La comparativa es cualitativa: no hay datos de rendimiento cruzados en la informacion disponible. Frente a modelos de difusion, este Pix2Pix es mucho mas ligero y rapido, pero genera imagenes de menor resolucion y menor diversidad.

## Limitaciones y advertencias

- Resolucion de salida fija de 128 × 128 px; no escala a resoluciones mayores sin reentrenamiento.
- Especifico por dominio: cada checkpoint solo genera calzado o bolsos; no generaliza a otras categorias.
- El checkpoint `sketchy.onnx` es experimental y sus metricas son bajas (SSIM 0.204, PSNR 10.8 dB), lo que indica salidas poco fieles al boceto.
- Riesgo de alucinacion visual: la GAN puede inventar texturas o detalles no presentes en el boceto.
- Sesgos de dataset: los resultados heredan los sesgos de Edges2Shoes, Edges2Handbags y Sketchy (categorias, estilos y distribuciones limitadas).
- Entrada estricta: requiere tensor `[1, 3, 128, 128]` float32 en [-1, 1]; no acepta prompts de texto ni otras resoluciones.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre la calidad o idoneidad de las salidas.
- Sin datos publicados de sesgos, robustez o evaluacion humana; no recomendable en produccion sin validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nirokingg/sketch-to-real-pix2pix
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/nirokingg/sketch-to-real-pix2pix
- Codigo, entrenamiento y pesos PyTorch: https://github.com/NasserHossam/Sketch-to-Real-Image-Translation-cGAN
