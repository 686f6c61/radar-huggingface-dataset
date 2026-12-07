# safouaneelg/SyMTRS-v2-models

## Resumen

SyMTRS-v2-models es una colección de checkpoints entrenados sobre el conjunto de datos SyMTRS-v2, un corpus de imagenes aereas sinteticas generadas con Unreal Engine 5 y renderizadas en cinco modalidades: RGB diurno, RGB nocturno, RGB sin sombras, mascaras semanticas de cinco clases y profundidad metrica. El repositorio lo publica el autor safouaneelg y no contiene un unico modelo fundacional, sino 78 ficheros de pesos (62,8 GiB) que cubren ocho familias de tareas de vision por computador: profundidad monocula, segmentacion semantica, superresolucion, traduccion dia-noche y con sombra-sin sombra, eliminacion de sombras y adaptacion de dominio nocturna.

El valor del paquete es de tipo benchmark reproducible: cada checkpoint es el `weights/best.pt` seleccionado por menor perdida de validacion de la ejecucion que respalda la cifra publicada en el articulo arXiv 2604.21801. Las imagenes estan registradas a 2048 × 2048 y divididas en 14.000 vistas de entrenamiento, 3.000 de validacion y 3.000 de test. Esto permite comparar arquitecturas (MiDaS, DPT, Depth Anything 3, U-Net, SegFormer, DeepLabV3, SRCNN, SRGAN, SwinIR, ShadowFormer, Restormer, Uformer, ShadowMaskFormer, CycleGAN, pix2pix) bajo un mismo protocolo de evaluacion.

