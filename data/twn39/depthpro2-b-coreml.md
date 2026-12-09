# twn39/DepthPro2-B-CoreML

## Resumen

DepthPro2-B CoreML es una conversión optimizada para el Apple Neural Engine (ANE) del modelo de estimación de profundidad monocular métrica apple/DepthPro2-B, publicada por el usuario twn39. El modelo original, desarrollado por Apple Machine Learning Research, emplea una arquitectura híbrida ViT + DPT (un backbone vit_base_patch16_dinov3 de 96,51 millones de parámetros acoplado a un decodificador DPT) para predecir profundidad inversa métrica a partir de una sola imagen RGB.

La conversión está empaquetada como mlprogram de CoreML, compatible con iOS 18+ y macOS 15+, y reescribe el grafo computacional para alcanzar una residencia del 99,5 % en la ANE, eliminando cuellos de botella como la permutación 5D de los tensores QKV que provocaba fallos del compilador ANE. Incluye variantes cuantizadas en W8A16 (con capas de valores atípicos preservadas en FP16) y una variante de referencia en FP16 completa.

El interés de esta ficha radica en que demuestra una técnica de despliegue de modelos de visión en hardware Apple consumer con latencias de 25,8 fps en un iPhone 17 Pro (A19 Pro) y un consumo de memoria de aplicación de apenas 40,5 MB, manteniendo una paridad numérica con la implementación FP32 de referencia (AbsRel de 0,00794 y correlación de 0,999986). No obstante, la licencia apple-amlr restringe estrictamente el uso a investigación científica no comercial y desarrollo académico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-Base (vit_base_patch16_dinov3) + decodificador DPT, convertida a CoreML mlprogram |
| Parametros totales | 96,51 millones (modelo base DepthPro2-B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto; entrada de imagen fija de 384×512 o 480×640) |
| Tipos de cuantizacion | W8A16 con per_channel outlier-aware (38 capas lineales del ViT en INT8, 10 capas atípicas + patch_embed + DPTDecoder + cabeza en FP16); variante FP16 completa |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License), solo investigación no comercial |
| Formato de pesos | CoreML mlpackage / mlmodelc (mlprogram) |
| Resoluciones de entrada | 384×512 y 480×640 (relación 4:3) |
| Precisión de salida | float32 (profundidad inversa métrica) |
| Tamaño del paquete | 124,67 MB (W8Mix 384×512), 124,88 MB (W8Mix 480×640), 184,93 MB (FP16 480×640) |
| Requisitos de plataforma | iOS 18+ / macOS 15+ |
| Residencia ANE | 99,5 % (549 operaciones ANE) |

## Arquitectura y entrenamiento

El modelo subyacente DepthPro2-B combina un backbone Vision Transformer de tipo DINOv3 (vit_base_patch16_dinov3) con un decodificador DPT para la predicción de profundidad inversa métrica. La conversión a CoreML reescribe el grafo sin reentrenamiento: sustituye la permutación 5D de los tensores QKV de timm por operaciones 4D puras (split + reshape + transpose), lo que permite al compilador ANE procesar el grafo completo, incluidas las 7 capas ConvTranspose2d del decodificador.

