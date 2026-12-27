# taipham1803/passpose-models

## Resumen

`taipham1803/passpose-models` es un repositorio de pesos en formato Core ML que agrupa cuatro modelos de vision por computador convertidos a fp16 para su ejecucion en dispositivo en iOS 17 o posterior. Los modelos no son de entrenamiento propio: son conversiones de proyectos abiertos (MODNet para matting de retrato, el segmentador multiclase de MediaPipe para partes de la cara y el cuerpo, ormbg para eliminacion de fondo con cabello fino y Real-ESRGAN x4v3 para superresolucion) que alimentan la aplicacion Passpose.

El problema que resuelve es el de disponer de un pipeline de recorte, segmentacion y reescalado de imagenes completamente offline en dispositivos Apple, sin subir fotos a servidores externos. Cada modelo cubre una etapa: `PortraitCut.mlpackage` genera una mascara alfa 512×512, `FaceParts.mlpackage` segmenta seis clases (fondo, pelo, piel del cuerpo, piel de la cara, ropa y objetos puestos) a 256×256, `FineHair.mlpackage` produce una alfa de alta resolucion 1024×1024 y `Sharpen.mlpackage` reescala de 256×256 a 1024×1024.

Su relevancia es acotada pero practica: es un ejemplo de distribucion de modelos de segmentacion empaquetados como `.mlpackage` con licencias mixtas Apache-2.0 y BSD-3-Clause, orientados a inferencia local en movil. El tamano del repositorio es de aproximadamente 0,1 GB y no incluye metadatos de idioma ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma agregada; el repo agrupa cuatro modelos distintos: MODNet (matting de retrato), segmentador multiclase de MediaPipe (Selfie Multiclass), ormbg (eliminacion de fondo) y Real-ESRGAN x4v3 (superresolucion) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de vision, entrada de imagen fija) |
| Tipos de cuantizacion | fp16 (conversion a media precision) y distribucion en `.mlpackage` de Core ML |
| Idiomas soportados | No disponible |
| Licencia | Mixta: `other`, con nombre `mixed-apache-2.0-bsd-3` (Apache-2.0 para PortraitCut, FaceParts y FineHair; BSD-3-Clause para Sharpen) |
| Formato de pesos | Core ML `.mlpackage` (fp16) |

Tabla de ficheros del repositorio:

| Fichero | Modelo de origen | Licencia | Entrada | Salida |
|---|---|---|---|---|
| `PortraitCut.mlpackage` | MODNet (matting fotografico de retrato) | Apache-2.0 | RGB 512×512 | alfa, 512×512 |
| `FaceParts.mlpackage` | Selfie Multiclass segmentation (MediaPipe) | Apache-2.0 | RGB 256×256 | fondo, pelo, piel del cuerpo, piel de la cara, ropa, objetos puestos |
| `FineHair.mlpackage` | ormbg (eliminacion de fondo abierta) | Apache-2.0 | RGB 1024×1024 | alfa, 1024×1024 |
| `Sharpen.mlpackage` | Real-ESRGAN general x4v3 | BSD-3-Clause | RGB 256×256 | RGB 1024×1024, rango 0 a 1 |

## Arquitectura y entrenamiento

El repositorio no contiene modelos entrenados por el autor: son conversion a Core ML en media precision de pesos preexistentes. Por tanto, la arquitectura es la de cada modelo de origen: MODNet para matting de retrato, el segmentador multiclase de MediaPipe para clases de partes del cuerpo y la cara, ormbg para eliminacion de fondo orientada a cabello fino y Real-ESRGAN x4v3 para superresolucion x4. No se especifica en la model card si las conversiones incluyen modificaciones estructurales mas alla del cambio a fp16.

Tampoco se documentan datos de entrenamiento, numero de tokens o imagenes, composicion del dataset, tecnicas de RLHF o DPO ni innovaciones propias. La unica modificacion declarada es el escalado de color integrado en cada modelo, de modo que la entrada es una imagen RGB estandar, y la conversion a media precision sin cambios en los pesos. Los requisitos de runtime son Core ML en iOS 17 o posterior.

## Capacidades

- Matting de retrato sobre imagenes RGB 512×512, con salida de canal alfa a la misma resolucion (`PortraitCut`).
- Segmentacion multiclase de selfies en seis clases: fondo, pelo, piel del cuerpo, piel de la cara, ropa y objetos puestos (`FaceParts`).
- Eliminacion de fondo con enfasis en cabello fino sobre imagenes RGB de 1024×1024, con salida alfa 1024×1024 (`FineHair`).
- Superresolucion x4 de 256×256 a 1024×1024 con salida RGB normalizada entre 0 y 1 (`Sharpen`).
- Inferencia completamente en dispositivo, sin dependencia de red, distribuida mediante descarga desde la aplicacion Passpose.
- No se documentan capacidades de generacion de texto, tool calling, agentes, razonamiento multi-paso, audio ni idiomas.

