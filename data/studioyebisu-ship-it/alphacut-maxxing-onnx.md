# StudioYebisu-ship-it/AlphaCut-maxxing-ONNX

## Resumen

AlphaCut-maxxing-ONNX es un repositorio de exportaciones ONNX publicadas por StudioYebisu-ship-it que empaqueta modelos de eliminación de fondo y matting (recorte alfa de alta precisión) basados en la arquitectura BEN3 y en cabeceras de fusión propias denominadas OmniSAM. El repositorio incluye `ben3-1024.onnx` (431,6 MB, FP32, entrada `pixels [1,3,1024,1024]` y salida `alpha [1,1,1024,1024]`) y varias variantes OmniSAM v2 en opset 20 con pesos embebidos: `omnisam-1024.onnx`, `omnisam-fg-1024.onnx` (que además devuelve `fg_rgb`), `omnisam-video-512.onnx` con estado temporal ConvGRU (`h_prev`/`h_next`) y `omnisam-fusion-head.onnx` (18,6 MB, solo la cabecera de fusión).

El modelo resuelve el problema de generar máscaras alfa limpias para composición de imagen y vídeo, con resolución nativa de 1024x1024 (512x512 en la variante de vídeo temporal) y compatibilidad declarada con Apple Silicon/CoreML mediante nodos `Reshape` específicos tras `Gather`. Es relevante porque ofrece un pipeline de matting sin PyTorch (solo ONNX Runtime), con contratos de tensor estables y hashes SHA-256 publicados, lo que facilita su integración en ComfyUI, CLIs y APIs Python.

El repositorio ocupa 2,3 GB, tiene 0 descargas y 2 likes en el momento de la consulta, y su licencia es compuesta: MIT para el código y el empaquetado de BEN3, Apache-2.0 para los pesos de la cabecera de fusión OmniAlphaFusionHead v2 y la licencia de Meta DINOv3 para los pesos del codificador visual derivados de `facebook/dinov3-vitb16-pretrain-lvd1689m`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder visual tipo ViT (derivado de DINOv3 ViT-B/16) + cabecera de fusión OmniAlphaFusionHead v2 (BN-folded, variante `v2_bn_aspp`); variante de vídeo con ConvGRU temporal |
| Parametros totales | No disponible de forma explícita; el fichero `ben3-1024.onnx` pesa 431.653.403 bytes en FP32 (aproximadamente 108 M de parámetros si todos fueran FP32) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión); resolución de entrada 1024x1024 en BEN3/OmniSAM y 512x512 en la variante de vídeo |
| Tipos de cuantizacion | No disponible; las exportaciones son FP32 |
| Idiomas soportados | No disponible (modelo de imagen, sin componente de texto) |
| Licencia | Compuesta: MIT (código y empaquetado BEN3), Apache-2.0 (pesos OmniAlphaFusionHead v2), Meta DINOv3 License (codificador visual derivado de DINOv3) |
| Formato de pesos | ONNX (opset 20 en las variantes OmniSAM v2), pesos embebidos en el grafo; checkpoint original en safetensors (`ben3.safetensors`) |

## Arquitectura y entrenamiento

Las exportaciones combinan un codificador visual derivado de Meta DINOv3 ViT-B/16 (`facebook/dinov3-vitb16-pretrain-lvd1689m`) con una cabecera de fusión propia, OmniAlphaFusionHead v2 en su variante `v2_bn_aspp` con batch normalization plegada (BN-folded). El grafo de `ben3-1024.onnx` es de cabeza única (`selected-v2`) en FP32 y mapea `pixels [1,3,1024,1024]` a `alpha [1,1,1024,1024]`, con nodos `Reshape` por cabeza tras `Gather` para compatibilidad con CoreML en Apple Silicon. Las variantes OmniSAM v2 usan opset 20, incluyen pesos embebidos y metadatos `COREML_CACHE_KEY`, y mantienen el mismo contrato de entrada/salida que BEN3, de modo que `omnisam-1024.onnx` es un reemplazo directo de `ben3-1024.onnx`.