Entre las optimizaciones destacables figuran: escalado FP16 con doble guarda y protección quirúrgica de la atención del bloque 0 (los valores atípicos de LayerNorm en el bloque 11 alcanzan un pico de 401.885, 6,1 veces por encima del máximo FP16 de 65.504, y el pico de logits QK centrados del bloque 0 llega a 890.059); reducción del grafo de 1.619 a 1.411 operaciones MIL mediante el pre-padding de 5 filas identidad en el buffer RoPE y la unificación de los bloques cross_frame [5, 7, 9, 11]; y cuantización selectiva W8A16 que mantiene en FP16 las 10 capas MLP/proj del ViT con valores atípicos extremos (ratio max/rms > 24×). No se dispone de información sobre el dataset de entrenamiento original ni sobre el proceso de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Estimación de profundidad monocular métrica (profundidad inversa) a partir de una sola imagen RGB.
- Inferencia en tiempo real en dispositivos Apple con Neural Engine: 25,8 fps a 384×512 y 11,6 fps a 480×640 en iPhone 17 Pro (A19 Pro).
- Entrada zero-copy mediante CVPixelBuffer (ImageType) alineado a 16, sin copias de preprocesado Metal ni padding replicate.
- Salida en float32 para evitar el escalonado de la profundidad métrica en campo lejano.
- Ejecución con compute units .cpuAndNeuralEngine (99,5 % ANE, 0 % GPU) o .cpuAndGPU como alternativa.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Escaneo 3D y reconstrucción de escenas en apps iOS: el modelo genera mapas de profundidad métrica por fotograma a 25,8 fps en el ANE, lo que permite alimentar pipelines de fotogrametría o mallas de profundidad en tiempo real desde la cámara del dispositivo.
- Realidad aumentada y oclusión: la profundidad inversa float32 de 384×512 permite ocluir objetos virtuales con geometría real en apps ARKit, ejecutándose íntegramente en el Neural Engine con un footprint de 40,5 MB.
- Enfoque y efecto bokeh computacional: la estimación métrica por píxel posibilita desenfoques selectivos por distancia real en apps de fotografía, con latencia de 38,75 ms por fotograma a resolución 384×512.
- Segmentación por profundidad en edición de vídeo: el modelo puede procesar fotogramas de vídeo a 11,6 fps en 480×640 para separar primer plano y fondo en herramientas de edición móvil, con paridad FP32 verificada (corr = 0,999983).
- Navegación asistida y detección de obstáculos: la profundidad métrica permite estimar distancias a objetos en apps de accesibilidad o robótica móvil ligera, aprovechando la salida float32 para evitar artefactos en distancias lejanas.
- Procesado por lotes en macOS Apple Silicon: la variante CoreML puede ejecutarse en Macs con chip Apple para preprocesar datasets de imágenes y generar mapas de profundidad de referencia en pipelines de investigación académica.
- Prototipado de investigación en visión por computador: la licencia permite uso académico no comercial, por lo que sirve para experimentar con estimación de profundidad monocular en dispositivos Apple sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Resultados medidos en iPhone 17 Pro (A19 Pro) con entrada zero-copy IOSurface-backed CVPixelBuffer, verificados contra la implementación FP32 de PyTorch DepthPro2.infer():

| Variante | Tamaño | Paridad FP32 (AbsRel / δ1 / corr) | Unidades de cómputo | Residencia ANE | Carga en frío | Mediana en caliente (FPS) | Footprint de app | corr GPU vs ANE (NaN) |
|---|---:|---|---|---:|---:|---:|---:|---|
| 384×512 W8Mix (recomendada) | 124,7 MB | 0,00794 / 99,91 % / 0,999986 | .cpuAndNeuralEngine | 99,5 % | 5,23 s | 38,75 ms (25,8 fps) | 40,5 MB | 0,999998 (0) |
| 384×512 W8Mix | 124,7 MB | Igual | .cpuAndGPU | — | 256 ms | 54,97 ms (18,2 fps) | 177,2 MB | baseline |
| 480×640 W8Mix | 124,9 MB | 0,00979 / 99,91 % / 0,999983 | .cpuAndNeuralEngine | 99,5 % | 5,02 s | 86,39 ms (11,6 fps) | 30,6 MB | 0,999998 (0) |
| 480×640 W8Mix | 124,9 MB | Igual | .cpuAndGPU | — | 235 ms | 85,14 ms (11,7 fps) | 293,7 MB | baseline |
| 480×640 FP16 | 184,9 MB | 0,00072 / 100,00 % / 1,000000 | .cpuAndNeuralEngine | 99,5 % | 4,95 s | 87,42 ms (11,4 fps) | 36,4 MB | 0,999990 (0) |
| 480×640 FP16 | 184,9 MB | Igual | .cpuAndGPU | — | 290 ms | 83,18 ms (12,0 fps) | 293,7 MB | baseline |

