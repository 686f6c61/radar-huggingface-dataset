# shahafvl/gaussianformer-v21

## Resumen

GaussianFormer V21 es un modelo transformer para renderizado neuronal de escenas representadas como 3D Gaussian Splatting (3DGS). Lo desarrolla el autor independiente shahafvl y adapta RenderFormer (SIGGRAPH 2025, Microsoft), un renderizador transformer diseñado originalmente para mallas triangulares. La innovacion clave es que cada gaussiana, codificada con sus 14 parametros (posicion, escala, cuaternion, color RGB y opacidad), se convierte en un token de escena, eliminando la necesidad de rasterizacion y de optimizacion por escena.

El modelo mantiene la arquitectura de dos etapas de RenderFormer: un codificador de escena independiente de la vista y un decodificador de rayos dependiente de la vista con cabeza DPT. Se inicializa con los pesos de RenderFormer y se entrena sobre 26.820 objetos de Objaverse_Splats. Con 194,8 millones de parametros y un repositorio de 0,8 GB, es un modelo compacto orientado a sintesis de vistas novedosas (novel view synthesis) en el pipeline image-to-image.

Esta version (V21) se publica como receta final sin huella proyectada (projected footprint) y se ofrece principalmente para comparacion con la V22, que anade dicha huella y es la recomendada por el autor. Su relevancia radica en demostrar que un transformer puro puede aproximar el renderizado de splats gaussianos sin rasterizador, a costa de velocidad y detalle fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos etapas (codificador de escena + decodificador de rayos con cabeza DPT), adaptado de RenderFormer |
| Parametros totales | 194.869.143 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (atencion cuadratica sobre el numero de gaussianas, ~20k tokens de escena) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision/renderizado, no linguistico) |
| Licencia | MIT (pesos y codigo) |
| Formato de pesos | safetensors (libreria gaussianformer, PyTorch) |

## Arquitectura y entrenamiento

La arquitectura replica el esquema de RenderFormer: un codificador de escena que procesa los tokens de gaussiana de forma independiente a la vista, seguido de un decodificador de rayos dependiente de la vista con una cabeza DPT que produce imagenes de 512x512 píxeles. Cada gaussiana aporta 14 valores activados: posicion (3), escala lineal (3), cuaternion unitario en orden wxyz (4), color RGB (3) y opacidad en [0,1] (1). El modelo usa atencion cruzada densa, RoPE 2D proyectado y parches de 4 px. La atencion del codificador de escena es cuadratica en el numero de gaussianas.

El entrenamiento parte de los pesos de microsoft/renderformer-v1-base y utiliza los 26.820 objetos de entrenamiento de Objaverse_Splats, cada uno podado de ~50k a 20k gaussianas mediante la puntuacion de importancia de LightGaussian y un ajuste fino de recuperacion. Los objetivos son renders de gsplat del splat completo sin podar a 512 px, con 28 vistas por objeto a distancias de camara 1.15, 1.7 y 2.45. El schedule incluye una fase inicial a 256 px, una etapa corta a 256 px activando RoPE 2D proyectado y parches de 4 px, y 385k pasos a 512 px en 8 GPUs (una vista por GPU por paso, 4 pasadas sobre cada vista), con learning rate warmup-stable-decay de 5e-5 y decaimiento coseno a 5e-7 en los ultimos 10k pasos. La funcion de perdida combina L1 log-HDR (ponderando el fondo a 0.05) y LPIPS-VGG, a partes iguales.

## Capacidades

- Renderizado neuronal de escenas 3D Gaussian Splatting sin rasterizador y sin optimizacion por escena.
- Sintesis de vistas novedosas (novel view synthesis) a partir de un PLY de gaussianas y poses de camara.
- Generacion de imagenes de 512x512 píxeles por vista, con pipeline image-to-image.
- Conversion y normalizacion de PLY (escalas logaritmicas, cuaterniones crudos, armonicos esfericos y logits de opacidad) mediante `load_ply`, con poda a 20k gaussianas y ajuste fino.
- Inferencia por lotes de vistas a traves de matrices camara-mundo (c2w) y campo de vision configurable.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual/geometrico.

## Casos de uso

- Prototipado rapido de renderizado de splats: dado un PLY de objeto, el modelo genera vistas sin necesidad de configurar un rasterizador, util para validar pipelines de captura 3D antes de invertir en infraestructura de renderizado.
- Comparacion de metodos de renderizado neuronal: al publicarse junto a la V22 y a la rasterizacion de gsplat, sirve como referencia para medir la brecha entre renderizado neuronal y rasterizado clasico en PSNR, SSIM y LPIPS.
- Generacion de vistas de catalogo para objetos 3D: con 28 vistas por objeto a distancias controladas, se pueden producir imagenes consistentes para visores web o fichas de producto, aceptando la perdida de detalle fino.
- Investigacion en compresion de escenas: al operar sobre splats podados a 20k gaussianas, permite estudiar el impacto de la poda en la calidad percibida y entrenar variantes con menos tokens.
- Docencia y experimentacion con transformers geometricos: la arquitectura de dos etapas y el uso de RoPE 2D proyectado son un caso de estudio reproducible con el codigo y los scripts de entrenamiento publicados.
- Integracion en pipelines de vision por computador: como etapa image-to-image, puede encadenarse tras un modelo de reconstruccion 3DGS para obtener renders rapidos en entornos de investigacion con GPU NVIDIA.

