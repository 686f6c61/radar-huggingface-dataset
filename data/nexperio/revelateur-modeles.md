# Nexperio/revelateur-modeles

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un paquete de tres modelos de vision por computador convertidos a Core ML y cuantizados a enteros de 8 bits, distribuidos por Nexperio para su uso dentro de la aplicacion macOS Révélateur. Los tres modelos cubren tareas distintas: segmentacion de cielo (skyseg, basado en U²-Net), segmentacion multiclase de retratos (MediaPipe Selfie Multiclass de Google) y estimacion de profundidad monocular (Depth Anything V2 Small de Apple). El repositorio actua como agregador de pesos ya existentes, no como un modelo entrenado por el autor.

La relevancia practica esta en el empaquetado: pesos en formato `.mlpackage` con cuantizacion simetrica de 8 bits mediante coremltools 8.1, lo que reduce el tamano en disco aproximadamente a la mitad respecto a los originales (por ejemplo, skyseg pasa de 88 MB a 44 MB y Depth Anything V2 Small de 48 MB a 24 MB). El pipeline declarado en Hugging Face es `depth-estimation`, aunque el repositorio incluye tambien segmentacion.

No hay informacion sobre arquitectura de lenguaje, parametros de un LLM, contexto ni idiomas: se trata exclusivamente de redes convolucionales/transformer de vision para inferencia en el ecosistema Apple (macOS 15 / iOS 18 como minimo para la parte de segmentacion de cielo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres modelos independientes: U²-Net (skyseg), MediaPipe Selfie Multiclass (CNN de segmentacion), Depth Anything V2 Small (transformer de profundidad) |
| Parametros totales | no disponible (no se publican recuentos; solo tamanos de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, sin contexto textual) |
| Tipos de cuantizacion | Enteros de 8 bits simetricos (`linear_quantize_weights`, coremltools 8.1) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT y Apache-2.0 combinadas (skyseg: MIT; Selfie Multiclass: Apache-2.0; Depth Anything V2 Small: Apache-2.0) |
| Formato de pesos | Core ML `.mlpackage` (Manifest.json, model.mlmodel y weight.bin) |

Detalle por submodelo:

| Submodelo | Entrada | Salida | Tamano original | Tamano 8 bits |
|---|---|---|---|---|
| SkySegmentation | `image` 1×3×320×320 (normalizacion ImageNet) | `score` 1×1×320×320 | 88 MB | 44 MB |
| SelfieMulticlass | `image` 1×256×256×3 | `segmentation` 1×256×256×6 | 16 MB | 4,4 MB |
| DepthAnythingV2Small | `image` 518×392 | `depth` | 48 MB | 24 MB |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: agrega tres artefactos preexistentes y los convierte a Core ML. SkySegmentation deriva de skyseg (U²-Net), una red con estructura de U con bloques de atencion para segmentacion binaria de cielo; la conversion a Core ML procede de `melmass/skyseg-coreml` (revision 0072739). SelfieMulticlass es el modelo TFLite oficial de Google MediaPipe Selfie Multiclass a 256×256 (SHA-256 `c6748b12…e0e0`), convertido a Core ML, con salida de 6 canales. DepthAnythingV2Small es la variante Small de Depth Anything V2 de Apple, tomada de `apple/coreml-depth-anything-v2-small` (revision cfef6f6, DepthAnythingV2SmallF16).

La innovacion tecnica del paquete es la cuantizacion: se aplica `linear_quantize_weights` simetrica a 8 bits con coremltools 8.1, lo que reduce el peso en disco a la mitad manteniendo el grafo Core ML. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO, ya que son modelos de vision heredados de sus autores originales. El repositorio incluye sumas SHA-256 de cada archivo para verificacion de integridad.

## Capacidades

- Segmentacion de cielo: genera una mascara `score` 1×1×320×320 a partir de una imagen RGB 320×320 normalizada con estadisticas ImageNet.
- Segmentacion multiclase de retratos: produce una salida `segmentation` 1×256×256×6 (seis clases, tipicamente fondo, pelo, cuerpo, cara, ropa y accesorios segun el esquema MediaPipe).
- Estimacion de profundidad monocular: genera un mapa `depth` a partir de una entrada 518×392.
- Inferencia en dispositivo (on-device) en macOS 15 / iOS 18 como minimo para el submodelo de cielo.
- Ejecucion via Core ML, sin dependencia de frameworks de servidor ni de GPU dedicada.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No incluye modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Edicion fotografica con reemplazo de cielo: usar SkySegmentation para obtener la mascara del cielo y sustituirlo por otro en una app macOS, aprovechando la entrada 320×320 y la salida binaria para composicion rapida.
- Retoque de retratos con mascaras por region: SelfieMulticlass permite aislar pelo, cara, cuerpo y ropa para aplicar ajustes selectivos (suavizado de piel, cambio de fondo) en 256×256.
- Efecto bokeh o desenfoque de fondo: DepthAnythingV2Small genera un mapa de profundidad 518×392 que permite desenfocar selectivamente segun distancia estimada.
- Reconstruccion 3D ligera o realidad aumentada: el mapa de profundidad sirve para colocar objetos virtuales con oclusion aproximada en apps iOS/macOS.
- Procesamiento por lotes en dispositivo: al ser Core ML y estar cuantizados a 8 bits, se pueden ejecutar en segundo plano en Mac sin GPU dedicada para preprocesar bibliotecas de fotos.
- Previsualizacion en apps de edicion: integrar los tres modelos en un pipeline de previsualizacion en tiempo real (mascara de cielo, retrato y profundidad) antes de exportar a alta resolucion.
- Automatizacion de catalogos de imagen: clasificar y etiquetar fotos por presencia de cielo, retrato o profundidad estimada en un flujo local sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en dispositivo Apple: requiere macOS 15 / iOS 18 como minimo para el submodelo de cielo; el resto depende de la compatibilidad Core ML del sistema.
- VRAM estimada: no aplica en el sentido tradicional; los pesos ocupan 44 MB, 4,4 MB y 24 MB respectivamente, por lo que caben holgadamente en memoria unificada de cualquier Mac o dispositivo iOS reciente.
- GPU recomendadas: no se especifican; Core ML puede ejecutar en CPU, GPU o Neural Engine segun la configuracion del dispositivo.
- Cabe en cualquier GPU consumer y en dispositivos Apple Silicon; no requiere A100, H100 ni RTX 4090.
- Opciones de despliegue: Core ML (`.mlpackage`), integracion nativa en apps macOS/iOS; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision Core ML).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (skyseg + Selfie Multiclass + Depth Anything V2 Small, 8 bits) | Segmentacion de cielo, retrato y profundidad | no disponible | 320×320 / 256×256 / 518×392 | MIT + Apache-2.0 | Core ML, macOS/iOS |
| skyseg original (xiongzhu666) | Segmentacion de cielo | no disponible | no disponible | MIT | GitHub |
| MediaPipe Selfie Multiclass (Google) | Segmentacion de retrato | no disponible | 256×256 | Apache-2.0 | TFLite |
| Depth Anything V2 Small (Apple) | Profundidad monocular | no disponible | 518×392 | Apache-2.0 | Core ML / otros |

