# twn39/BiRefNet-V2_lite-DIS5K-CoreML

## Resumen

BiRefNet-V2_lite-DIS5K-CoreML es la conversión a formato CoreML (MLProgram, iOS 18+ / macOS 15+) del modelo de segmentación dicotómica de imágenes ZhengPeng7/BiRefNet-V2_lite-DIS5K, desarrollada por el usuario twn39. El modelo original emplea una arquitectura BiRefNet-V2 con backbone DINOv3-S+ y aproximadamente 35,4 millones de parámetros, orientada a la generación de máscaras de primer plano y eliminación de fondo de alta resolución. Esta conversión empaqueta el modelo en cuatro variantes (resolución 512 y 1024, precisión FP16 pura y cuantización LUT8) optimizadas para ejecutarse en el Apple Neural Engine (ANE) y la GPU Metal de chips Apple Silicon.

La relevancia de esta ficha radica en que no se trata de un modelo de lenguaje, sino de un modelo de visión por computador para segmentación de imagen, con un enfoque de ingeniería muy específico: eliminar las operaciones en FP32 que lastraban la versión V1, lograr una residencia del 99,9 % en el Neural Engine del iPhone 17 Pro (A19 Pro) y reducir el peso en disco hasta 42,3 MB mediante una cuantización LUT8 de solo pesos lineales. El modelo base se distribuye bajo licencia MIT combinada con la licencia de DINOv3, y esta conversión hereda esa restricción (mit-and-dinov3).

Es una pieza pensada para desarrolladores de apps iOS y macOS que necesiten ejecutar segmentación de primer plano en el dispositivo, sin conexión y con latencia de decenas de milisegundos, en lugar de recurrir a servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 con backbone DINOv3-S+ (red de segmentación dicotómica de imágenes) |
| Parametros totales | ~35,4 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 512×512 o 1024×1024) |
| Tipos de cuantizacion | FP16 pura y LUT8 lineal (per_grouped_channel, K-Means, group_size=32) con convoluciones 4D en FP16 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | mit-and-dinov3 (MIT + licencia DINOv3) |
| Formato de pesos | CoreML `.mlpackage` (MLProgram); modelo base en PyTorch |
| Tamano del repo | 0,5 GB |
| Resoluciones de entrada | 512×512 y 1024×1024 |
| Compute units soportadas | `.cpuAndNeuralEngine`, `.cpuAndGPU` |
| Requisitos de plataforma | iOS 18+ / macOS 15+ (probado en iOS 26.2 / macOS 26.2) |

## Arquitectura y entrenamiento

El modelo subyacente es BiRefNet-V2, una red de segmentación dicotómica de imágenes (DIS) que combina un backbone DINOv3-S+ con el esquema de agregación multi-escala de BiRefNet para producir máscaras de primer plano de alta fidelidad, incluyendo estructuras finas. El modelo base fue entrenado sobre el conjunto DIS5K por el autor original (ZhengPeng7); esta conversión no reentrena el modelo, sino que transforma los pesos a CoreML manteniendo la referencia FP32 de PyTorch como patrón de comparación.

La innovación técnica de esta conversión V2 reside en la eliminación de las operaciones en FP32 que la V1 necesitaba como salvaguarda de precisión mixta (431 operaciones), sustituyéndolas por un reescalado exacto de pesos calibrado para el ANE (backbone_residual_stream = 4.0 y 16 pares bidireccionales conv_before_layernorm). Además, la cuantización LUT8 se aplica solo a pesos lineales en grupos de 32, manteniendo las convoluciones 4D en FP16 puro para evitar la degradación observada con INT8 por canal en los pesos atípicos de DINOv3 (8,5×–14,6×). También se corrige un problema de NaN en Metal GPU en macOS/iOS 26.2 eliminando `common::fuse_transpose_matmul` del pipeline por defecto.

## Capacidades