La variante de vídeo, `omnisam-video-512.onnx`, añade un estado recurrente ConvGRU (`h_prev`/`h_next`) para matting temporal a 512x512, mientras que `omnisam-fusion-head.onnx` aísla solo la cabecera de fusión con entradas `x_spatial`, `ben3_feat_half`, `ben3_path1` y `h_prev`, y salidas `alpha`, `fg_rgb` y `h_next`. No se han publicado en la información disponible datos sobre el número de tokens o imágenes de entrenamiento, la composición del dataset ni si se aplicó RLHF/DPO (no aplica en un modelo de segmentación). La innovación técnica destacable es el empaquetado ONNX autocontenido con hashes verificables y la compatibilidad CoreML declarada.

## Capacidades

- Eliminación de fondo y generación de máscara alfa a 1024x1024 con `ben3-1024.onnx` y `omnisam-1024.onnx`.
- Matting con separación de primer plano: `omnisam-fg-1024.onnx` devuelve además `fg_rgb [1,3,1024,1024]`, útil para composición directa.
- Matting temporal de vídeo a 512x512 mediante estado ConvGRU (`h_prev`/`h_next`) en `omnisam-video-512.onnx`.
- Uso modular de la cabecera de fusión (`omnisam-fusion-head.onnx`) para integrar características espaciales y de BEN3 en pipelines propios.
- Inferencia sin PyTorch mediante ONNX Runtime, con runner documentado en `app_sdk/README.md`.
- Compatibilidad con ComfyUI a través de los nodos personalizados de ComfyUI-OmniSAM y con CLI/API Python del mismo repositorio.
- Soporte declarado de CoreML en Apple Silicon gracias a los nodos `Reshape` por cabeza y a los metadatos `COREML_CACHE_KEY`.
- No se documentan capacidades de generación de texto, tool calling, agentes ni multilingüismo, al tratarse de un modelo de segmentación de imagen.

## Casos de uso

- Eliminación de fondo en producción de e-commerce: usar `omnisam-fg-1024.onnx` para obtener simultáneamente la máscara alfa y el primer plano RGB a 1024x1024, lo que permite generar fichas de producto con fondo transparente sin un segundo pase de composición.
- Rotoscopia y matting de vídeo: emplear `omnisam-video-512.onnx` con el estado ConvGRU (`h_prev`/`h_next`) para mantener coherencia temporal entre fotogramas en clips de 512x512, reduciendo el parpadeo típico del matting fotograma a fotograma.
- Integración en ComfyUI: cargar las exportaciones ONNX mediante los nodos de ComfyUI-OmniSAM para insertar el recorte alfa en flujos de composición y postprocesado ya existentes, sin dependencia de PyTorch.
- Pipelines de edición automática de imagen: usar `ben3-1024.onnx` como reemplazo directo por su contrato simple `pixels -> alpha`, integrándolo en servicios de recorte por lotes con ONNX Runtime.
- Aplicaciones en Apple Silicon: desplegar las variantes con `COREML_CACHE_KEY` y nodos compatibles con CoreML para inferencia local en macOS, aprovechando la aceleración de Neural Engine o GPU.
- Investigación en fusión de características: utilizar `omnisam-fusion-head.onnx` (18,6 MB) para experimentar con las entradas `x_spatial`, `ben3_feat_half`, `ben3_path1` y `h_prev` sin cargar el codificador completo.
- Verificación de integridad en despliegues: los SHA-256 publicados por fichero permiten validar artefactos en CI/CD antes de servirlos en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los ficheros ONNX pesan entre 18,6 MB (`omnisam-fusion-head.onnx`) y 462,8 MB (`omnisam-fg-1024.onnx`) en FP32; se estima un consumo de VRAM del orden de 1 a 2 GB para las variantes de 1024x1024, incluyendo activaciones a esa resolución (estimación propia, no publicada por el autor).
- GPU recomendadas: no disponible en la información proporcionada; al ser exportaciones ONNX Runtime, son compatibles con GPU NVIDIA vía CUDA/TensorRT y con Apple Silicon vía CoreML.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 2 GB o más de VRAM (GTX 1650, RTX 3060, RTX 4090), aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: ONNX Runtime (runner documentado en `app_sdk/README.md`), ComfyUI mediante ComfyUI-OmniSAM, CLI y API Python del repositorio, y CoreML en Apple Silicon.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlphaCut-maxxing-ONNX (BEN3 / OmniSAM v2) | No disponible (431,6 MB FP32 en `ben3-1024.onnx`) | 1024x1024; vídeo a 512x512 con ConvGRU | Sin benchmarks publicados | MIT + Apache-2.0 + Meta DINOv3 | Hugging Face, 0 descargas, 2 likes |
| BEN3-safetensors-ComfyUI (checkpoint origen) | No disponible | 1024x1024 | No disponible | MIT (según empaquetado BEN3) | Hugging Face, mismo autor |
| OmniSAM (solo cabecera de fusión) | No disponible (`omni_alpha_fusion_v1.safetensors`) | Depende del codificador externo | No disponible | Apache-2.0 | Hugging Face, mismo autor |
| OmniSAM-v1-Unified | No disponible | 1024x1024 | No disponible | Multi-licencia (SAM, DINOv3, MIT, Apache-2.0, GPL-3.0) | Hugging Face, mismo autor |

