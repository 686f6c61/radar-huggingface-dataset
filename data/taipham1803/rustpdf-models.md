# taipham1803/rustpdf-models

## Resumen

`taipham1803/rustpdf-models` es un repositorio de modelos Core ML convertidos a partir de modelos de codigo abierto de restauracion de imagen, empaquetados para su uso en la aplicacion iOS RustPDF (un escaner de documentos). No se trata de un unico modelo, sino de una coleccion de cuatro redes independientes, cada una especializada en una tarea concreta de mejora de imagenes de documentos: eliminacion de desenfoque por movimiento, eliminacion de sombras, mejora de apariencia y superresolucion 4x.

El repositorio esta pensado para descarga bajo demanda desde la aplicacion: cada modelo se distribuye como un ML Program en fp16 para iOS 17 o superior, dentro de un archivo Apple Archive (`.mlpackage.aar`). El tamano total del repositorio es de 0,1 GB y todos los modelos comparten un contrato de entrada y salida comun (tensor RGB float32 de `[1, 3, T, T]` a `[1, 3, T*s, T*s]`), lo que facilita su integracion en un pipeline de procesamiento por mosaicos.

Su relevancia es practica: demuestra como llevar modelos de restauracion de documentos de ultima generacion (NAFNet, DocShadow-SD7K, DocRes, Real-ESRGAN) a inferencia local en dispositivos Apple mediante Core ML, con fidelidad numerica verificada frente a PyTorch (PSNR entre 58,5 y 73,6 dB en el pipeline por mosaicos). No es un modelo de lenguaje ni un modelo generativo de texto: es un conjunto de modelos de vision image-to-image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro modelos independientes: NAFNet (width32), FSENet (DocShadow-SD7K), Restormer (DocRes) y Real-ESRGAN x4plus |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelos de imagen; tamano de mosaico T entre 256 y 1024 px) |
| Tipos de cuantizacion | fp16 (ML Program Core ML); pesos originales en fp32 en los proyectos upstream |
| Idiomas soportados | no disponible (no aplica; modelos de imagen) |
| Licencia | Mixta permisiva: MIT (NAFNet, DocShadow-SD7K, DocRes/Restormer) y BSD-3-Clause (Real-ESRGAN) |
| Formato de pesos | Apple Archive `.mlpackage.aar` (ML Program Core ML, fp16), descomprimible con `aa extract` |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro conversiones independientes a Core ML, realizadas con coremltools 9 y PyTorch 2.15 desde los scripts en `tools/models/` del repositorio RustPDF. Cada modelo conserva la matematica de su proyecto upstream, con cambios de grafo minimos para garantizar compatibilidad con Core ML y con fp16:

- **DeblurPro** (NAFNet width32, pesos GoPro): se sustituye la LayerNorm con autograd personalizado por una LayerNorm de operaciones planas. Con T = 384, el pooling TLC de NAFNetLocal equivale exactamente a un average pooling global.
- **ShadowRemove** (DocShadow-SD7K, FSENet, pesos `SD7K.pth`): los redimensionados bicubicos se reescriben como multiplicaciones de matrices constantes (resultado bicubico exacto); la atencion por capas (TAA) y LayerNorm se reescriben con la misma matematica para mantenerse en rango fp16 y evitar la fusion en un kernel de atencion sobredimensionado.
- **MagicDoc** (DocRes, basado en Restormer, pesos `docres.pkl`, tarea "appearance"): la entrada de 6 canales (BGR mas "appearance prompt") se construye dentro del grafo a partir del mosaico RGB. La estimacion de fondo original (dilate-7 y mediana-21) se calcula a media resolucion con una pseudo-mediana separable y normalizacion fija, de modo que mosaicos vecinos coincidan. La atencion por canales se reescribe en forma segura para fp16.
- **HDUpscale** (Real-ESRGAN `RealESRGAN_x4plus`): superresolucion 4x con T = 256.

No hay informacion sobre el numero de tokens, composicion del dataset ni procesos de RLHF/DPO, ya que no son modelos de lenguaje. Los entrenamientos corresponden a los trabajos publicados upstream (NAFNet, ECCV 2022; DocShadow-SD7K, ICCV 2023; DocRes, CVPR 2024; Real-ESRGAN, ICCVW 2021). La fidelidad numerica de las conversiones se verifico con PSNR entre Core ML (fp16) y PyTorch (fp32) a traves del pipeline por mosaicos de la aplicacion: 64,6 dB en deblur, 66,9 dB en shadow, 73,6 dB en magic-doc y 58,5 dB en upscale.