- Segmentación dicotómica de imágenes: genera una máscara de primer plano a partir de una imagen de entrada a 512×512 o 1024×1024.
- Eliminación de fondo de alta resolución, con buen comportamiento en estructuras finas y escenas de alta frecuencia.
- Robustez ante condiciones adversas: el modelo mantiene IoU alta en escenas sobreexpuestas, con un 5 % de luz baja y patrones de tablero de ajedrez de 2 px.
- Salida de máscara en Float16 con soporte de zero-copy mediante `MLPredictionOptions.outputBackings`.
- Ejecución en dispositivo: inferencia local en iPhone (A19 Pro) y Mac Apple Silicon, sin conexión a red.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión.

## Casos de uso

- Eliminación de fondo en apps de fotografía para iOS: el modelo puede procesar una imagen de 512×512 en aproximadamente 57 ms en la GPU del iPhone 17 Pro, lo que permite edición interactiva en tiempo real dentro de la app.
- Retoque y composición en macOS: con la variante 1024×1024 en `.cpuAndGPU` (unos 415 ms en Mac Apple Silicon), se puede generar una máscara de alta resolución para herramientas de diseño o edición de vídeo.
- Segmentación de producto en e-commerce: generación automática de fondos limpios para catálogos, ejecutada localmente en el dispositivo del operador sin subir imágenes a la nube.
- Videollamadas y efectos en tiempo real: la variante 512 FP16 en ANE, con latencia en torno a 100 ms y residencia del 99,9 %, permite sustitución de fondo por fotograma en apps de videoconferencia.
- Recorte de sujetos para modelos de generación de imagen: la máscara generada puede alimentar pipelines de inpainting o composición en apps de creación de contenido.
- Procesamiento por lotes en Mac: con la variante LUT8 de 42,3 MB y bajo consumo de memoria, se puede ejecutar segmentación masiva de imágenes en un Mac con recursos limitados.
- Aplicaciones de accesibilidad: extracción de siluetas o recortes para herramientas de descripción visual o edición asistida en el dispositivo.

## Benchmarks y rendimiento

El autor publica métricas de IoU frente a la referencia FP32 de PyTorch y latencias medidas en hardware físico. Se recogen a continuación las más representativas (iPhone 17 Pro, A19 Pro, iOS 26.2).

| Variante | Entrada | Compute | Latencia en caliente | IoU vs PyTorch FP32 (casos) |
|---|---|---:|---:|---|
| 512 FP16 | 512×512 | ANE | 99,68 ms | dog 0,9974 · wheel 1,0000 · overexp 0,9897 · low5% 0,8143 |
| 512 FP16 | 512×512 | GPU | 57,20 ms | dog 0,9930 · wheel 1,0000 · overexp 0,9804 · low5% 0,9374 |
| 512 LUT8 | 512×512 | ANE | 102,75 ms | dog 0,9909 · wheel 1,0000 · overexp 0,9498 · low5% 0,7838 |
| 512 LUT8 | 512×512 | GPU | 57,73 ms | dog 0,9847 · wheel 1,0000 · overexp 0,9645 · low5% 0,7775 |
| 1024 FP16 | 1024×1024 | ANE | 871,56 ms | freq 0,9898 · wheel 1,0000 · low5% 0,9889 |
| 1024 FP16 | 1024×1024 | GPU | 286,72 ms | freq 0,9817 · wheel 1,0000 · low5% 0,9929 |
| 1024 LUT8 | 1024×1024 | ANE | 873,85 ms | freq 0,9537 · wheel 0,9999 · low5% 0,9848 |
| 1024 LUT8 | 1024×1024 | GPU | 288,20 ms | freq 0,9388 · wheel 0,9999 · low5% 0,9817 |

En Mac Apple Silicon (macOS 26.2), las latencias en caliente con `.cpuAndGPU` son de 76,36 ms (512 FP16), 77,50 ms (512 LUT8), 415,45 ms (1024 FP16) y 467,56 ms (1024 LUT8). En M-series, la variante 1024 no cabe en el ANE y cae a CPU. Como referencia, el autor indica que el modelo PyTorch en bfloat16 obtiene IoU = 0,6558 en la prueba de luz baja al 5 % a 512×512, por debajo de todas las variantes CoreML V2.

## Requisitos de hardware

- Memoria residente en iPhone 17 Pro: 53,6–81,5 MB según variante (ANE), entre 3 y 7 veces menos que en GPU.
- Pico de memoria en GPU: ~409 MB (512) y 234,9 MB (1024) en iPhone 17 Pro.
- GPU recomendadas: Apple A19 Pro (iPhone 17 Pro) y chips Apple Silicon M-series para macOS; no se contemplan GPU NVIDIA.
- Cabe en hardware de consumo Apple: sí, en iPhone y Mac con Apple Silicon; no requiere GPU dedicada.
- Opciones de despliegue: CoreML (`MLProgram`) con `.cpuAndNeuralEngine` o `.cpuAndGPU`; requiere iOS 18+ / macOS 15+.
- Latencias: 57,2 ms (512 FP16 GPU) y 286,7 ms (1024 FP16 GPU) en iPhone 17 Pro; 76,4 ms y 415,5 ms respectivamente en Mac Apple Silicon.
- Carga en caché: 48–61 ms (ANE) frente a 10,3–19,7 s en frío.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| BiRefNet-V2_lite-DIS5K-CoreML (este) | ~35,4 M | 512 / 1024 | CoreML | mit-and-dinov3 | Optimizado para ANE/GPU Apple |
| ZhengPeng7/BiRefNet-V2_lite-DIS5K (base) | ~35,4 M | 512 / 1024 | PyTorch | MIT + DINOv3 | Referencia FP32; no ejecutable directamente en CoreML |
| BiRefNet V1 (referencia del autor) | no disponible | 512 / 1024 | CoreML (V1 mixed_fp16 / w8a16) | no disponible | Precisión mixta con 431 ops FP32; sustituido por V2 |

No se dispone de datos de benchmarks de otros modelos de segmentación comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de visión: no genera texto, no razona, no soporta tool calling ni agentes; no debe evaluarse como un LLM.
- La licencia combina MIT con la licencia DINOv3; es necesario revisar `LICENSE-DINOv3.md` antes de un uso comercial, ya que las restricciones de DINOv3 pueden condicionar el despliegue en producto.
- La variante 1024 no se ejecuta en el ANE de los chips M-series y cae a CPU, con la penalización de latencia correspondiente.
- La cuantización LUT8 reduce la precisión en escenas de luz baja (por ejemplo, IoU 0,7775 en 512 LUT8 GPU frente a 0,9374 en FP16 GPU); para casos críticos conviene usar FP16.
- El modelo está pensado para imágenes naturales; no se han documentado resultados en dominios médicos, satelitales o industriales.
- Riesgo de máscaras imperfectas en estructuras muy finas o con fondos de bajo contraste; el autor reporta pruebas de estrés, pero no una evaluación sistemática de sesgos.
- Solo disponible para el ecosistema Apple (CoreML); no es portable a otros runtimes sin reconversión.
- El repositorio tiene muy pocas descargas (17) y ningún like en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twn39/BiRefNet-V2_lite-DIS5K-CoreML
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet-V2_lite-DIS5K
- Licencia DINOv3: https://huggingface.co/twn39/BiRefNet-V2_lite-DIS5K-CoreML/blob/main/LICENSE-DINOv3.md
- Paper referenciado (arXiv:2611.11272): https://arxiv.org/abs/2611.11272
- Paper referenciado (arXiv:2508.10104): https://arxiv.org/abs/2508.10104
- Hilo de Apple Developer Forums sobre el problema de NaN en Metal (#814557): https://developer.apple.com/forums/thread/814557