Es relevante ahora porque la teledeteccion aerea necesita datos anotados densamente y con ground truth metrico fiable, algo caro de obtener con capturas reales. Al ser sintetico y estar registrado pixel a pixel entre modalidades, SyMTRS-v2 permite aislar el comportamiento de cada arquitectura sin el ruido de anotacion humana. No es un modelo de lenguaje: no genera texto ni soporta tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples: CNN (U-Net, DeepLabV3, SRCNN, SRGAN, Restormer, Uformer), transformers (SegFormer, SwinIR, DPT, Depth Anything 3, ShadowFormer), GAN de traduccion (CycleGAN, pix2pix) |
| Parametros totales | Variable por checkpoint: desde 3,7 M (SegFormer-B0) hasta 410,9 M (Depth Anything 3 Large) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision; entrada de imagen de 256, 512, 1024 o 2048 px) |
| Tipos de cuantizacion | No disponible (pesos en punto flotante PyTorch, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | No aplica; la model card declara `en` como idioma de documentacion |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (checkpoints PyTorch) y `.pth` (generadores de traduccion) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura unica, sino que agrupa los mejores checkpoints de cada familia evaluada en el articulo. En profundidad se incluyen MiDaS-small (21,4 M), DPT-Swin2-Tiny (43,0 M), DPT-Hybrid (123,2 M), DPT-Large (344,1 M), DPT-BEiT-Large (352,3 M), Depth Anything 3 Large (410,9 M) y Depth Anything 3 Metric (334,2 M). En segmentacion se cubren U-Net (7,9 M), SegFormer-B0/B1/B2 (3,7 M, 13,7 M y 24,7 M) y DeepLabV3 con backbone ResNet-50 y ResNet-101 (42,1 M y 61,1 M). En superresolucion se incluyen autoencoder, SRCNN, SRGAN y SwinIR para factores ×2, ×4 y ×8. En eliminacion de sombras, ShadowFormer, Restormer, Uformer-B y ShadowMaskFormer. La traduccion de dominio se resuelve con CycleGAN y pix2pix.

El entrenamiento se realiza sobre las vistas de SyMTRS-v2 a la resolucion indicada en la ruta de cada checkpoint (256, 512, 1024 o 2048 px). En superresolucion, la resolucion de carpeta es la de la entrada de baja resolucion y el objetivo es siempre 2048 nativo. La model card advierte que la inicializacion de los modelos de eliminacion de sombras no es homogenea: ShadowFormer parte de ISTD+, Restormer y Uformer de SIDD (denoising) y ShadowMaskFormer se entrena desde cero, lo que condiciona la comparacion. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset mas alla de las cinco modalidades y el split 14k/3k/3k; tampoco se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a este dominio.

## Capacidades

- Estimacion de profundidad monocula, con variantes de protocolo relativo (escala o escala y desplazamiento en espacio de disparidad) y metrica sin alineacion.
- Segmentacion semantica densa en cinco clases sobre imagenes aereas a resoluciones de 256 a 2048 px.
- Superresolucion de imagen con factores ×2, ×4 y ×8 hasta 2048 px nativo.
- Traduccion de imagen a imagen dia a noche y con sombra a sin sombra mediante CycleGAN y pix2pix.
- Eliminacion de sombras en imagenes aereas a 2048 px.
- Adaptacion de dominio nocturna en dos variantes: `oracle_night` y `finetune_night`, sobre modelos de profundidad y segmentacion a 256 px.
- Evaluacion reproducible: cada checkpoint se corresponde con la cifra de test publicada en el articulo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es exclusivamente vision por computador.

## Casos de uso

- Generacion de mapas de elevacion a partir de ortoimagenes: usar los checkpoints de profundidad (por ejemplo DPT-Hybrid a 1024 px, RMSE 5,48 m) para derivar modelos digitales de superficie en zonas donde no hay LiDAR disponible.
- Segmentacion de cobertura del suelo: emplear U-Net a 2048 px (mIoU 0,9794) para clasificar cinco clases en imagenes aereas de alta resolucion dentro de pipelines de inventario urbano o agricola.
- Restauracion de imagenes satelitales de baja resolucion: aplicar SwinIR ×4 (PSNR 21,95 dB) para aumentar la resolucion de recortes de sensores con menor muestreo espacial antes de alimentar un modelo aguas abajo.
- Correccion de sombras en campanas de adquisicion: usar ShadowMaskFormer (PSNR global 23,95 dB) para normalizar imagenes con sombras proyectadas antes de tareas de deteccion o cambio de uso del suelo.
- Aumento de datos sinteticos para entrenamiento: aprovechar los generadores CycleGAN y pix2pix para convertir escenas diurnas en nocturnas y ampliar la variabilidad de un dataset de entrenamiento sin capturas reales adicionales.
- Adaptacion a condiciones nocturnas: utilizar los brazos `oracle_night` y `finetune_night` para evaluar cuanto degrada la noche el rendimiento de un modelo de profundidad o segmentacion y calibrar estrategias de fine-tuning.
- Benchmark interno de arquitecturas: servir como linea base reproducible para comparar nuevas propuestas de segmentacion, profundidad o restauracion bajo un protocolo comun de 3.000 vistas de test.
- Docencia e investigacion en teledeteccion: el caracter sintetico y registrado del dataset permite estudiar errores por modalidad sin la ambiguedad de anotaciones humanas.

## Benchmarks y rendimiento

Profundidad, RMSE de test en metros (menor es mejor):

| Modelo | Parametros | Protocolo | 256 | 512 | 1024 | 2048 |
|---|---:|---|---:|---:|---:|---:|
| MiDaS-small | 21,4 M | rel., disparidad | 9,05 | 8,16 | 7,74 | 19,91 |
| DPT-Swin2-Tiny | 43,0 M | rel., disparidad | 6,54 | 6,02 | 5,67 | 18,46 |
| DPT-Hybrid | 123,2 M | rel., disparidad | 6,37 | 5,49 | 5,48 | 18,66 |
| DPT-Large | 344,1 M | rel., disparidad | 8,39 | 8,03 | 10,44 | 18,91 |
| DPT-BEiT-Large | 352,3 M | rel., disparidad | 8,63 | 6,66 | 9,46 | 19,33 |
| Depth Anything 3 Large | 410,9 M | rel., escala | 6,80 | 4,65 | 4,53 | 5,37 |
| Depth Anything 3 Metric | 334,2 M | metrica | 8,97 | 4,81 | 4,54 | 5,18 |

Las filas no son comparables entre bloques de protocolo: las relativas se puntuan tras alineacion por imagen (escala para Depth Anything 3, escala y desplazamiento en disparidad para MiDaS) y la metrica sin alineacion.

Segmentacion, mIoU de test (mayor es mejor):

| Modelo | Parametros | 256 | 512 | 1024 | 2048 |
|---|---:|---:|---:|---:|---:|
| U-Net | 7,9 M | **0,9115** | **0,9594** | **0,9721** | **0,9794** |
| SegFormer-B0 | 3,7 M | 0,8151 | 0,9057 | 0,9483 | 0,9677 |
| SegFormer-B1 | 13,7 M | 0,8377 | 0,9213 | 0,9584 | 0,9727 |
| SegFormer-B2 | 24,7 M | 0,8451 | 0,9277 | 0,9633 | 0,9759 |
| DeepLabV3-R50 | 42,1 M | 0,7940 | 0,8959 | 0,9551 | 0,9727 |
| DeepLabV3-R101 | 61,1 M | 0,7933 | 0,8949 | 0,9537 | 0,9717 |

Superresolucion, PSNR de test en dB (objetivo 2048 nativo):

| Escala | Autoencoder | SRCNN | SRGAN | SwinIR |
|---|---:|---:|---:|---:|
| ×2 | 24,42 | 23,95 | 24,03 | **24,58** |
| ×4 | 21,63 | 21,11 | 20,66 | **21,95** |
| ×8 | 19,42 | 18,97 | 19,31 | **20,02** |

PSNR sobre RGB para autoencoder, SRGAN y SwinIR, y sobre luma para SRCNN.

Eliminacion de sombras, test a 2048:

| Modelo | PSNR global | SSIM global | PSNR sombra | PSNR no sombra |
|---|---:|---:|---:|---:|
| ShadowFormer | 23,15 | 0,770 | 19,94 | 31,19 |
| Restormer | 23,00 | 0,788 | 20,06 | 28,53 |
| Uformer-B | 22,53 | 0,772 | 19,63 | 27,87 |
| ShadowMaskFormer | **23,95** | **0,790** | **20,80** | **31,53** |

SSIM sobre canal de luma; las columnas de sombra y no sombra usan la mascara derivada.

## Requisitos de hardware

- VRAM estimada para profundidad: DPT-Hybrid a 1024 px requiere aproximadamente 4-6 GB en fp16; Depth Anything 3 Large a 2048 px puede superar los 12-16 GB segun tamano de lote. No hay cifras oficiales publicadas en la informacion disponible.
- VRAM estimada para segmentacion: U-Net a 2048 px es la opcion mas ligera (7,9 M de parametros) y cabe en GPUs de consumo con 8 GB; SegFormer-B2 a 2048 px requiere mas activaciones y conviene 12-16 GB.
- VRAM estimada para eliminacion de sombras a 2048: Restormer y Uformer son los mas exigentes por atencion a alta resolucion; se recomienda 16-24 GB.
- GPU recomendadas: A100 40/80 GB o H100 para lotes grandes a 2048 px; RTX 4090 (24 GB) para inferencia individual a 2048; RTX 3090/4080 (16-24 GB) para 1024 px; RTX 3060 (12 GB) para 256-512 px.
- Cabe en GPU de consumo: si, para segmentacion y profundidad a 256-1024 px; los modelos de restauracion a 2048 px son los mas justos.
- Opciones de despliegue: PyTorch nativo (los checkpoints son `.pt` y `.pth`); el autor publica un launcher `symtrs get` y una API Python documentada en la wiki. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SyMTRS-v2 (Depth Anything 3 Large) | 410,9 M | imagen hasta 2048 px | RMSE 4,53 m a 1024 px (rel., escala) | Apache 2.0 | Hugging Face, repo de 67,4 GB |
| SyMTRS-v2 (U-Net) | 7,9 M | imagen hasta 2048 px | mIoU 0,9794 a 2048 px | Apache 2.0 | Hugging Face |
| SyMTRS-v2 (SwinIR) | no disponible | LR 256-1024 px, objetivo 2048 | PSNR 24,58 dB en ×2 | Apache 2.0 | Hugging Face |
| Depth Anything 3 (original) | 334-411 M | imagen variable | referencia de profundidad monocula general | no disponible en esta ficha | repo oficial del autor original |
| SegFormer (original) | 3,7-24,7 M | imagen variable | referencia de segmentacion eficiente | no disponible en esta ficha | repo oficial del autor original |

La comparativa directa con los modelos originales no es posible con los datos disponibles: los checkpoints de SyMTRS-v2 estan reentrenados sobre el dataset sintetico y las cifras del articulo no se acompanan de una reevaluacion de los originales bajo el mismo protocolo.

## Limitaciones y advertencias

- El dominio es exclusivamente sintetico (Unreal Engine 5). El salto a imagenes aereas reales puede degradar el rendimiento y no se documenta una evaluacion de generalizacion a datos reales.
- La comparacion de eliminacion de sombras no es homogenea: las inicializaciones parten de ISTD+, SIDD o desde cero, lo que puede favorecer o penalizar injustamente a algunos modelos.
- Las cifras de profundidad no son comparables entre bloques de protocolo (relativo con escala, relativo con escala y desplazamiento, metrica sin alineacion).
- El repositorio pesa 67,4 GB y contiene 78 ficheros; la descarga completa es costosa y conviene usar `--include` para bajar solo la familia necesaria.
- No hay checkpoints cuantizados ni formatos GGUF/ONNX publicados; el despliegue en produccion exige convertir y validar los pesos.
- Ausencia de soporte para texto, tool calling, agentes o multilingue: no debe confundirse con un modelo de lenguaje.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de validar en produccion recae en el integrador.
- Riesgo de alucinacion no aplica en el sentido de lenguaje, pero si existe riesgo de predicciones erroneas en zonas con oclusiones, sombras extremas o clases no representadas en el dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/safouaneelg/SyMTRS-v2-models
- Dataset: https://huggingface.co/datasets/safouaneelg/SyMTRS-v2
- Codigo: https://github.com/safouaneelg/SyMTRS
- Pagina del proyecto: https://safouaneelg.github.io/SyMTRS/
- Wiki: https://safouaneelg.github.io/SyMTRS/wiki.html
- Articulo: https://arxiv.org/abs/2604.21801
