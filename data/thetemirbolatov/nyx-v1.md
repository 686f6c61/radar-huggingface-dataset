# thetemirbolatov/nyx-v1

## Resumen

Nyx v1 es un modelo de deteccion de objetos espacial disenado especificamente para la moderacion visual de privacidad con conciencia de contexto. Lo desarrolla Muhammad Temirbolatov (usuario `thetemirbolatov` en Hugging Face) y se publica bajo licencia Apache 2.0. A diferencia de los clasificadores NSFW de fotograma completo, Nyx v1 aplica una politica contextual: solo bloquea contenido cuando detecta simultaneamente una cara identificable y zonas intimas (pechos o genitales), ignorando correctamente ropa interior, banadores y prendas benignas.

El modelo se construye sobre la arquitectura YOLOv11m (variante medium de deteccion de objetos) con aproximadamente 20 millones de parametros y una entrada de 640x640 RGB. Se distribuye en dos formatos: pesos PyTorch (`nyx_v1.pt`, ~38,6 MB) y ONNX puro (`nyx_v1.onnx`, ~76 MB), lo que permite inferencia sin dependencias de PyTorch mediante ONNX Runtime.

Su propuesta de valor principal es la robustez en condiciones de baja iluminacion (hasta -65% de brillo), sombras duras, ruido de sensor, desenfoque de movimiento y compresion JPEG de aplicaciones de mensajeria. Ademas, esta optimizado para ejecutarse localmente en instancias VPS de gama baja (desde 1 GB de RAM, solo CPU), lo que lo hace adecuado para despliegues con requisitos estrictos de privacidad donde no se pueden enviar imagenes a APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv11m (deteccion de objetos, backbone medium) |
| Parametros totales | ~20,0 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640 RGB) |
| Tipos de cuantizacion | no disponible (se distribuye en FP32 PyTorch y ONNX) |
| Idiomas soportados | en (etiquetas de clase en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) y ONNX (`.onnx`) |

## Arquitectura y entrenamiento

Nyx v1 emplea la arquitectura YOLOv11m para deteccion multi-clase de objetos con tres clases: `0` face, `1` breasts y `2` genitalia. La entrada es una imagen RGB de 640x640 con letterbox padding y normalizacion a `[0,0, 1,0]`. El modelo se entreno durante 65 epocas en una GPU NVIDIA T4 con `imgsz=640`, `batch=16`, `hsv_v=0.5`, `degrees=20.0` y `fliplr=0.5`.

El dataset se construyo a partir de 367 fotos amateur filtradas y fotogramas de videos y circulos de mensajeria, etiquetados automaticamente con NudeDetector con umbral de confianza rebajado (`conf=0.25`) para capturar angulos dificiles. Posteriormente se amplio con Albumentations (`AUG_COPIES=5`) hasta aproximadamente 1.850 imagenes: 294 originales mas 1.470 copias aumentadas en entrenamiento, y 74 originales en validacion. Las aumentaciones incluyen caidas bruscas de brillo y contraste, sombras duras, ruido gaussiano de sensor, desenfoque de movimiento, compresion JPEG agresiva, rotaciones de hasta 25 grados y `erasing=0.2` para simular oclusion parcial de cara o cuerpo.

No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de un entrenamiento supervisado de deteccion de objetos con metricas mAP, precision y recall.

## Capacidades

- Deteccion espacial multi-clase de caras, pechos y genitales en imagenes RGB.
- Aplicacion de politica de privacidad contextual: bloqueo solo cuando coexisten cara y zona intima en la misma imagen.
- Robustez a baja iluminacion (hasta -65% de brillo), sombras duras y ruido de sensor.
- Tolerancia a desenfoque de movimiento, compresion JPEG de mensajeria y oclusion parcial de cara (manos, telefonos, pelo).
- Inferencia local sin dependencias de PyTorch mediante ONNX Runtime.
- Ejecucion en CPU en instancias VPS de gama baja (desde 1 GB de RAM).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un detector de objetos, no un LLM).
- Capacidades multilingues no disponibles; las etiquetas de clase estan en ingles.

## Casos de uso

- Moderacion de contenido en aplicaciones de mensajeria: el modelo puede procesar fotogramas de videos y circulos en el servidor local para decidir si se bloquea una imagen, aplicando la regla de cara mas zona intima y evitando falsos positivos en banadores o ropa interior.
- Proteccion de privacidad en plataformas de comparticion de imagenes: al ejecutarse en ONNX Runtime sobre CPU, permite desplegar un filtro previo a la publicacion sin enviar fotos a APIs externas, cumpliendo requisitos de residencia de datos.
- Moderacion en entornos con mala iluminacion: su entrenamiento especifico con caidas de brillo y ruido de sensor lo hace adecuado para vigilar contenido subido desde camaras de baja calidad o en condiciones nocturnas.
- Filtrado en dispositivos de borde o VPS economicas: con ~76 MB en ONNX y ~85 ms por inferencia en CPU de un nucleo, puede integrarse en servidores de 1 GB de RAM sin GPU dedicada.
- Pre-filtro en pipelines de moderacion mas amplios: al detectar regiones espaciales, puede alimentar sistemas posteriores que apliquen blur selectivo o redaccion de zonas intimas en lugar de bloquear la imagen completa.
- Auditoria de contenido en plataformas de citas o redes sociales: la politica contextual reduce falsos positivos en imagenes de playa o ropa deportiva, lo que disminuye la carga de revision manual.
- Complemento de moderacion de audio: junto con `kora-v2` (modelo de moderacion de audio del mismo autor), permite construir una pipeline de seguridad multimodal para plataformas que reciben imagenes y audio.

