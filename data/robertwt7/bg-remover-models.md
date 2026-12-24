# robertwt7/bg-remover-models

## Resumen

`robertwt7/bg-remover-models` no es un modelo único, sino un repositorio empaquetado de modelos ONNX heterogéneos que dan soporte a [bgremovefree.com](https://bgremovefree.com), una aplicación web de eliminación de fondos y borrado de objetos que se ejecuta íntegramente en el navegador mediante `onnxruntime-web` con aceleración WebGPU y alternativa WASM. El repositorio agrupa un conjunto de redes de segmentación, matting, inpainting, superresolución, detección de rostros y OCR, cada una con su propia procedencia, licencia y condiciones de datos de entrenamiento.

El paquete incluye modelos de segmentación de primer plano como U²-Net, MODNet, Silueta y BiRefNet_lite; modelos de inpainting como LaMa y MI-GAN; un upscaler Real-ESRGAN; un detector de rostros YuNet; y los módulos de detección y reconocimiento de texto de PP-OCRv6. Los tamaños van desde 0,2 MB (YuNet) hasta 223 MB (BEN2 Base), con un total de repositorio de 5,1 GB. La relevancia actual radica en que demuestra un patrón de despliegue de visión por computador completamente local en cliente, sin servidor, y en que documenta con precisión las adaptaciones de grafo necesarias para que estos modelos funcionen en WebGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heterogénea: U²-Net (encoder-decoder con RSU), MODNet (matting), BiRefNet (Swin-T), BEN2 (segmentación), LaMa/MI-GAN (inpainting), SRVGGNetCompact (upscaling), YuNet (detección), PP-OCRv6 (detección y reconocimiento de texto) |
| Parametros totales | No disponible de forma agregada; por modelo: SRVGGNetCompact 1,2 M; U²-Net small ~4,6 MB en pesos; resto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | ONNX fp16 (MODNet, BiRefNet_lite), int4/int8 con rango ≤ 4 (LaMa), pesos cuantizados en Silueta; resto sin cuantizar o no especificado |
| Idiomas soportados | No disponible (OCR reconoce texto impreso, idioma no declarado) |
| Licencia | `other` a nivel de repositorio con "per-file-licences": Apache-2.0, MIT, BSD-3-Clause y condiciones de investigación no comercial según el archivo |
| Formato de pesos | ONNX (`.onnx`), con variantes optimizadas para WebGPU |

## Arquitectura y entrenamiento

El repositorio combina arquitecturas dispares orientadas a tareas concretas de visión. Para eliminación de fondo emplea U²-Net (arquitectura de dos niveles con bloques RSU y supervisión de mapas de saliencia), MODNet (matting de retrato en tiempo real con ramas de semántica, detalle y fusión), Silueta (U²-Net comprimida) y BiRefNet_lite v1 General con backbone Swin-T exportado a fp16. Para borrado de objetos usa LaMa (big-lama) con pesos int4/int8 de rango ≤ 4 y MI-GAN 512. El upscaler es Real-ESRGAN general x4v3 con SRVGGNetCompact de 1,2 M de parámetros, y la parte de detección/OCR recurre a YuNet y PP-OCRv6 small.

Los datos de entrenamiento varían por archivo: DUTS-TR para U²-Net, datos de matting de retrato para MODNet, mezcla de conjuntos públicos (DIS5K, DUTS, HRSOD, UHRSD, P3M-10k) para BiRefNet_lite, Places2 para LaMa y MI-GAN, DF2K y OST para Real-ESRGAN, WIDER FACE para YuNet. Varios de estos conjuntos (DIS5K, Places2, DIV2K, WIDER FACE) tienen términos de investigación no comercial, lo que condiciona el uso de los modelos derivados. Las innovaciones técnicas documentadas son adaptaciones de grafo para WebGPU: reescrituras de árboles `Concat`/`Split`, cadenas `Sum` → `Add`, precomputación de subgrafos constantes para la entrada fija de 512² en LaMa (de 16.677 a 3.447 nodos) y conversión de LayerNorms de float64 a float32 en BEN2. No se documenta RLHF ni entrenamiento por preferencias, al no ser modelos de lenguaje.

## Capacidades

- Segmentación de primer plano y eliminación de fondo en imágenes, con variantes específicas para retrato (MODNet) y para uso general (U²-Net, Silueta, BiRefNet_lite, BEN2).
- Matting de alta calidad en bordes para retratos.
- Inpainting y borrado de objetos mediante máscara (LaMa, MI-GAN).
- Superresolución x4 de imágenes (Real-ESRGAN general x4v3).
- Detección de rostros (YuNet 2023mar).
- Detección y reconocimiento de texto impreso (PP-OCRv6 small det y rec).
- Ejecución íntegra en navegador con `onnxruntime-web` sobre WebGPU, con respaldo WASM.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües de lenguaje natural.

## Casos de uso

- Eliminación de fondo en aplicaciones web sin backend: el paquete permite cargar U²-Net o BiRefNet_lite en el navegador y generar la máscara en cliente, evitando enviar imágenes a un servidor y reduciendo costes de infraestructura.
- Edición fotográfica en el navegador: MODNet produce matting de retrato adecuado para cambiar fondos de fotos de perfil o de producto con bordes suaves.
- Borrado de objetos en capturas y fotos: LaMa o MI-GAN permiten seleccionar una región y reconstruir el fondo, útil en herramientas de edición rápida o en la preparación de imágenes para catálogos.
- Mejora de resolución de imágenes de baja calidad: Real-ESRGAN x4v3 sirve para reescalar miniaturas o imágenes de producto antes de mostrarlas en una web.
- Anonimización de rostros: YuNet detecta caras y se combina con un desenfoque o máscara para publicar imágenes en las que aparecen personas.
- Digitalización ligera de texto en imágenes: PP-OCRv6 det y rec permiten extraer texto de capturas o documentos escaneados directamente en el cliente.
- Prototipado de pipelines de visión sin GPU dedicada: al ejecutarse sobre WebGPU o WASM, el conjunto es útil para demos y pruebas de concepto en portátiles convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de fidelidad de las adaptaciones respecto a los modelos originales: diferencias máximas absolutas de 0,00049 en BEN2 Base, 0,001 sobre escala 0-255 en LaMa, 3,8e-6 en Real-ESRGAN y coincidencia de máscaras en al menos el 99,5 % de píxeles en `silueta_webgpu.onnx`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; los modelos individuales van de 0,2 MB a 223 MB, por lo que la huella en memoria es reducida incluso en fp16.
- GPU recomendadas: cualquier GPU con soporte WebGPU para ejecución en navegador; en servidor, GPU consumer o de datacenter sin requisitos específicos documentados.
- Cabe en GPU consumer: sí, todos los archivos caben holgadamente en GPUs consumer e incluso en equipos sin GPU mediante WASM.
- Opciones de despliegue: `onnxruntime-web` (WebGPU y WASM) es el objetivo principal; también `onnxruntime` en Python/C++ para servidor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `robertwt7/bg-remover-models` | Paquete ONNX multi-tarea | 5,1 GB (repo); 0,2-223 MB por archivo | No aplica | Per-file (Apache-2.0, MIT, BSD-3, investigación no comercial) | Hugging Face, ONNX |
| `Xenova/modnet` | Matting de retrato ONNX | ~13 MB fp16 | No aplica | Apache-2.0 | Hugging Face, ONNX |
| `onnx-community/BiRefNet_lite-ONNX` | Segmentación de primer plano ONNX | ~113-115 MB fp16 | No aplica | MIT (datos con restricciones) | Hugging Face, ONNX |
| `Carve/LaMa-ONNX` | Inpainting ONNX | ~200 MB aprox. (no confirmado) | No aplica | Apache-2.0 (datos Places2 no comercial) | Hugging Face, ONNX |

La ventaja del paquete es la integración de varias tareas en un solo repositorio con grafo optimizado para WebGPU; las alternativas individuales ofrecen los mismos modelos base sin las reescrituras de grafo ni la cuantización específica.

## Limitaciones y advertencias

- Licencias heterogéneas: el tag `other` con "per-file-licences" obliga a revisar cada archivo antes de uso comercial; varios modelos derivan de conjuntos con términos de investigación no comercial (DIS5K en BiRefNet_lite, Places2 en LaMa y MI-GAN, DIV2K en Real-ESRGAN, WIDER FACE en YuNet).
- `silueta.onnx` no tiene licencia separada declarada por el autor del fine-tune, lo que introduce incertidumbre legal.
- `birefnet_lite_fp16_r2.onnx` está marcado como reemplazado por `r3` porque devuelve máscaras vacías en algunas fotos bajo WebGPU.
- No hay información sobre sesgos, idiomas de OCR ni evaluación de calidad en condiciones reales.
- La ejecución en navegador depende del soporte WebGPU del cliente; el respaldo WASM puede ser notablemente más lento, aunque no se publican cifras.
- Los modelos de segmentación pueden fallar en escenas con fondos complejos o sujetos poco contrastados; no se documentan tasas de error.
- No se trata de un modelo de lenguaje: no debe esperarse razonamiento, generación de texto ni capacidades conversacionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/robertwt7/bg-remover-models
- Aplicación que lo consume: https://bgremovefree.com
- U²-Net: https://github.com/xuebinqin/U-2-Net
- rembg: https://github.com/danielgatis/rembg
- MODNet: https://github.com/ZHKKKe/MODNet
- Xenova/modnet: https://huggingface.co/Xenova/modnet
- BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- onnx-community/BiRefNet_lite-ONNX: https://huggingface.co/onnx-community/BiRefNet_lite-ONNX
- BEN2: https://huggingface.co/PramaLLC/BEN2
- LaMa int4/int8: https://huggingface.co/othytenk/lama-int4-int8
- LaMa ONNX: https://huggingface.co/Carve/LaMa-ONNX
- LaMa original: https://github.com/advimman/lama
- MI-GAN: https://github.com/Picsart-AI-Research/MI-GAN
- MI-GAN ONNX: https://huggingface.co/andraniksargsyan/migan
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Real-ESRGAN ONNX: https://huggingface.co/jonathanst29/tinier-upscale-models
- YuNet: https://github.com/ShiqiYu/libfacedetection.train
- YuNet ONNX: https://huggingface.co/opencv/face_detection_yunet
- PP-OCRv6 small det: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_onnx
- PP-OCRv6 small rec: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx (referencia inferida; el enlace exacto no aparece completo en la información disponible)