## Capacidades

- Eliminacion de desenfoque por movimiento en imagenes de documentos (DeblurPro, NAFNet, T = 384, escala 1).
- Eliminacion de sombras en documentos capturados con camara (ShadowRemove, DocShadow-SD7K, T = 1024, escala 1).
- Mejora de apariencia de documentos (MagicDoc, DocRes, T = 512, escala 1).
- Superresolucion 4x de imagenes de documentos (HDUpscale, Real-ESRGAN, T = 256, escala 4).
- Procesamiento por mosaicos con solapamientos difuminados (feathered overlaps) para paginas grandes.
- Contrato de entrada/salida homogeneo: entrada `image` float32 `[1, 3, T, T]` RGB en 0..1; salida `output` float32 `[1, 3, T*s, T*s]` RGB en 0..1 con recorte (clamp).
- Ejecucion en dispositivo (on-device) en iOS 17 o superior mediante Core ML.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Escaneo de documentos en iOS: la aplicacion RustPDF descarga bajo demanda el modelo adecuado y procesa cada pagina por mosaicos, aplicando primero eliminacion de sombras y deblur y despues mejora de apariencia, todo en local sin enviar imagenes a la nube.
- Digitalizacion de documentos fotografiados con movil: ShadowRemove corrige sombras de iluminacion no uniforme en capturas de camara (T = 1024), un caso frecuente en fotos de paginas sobre superficies irregulares.
- Recuperacion de documentos desenfocados: DeblurPro (NAFNet con pesos GoPro) corrige desenfoque por movimiento en capturas tomadas con pulso o en movimiento, manteniendo la escala original.
- Mejora de legibilidad para OCR: MagicDoc (DocRes, tarea "appearance") normaliza la apariencia de la pagina antes de pasarla a un motor de OCR, reduciendo errores de reconocimiento en documentos con fondo degradado.
- Ampliacion de documentos de baja resolucion: HDUpscale aplica superresolucion 4x con Real-ESRGAN x4plus para aumentar la resolucion de recortes o paginas escaneadas a baja calidad antes de su archivado o impresion.
- Archivado y comparticion de documentos: el pipeline combinado de los cuatro modelos permite producir PDFs escaneados de calidad uniforme en el propio dispositivo, sin coste de servidor ni problemas de privacidad.
- Integracion en pipelines de vision fuera de iOS: los pesos upstream (NAFNet, DocShadow-SD7K, DocRes, Real-ESRGAN) pueden usarse directamente en PyTorch para procesamiento por lotes en servidor, ya que las conversiones Core ML conservan la matematica original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (PSNR/SSIM sobre conjuntos publicos) en la informacion disponible. El unico dato numerico proporcionado es la fidelidad de la conversion Core ML (fp16) frente a PyTorch (fp32) medida en PSNR a traves del pipeline por mosaicos de la aplicacion:

| Modelo | Tarea | T | Escala | PSNR Core ML vs PyTorch |
|---|---|---|---|---|
| DeblurPro (NAFNet) | motion deblur | 384 | 1 | 64,6 dB |
| ShadowRemove (DocShadow-SD7K) | document shadow removal | 1024 | 1 | 66,9 dB |
| MagicDoc (DocRes) | document appearance enhancement | 512 | 1 | 73,6 dB |
| HDUpscale (Real-ESRGAN) | 4x super-resolution | 256 | 4 | 58,5 dB |

Estos valores miden la equivalencia numerica de la conversion, no la calidad absoluta de la restauracion frente a las imagenes originales.

## Requisitos de hardware