## Benchmarks y rendimiento

Resultados de entrenamiento y evaluacion reportados en la model card:

| Epoca | Box loss | Class loss | Precision | Recall | mAP@50 | mAP@50-95 |
|---|---|---|---|---|---|---|
| 1 | 1,934 | 2,379 | 61,0% | 48,0% | 53,2% | 18,6% |
| 15 | 1,407 | 1,313 | 88,5% | 79,5% | 83,1% | 49,4% |
| 35 | 0,990 | 0,740 | 93,8% | 84,8% | 88,6% | 61,2% |
| 63 (mejor) | 0,755 | 0,461 | 95,3% | 86,7% | 90,4% | 67,3% |
| 65 (final) | 0,751 | 0,458 | 95,3% | 86,7% | 90,4% | 67,2% |

Prueba ciega sobre trafico real de mensajeria: 98,6% de precision (70 de 71 fotos dificiles clasificadas sin error).

Comparativa publicada por el autor:

| Modelo | Precision (oscuro/baja luz) | Falsos positivos (banadores/sombras) |
|---|---|---|
| Nyx v1 | 98,6% | 4,5% |
| OpenNSFW2 | 64,0% | 78,0% |
| NudeNet 320n estandar | 76,5% | 34,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo ONNX de ~76 MB puede ejecutarse en CPU. En GPU, el consumo es minimo (por debajo de 1 GB).
- GPU recomendadas: NVIDIA T4 (usada en entrenamiento, ~18,4 ms por inferencia). Cualquier GPU moderna con soporte ONNX Runtime o CUDA es suficiente.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (RTX 4090, RTX 3060, etc.), aunque no es necesario.
- Despliegue en CPU: si, en instancias VPS desde 1 GB de RAM con ONNX Runtime (`CPUExecutionProvider`).
- Opciones de despliegue: ONNX Runtime (recomendado, sin PyTorch), PyTorch con los pesos `.pt`, y potencialmente exportacion a otros runtimes compatibles con ONNX.
- Latencia estimada: ~18,4 ms en NVIDIA T4; ~85 ms en CPU de un nucleo.
- Throughput: no disponible de forma explicita; se puede estimar a partir de la latencia por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Precision baja luz | Falsos positivos | Licencia | Formato |
|---|---|---|---|---|---|---|
| Nyx v1 | ~20 M | Deteccion espacial multi-clase con politica contextual | 98,6% | 4,5% | Apache 2.0 | PyTorch, ONNX |
| OpenNSFW2 | no disponible | Clasificador NSFW de fotograma completo | 64,0% | 78,0% | no disponible | no disponible |
| NudeNet 320n | no disponible | Detector de desnudez | 76,5% | 34,0% | no disponible | no disponible |

La comparativa se basa en los datos publicados por el autor en la model card; no se dispone de una evaluacion independiente.

## Limitaciones y advertencias

- El dataset de entrenamiento es pequeno (~1.850 imagenes tras aumentacion) y procede de fuentes amateur y de mensajeria, lo que puede limitar la generalizacion a otros dominios (fotografia profesional, imagenes medicas, etc.).
- El etiquetado automatico con NudeDetector puede introducir ruido en las anotaciones, especialmente en angulos dificiles.
- La politica de bloqueo (cara mas zona intima) puede no cubrir todos los casos de contenido sensible; por ejemplo, contenido intimo sin cara no se bloquearia por diseno.
- Riesgo de falsos negativos en escenas con oclusion severa, iluminacion extrema fuera del rango entrenado o resoluciones muy bajas.
- El modelo solo soporta etiquetas en ingles y no dispone de capacidades multilingues.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el despliegue en produccion para moderacion de contenido conlleva responsabilidad legal y etica; se recomienda validacion con datos propios y supervision humana.
- No se han publicado evaluaciones independientes ni auditorias de sesgo; el rendimiento reportado procede del propio autor.
- El modelo no es un LLM: no soporta generacion de texto, razonamiento, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/thetemirbolatov/nyx-v1
- Modelo de moderacion de audio complementario: https://huggingface.co/thetemirbolatov/kora-v2
- Perfil del autor: https://huggingface.co/thetemirbolatov
- NudeDetector (herramienta de etiquetado): no disponible como enlace en la informacion proporcionada
- Albumentations (libreria de aumentacion): no disponible como enlace en la informacion proporcionada
- OpenNSFW2 (modelo comparado): no disponible como enlace en la informacion proporcionada
- NudeNet (modelo comparado): no disponible como enlace en la informacion proporcionada