La paridad matemática de las reescrituras de grafo frente a la implementación FP32 oficial se sitúa en MAE = 1,17e-8 y correlación 1,00000000. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje.

## Requisitos de hardware

- Hardware objetivo: Apple Neural Engine de chips A-series (iOS 18+) y M-series (macOS 15+); medido en iPhone 17 Pro (A19 Pro).
- VRAM/memoria: footprint de aplicación de 30,6–40,5 MB en ANE frente a 177,2–293,7 MB en GPU; el paquete compilado ocupa 124,7–184,9 MB en disco.
- Cabe en hardware consumer Apple: sí, en cualquier dispositivo con ANE compatible con iOS 18 / macOS 15. No está pensado para GPU NVIDIA ni AMD.
- Opciones de despliegue: CoreML nativo en Swift (MLModel con computeUnits .cpuAndNeuralEngine), integrable en apps iOS/macOS; no aplica vLLM, llama.cpp, Ollama ni TGI por ser un modelo visual CoreML.
- Latencia: 38,75 ms por fotograma a 384×512 (25,8 fps) y 86,39 ms a 480×640 (11,6 fps) en ANE; la carga en frío tarda entre 4,95 y 5,23 s en ANE frente a 235–290 ms en GPU.
- Throughput: superior en ANE para 384×512 (42 % más rápido que GPU); prácticamente equivalente en 480×640.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DepthPro2-B CoreML (este) | 96,51 M | Imagen 384×512 / 480×640 | CoreML mlprogram | apple-amlr (no comercial) | Hugging Face (twn39) |
| apple/DepthPro2-B (base) | 96,51 M | Imagen (PyTorch) | PyTorch | apple-amlr (no comercial) | Hugging Face (apple) |
| DepthPro2-B FP16 CoreML | 96,51 M | Imagen 480×640 | CoreML mlprogram | apple-amlr (no comercial) | Incluido en este repo |

No se dispone de información sobre otros modelos comparables de profundidad monocular convertidos a CoreML en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia apple-amlr: uso estrictamente limitado a investigación científica no comercial y desarrollo académico; queda prohibido el uso comercial sin autorización expresa de Apple.
- Modelo especializado exclusivamente en profundidad monocular: no genera texto, no razona, no soporta tool calling ni agentes.
- La cuantización W8A16 introduce una degradación medible frente a FP16 (AbsRel 0,00794–0,00979 frente a 0,00072), aceptable para tiempo real pero no para aplicaciones de alta precisión métrica.
- La variante FP16 completa ofrece la mejor paridad (δ1 = 100,00 %, corr = 1,000000) pero ocupa 184,93 MB y no mejora la latencia en ANE.
- Requiere iOS 18+ / macOS 15+ y hardware con Neural Engine; no es desplegable en GPU NVIDIA ni en entornos sin CoreML.
- La carga en frío en ANE es lenta (aproximadamente 5 s) frente a GPU (235–290 ms), lo que puede afectar al arranque de la app.
- Los valores atípicos de DINOv3 (picos de LayerNorm de 401.885 y logits QK de 890.059) obligan a protecciones específicas; modificaciones del grafo sin estas salvaguardas pueden producir deriva numérica o NaN.
- No se han publicado datos sobre sesgos del modelo base ni sobre su comportamiento en dominios visuales fuera de distribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/twn39/DepthPro2-B-CoreML
- Modelo base: https://huggingface.co/apple/DepthPro2-B
- Licencia apple-amlr: incluida en el repositorio como LICENSE
- Script de conversión: convert_depthpro2_b_coreml.py (incluido en el repositorio)
