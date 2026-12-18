# twn39/PP-OCRv6-CoreML

## Resumen

PP-OCRv6-CoreML es una conversión nativa a CoreML del sistema OCR PP-OCRv6 de PaddlePaddle, publicada por el usuario twn39. Empaqueta dos componentes: un detector de texto DBNet (`PP-OCRv6_small_det`, 5,36 MiB en FP16) y un reconocedor CTC (`PP-OCRv6_medium_rec`, 37,39 MiB en FP16), con un peso compilado combinado de 42,75 MiB. El objetivo es ejecutar OCR de documentos multilingüe íntegramente en el Apple Neural Engine (ANE) de dispositivos iOS 18+ y macOS 15+, sin puentes ONNX ni caídas a CPU.

La relevancia de esta versión radica en la reescritura de la exportación: sustituye una exportación dinámica `.cpuOnly` en W8A16 (30,3 MB, CER de 0,50–0,54 %, 7–34 ms por línea) por bundles MultiFunction en FP16 puro con ejecución 100 % ANE, reduciendo el CER a 0,252 % y acelerando el detector 2,2× y el reconocedor 2–3× en iPhone 17 Pro. El vocabulario CTC cubre 18.710 clases y el autor declara soporte para 50 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector DBNet (neck FPN refactorizado) + reconocedor CTC tipo LightSVTR, ambos exportados a CoreML |
| Parametros totales | No disponible de forma agregada; el reconocedor `medium_rec` declara 19,18 M (cabeza CTC de 3,59 M, 18,7 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión OCR, no de lenguaje) |
| Tipos de cuantizacion | FP16 puro (sin cuantización de pesos); la versión anterior usaba W8A16 |
| Idiomas soportados | 50 idiomas según el autor; vocabulario CTC de 18.710 clases |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mlmodelc` compilado y `.mlpackage` sin compilar (CoreML), más `ppocrv6_dict.txt` |

## Arquitectura y entrenamiento

El repositorio no entrena modelos nuevos: exporta directamente los checkpoints oficiales `PaddlePaddle/PP-OCRv6_small_det_safetensors` y `PaddlePaddle/PP-OCRv6_medium_rec_safetensors` mediante `coremltools` con especificación MIL v9 (iOS 18). El detector es una red DBNet que produce un mapa de probabilidad; el reconocedor es una red CTC con atención multi-cabeza de rango ≤4 en el bloque LightSVTR y una cabeza de 18.710 clases.

Las optimizaciones técnicas documentadas incluyen: plegado de 36 capas BatchNorm2d en el detector y 39 en el reconocedor en FP64 antes de exportar a FP16; ablaciones en dispositivo A19 Pro que muestran que `gelu` y `silu` nativos degradan la SNR 3–5 dB, por lo que se mantiene la formulación exacta de GELU/SiLU y se usa `Hardsigmoid` nativo (100 % ANE y sin pérdida), reduciendo operaciones MIL de 519 a 404 (−22,2 %); refactorización del cuello FPN del detector (4 ramas `Conv2d(24→24, 3×3)` en paralelo + suma en lugar de `concat` + `Conv2d(96→24)`); sustitución de dos `ConvTranspose2d` por `Conv2d 1×1 + PixelShuffle(2)` con paridad FP32 de 119,7 dB; y división de la cabeza CTC en `head_0` (9.344) y `head_1` (9.366) para superar el límite de eje 16.384 del ANE, con salidas `logits_0`/`logits_1` en FP16 sin softmax interno.

## Capacidades

- Detección de texto en imágenes mediante mapa de probabilidad DBNet con postprocesado recomendado (`thresh=0.2`, `box_thresh=0.45`, `unclip_ratio=1.4`).
- Reconocimiento de texto con cabeza CTC de 18.710 clases (índice 0 = blank CTC, 1..18708 = diccionario, 18709 = espacio).
- OCR multilingüe: el autor declara 50 idiomas.
- Ejecución 100 % en Apple Neural Engine con `MLModelConfiguration.computeUnits = .cpuAndNeuralEngine`.
- Entradas y salidas `Float16`; detector con orden de canales BGR y normalización ImageNet (`mean=[0.485,0.456,0.406]`, `std=[0.229,0.224,0.225]`).
- Buckets estáticos MultiFunction: 3 en el detector (`portrait_960x1280` por defecto, `landscape_1280x960` y un tercero no detallado en la información disponible) y 5 en el reconocedor.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un pipeline de visión OCR.

## Casos de uso

- Digitalización de documentos en iOS: el detector con bucket `portrait_960x1280` está pensado para escaneos A4 verticales de móvil; el pipeline completo se ejecuta en ANE sin salir del dispositivo, lo que encaja con requisitos de privacidad en apps de notas o escáner.
- Extracción de texto de recibos y diapositivas: el bucket `landscape_1280x960` cubre páginas anchas y tickets; el reconocedor `medium_rec` con CER de 0,252 % reduce errores en cadenas numéricas de importes.
- OCR en macOS 15+ para herramientas de productividad: al ser CoreML nativo, se integra en apps Swift sin dependencias de Python ni ONNX Runtime, con compilación en frío de ~0,9 s menos que la versión previa.
- Procesamiento por lotes en Apple Silicon: el throughput declarado de 0,94–3,09 ms por línea en la variante Small y la aceleración 2–3× del reconocedor permiten indexar grandes volúmenes de páginas escaneadas localmente.
- Traducción o búsqueda sobre documentos multilingües: el vocabulario de 18.710 clases y los 50 idiomas declarados permiten alimentar pipelines de extracción de texto en varios idiomas sin cambiar de modelo.
- Apps de accesibilidad: lectura de texto en tiempo real desde la cámara con latencia de milisegundos por línea en ANE, adecuada para lectura en voz alta de carteles o etiquetas.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| CER (reconocedor, FP16 ANE) | 0,252 % | Versión v2; la v1 W8A16 daba 0,50–0,54 % |
| SNR media | 38,34 dB | Medida en dispositivo A19 Pro |
| Latencia por línea (variante Small) | 0,94–3,09 ms | `small_det` + `small_rec`, 14,52 MiB, en ANE |
| Aceleración detector | 2,2× | Frente a v1 en iPhone 17 Pro |
| Aceleración reconocedor | 2–3× | Frente a v1 en iPhone 17 Pro |
| Operaciones MIL (reconocedor) | 404 (antes 519) | −22,2 % |
| Operaciones ANE | 509/509 en detector, 404/404 en reconocedor | 100 % ANE |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) porque no aplican a un modelo OCR.

## Requisitos de hardware

- Huella compilada combinada: 42,75 MiB (detector 5,36 MiB + reconocedor 37,39 MiB), muy por debajo de la VRAM de cualquier GPU consumer.
- Ejecución objetivo: Apple Neural Engine en iOS 18+ y macOS 15+; el autor recomienda `computeUnits = .cpuAndNeuralEngine`.
- Compatible con Apple Silicon (A19 Pro verificado en las mediciones); no está pensado para GPU NVIDIA ni CUDA.
- Despliegue: CoreML nativo en apps Swift/Objective-C; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI porque el formato `.mlmodelc` no es compatible con esos runtimes.
- Latencia declarada: 0,94–3,09 ms por línea en la variante Small; para esta variante Medium no se da cifra absoluta, solo la mejora de 2–3× frente a v1.

## Comparativa con modelos similares

| Modelo | Tamano | Precision | CER | Ejecucion | Licencia |
|---|---|---|---|---|---|
| PP-OCRv6-CoreML (este) | 42,75 MiB | FP16 puro | 0,252 % | 100 % ANE (iOS/macOS) | Apache-2.0 |
| PP-OCRv6-Small-CoreML (BitesBytesLab) | 14,52 MiB | FP16 | No disponible | 100 % ANE | No disponible en la informacion |
| PP-OCRv6-CoreML v1 (exportacion previa) | 30,3 MB | W8A16 | 0,50–0,54 % | `.cpuOnly` | Apache-2.0 |
| PP-OCRv6 oficial (PaddlePaddle) | No disponible | safetensors | No disponible | PaddlePaddle / ONNX | No disponible en la informacion |

## Limitaciones y advertencias

- Solo funciona en el ecosistema Apple (iOS 18+, macOS 15+); no hay exportación para CUDA, ROCm ni CPU genérica.
- Las formas de entrada son estáticas por bucket; imágenes fuera de las resoluciones soportadas requieren redimensionado previo.
- El detector espera canales en orden BGR con normalización ImageNet; un preprocesado incorrecto degrada la precisión.
- La cabeza CTC está dividida en dos salidas (`logits_0`, `logits_1`) sin softmax interno: el integrador debe concatenar y aplicar argmax en CPU o en su propio grafo.
- El autor advierte de que las activaciones nativas `gelu`/`silu` del A19 Pro degradan la SNR; no se garantiza el mismo rendimiento en generaciones anteriores de ANE.
- Riesgo de alucinación propio de OCR: caracteres confundidos en texto de baja resolución o fuentes atípicas; el CER de 0,252 % es una media y no cubre todos los dominios.
- No se documentan sesgos idiomáticos ni evaluación por idioma de los 50 declarados.
- Licencia Apache-2.0 permite uso comercial, pero los modelos base de PaddlePaddle deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/twn39/PP-OCRv6-CoreML
- Modelo base detector: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_safetensors
- Modelo base reconocedor: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_safetensors
- Variante Small CoreML: https://huggingface.co/BitesBytesLab/PP-OCRv6-Small-CoreML
