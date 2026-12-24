# ptaru/vidcore-models

## Resumen

VidCore optional models es un repositorio de paquetes de modelos auxiliares distribuidos por el proyecto VidCore, alojado bajo el identificador `ptaru/vidcore-models`. No se trata de un unico modelo de lenguaje, sino de un conjunto de pesos convertidos a formatos nativos de Apple (CoreML `.mlmodelc`, `.mlpackage` y shaders Metal) que la aplicacion VidCore descarga bajo demanda desde su menu "Settings → Models". El repositorio ocupa 0,5 GB y fue creado el 8 de diciembre de 2026, con ultima actualizacion el 23 de diciembre de 2026.

Las tareas cubiertas son procesado de video y audio: reescalado (super-resolution) mediante CuNNy y FSRCNNX, colorizacion de video en blanco y negro con DDColor, y separacion de fuentes vocales para karaoke con VocalSplit. Cada paquete se empaqueta como Apple Archive (`.aar` con compresion LZFSE o LZMA) y se valida contra un SHA-256 incluido en `manifest.json` antes de instalarse.

Su relevancia es practica: ofrece una via reproducible de llevar pesos de investigacion open source (upscalers, modelos de colorizacion, separacion de audio) a inferencia acelerada en hardware Apple (Metal/CoreML) sin que la aplicacion principal tenga que embarcar todos los pesos. La licencia es mixta: cada pack conserva la licencia de su proyecto upstream (LGPL-3.0, GPL-3.0, Apache-2.0, MIT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (coleccion de modelos: redes neuronales de super-resolution, colorizacion y separacion de fuentes; shaders Metal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos convertidos a CoreML `.mlmodelc` / `.mlpackage` y shader Metal) |
| Idiomas soportados | no disponible |
| Licencia | mixta por paquete: LGPL-3.0 (CuNNy), GPL-3.0 (FSRCNNX), Apache-2.0 (DDColor), MIT (VocalSplit) |
| Formato de pesos | CoreML (`.mlmodelc`, `.mlpackage`), shader Metal, empaquetado en Apple Archive `.aar` |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro paquetes con origen y tecnologia distintos. `CuNNy.aar` incluye los upscalers CuNNy en variantes DS, NVL y SOFT compilados como `.mlmodelc` para CoreML, derivados del proyecto `funnyplanter/CuNNy` (licencia LGPL-3.0). `FSRCNNX.aar` contiene el shader Metal de FSRCNNX 8-0-4-1, derivado de `igv/FSRCNN-TensorFlow` (GPL-3.0), orientado a reescalado en GPU mediante shaders. `DDColor.aar` incorpora un modelo CoreML temporal de colorizacion "DDColor Artistic" junto con un shader de refinado de croma, derivado de `piddnad/DDColor` (Apache-2.0). `VocalSplit.aar` contiene un modelo `.mlpackage` y un manifiesto `.stems.json` para separacion de voz en modo karaoke, basado en investigacion de Roman Solovyev et al. (MIT).

Los modelos no se entrenan en este repositorio: son conversiones de pesos upstream a CoreML/Metal. La model card indica que los scripts de conversion (`Scripts/Rendering/convert-cunny-coreml.py` y `convert-ddcolor-coreml.py`) permiten reproducir los modelos CoreML a partir de las fuentes originales. No se documentan detalles de datasets de entrenamiento, numero de tokens, ni tecnicas de RLHF/DPO, ya que no son modelos de lenguaje y la informacion proporcionada no incluye esos datos.

## Capacidades

- Super-resolution / reescalado de video mediante CuNNy (variantes DS, NVL, SOFT) en CoreML y FSRCNNX 8-0-4-1 como shader Metal.
- Colorizacion de video en blanco y negro con DDColor Artistic, incluyendo un shader de refinado de croma para coherencia temporal.
- Separacion de fuentes vocales (voz vs. instrumental) para funcionalidad de karaoke mediante VocalSplit.
- Empaquetado en Apple Archive `.aar` (LZFSE o LZMA) con verificacion de integridad SHA-256 contra `manifest.json`.
- Descarga bajo demanda desde la interfaz de VidCore (Settings → Models), evitando embeber todos los pesos en la aplicacion.
- Ejecucion acelerada en hardware Apple mediante CoreML y Metal.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Reescalado de video en edicion domestica: aplicar CuNNy o FSRCNNX a material de baja resolucion (por ejemplo, 480p a 1080p/4K) en un Mac con GPU Metal, aprovechando la aceleracion nativa de CoreML.
- Restauracion de archivo en blanco y negro: colorizar peliculas o grabaciones antiguas con DDColor Artistic, usando el shader de refinado de croma para reducir parpadeo temporal entre fotogramas.
- Karaoke y separacion de pistas: aislar la voz principal de una mezcla musical con VocalSplit para generar pistas instrumentales o vocales en un flujo de edicion de audio.
- Pipeline de postproduccion automatizado: integrar los paquetes en scripts de VidCore para procesar lotes de clips (upscale + colorizacion) sin salir del entorno Apple.
- Prototipado de shaders de reescalado: usar FSRCNNX 8-0-4-1 como referencia Metal para comparar calidad y coste computacional frente a los upscalers CoreML.
- Distribucion controlada de modelos: el mecanismo de descarga bajo demanda con verificacion SHA-256 permite a VidCore ofrecer modelos opcionales sin aumentar el tamano base de la aplicacion.
- Reproducibilidad de conversion: emplear los scripts `convert-cunny-coreml.py` y `convert-ddcolor-coreml.py` para regenerar los modelos CoreML desde los pesos upstream y auditar el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el repo completo ocupa 0,5 GB, lo que da una cota superior del espacio en disco necesario para todos los paquetes.
- GPU recomendadas: hardware Apple con soporte Metal y CoreML (Mac con chip Apple Silicon o GPU AMD/Intel compatible con Metal); no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: los modelos estan disenados para ejecutarse en hardware Apple; no se documenta soporte para GPUs NVIDIA/AMD en Linux o Windows.
- Opciones de despliegue: aplicacion VidCore con descarga de paquetes `.aar` desde Settings → Models; ejecucion via CoreML (`.mlmodelc`, `.mlpackage`) y shaders Metal. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / proyecto | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| VidCore optional models (este repo) | Paquetes de upscaling, colorizacion y separacion vocal para Apple | CoreML, Metal, `.aar` | Mixta (LGPL-3.0, GPL-3.0, Apache-2.0, MIT) | Hugging Face `ptaru/vidcore-models` |
| funnyplanter/CuNNy | Upscalers de video (upstream) | Pesos originales | LGPL-3.0 | GitHub |
| igv/FSRCNN-TensorFlow | Upscaler FSRCNN (upstream) | TensorFlow | GPL-3.0 | GitHub |
| piddnad/DDColor | Colorizacion de imagenes/video (upstream) | Pesos originales | Apache-2.0 | GitHub |

La comparativa se limita a los proyectos upstream citados en la model card; no se dispone de datos de rendimiento ni de otros paquetes equivalentes para Apple en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia mixta: cada paquete hereda la licencia de su upstream. CuNNy es LGPL-3.0, FSRCNNX es GPL-3.0 (copyleft fuerte, relevante si se redistribuye o integra en producto propietario), DDColor es Apache-2.0 y VocalSplit es MIT. Es necesario revisar cada licencia antes de uso comercial.
- Los modelos estan orientados exclusivamente a hardware Apple (CoreML/Metal); no hay soporte documentado para otras plataformas.
- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento, codigo, tool calling ni capacidades multilingues.
- No se publican benchmarks, metricas de calidad (PSNR/SSIM, FID) ni requisitos de VRAM, por lo que la evaluacion de rendimiento requiere pruebas propias.
- La colorizacion con DDColor puede introducir artefactos o decisiones cromaticas subjetivas; el shader de refinado reduce pero no elimina la incoherencia temporal.
- La separacion vocal con VocalSplit puede dejar residuos de voz en el instrumental o de instrumentos en la pista vocal, especialmente en mezclas densas.
- Al ser modelos convertidos, pueden existir diferencias numericas respecto a los pesos upstream originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado recientemente (diciembre de 2026): madurez y soporte de la comunidad no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/ptaru/vidcore-models
- Upstream CuNNy: https://github.com/funnyplanter/CuNNy
- Upstream FSRCNN-TensorFlow: https://github.com/igv/FSRCNN-TensorFlow
- Upstream DDColor: https://github.com/piddnad/DDColor
- VocalSplit: basado en investigacion de Roman Solovyev et al. (sin URL concreta en la informacion proporcionada)
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada
