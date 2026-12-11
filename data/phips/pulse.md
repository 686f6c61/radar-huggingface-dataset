# Phips/PULSE

## Resumen

PULSE es una red neuronal convolucional para superresolución de imagen única (SISR) desarrollada por el usuario Phips, publicada bajo licencia MIT. Se presenta como la variante "diminuta y rápida" de su modelo hermano NERVE, con el que comparte filosofía de despliegue: pesos y código permisivos, grafo ONNX sin operaciones problemáticas y entrenamiento reproducible en hardware de consumo. Existen dos variantes, `pulse` (48 canales, 353.856 parámetros) y `pulse_fast` (32 canales, 162.192 parámetros), cada una en escalas 2x y 4x.

El modelo resuelve un problema muy concreto: la superresolución local de bajo coste en entornos donde un transformer o una red de restauración pesada no caben. Al limitarse a operaciones estándar (Conv, Add, ReLU, Pad y DepthToSpace) y eliminar cualquier operación `Resize` del grafo exportado, garantiza un comportamiento idéntico en ONNX Runtime, TensorRT, NCNN y otros runtimes, sin discrepancias de implementación de interpolación. La escala se resuelve con una base fija MKS2013 sin parámetros aprendidos más PixelShuffle.

Es relevante ahora por su envelope operativo: cabe en presupuestos de WASM en navegador, en GPUs de consumo y en pipelines embebidos, y se entrena desde cero en una única RTX 3060. No compite en PSNR con modelos de restauración mayores; su propuesta es coste casi nulo, auditabilidad total del grafo y portabilidad entre runtimes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional SISR (sin atención ni normalización), base fija MKS2013 + PixelShuffle |
| Parametros totales | 353.856 (`pulse`) / 162.192 (`pulse_fast`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | FP16 (ONNX `*_fp16.onnx`); otras no disponibles |
| Idiomas soportados | en (metadato de la model card; el modelo no procesa texto) |
| Licencia | MIT (código y pesos) |
| Formato de pesos | `.safetensors` (PyTorch) y `.onnx` dinámico |

## Arquitectura y entrenamiento

PULSE es una red convolucional pura para superresolución, sin mecanismos de atención ni capas de normalización. La escala se implementa mediante una base de upsampling fija MKS2013, sin parámetros aprendidos ni ramas dinámicas, combinada con PixelShuffle (DepthToSpace). El grafo exportado contiene únicamente operaciones estándar, lo que permite auditoría directa, simplificación con `onnxsim` y compilación con TensorRT sin pasos de fusión frágiles. La ausencia de normalización facilita el entrenamiento con AMP en bf16 y reduce los picos de memoria.

El entrenamiento publicado es un pretrain de fidelidad con pérdida Charbonnier exclusivamente: sin discriminador, sin pila perceptual y sin schedule GAN. Se usan únicamente imágenes CC0 o de dominio público (pretrain de 200k, según la model card), con batch 8 y bf16 en una RTX 3060. Las velocidades reportadas son de ~29 it/s (`pulse` 4x), ~9,8 it/s (`pulse` 2x), ~36 it/s (`pulse_fast` 4x) y ~20 it/s (`pulse_fast` 2x). Las ramas perceptuales son experimentales y no forman parte de esta release. La exportación ONNX es dinámica: un mismo modelo funciona a cualquier resolución de entrada/salida sin exports por tamaño.

## Capacidades

- Superresolución 2x y 4x de imágenes en color, con variantes `pulse` y `pulse_fast`.
- Restauración ligera y limpieza de imágenes con degradación suave (el pretrain limpio no está entrenado para artefactos de compresión).
- Inferencia por fotograma en CPU, GPU y navegador (ONNX Runtime Web/WASM/WebGPU).
- Exportación a ONNX dinámico y compilación a TensorRT, NCNN y otros runtimes con el mismo grafo.
- Integración con Spandrel y chaiNNer para pipelines de restauración.
- No soporta tool calling, agentes, razonamiento multi-step ni procesamiento de texto: es un modelo image-to-image.
- No incluye limpieza temporal de vídeo; la variante para artefactos de compresión (PULSE-Web) es un finetune separado no incluido en esta release.

## Casos de uso

- Upscaling en navegador: los modelos 2x pueden ejecutarse con ONNX Runtime Web/WASM/WebGPU dentro de una página, sin round-trip al servidor, para visores de imágenes o galerías que necesitan una pasada rápida antes de mostrar.
- Pipelines de miniaturas: aplicar un pase 2x local antes de generar thumbnails en un servidor de imágenes, con coste de CPU/GPU mínimo y sin dependencia de interpolación del runtime.
- Stills de anime e ilustración: upscaling limpio 2x/4x de imágenes sin degradación fuerte, donde el modelo pequeño es suficiente y el coste por imagen importa.
- Preprocesado por lotes offline: compartir una GPU de consumo o incluso CPU entre varios jobs de restauración ligera, gracias a los 162K–354K parámetros.
- Integración embebida en aplicaciones de escritorio: un único archivo de arquitectura y un conjunto de operaciones estándar permiten embeber el modelo sin paso de fusión ni kernels personalizados.
- Despliegue en TensorRT para edge: compilar el motor localmente y servir 720p/1080p con latencias de decenas de milisegundos en una RTX 3060 (ver tabla de velocidad).
- Componente en pipelines de restauración mayores: usar PULSE como etapa de upscaling barata dentro de un flujo gestionado por chaiNNer o Spandrel.

## Benchmarks y rendimiento

Validación en Urban100 (pesos EMA, sin TTA; PSNR/SSIM en canal Y con recorte de borde de 4 px; TopIQ/LPIPS en RGB):

| Modelo | PSNR | SSIM | TopIQ | LPIPS |
|---|---:|---:|---:|---:|
| 4x `pulse` | 25,6523 | 0,7717 | 0,5907 | 0,2452 |
| 2x `pulse` | 31,4423 | 0,9221 | 0,8614 | 0,0721 |
| 4x `pulse_fast` | 25,4239 | 0,7638 | 0,5748 | 0,2553 |
| 2x `pulse_fast` | 31,1371 | 0,9188 | 0,8551 | 0,0755 |

Velocidad de inferencia (RTX 3060, batch 1, fp16; motor TensorRT construido localmente; tiempos en milisegundos):

| Modelo | 256² eager | 720p eager | 1080p eager | 256² TRT | 720p TRT | 1080p TRT |
|---|---:|---:|---:|---:|---:|---:|
| `pulse_fast` | 3,65 | 47,00 | 103,88 | 1,43 | 17,52 | 39,60 |
| `pulse` | 6,71 | 90,20 | 199,28 | 2,82 | 35,35 | 79,65 |

No se han publicado resultados de benchmarks frente a modelos de otras familias en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; con 162K–354K parámetros, los pesos en fp16 ocupan menos de 1 MB, por lo que el consumo lo domina el tamaño de los tensores de activación según resolución.
- GPU recomendadas: cualquier GPU de consumo moderna; los datos de velocidad publicados usan una RTX 3060. Para TensorRT se recomienda una GPU con soporte de fp16.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos unos pocos cientos de MB libres; también en CPU y en navegador.
- Opciones de despliegue: ONNX Runtime (incluido Web/WASM/WebGPU), TensorRT, PyTorch con `.safetensors`, NCNN, Spandrel y chaiNNer.
- Latencia y throughput: en RTX 3060, `pulse_fast` 1080p tarda ~104 ms en eager y ~40 ms con TensorRT; `pulse` 1080p tarda ~199 ms en eager y ~80 ms con TensorRT. El 2x es la opción recomendada para CPU y navegador.

## Comparativa con modelos similares

| Modelo | Parámetros | Escalas | Licencia | Enfoque | Disponibilidad |
|---|---:|---|---|---|---|
| PULSE (`pulse`) | 353.856 | 2x / 4x | MIT | CNN SISR diminuta, despliegue primero | Hugging Face, ONNX, TensorRT |
| PULSE (`pulse_fast`) | 162.192 | 2x / 4x | MIT | Variante aún más rápida | Hugging Face, ONNX, TensorRT |
| NERVE (mismo autor) | ~1,8 M (según model card) | no disponible | no disponible en la información | CNN de restauración más capaz | Hugging Face |
| HEART (mismo autor) | no disponible | no disponible | no disponible en la información | Máxima calidad, presupuesto de GPU de escritorio/servidor | Hugging Face |

La model card indica que PULSE no compite con HEART en PSNR y que NERVE es el modelo de restauración más capaz. No se dispone de datos de benchmarks de NERVE o HEART en la información proporcionada para una comparación numérica.

## Limitaciones y advertencias

- El pretrain limpio no está entrenado para artefactos de compresión (JPEG, WebP, AVIF, H.265, GIF); para eso se necesita el finetune separado PULSE-Web, no incluido en esta release.
- No es un modelo de restauración ciega: no maneja bien blur o ruido intensos; para esos casos la model card remite a NERVE/HEART OTF o a modelos de restauración mayores.
- No es adecuado para upscaling de texto, UI o capturas de pantalla; se recomienda un modelo text-aware.
- Solo procesa fotogramas individuales; no incluye limpieza temporal de vídeo y el flicker no se corrige.
- Riesgo de artefactos y alucinación de detalle en regiones con degradación severa, propio de los modelos SISR pequeños.
- El metadato de idioma es "en", pero el modelo no procesa texto; no aplica soporte multilingüe real.
- Licencia MIT permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento (CC0/dominio público según la model card) si se redistribuye.
- El repositorio figura con 0 descargas y tamaño de 0.0 GB en la información de Hugging Face; verificar la disponibilidad real de los pesos antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phips/PULSE
- Modelo hermano NERVE: https://huggingface.co/Phips/NERVE
- Modelo hermano HEART: https://huggingface.co/Phips/HEART
- Demo de PULSE: https://huggingface.co/spaces/Phips/PULSE-demo
- Conversor ONNX de PULSE: https://huggingface.co/spaces/Phips/PULSE-convert
