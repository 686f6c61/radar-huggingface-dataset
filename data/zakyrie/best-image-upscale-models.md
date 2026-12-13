# Zakyrie/best-image-upscale-models

## Resumen

`Zakyrie/best-image-upscale-models` no es un modelo generativo de lenguaje, sino una coleccion curada de once redes de superresolucion y reescalado de imagen exportadas al formato ONNX. El repositorio, publicado por el usuario Zakyrie, agrupa pesos preentrenados de arquitecturas consolidadas en la literatura de vision por computador (RRDB/ESRGAN, SRVGGNetCompact, Swin Transformer, IRCNN, RealPLKSR) con el objetivo de ofrecer un paquete listo para inferencia en CPU y GPU mediante `onnxruntime`.

El problema que resuelve es la dispersion de pesos y licencias en el ecosistema de upscaling: cada modelo original vive en un repositorio distinto (cszn/BSRGAN, xinntao/Real-ESRGAN, JingyunLiang/SwinIR, Phhofm/models, QualityScaler) con formatos de pesos heterogeneos (PyTorch `.pth`, a menudo sin exportacion ONNX oficial). Esta coleccion unifica el acceso, declara la licencia de cada entrada y proporciona los ficheros `.onnx` con precision fp16 o fp32 segun convenga a cada arquitectura.

Es relevante para desarrolladores que necesitan integrar superresolucion en pipelines de produccion sin depender de PyTorch ni de toolchains de conversion: al ser ONNX, los modelos se ejecutan con `CPUExecutionProvider`, `CUDAExecutionProvider` o `DmlExecutionProvider` desde Python, C#, C++ o JavaScript. El repositorio ocupa 0,3 GB e incluye escalas x1 (denoising), x2 y x4, cubriendo fotografia realista, anime, line art y limpieza de fuentes ruidosas o comprimidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea: RRDB/ESRGAN, SRVGGNetCompact, Swin Transformer, IRCNN, RealPLKSR, ONNX legacy |
| Parametros totales | no disponible (varia por fichero; el repo completo pesa 0,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de texto) |
| Tipos de cuantizacion | fp16 y fp32 (precisión fijada por fichero, no hay variantes GGUF ni int8) |
| Idiomas soportados | no aplica (procesamiento de imagen) |
| Licencia | mixta: Apache-2.0, BSD-3-Clause, CC-BY-4.0, MIT y "other" (IRCNN sin licencia explicita upstream) |
| Formato de pesos | ONNX (`.onnx`), ejecutable con onnxruntime |
| Escalas de superresolucion | x1 (denoising), x2 y x4 |
| Numero de modelos | 11 ficheros ONNX |
| Tamano del repo | 0,3 GB |
| Libreria | onnxruntime |
| Pipeline | image-to-image |

Desglose de ficheros incluidos:

| Fichero | Modelo | Escala | Precision | Arquitectura | Licencia |
|---|---|---|---|---|---|
| `BSRGANx2_fp16.onnx` | BSRGAN | x2 | fp16 | RRDB / ESRGAN | Apache-2.0 |
| `BSRGANx4_fp16.onnx` | BSRGAN | x4 | fp16 | RRDB / ESRGAN | Apache-2.0 |
| `RealESR_Gx4_fp16.onnx` | Real-ESRGAN general | x4 | fp16 | SRVGGNetCompact | BSD-3-Clause |
| `RealESR_Ax4_fp16.onnx` | Real-ESRGAN anime | x4 | fp16 | SRVGGNetCompact | BSD-3-Clause |
| `RealESRGANx4_fp16.onnx` | Real-ESRGAN | x4 | fp16 | RRDB / ESRGAN | BSD-3-Clause |
| `NomosWebPhoto_RealPLKSRx4_fp32.onnx` | RealPLKSR | x4 | fp32 | RealPLKSR | CC-BY-4.0 |
| `SwinIRLargex4_fp32.onnx` | SwinIR-Large | x4 | fp32 | Swin Transformer | Apache-2.0 |
| `IRCNN_Mx1_fp16.onnx` | IRCNN medium | x1 | fp16 | IRCNN denoiser | no declarada upstream |
| `IRCNN_Lx1_fp16.onnx` | IRCNN large | x1 | fp16 | IRCNN denoiser | no declarada upstream |
| `LVAx2_fp16.onnx` | LVA | x2 | fp16 | ONNX legacy | MIT |
| `MSharpx4_fp16.onnx` | MSharp | x4 | fp16 | ONNX legacy | MIT |

## Arquitectura y entrenamiento

La coleccion no entrena ningun modelo propio: redistribuye pesos preentrenados por sus autores originales, exportados a ONNX. Las arquitecturas representadas son:

- **RRDB/ESRGAN** (BSRGAN x2/x4, RealESRGAN x4): red generativa con bloques residuales densos (Residual-in-Residual Dense Block) y discriminador adversarial durante el entrenamiento. BSRGAN se entrena con un modelo de degradacion practico y aleatorio (arxiv:2103.14006) que simula desenfoque, ruido, compresion JPEG y reescalado; Real-ESRGAN (arxiv:2107.10833) amplia esa idea con degradaciones de orden superior.
- **SRVGGNetCompact** (Real-ESR_G, Real-ESR_A): variante compacta de VGG con conexiones residuales, disenada para velocidad en GPU. Las versiones "G" (general) y "A" (anime) comparten arquitectura pero difieren en datos de entrenamiento.
- **Swin Transformer** (SwinIR-Large): transformer con atencion por ventanas desplazadas (arxiv:2108.10257), adaptado a restauracion de imagen. Requiere entradas con altura y anchura divisibles por la ventana de atencion (8 px), por lo que hay que aplicar padding antes de la inferencia.
- **RealPLKSR** (NomosWebPhoto): arquitectura basada en kernels grandes y atencion parcial, orientada a fotografia web real; pesos de Philip Hofmann (Phhofm/Phips).
- **IRCNN** (x1): denoiser convolucional de Kai Zhang (CVPR 2017) que mantiene resolucion y elimina ruido; se encadena antes de una etapa de upscaling.
- **ONNX legacy** (LVA x2, MSharp x4): pesos distribuidos con el proyecto QualityScaler de Djdefrag, sin documentacion publica del entrenamiento original.

No se documentan en la model card el numero de tokens (no aplica), la composicion exacta de los datasets ni detalles de RLHF/DPO (no aplica a vision). La innovacion practica del repositorio es la propia exportacion ONNX y la unificacion de licencias, no una tecnica de entrenamiento nueva.

## Capacidades

- Superresolucion de imagen fotografica realista con recuperacion de detalle natural y sin halos ni sobresaturacion (BSRGAN, Real-ESRGAN general, RealPLKSR).
- Superresolucion de anime y video frame a frame con modelos rapidos y consistentes (Real-ESR_A, MSharp).
- Superresolucion de line art y artwork con preservacion de bordes limpios y textura fina (SwinIR-Large, BSRGAN).
- Denoising y limpieza de fuentes ruidosas o comprimidas a resolucion original (IRCNN x1, encadenable antes del upscaling).
- Escalado x2 y x4 nativo; otras escalas se obtienen encadenando modelos o redimensionando despues.
- Inferencia en CPU, GPU CUDA y DirectML mediante `onnxruntime`, sin dependencia de PyTorch.
- Procesamiento por teselas (tiling) con solapamiento para entradas grandes que no caben en VRAM.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente image-to-image.

## Casos de uso

- **Restauracion de fotografia historica o de baja resolucion**: aplicar BSRGAN x4 o Real-ESRGAN x4 sobre escaneos antiguos recupera detalle y reduce artefactos de compresion; el modelo de degradacion con el que se entrenaron simula precisamente ese tipo de fuentes.
- **Mejora de miniaturas y assets web**: integrar Real-ESR_G x4 (SRVGGNetCompact, fp16) en un pipeline de build que regenere thumbnails a partir de originales pequenos; su arquitectura compacta prioriza velocidad sobre calidad maxima, adecuada para procesamiento por lotes.
- **Limpieza previa a OCR o vision artificial**: encadenar IRCNN x1 (denoising) y despues un x2/x4 antes de pasar la imagen a un motor OCR o a un detector de objetos, mejorando la tasa de reconocimiento en documentos escaneados con ruido.
- **Upscaling de frames de anime o video**: usar Real-ESR_A x4 o MSharp x4 para procesar fotogramas de forma consistente; al ser ONNX se pueden desplegar en un servicio que reciba frames y devuelva versiones ampliadas con latencia controlada.
- **Pipeline de arte digital y line art**: SwinIR-Large x4 o BSRGAN x2 sobre ilustraciones e imagenes de linea, donde la atencion por ventanas del transformer preserva bordes finos mejor que las redes puramente convolucionales.
- **Servicio de imagen como API en produccion**: desplegar los `.onnx` con `onnxruntime` en un microservicio (por ejemplo FastAPI) que seleccione el modelo segun el tipo de entrada (foto, anime, artwork) y la escala solicitada, con tiling para imagenes grandes.
- **Preprocesado en aplicaciones de escritorio**: usar `DmlExecutionProvider` (DirectML) para ejecutar el upscaling en GPU integrada de Windows sin CUDA, util en herramientas de edicion de imagen de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de PSNR, SSIM, LPIPS ni comparativas numericas entre los modelos de la coleccion; el apartado de comparativas visuales aparece marcado como "coming soon".

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explicita. Como referencia, los modelos SRVGGNetCompact fp16 son los mas ligeros (aptos para GPU integrada), mientras que SwinIR-Large fp32 y RealPLKSR fp32 son los mas exigentes en memoria.
- **GPU recomendadas**: no especificadas por el autor. Por arquitectura, SwinIR-Large fp32 se beneficia de GPU dedicadas (serie RTX 30/40, A100, H100); los modelos fp16 compactos funcionan en GPU de gama media e integradas.
- **Consumer GPU**: los modelos fp16 (BSRGAN, Real-ESR, IRCNN, LVA, MSharp) son los candidatos a caber en GPU de consumo; el autor no publica cifras de VRAM por modelo.
- **Opciones de despliegue**: `onnxruntime` con `CPUExecutionProvider`, `CUDAExecutionProvider` o `DmlExecutionProvider`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje).
- **Entradas grandes**: el autor recomienda dividir en teselas con solapamiento y recombinar para ajustarse a la VRAM disponible.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La coleccion compite con otros repositorios de upscaling ONNX y con los repositorios upstream de cada arquitectura. Comparativa de alternativas:

| Alternativa | Tipo | Escalas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `Zakyrie/best-image-upscale-models` | Coleccion curada (11 modelos) | x1, x2, x4 | ONNX | mixta (Apache-2.0, BSD-3, CC-BY-4.0, MIT, other) | Unifica pesos y licencias en un solo repo |
| `xinntao/Real-ESRGAN` (upstream) | Modelo individual | x2, x4 | PyTorch `.pth` | BSD-3-Clause | Requiere conversion a ONNX; no incluye BSRGAN ni SwinIR |
| `cszn/BSRGAN` (upstream) | Modelo individual | x2, x4 | PyTorch `.pth` | Apache-2.0 | Solo BSRGAN; sin exportacion ONNX oficial |
| `JingyunLiang/SwinIR` (upstream) | Modelo individual | x2, x3, x4, x8 | PyTorch `.pth` | Apache-2.0 | Mayor variedad de escalas; sin ONNX |
| `Phhofm/models` (upstream) | Coleccion de modelos | variable | PyTorch | variable | Fuente de RealPLKSR; mayor catalogo pero sin empaquetado ONNX unificado |

No se dispone de datos de rendimiento comparativo (PSNR/SSIM) en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- **Licencia mixta y no homogenea**: aunque el repositorio se presenta como "comercialmente enfocado", la licencia del repo es "other" y cada fichero tiene su propia licencia. IRCNN no tiene licencia explicita upstream, por lo que su redistribucion comercial es dudosa y el autor recomienda consultar el repositorio original.
- **Procedencia no documentada**: LVA x2 y MSharp x4 se atribuyen al proyecto QualityScaler bajo MIT, pero sus entrenadores originales no estan publicamente documentados; el autor lo advierte explicitamente.
- **Sin benchmarks publicados**: no hay metricas objetivas (PSNR, SSIM, LPIPS) que permitan comparar la calidad de los modelos de la coleccion entre si ni frente a alternativas.
- **Riesgo de artefactos**: los modelos generativos adversariales (ESRGAN, BSRGAN) pueden inventar detalle inexistente (alucinacion visual) en caras, texto y patrones finos; no son adecuados para uso forense o documental donde la fidelidad sea critica.
- **Restriccion de SwinIR**: requiere padding a multiplos de 8 px en altura y anchura; sin ese preprocesado la inferencia falla o produce resultados incorrectos.
- **Escalas limitadas**: solo x1, x2 y x4 nativos; otras escalas requieren encadenar modelos o redimensionar, lo que puede acumular artefactos.
- **Memoria en entradas grandes**: sin tiling, las imagenes de alta resolucion pueden agotar la VRAM; el autor recomienda teselado con solapamiento.
- **Sin soporte de texto ni multilingue**: no es un modelo de lenguaje; cualquier expectativa de generacion de texto, razonamiento o tool calling queda fuera de su alcance.
- **Repositorio con 0 descargas y 0 likes**: no hay evidencia de uso en produccion ni de validacion por la comunidad en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Zakyrie/best-image-upscale-models
- BSRGAN (Kai Zhang): https://github.com/cszn/BSRGAN
- Licencia BSRGAN (Apache-2.0): https://github.com/cszn/BSRGAN/blob/main/LICENSE
- Real-ESRGAN (Xintao Wang): https://github.com/xinntao/Real-ESRGAN
- Licencia Real-ESRGAN (BSD-3-Clause): https://github.com/xinntao/Real-ESRGAN/blob/master/LICENSE
- SwinIR (Jingyun Liang): https://github.com/JingyunLiang/SwinIR
- Licencia SwinIR (Apache-2.0): https://github.com/JingyunLiang/SwinIR/blob/main/LICENSE
- IRCNN (Kai Zhang): https://github.com/cszn/IRCNN
- Modelos de Philip Hofmann (Phhofm): https://github.com/Phhofm/models
- RealPLKSR en Hugging Face: https://huggingface.co/Phips/4xNomosWebPhoto_RealPLKSR
- Licencia CC-BY-4.0 de RealPLKSR: https://huggingface.co/Phips/4xNomosWebPhoto_RealPLKSR
- QualityScaler (Djdefrag): https://github.com/Djdefrag/QualityScaler
- Licencia QualityScaler (MIT): https://github.com/Djdefrag/QualityScaler/blob/main/LICENSE
- Paper BSRGAN (arxiv:2103.14006): https://arxiv.org/abs/2103.14006
- Paper Real-ESRGAN (arxiv:2107.10833): https://arxiv.org/abs/2107.10833
- Paper SwinIR (arxiv:2108.10257): https://arxiv.org/abs/2108.10257
- onnxruntime: https://onnxruntime.ai/