- Inferencia en dispositivo Apple con iOS 17 o superior (ML Program Core ML en fp16); no se especifican modelos de iPhone o iPad concretos.
- VRAM unificada estimada: no disponible; el repositorio completo ocupa 0,1 GB y cada modelo se descarga bajo demanda, por lo que el peso en disco de cada archivo es reducido.
- GPU recomendadas: no aplica en el sentido de GPU de escritorio; el destino es el Neural Engine y la GPU integrada de los SoC Apple. Para ejecutar los pesos upstream en PyTorch se requiere una GPU convencional, pero no se proporcionan requisitos concretos.
- Cabe en hardware consumer: si, en dispositivos Apple compatibles con iOS 17; no hay datos sobre ejecucion en GPU consumer x86.
- Opciones de despliegue: Core ML (unico formato distribuido en el repositorio); los pesos upstream pueden desplegarse con PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de imagen.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rustpdf-models (este repo) | Coleccion Core ML de restauracion de documentos | no disponible | Mosaicos T = 256 a 1024 px | Mixta permisiva (MIT + BSD-3-Clause) | Hugging Face y GitHub release `models-v1` |
| NAFNet (upstream) | Red de restauracion de imagen | width32 (no disponible en detalle) | Imagen completa en PyTorch | MIT | GitHub megvii-research/NAFNet |
| DocRes (upstream) | Modelo generalista de restauracion de documentos | no disponible | Imagen completa en PyTorch | MIT | GitHub ZZZHANG-jx/DocRes |
| Real-ESRGAN (upstream) | Superresolucion ciega | no disponible | Imagen completa en PyTorch | BSD-3-Clause | GitHub xinntao/Real-ESRGAN |

La diferencia principal frente a los proyectos upstream es el formato: este repositorio ofrece conversiones Core ML fp16 listas para iOS, con un contrato de entrada/salida comun y procesamiento por mosaicos, mientras que los upstream se distribuyen como pesos PyTorch para ejecucion en servidor o escritorio.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni capacidades multilingues; cualquier expectativa en ese sentido es erronea.
- La licencia es mixta y hereda las condiciones de cada proyecto upstream (MIT para NAFNet, DocShadow-SD7K y DocRes/Restormer; BSD-3-Clause para Real-ESRGAN); es necesario revisar los textos completos en `LICENSES/` antes de uso comercial.
- Los modelos estan pensados para imagenes de documentos; su comportamiento en otros dominios (fotografia natural, video, imagenes medicas) no esta documentado.
- El procesamiento por mosaicos con solapamientos difuminados puede introducir artefactos en los bordes de cada mosaico; la conversion de DocRes usa una estimacion de fondo a media resolucion con pseudo-mediana separable para que mosaicos vecinos coincidan, pero no hay evaluacion publicada de artefactos.
- La cuantizacion fp16 puede degradar ligeramente la salida frente a fp32; la fidelidad medida es alta (PSNR de 58,5 a 73,6 dB), pero no se han publicado metricas de calidad absoluta (PSNR/SSIM frente a imagenes de referencia).
- Dependencia de plataforma: los archivos `.mlpackage.aar` solo son ejecutables en el ecosistema Apple con iOS 17 o superior; para otras plataformas hay que usar los pesos upstream en PyTorch.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado resultados de benchmarks en la informacion disponible; la madurez y el soporte comunitario son limitados.
- No se dispone de informacion sobre sesgos, ya que no aplica a modelos de restauracion de imagen, ni sobre limites de idioma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/taipham1803/rustpdf-models
- Licencias del repositorio: https://huggingface.co/taipham1803/rustpdf-models/tree/main/LICENSES
- Mirror en GitHub release `models-v1`: https://github.com/taipham1803/rustpdf-releases/releases/tag/models-v1
- NAFNet (upstream): https://github.com/megvii-research/NAFNet
- DocShadow-SD7K (upstream): https://github.com/CXH-Research/DocShadow-SD7K
- DocRes (upstream): https://github.com/ZZZHANG-jx/DocRes
- Real-ESRGAN (upstream): https://github.com/xinntao/Real-ESRGAN
- Paper NAFNet, "Simple Baselines for Image Restoration" (ECCV 2022)
- Paper DocShadow-SD7K, "High-Resolution Document Shadow Removal via a Large-Scale Real-World Dataset and a Frequency-Aware Shadow Erasing Net" (ICCV 2023)
- Paper DocRes, "DocRes: A Generalist Model Toward Unifying Document Image Restoration Tasks" (CVPR 2024)
- Paper Real-ESRGAN, "Real-ESRGAN: Training Real-World Blind Super-Resolution with Pure Synthetic Data" (ICCVW 2021)
