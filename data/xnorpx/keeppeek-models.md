# xnorpx/keeppeek-models

## Resumen

`xnorpx/keeppeek-models` es un repositorio de artefactos de deteccion de objetos COCO-80 preconvertidos para inferencia en dispositivo (on-device), mantenido por el usuario xnorpx. No es un modelo unico, sino una coleccion de diez detectores convertidos desde checkpoints upstream de licencia permisiva (Apache-2.0 y BSD-3-Clause) a tres formatos de despliegue: Core ML (`.mlmodelc.tar.gz`) para Apple, LiteRT (`.tflite`) para Android y ONNX opset-18 (`.onnx`) para Windows.

El repositorio resuelve un problema de ingenieria de despliegue: evitar que cada cliente tenga que convertir y empaquetar modelos de vision por computador para cada plataforma. Los clientes verifican digests SHA-256 contra `manifest.json` antes de instalar. El tamano del repo es de 1,3 GB y la libreria asociada es `keeppeek`.

La relevancia actual radica en que agrupa detectores de arquitecturas muy distintas (SSDLite, NanoDet-Plus, RTMDet, YOLOX, RT-DETRv4, D-FINE y RF-DETR) bajo una interfaz comun y con requisitos de RAM declarados por modelo, lo que facilita elegir el compromiso entre precision y huella de memoria en dispositivos moviles y de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion de detectores: SSDLite MobileNetV3-Large, NanoDet-Plus, RTMDet (Tiny/S), YOLOX (Tiny/S), RT-DETRv4-S, D-FINE-S, RF-DETR (Nano/Small) |
| Parametros totales | No disponible (el repositorio publica tamanos de artefacto, no recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (se publican artefactos ya convertidos; no se detalla el esquema de cuantizacion) |
| Idiomas soportados | No disponible (modelos de vision; etiquetas COCO-80 en ingles) |
| Licencia | Apache-2.0 para el repositorio; los modelos upstream incluyen BSD-3-Clause (SSDLite) y Apache-2.0 (resto) |
| Formato de pesos | Core ML `.mlmodelc.tar.gz`, LiteRT `.tflite`, ONNX opset-18 `.onnx` |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: convierte checkpoints upstream ya entrenados sobre COCO-80. Las arquitecturas cubiertas abarcan detectores de una etapa basados en CNN (SSDLite sobre MobileNetV3-Large, NanoDet-Plus, RTMDet, YOLOX), detectores basados en transformer (RT-DETRv4-S, D-FINE-S) y detectores tipo DETR con backbone hibrido (RF-DETR Nano y Small).

Los tamanos de entrada varian segun el modelo: 320 px para SSDLite y NanoDet-Plus, 384 px para RF-DETR-Nano, 512 px para RF-DETR-Small y 640 px para el resto. Los artefactos LiteRT usan entrada nativa NHWC y los ONNX se exportan en opset 18. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset mas alla de COCO-80, ni si hubo tecnicas de ajuste fino adicionales.

## Capacidades

- Deteccion de objetos en las 80 clases de COCO.
- Inferencia local en dispositivo en Apple (macOS/iOS), Android y Windows mediante formatos nativos.
- Verificacion de integridad por SHA-256 contra `manifest.json` antes de instalar.
- Modelo por defecto embebido en la app cliente (`ssdlite-mobilenetv3-large-320`) para funcionar sin descarga previa en dispositivos de 2 GB o mas de RAM.
- Seleccion de modelo por presupuesto de memoria: requisitos declarados desde 2 GB hasta 8 GB de RAM.
- No se documentan capacidades de segmentacion, clasificacion, tool calling, agentes ni procesamiento de lenguaje.

## Casos de uso

- Deteccion en tiempo real en apps iOS: usar `rtmdet-tiny-640` o `yolox-tiny-640` en formato Core ML para identificar objetos en el flujo de camara con un presupuesto de 4 GB de RAM.
- Vision en Android de gama media: emplear `ssdlite-mobilenetv3-large-320` (13,4 MB en `.tflite`) o `nanodet-plus-m-320` (4,9 MB) para deteccion continua con bajo consumo de memoria en dispositivos de 2-4 GB.
- Aplicacion de escritorio en Windows: integrar los `.onnx` opset-18 con ONNX Runtime para analisis de imagenes locales sin depender de servicios en la nube.
- Pipeline de moderacion de contenido: combinar `rf-detr-small-512` (mayor resolucion, 110,9 MB en LiteRT) para detectar objetos sensibles en imagenes subidas por usuarios.
- Analisis de inventario o retail: usar `rtdetrv4-s-coco` o `dfine-s-640` en dispositivos con 4-6 GB para conteo de productos en estanterias a 640 px.
- Prototipado rapido multiplataforma: el mismo modelo ID se despliega en las tres plataformas con artefactos preconvertidos, reduciendo el trabajo de conversion y empaquetado en CI/CD.
- Aplicaciones de accesibilidad: deteccion de obstaculos o lectura de escena en dispositivos moviles con el modelo embebido por defecto, sin descarga inicial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara tamanos de artefacto y requisitos minimos de RAM por modelo, no metricas de precision (mAP) ni latencia.

## Requisitos de hardware

- RAM minima declarada por modelo: 2 GB (`ssdlite-mobilenetv3-large-320`), 4 GB (`nanodet-plus-m-320`, `rtmdet-tiny-640`, `yolox-tiny-640`, `rtdetrv4-s-coco`), 6 GB (`rtmdet-s-640`, `yolox-s-640`, `dfine-s-640`, `rf-detr-nano-384`) y 8 GB (`rf-detr-small-512`).
- Tamanos de artefacto: desde 2,1 MB (NanoDet-Plus en Core ML) hasta 115,0 MB (RF-DETR-Small en ONNX).
- GPU recomendadas: no disponible; los formatos estan orientados a inferencia en dispositivo (CPU, GPU integrada o NPU segun plataforma).
- Compatibilidad con GPU de consumo: no se especifica; los modelos estan pensados para moviles y equipos de escritorio, no para aceleradores de datacenter.
- Opciones de despliegue: Core ML en Apple, LiteRT en Android, ONNX Runtime en Windows; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Entrada | Tamano (ONNX) | RAM minima | Licencia | Plataformas |
|---|---|---|---|---|---|
| `ssdlite-mobilenetv3-large-320` | 320 px | 13,7 MB | 2 GB | BSD-3-Clause | Core ML, LiteRT, ONNX |
| `nanodet-plus-m-320` | 320 px | 5,2 MB | 4 GB | Apache-2.0 | Core ML, LiteRT, ONNX |
| `rtmdet-tiny-640` | 640 px | 19,3 MB | 4 GB | Apache-2.0 | Core ML, LiteRT, ONNX |
| `yolox-tiny-640` | 640 px | 19,9 MB | 4 GB | Apache-2.0 | Core ML, LiteRT, ONNX |
| `rf-detr-small-512` | 512 px | 115,0 MB | 8 GB | Apache-2.0 | Core ML, LiteRT, ONNX |

La comparativa interna muestra el compromiso entre resolucion de entrada, tamano de artefacto y RAM: NanoDet-Plus es el mas ligero (5,2 MB) pero requiere 4 GB, mientras que SSDLite es el unico que funciona con 2 GB. Los detectores basados en transformer (RT-DETRv4-S, D-FINE-S, RF-DETR) ocupan entre 41 y 115 MB y exigen 4-8 GB. No se dispone de datos de precision para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- No se publican metricas de precision (mAP) ni latencia, por lo que la eleccion entre modelos debe basarse en pruebas propias.
- Las clases se limitan a las 80 categorias de COCO; no cubre clases personalizadas ni dominios especializados.
- Algunos modelos no tienen artefacto LiteRT: `rtdetrv4-s-coco` y `dfine-s-640` solo ofrecen Core ML y ONNX.
- La licencia del repositorio es Apache-2.0, pero cada modelo upstream conserva su licencia (SSDLite es BSD-3-Clause); es necesario revisar `licenses/` para cumplir la atribucion en uso comercial.
- El esquema de cuantizacion no esta documentado, lo que impide anticipar perdidas de precision respecto a los checkpoints originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia publica de validacion por terceros.
- No se documentan sesgos especificos ni riesgos de alucinacion (no aplica a modelos de vision), pero los sesgos de COCO-80 en cuanto a desbalance de clases y contextos de entrenamiento son conocidos en los modelos upstream.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xnorpx/keeppeek-models
- Manifest de integridad: https://huggingface.co/xnorpx/keeppeek-models/blob/main/manifest.json
- Upstream SSDLite320 MobileNetV3-Large: https://github.com/pytorch/vision
- Upstream RTMDet: https://github.com/open-mmlab/mmdetection
- Upstream NanoDet-Plus: https://github.com/RangiLyu/nanodet
- Upstream YOLOX: https://github.com/Megvii-BaseDetection/YOLOX
- Upstream RT-DETRv4: https://github.com/RT-DETRs/RT-DETRv4
- Upstream D-FINE: https://github.com/Peterande/D-FINE
- Upstream RF-DETR: https://github.com/roboflow/rf-detr
