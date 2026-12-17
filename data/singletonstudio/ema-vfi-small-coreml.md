# singletonstudio/EMA-VFI-small-CoreML

## Resumen

EMA-VFI small CoreML es una conversión a Core ML (formato ML Program, requiere iOS 18 o superior) del modelo EMA-VFI small, una red neuronal de interpolación de fotogramas de vídeo publicada en CVPR 2023 por investigadores de la Universidad de Nanjing (MCG-NJU). El modelo genera el fotograma intermedio (t = 0.5) entre dos fotogramas consecutivos de entrada, lo que permite duplicar la tasa de fotogramas de un vídeo o generar cámara lenta fluida sin necesidad de un servidor.

La relevancia de esta conversión concreta es su orientación a la inferencia local en dispositivos Apple: se distribuye como paquete `.mlpackage` multifunción con pesos compartidos entre dos variantes de resolución (apaisado 544×960 y vertical 960×544), en precisión fp16, y con el paso temporal fijado en el grafo. El modelo original emplea atención inter-fotograma para extraer de forma separada movimiento y apariencia, lo que reduce el coste computacional frente a aproximaciones basadas en flujo óptico explícito.

El repositorio pertenece a `singletonstudio`, tiene licencia Apache-2.0 heredada del proyecto original y no registra descargas ni valoraciones en el momento de la consulta. No es un modelo de lenguaje: no procesa texto ni dispone de ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EMA-VFI (red de interpolación de vídeo basada en atención inter-fotograma); configuración small: F = 16, ventana 7, profundidades [2, 2, 2, 2, 2] |
| Parametros totales | no disponible (el repositorio indica tamaño 0.0 GB y no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16 (pesos y cómputo); no se documentan otras precisiones |
| Idiomas soportados | no aplica (entrada y salida son imágenes RGB) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML ML Program (`.mlpackage`), multifunción con pesos compartidos |
| Entradas | `frame0`, `frame1`: float32, forma 1×3×H×W, RGB en rango 0…1 |
| Salida | `output`: float32, forma 1×3×H×W, RGB en rango 0…1, fotograma intermedio t = 0.5 |
| Resoluciones soportadas | `landscape` 544×960 (función por defecto) y `portrait` 960×544 |
| Requisito de sistema | iOS 18 o superior (selección de función mediante `MLModelConfiguration.functionName`) |
| Herramienta de conversión | coremltools 9 |

## Arquitectura y entrenamiento

EMA-VFI (Extracting Motion and Appearance via Inter-Frame Attention for Efficient Video Frame Interpolation) es una arquitectura de interpolación de fotogramas que, en lugar de estimar un flujo óptico explícito y aplicar después un warping, utiliza atención entre los dos fotogramas de entrada para extraer de forma conjunta información de movimiento y de apariencia. La configuración small emplea F = 16 canales de características, ventana de atención de 7 y cinco etapas con profundidad 2 cada una ([2, 2, 2, 2, 2]).

La conversión a Core ML se realizó con coremltools 9 y solo introdujo cambios de trazado: se eliminó la llamada `.cuda()`, el mapa de paso temporal se sustituyó por el escalar 0.5 (misma matemática) y cada forma se trazó por separado. Los pesos provienen del fichero oficial `ours_small.pkl` a través del rehost en safetensors `WAS/EMA-VFI` (`ours_small.safetensors`), con carga estricta y round trip exacto; únicamente cambió la precisión de almacenamiento a fp16. No se documentan en la información disponible detalles sobre el dataset de entrenamiento, el número de tokens o iteraciones, ni sobre si se aplicó algún tipo de ajuste posterior.

## Capacidades

- Interpolación de un único fotograma intermedio entre dos fotogramas consecutivos, con paso temporal fijado en t = 0.5 dentro del grafo.
- Funciona en dos orientaciones predefinidas: apaisado (544×960) y vertical (960×544), seleccionables como funciones distintas del mismo paquete con pesos compartidos.
- Inferencia local en dispositivos Apple compatibles con Core ML ML Program en iOS 18 o superior.
- Entrada y salida en RGB normalizado en el rango 0…1, en float32, con precisión interna fp16.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión para vídeo.
- No permite interpolar con pasos temporales distintos de 0.5 ni con resoluciones diferentes de las dos trazas publicadas.

## Casos de uso

- Duplicación de tasa de fotogramas en apps de edición de vídeo para iOS: insertando el modelo entre cada par de fotogramas se pasa de 30 a 60 fps en local, sin subir el material a un servidor, gracias a que el paquete Core ML se ejecuta en el Neural Engine o la GPU del dispositivo.
- Cámara lenta fluida en grabaciones de móvil: a partir de vídeo a 60 fps se generan fotogramas intermedios para reproducir a 120 fps equivalentes en escenas de movimiento moderado, usando la función `landscape` o `portrait` según la orientación de la captura.
- Estabilización y retiming en pipelines de postproducción ligera: al disponer de un fotograma intermedio consistente se pueden aplicar curvas de velocidad más suaves sin artefactos de congelado.
- Procesado por lotes en macOS con Core ML: el mismo `.mlpackage` puede cargarse en un Mac con compute units ALL para preprocesar secuencias antes de montarlas, tal como se hizo en la comprobación de calidad del autor.
- Integración en apps de creación de contenido (transiciones, efectos de cámara lenta) que requieren privacidad y funcionamiento offline, ya que toda la inferencia ocurre en el dispositivo.
- Evaluación y prototipado de investigación en interpolación de vídeo sobre Apple Silicon: sirve como referencia reproducible en fp16 frente a la implementación PyTorch original, con PSNR medido frente a ella.

## Benchmarks y rendimiento

El autor publica una comprobación de calidad sobre movimiento sintético (una foto recortada con un desplazamiento de 12×6 px, cuyo fotograma intermedio real es el recorte de 6×3 px), ejecutada en Mac con compute units ALL:

| Imagen | Función | PSNR vs PyTorch (dB) | PSNR vs intermedio real (dB) | PyTorch vs intermedio real (dB) |
|---|---|---:|---:|---:|
| 00003.png | `landscape` 544×960 | 57.3 | 55.9 | 60.6 |
| 0014.jpg | `portrait` 960×544 | 56.9 | 55.2 | 59.1 |
| ADE_val_00000114.jpg | `landscape` 544×960 | 59.3 | 57.6 | 61.8 |

La conversión Core ML queda entre 3 y 4 dB por debajo de la implementación PyTorch de referencia en PSNR frente al fotograma intermedio real, diferencia atribuible a la precisión fp16. No se han publicado resultados de benchmarks estándar (Vimeo90K, UCF101, SNU-FILM) en la información disponible, ni latencias o throughput medidos.

## Requisitos de hardware

- VRAM o memoria unificada estimada: no disponible; el repositorio declara un tamaño de 0.0 GB y no se publica el número de parámetros ni el peso del `.mlpackage`.
- GPU o aceleradores recomendados: cualquier dispositivo Apple con Core ML ML Program en iOS 18 o superior (iPhone y iPad recientes con Neural Engine) o Apple Silicon en macOS; el autor verificó la conversión en un Mac con compute units ALL.
- Compatibilidad con GPU de consumo: no aplica a GPU NVIDIA o AMD; el formato Core ML está orientado a hardware Apple.
- Opciones de despliegue: carga directa del `.mlpackage` mediante Core ML en apps iOS/macOS, seleccionando la función con `MLModelConfiguration.functionName = "portrait"` o dejando la función por defecto `landscape`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Resoluciones | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EMA-VFI small CoreML (este) | Interpolación de vídeo, conversión Core ML | 544×960 y 960×544 | fp16 | Apache-2.0 | Hugging Face, paquete `.mlpackage` |
| EMA-VFI small (PyTorch, MCG-NJU) | Interpolación de vídeo, implementación original | Configurable | fp32 (por defecto) | Apache-2.0 | GitHub MCG-NJU/EMA-VFI y rehost `WAS/EMA-VFI` |
| Otras redes de interpolación (RIFE, FILM, etc.) | Interpolación de vídeo | Configurable | fp32/fp16 | Variables | no disponible en la información proporcionada |

La comparativa se limita al modelo original y a su rehost en safetensors, que son las únicas referencias citadas en la model card; no se dispone de datos de rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- El paso temporal está fijado en 0.5 dentro del grafo: no se puede interpolar en otros instantes (por ejemplo t = 0.25 o t = 0.75) sin reconvertir el modelo.
- Solo se han trazado dos resoluciones (544×960 y 960×544); otras resoluciones o relaciones de aspecto requieren una nueva conversión.
- La precisión fp16 introduce una pérdida medible frente a PyTorch (entre 3 y 4 dB de PSNR en las pruebas del autor), relevante en aplicaciones que exijan máxima fidelidad.
- Requiere iOS 18 o superior para la selección de función multifunción; en versiones anteriores el paquete puede no cargarse correctamente.
- El modelo está pensado para movimiento moderado; no hay datos publicados sobre su comportamiento en oclusiones severas, movimiento rápido o escenas con desenfoque de movimiento.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no procesa texto; sí puede propagar artefactos visuales del material de entrada.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del proyecto MCG-NJU/EMA-VFI y conviene conservar el aviso de licencia y la atribución.
- El repositorio no registra descargas ni valoraciones, y no se publican parámetros totales ni latencias, lo que dificulta estimar coste de integración en producción sin medirlo directamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/singletonstudio/EMA-VFI-small-CoreML
- Repositorio original MCG-NJU/EMA-VFI: https://github.com/MCG-NJU/EMA-VFI
- Rehost de pesos en safetensors: https://huggingface.co/WAS/EMA-VFI
- Paper (CVPR 2023): Guozhen Zhang, Yuhan Zhu, Haonan Wang, Youxin Chen, Gangshan Wu, Limin Wang, *Extracting Motion and Appearance via Inter-Frame Attention for Efficient Video Frame Interpolation* (no se proporciona URL directa en la información disponible).