Las variantes Base, Large y Giant de Depth Anything V2 estan bajo CC BY-NC y no se incluyen en este paquete, por lo que no son alternativas directamente comparables en terminos de licencia para uso comercial.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- El repositorio es un agregador de pesos de terceros; la calidad y los sesgos dependen de los modelos originales (skyseg, MediaPipe y Depth Anything V2).
- La cuantizacion a 8 bits puede introducir perdida de precision en las mascaras y mapas de profundidad respecto a los pesos originales en flotante.
- La segmentacion de cielo esta limitada a entradas 320×320 y a la normalizacion ImageNet; no se documenta comportamiento en escenas nocturnas o con cielos complejos.
- SelfieMulticlass esta disenado para retratos a 256×256; su rendimiento en grupos o cuerpos completos no esta documentado.
- Depth Anything V2 Small ofrece menor calidad que las variantes Base, Large y Giant, que ademas tienen licencia CC BY-NC y no se incluyen.
- Licencia combinada MIT y Apache-2.0: el uso comercial es posible, pero debe respetarse la licencia de cada submodelo por separado; verificar los textos originales enlazados.
- No se documentan sesgos demograficos ni de otro tipo; deben evaluarse en el modelo original de cada componente.
- Requiere macOS 15 / iOS 18 como minimo para el submodelo de cielo; la compatibilidad del resto no se detalla.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validacion por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nexperio/revelateur-modeles
- skyseg original (GitHub): https://github.com/xiongzhu666/Sky-Segmentation-and-Post-processing
- Licencia skyseg: https://github.com/xiongzhu666/Sky-Segmentation-and-Post-processing/blob/main/LICENSE
- Conversion Core ML de skyseg: https://huggingface.co/melmass/skyseg-coreml
- MediaPipe Selfie Multiclass (licencia Apache-2.0): https://www.apache.org/licenses/LICENSE-2.0
- Depth Anything V2 Small (Apple, Core ML): https://huggingface.co/apple/coreml-depth-anything-v2-small
