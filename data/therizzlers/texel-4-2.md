# TheRizzlers/Texel-4.2

## Resumen

Texel-4.2 es un modelo de superresolución 2× especializado en texturas de videojuegos y fotografías, desarrollado por TheRizzlers. Su función es reconstruir detalle fino y eliminar artefactos de compresión (bloques BC1/DXT, blocking JPEG, ruido y banding) en lugar de suavizar la imagen, lo que lo hace adecuado para pipelines de upscaling de assets.

El modelo emplea una arquitectura ResSR (CNN residual con PixelShuffle y skip nearest-neighbour), con 128 canales, 80 convoluciones y 11,97 millones de parámetros. Se distribuye como un único archivo ONNX de 48 MB en fp32, funciona con cualquier tamaño de entrada y produce siempre una salida exactamente 2×.

Es relevante porque combina un coste de inferencia bajo (11,97M parámetros) con una mejora medible frente a Texel-4.1 y frente a Real-ESRGAN x2plus: en el conjunto de 100 fotos DIV2K obtiene 31,45 dB de PSNR frente a 30,60 dB de Texel-4.1, y en texturas de terreno de *Breath of the Wild* alcanza 33,91 dB frente a los 30,00 dB de Real-ESRGAN x2plus. El repo no tiene descargas ni likes registrados en el momento de la consulta y su tamaño es de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResSR (CNN residual con PixelShuffle y skip nearest-neighbour) |
| Parametros totales | 11,97 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no maneja contexto de texto) |
| Tipos de cuantizacion | No disponible; se publica en fp32 (`Texel-4.2_2x_fp32.onnx`) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | CC0 1.0 (dominio público) |
| Formato de pesos | ONNX (un único archivo fp32 de 48 MB) |
| Entrada / salida | `input` float32 `[batch, 3, H, W]` RGB en 0..1; `output` `[batch, 3, 2H, 2W]` |
| Factor de escala | 2× fijo |
| Canales | 128 |
| Convoluciones | 80 |

## Arquitectura y entrenamiento

ResSR es una CNN residual con 80 convoluciones, 128 canales y un skip nearest-neighbour, con muestreo ascendente mediante PixelShuffle. La misma arquitectura se usó en Texel-4 y Texel-4.1. El entrenamiento se realizó en dos etapas: primero, 30.000 pasos L1 partiendo de Texel-4 sobre texturas de videojuegos más 828 escaneos de materiales CC0 de Poly Haven, con cuotas iguales para cada conjunto; las entradas de entrenamiento llevaban una mezcla aleatoria de reducción de escala, JPEG, BC1, ruido y banding.

La segunda etapa es un ajuste fino de detalle de 10.000 pasos con la misma receta que Texel-4.1: estadísticas de textura de VGG19 (matrices de Gram), distancia de características VGG y L1 a nivel de píxel. Los recortes de entrenamiento favorecen parches de textura con mucha información, y una penalización en el dominio de la FFT evita que el modelo invente patrones de rejilla de píxeles repetidos. El autor indica que en uso real (texturas de 1024² ampliadas a 2048²) no aparece un patrón repetido visible.

## Capacidades

- Superresolución 2× de imágenes RGB, con salida siempre de tamaño exacto 2H×2W para cualquier entrada.
- Eliminación de artefactos de compresión: rejillas de bloques BC1/DXT, blocking JPEG, ruido y banding.
- Reconstrucción de grano fino de la superficie en lugar de suavizado, orientada a texturas de videojuegos y fotografías.
- Funciona con cualquier tamaño de entrada; para texturas repetibles (tiling) hay que aplicar wrap-padding manual de 16 px por lado y recortar 32 px de cada borde de la salida, ya que el ONNX no es consciente del tiling.
- Integración sin Python mediante chaiNNer (nodos Load Model ONNX y Upscale Image) y mediante `onnxruntime` en Python con `CUDAExecutionProvider` o `CPUExecutionProvider`.
- Solo RGB: para texturas con transparencia hay que ampliar el canal alfa por separado (por ejemplo, con Lanczos).
- No es un modelo de texto: no tiene generación, razonamiento, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Upscaling de texturas de videojuegos en producción: se procesan albedo de 1024² a 2048² en pipelines de compilación de assets, eliminando el blocking DXT/BC1 que introduce la compresión original y recuperando grano superficial.
- Remasterización de librerías de assets retro: texturas de baja resolución reescaladas 2× en lote dentro de chaiNNer mediante los nodos Load Model y Upscale Image, sin escribir código.
- Restauración de fotografías comprimidas: corrige blocking JPEG y banding; en las 100 fotos DIV2K del benchmark obtiene 31,45 dB de PSNR y un desplazamiento máximo de color de 0,7/255, muy por debajo de las 3,1/255 de Texel-4.1.
- Generación de texturas repetibles (tiling): con wrap-padding de 16 px y recorte de 32 px en la salida se obtienen materiales que se repiten sin costuras, útil para suelos, paredes y terreno.
- Miniaturas y previsualizaciones en herramientas de contenido: con 11,97 M de parámetros y 48 MB de pesos, la inferencia cabe en CPU y permite resolver vistas previas 2× sin servidor GPU.
- Post-procesado en pipelines de material PBR: el modelo se aplica a los mapas de color (albedo); los mapas normales y de máscaras deben procesarse con otras técnicas, de modo que encaja como etapa del flujo de generación de texturas de color.
- Ampliación de material escaneado: los 828 escaneos CC0 de Poly Haven usados en entrenamiento aportan dominio suficiente para upscaling de fotografías de superficies y materiales del mundo real.

## Benchmarks y rendimiento

Evaluación del autor: cada imagen se redujo 2× y se volvió a ampliar, comparándose con el original. La "distancia perceptual" usa características de VGG19 (menor es mejor). "Detalle" es la energía de detalle fino relativa a la imagen real, donde 1,0 significa igual detalle.

| Conjunto de prueba | Modelo | PSNR | Distancia perceptual (↓) | Detalle | Desplazamiento máximo de color |
|---|---|---|---|---|---|
| 83 texturas de terreno de *Breath of the Wild* | Texel-4.1 | 33,94 dB | 0,538 | 0,92 | 0,5/255 |
| | Texel-4.2 | 33,91 dB | 0,538 | 0,90 | 0,5/255 |
| 35 texturas Poly Haven no vistas en entrenamiento | Texel-4.1 | 32,28 dB | 0,552 | 0,83 | 0,6/255 |
| | Texel-4.2 | 32,23 dB | 0,513 | 0,90 | 0,6/255 |
| 100 fotos DIV2K | Texel-4.1 | 30,60 dB | 0,783 | 0,95 | 3,1/255 |
| | Texel-4.2 | 31,45 dB | 0,688 | 0,96 | 0,7/255 |
| Referencia en texturas de terreno | Real-ESRGAN x2plus | 30,00 dB | 0,834 | no disponible | 8,2/255 |

## Requisitos de hardware