No se dispone de datos de benchmarks ni de comparativas con modelos de terceros en la información proporcionada; las alternativas listadas son del mismo autor y forman parte del mismo ecosistema.

## Limitaciones y advertencias

- Licencia compuesta: aunque el código y el empaquetado BEN3 son MIT y la cabecera de fusión es Apache-2.0, los pesos del codificador visual derivan de Meta DINOv3 y quedan sujetos a la DINOv3 License; es obligatorio revisar `DINOV3_LICENSE.md` y `NOTICE` antes de uso comercial.
- El repositorio mezcla componentes con licencias distintas (MIT, Apache-2.0, DINOv3 y, en repositorios relacionados, SAM License y GPL-3.0); un uso comercial debe verificar cada artefacto por separado.
- Resolución fija: las variantes de 1024x1024 esperan exactamente `pixels [1,3,1024,1024]`; no se documenta soporte para resoluciones arbitrarias ni para lotes mayores que 1.
- La variante de vídeo opera a 512x512 y requiere gestionar el estado ConvGRU (`h_prev`/`h_next`) de forma explícita; no se documenta el manejo de cambios de escena o cortes.
- No se han publicado métricas de calidad (IoU, SAD, MSE) ni benchmarks, por lo que no es posible validar el rendimiento frente a alternativas.
- Riesgo de artefactos en bordes finos (pelo, cristal, movimiento) no cuantificado en la información disponible.
- Repositorio con 0 descargas y 2 likes: ecosistema pequeño y sin validación comunitaria amplia; conviene fijar versiones por SHA-256 en producción.
- No se documentan sesgos conocidos ni limitaciones por idioma (no aplica al no procesar texto).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/StudioYebisu-ship-it/AlphaCut-maxxing-ONNX
- Checkpoint origen BEN3 en safetensors: https://huggingface.co/StudioYebisu-ship-it/BEN3-safetensors-ComfyUI
- Repositorio OmniSAM (cabecera de fusión): https://huggingface.co/StudioYebisu-ship-it/OmniSAM
- Repositorio OmniSAM-v1-Unified: https://huggingface.co/StudioYebisu-ship-it/OmniSAM-v1-Unified
- Código fuente y nodos ComfyUI: https://github.com/yebisu0529-ship-it/ComfyUI-OmniSAM
- Runner ONNX Runtime sin PyTorch: https://github.com/yebisu0529-ship-it/ComfyUI-OmniSAM/blob/main/app_sdk/README.md
- Proyecto AlphaCut-maxxing: https://github.com/yebisu0529-ship-it/AlphaCut-maxxing
- Licencia DINOv3: https://huggingface.co/StudioYebisu-ship-it/AlphaCut-maxxing-ONNX/blob/main/DINOV3_LICENSE.md
- Modelo base del codificador visual: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