## Benchmarks y rendimiento

Resultados sobre 300 objetos reservados (nunca usados durante el desarrollo), PSNR sobre el recorte cuadrado alrededor del objeto frente al ground truth del splat completo, sobre las 28 vistas de entrenamiento y sobre 4 de ellas (vistas 0, 4, 7 y 11 a distancia 1.7):

| Metodo | PSNR 28 vistas | PSNR 4 vistas | SSIM | LPIPS |
|---|---|---|---|---|
| Rasterizacion gsplat del mismo input de 20k gaussianas | 44.02 | 44.97 | 0.9954 | 0.0046 |
| GaussianFormer V21 (este modelo) | 36.67 | 36.87 | 0.9779 | 0.0140 |
| GaussianFormer V22 (con huella proyectada) | 38.08 | 38.36 | 0.9814 | 0.0113 |

Sobre 300 objetos de entrenamiento, en sus 28 vistas de entrenamiento, V21 obtiene 36.86 dB. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo linguistico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 194,8 M de parametros en precision completa (~0,8 GB de pesos) y atencion cuadratica sobre ~20k tokens, se requiere una GPU con memoria suficiente para las activaciones, presumiblemente en el rango de 16-24 GB para 512 px.
- GPU recomendadas: el autor cita una L40S para medir latencia; tambien son adecuadas A100, H100 y GPUs consumer de gama alta con soporte CUDA 12.8.
- Cabe en GPU consumer: si, en modelos con suficiente VRAM (RTX 4090, RTX 3090 y similares), aunque no se especifica el minimo exacto.
- Opciones de despliegue: el paquete `gaussianformer` (instalable con `uv`, Python 3.12, Linux, NVIDIA GPU), con Flash Attention opcional mediante el extra `flash`; sin el, usa scaled-dot-product attention de PyTorch. Tambien se puede ejecutar por linea de comandos con `infer.py` y `tools.ply_to_h5`.
- Latencia y throughput: aproximadamente 0,3 s por vista de 512 px con 20k gaussianas en una L40S, segun el autor; el modelo es mucho mas lento que un rasterizador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tokens de escena | PSNR 28 vistas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GaussianFormer V21 | 194,8 M | ~20k gaussianas | 36.67 | MIT | Hugging Face |
| GaussianFormer V22 | no disponible | ~20k gaussianas | 38.08 | MIT | Hugging Face (recomendado por el autor) |
| Rasterizacion gsplat (referencia no neuronal) | no aplica | 20k gaussianas | 44.02 | no disponible | Codigo abierto |
| RenderFormer (modelo base, mallas) | no disponible | no disponible | no disponible | no disponible | Hugging Face (microsoft/renderformer-v1-base) |

## Limitaciones y advertencias

- Entrenado solo con objetos aislados centrados en [-0.45, 0.45]^3, campo de vision de 45 grados, 512x512 píxeles y distancias de camara entre 1.15 y 2.45; otras resoluciones, campos de vision o distancias degradan la calidad.
- Las capturas reales solo funcionan como regiones recortadas de una escena y vistas desde fuera.
- Disenado para entradas de ~20k gaussianas; entradas mas densas empeoran su calidad (mientras que mejoran la de un rasterizador) y la atencion del codificador es cuadratica en el numero de gaussianas.
- Los colores son independientes de la vista: solo se usa el color DC de cada gaussiana, por lo que no reproduce efectos dependientes de la direccion.
- El detalle fino (trazos finos, grabados, texto pequeno) es mas suave que al rasterizar el mismo splat.
- Es mucho mas lento que un rasterizador: ~0,3 s por vista de 512 px con 20k gaussianas en una L40S.
- Riesgo de alucinacion geometrica: al ser un modelo generativo de imagenes, puede producir detalles plausibles pero inexactos respecto al splat de entrada.
- Licencia MIT para pesos y codigo, pero el dataset de entrenamiento (Objaverse_Splats) deriva de Objaverse, cuyos objetos conservan sus licencias originales; conviene revisar la procedencia de los datos en usos comerciales.
- Publicado principalmente para comparacion; el autor recomienda la V22 para uso general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shahafvl/gaussianformer-v21
- Modelo recomendado (V22): https://huggingface.co/shahafvl/gaussianformer
- Checkpoint intermedio 256 px: https://huggingface.co/shahafvl/gaussianformer-256px
- Modelo base RenderFormer: https://huggingface.co/microsoft/renderformer-v1-base
- Paper: https://arxiv.org/abs/2611.05593
- Pagina del proyecto: https://svlwoof.github.io/gaussianrenderformer/
- Codigo: https://github.com/SVLwoof/gaussianformer
- Dataset Objaverse_Splats: https://huggingface.co/datasets/ShapeSplats/Objaverse_Splats
- Objaverse: https://objaverse.allenai.org/