- VRAM estimada: no publicada por el autor. Con 11,97 M de parámetros en fp32, los pesos ocupan unos 48 MB; el consumo real dependerá del tamaño de la imagen (la salida ocupa 2H×2W) y del overhead de activaciones del grafo de 80 convoluciones.
- GPU recomendadas: el autor no ofrece lista. Al ser un ONNX con `CUDAExecutionProvider`, funcionaría en cualquier GPU NVIDIA con CUDA; aceleración por CPU disponible mediante `CPUExecutionProvider`.
- GPU de consumo: por el tamaño del modelo cabe con holgura en cualquier GPU de consumo, aunque no hay datos de prueba disponibles.
- Opciones de despliegue: `onnxruntime` en Python, chaiNNer con nodos ONNX. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un upscaler de imagen).
- Latencia y throughput: no disponibles. El autor indica que Texel-4.5 (URL `TheRizzlers/Texel-4.5`) es aproximadamente el doble de rápido con algo menos de calidad.
- Restricción de memoria práctica: en texturas grandes puede requerir tiling manual; el modelo no trae gestión de tiles integrada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Texel-4.2 | 11,97 M | Cualquier tamaño, salida 2× | 31,45 dB PSNR y 0,688 de distancia perceptual en DIV2K; 33,91 dB en terreno | CC0 1.0 | Hugging Face, ONNX |
| Texel-4.1 | No disponible | Cualquier tamaño, salida 2× | 30,60 dB en DIV2K; 33,94 dB en terreno; peor en texturas no vistas (0,552) y en color (3,1/255) | CC0 1.0 | Hugging Face, referenciado en la model card |
| Texel-4 | No disponible | Cualquier tamaño, salida 2× | PSNR unos 1,5 dB por encima de Texel-4.2 según el autor; orientado a fidelidad píxel a píxel | No disponible | Hugging Face, referenciado en la model card |
| Texel-4.5 | No disponible | Cualquier tamaño, salida 2× | Aproximadamente 2× más rápido, calidad algo inferior | No disponible | Hugging Face, referenciado en la model card |
| Real-ESRGAN x2plus | No disponible | Superresolución 2× | 30,00 dB PSNR, 0,834 de distancia perceptual y 8,2/255 de desplazamiento de color en el conjunto de terreno | No disponible en la información | Referencia del benchmark |

## Limitaciones y advertencias

- Ajustado a detalle, no a fidelidad exacta: el PSNR es unos 1,5 dB inferior al de Texel-4, que se entrenó solo para PSNR. Parte del grano añadido es plausible pero no corresponde al original; si se necesita máxima coincidencia píxel a píxel, el autor recomienda Texel-4.
- Solo RGB: no debe aplicarse a mapas normales, máscaras u otros data maps. En texturas con transparencia hay que ampliar el alfa por separado (Lanczos, por ejemplo).
- No es consciente de tiling: para texturas repetibles hay que hacer wrap-padding de 16 px por lado y recortar 32 px de cada borde de la salida; sin ese proceso pueden aparecer costuras.
- Sin datos de sesgo o alucinación como modelo de texto, pero existe el riesgo de inventar microdetalle de textura en zonas de ruido o compresión severa.
- No hay datos de idiomas ni de uso conversacional: no es un modelo de lenguaje.
- Licencia de los pesos: CC0 1.0, dominio público, sin restricción de uso comercial indicada.
- Datos de entrenamiento: texturas de *The Legend of Zelda: Breath of the Wild*, *Bonelab*, texturas CC0 de Poly Haven y fotos DIV2K. Ninguno se incluye en el repositorio y los derechos permanecen en sus titulares. El proyecto no está afiliado ni respaldado por Nintendo, Stress Level Zero ni Poly Haven.
- Repositorio con 0 descargas y 0 likes y tamaño de 0,0 GB en el momento de la consulta: conviene verificar que el archivo `Texel-4.2_2x_fp32.onnx` esté realmente disponible antes de integrarlo en producción.
- No hay información sobre cuantizaciones distintas de fp32, throughput ni latencia, por lo que la planificación de capacidad requiere medir en el propio hardware.

## Enlaces

- Hugging Face: https://huggingface.co/TheRizzlers/Texel-4.2
- Archivo de pesos: https://huggingface.co/TheRizzlers/Texel-4.2/blob/main/Texel-4.2_2x_fp32.onnx
- Texel-4.5: https://huggingface.co/TheRizzlers/Texel-4.5
- Texel-4.1: https://huggingface.co/TheRizzlers/Texel-4.1
- Texel-4: https://huggingface.co/TheRizzlers/Texel-4
- Poly Haven (datos de entrenamiento CC0): https://polyhaven.com
- chaiNNer (interfaz sin Python para el modelo): no disponible en la información proporcionada.