## Casos de uso

- Eliminacion de fondo en una app de edicion de fotos: `FineHair.mlpackage` genera una alfa de 1024×1024 pensada para conservar hebras de cabello, lo que permite componer un retrato sobre otro fondo sin halo visible y sin salida a internet.
- Retoque de retratos con mascara alfa rapida: `PortraitCut.mlpackage` produce una alfa 512×512 sobre RGB 512×512, suficiente para vistas previas o composiciones de baja resolucion con coste de computo reducido.
- Segmentacion por partes para retoque selectivo: `FaceParts.mlpackage` separa pelo, piel de la cara, piel del cuerpo, ropa, objetos puestos y fondo a 256×256, lo que permite aplicar correcciones de color o textura solo a la region deseada.
- Mejora de resolucion de miniaturas o recortes: `Sharpen.mlpackage` reescala de 256×256 a 1024×1024, util para ampliar un avatar antes de composiciones o impresiones pequenas.
- Pipeline combinado en la app Passpose: encadenar segmentacion de partes, matting fino y reescalado para generar un recorte de alta calidad manteniendo todo el procesamiento en el dispositivo iOS, lo que evita enviar datos biometricos a la nube.
- Pruebas de integracion Core ML en proyectos iOS: los cuatro `.mlpackage` sirven como referencia de conversion a fp16 con escalado de color incluido y requisito de iOS 17, reutilizables como plantillas para empaquetar modelos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio ronda los 0,1 GB, por lo que los cuatro modelos en fp16 ocupan un espacio en disco muy reducido, pero no se desglosa por fichero.
- GPU recomendadas: no disponible. El destino declarado son dispositivos Apple con iOS 17 o posterior mediante Core ML; no se mencionan A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no aplica en el sentido habitual de CUDA; los modelos estan pensados para ejecutarse en el Neural Engine o la GPU integrada de dispositivos Apple.
- Opciones de despliegue: Core ML (`.mlpackage`) dentro de aplicaciones iOS 17 o posteriores. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefactos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `PortraitCut.mlpackage` | Matting de retrato | RGB 512×512 / alfa 512×512 | Core ML fp16 | Apache-2.0 | Incluido en el repo |
| `FineHair.mlpackage` | Eliminacion de fondo con cabello fino | RGB 1024×1024 / alfa 1024×1024 | Core ML fp16 | Apache-2.0 | Incluido en el repo |
| `FaceParts.mlpackage` | Segmentacion multiclase de selfie | RGB 256×256 / 6 clases | Core ML fp16 | Apache-2.0 | Incluido en el repo |
| `Sharpen.mlpackage` | Superresolucion x4 | RGB 256×256 / RGB 1024×1024 | Core ML fp16 | BSD-3-Clause | Incluido en el repo |

No se dispone de datos comparativos de parametros, contexto ni rendimiento frente a alternativas como MODNet en PyTorch, ormbg original o Real-ESRGAN en ONNX, ni de metricas como IoU, MAD o PSNR.

## Limitaciones y advertencias

- No hay metadatos de idiomas ni documentacion sobre sesgos; al tratarse de modelos de imagen, el riesgo se traslada a sesgos de segmentacion por tono de piel, iluminacion o tipo de cabello, que no se cuantifican en la model card.
- Al ser modelos discriminativos de segmentacion y superresolucion, no generan texto y no hay riesgo de alucinacion en el sentido linguistico, pero si de mascaras incorrectas o artefactos de reconstruccion en superresolucion.
- Resoluciones de entrada fijas y pequenas (256×256, 512×512 y 1024×1024): imagenes fuera de esas dimensiones requieren redimensionado previo, con perdida de detalle en objetos pequenos.
- Licencia mixta `mixed-apache-2.0-bsd-3`: el uso comercial exige cumplir simultaneamente las condiciones de Apache-2.0 (tres modelos) y BSD-3-Clause (Real-ESRGAN), incluida la retencion de avisos de copyright; debe consultarse `LICENSES.md` antes de redistribuir.
- Requisito de iOS 17 o posterior y dependencia de Core ML: no son directamente ejecutables en Linux, Windows ni Android sin reconvertir.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, mantenido por un autor individual: no hay garantia de soporte, versionado ni actualizaciones.
- No se especifican parametros ni latencias, por lo que la planificacion de recursos en produccion requiere medir en dispositivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/taipham1803/passpose-models
- Licencias del repositorio: https://huggingface.co/taipham1803/passpose-models/blob/main/LICENSES.md
- Aplicacion Passpose (releases): https://github.com/taipham1803/passpose-releases
- MODNet: https://github.com/ZHKKKe/MODNet
- MediaPipe Image Segmenter (Selfie Multiclass): https://ai.google.dev/edge/mediapipe/solutions/vision/image_segmenter
- ormbg: https://huggingface.co/schirrmacher/ormbg
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
