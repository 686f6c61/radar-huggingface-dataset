# twn39/DepthPro2-B-CoreML

## Resumen

DepthPro2-B CoreML V3 es una conversión optimizada para el Apple Neural Engine (ANE) del modelo de estimación de profundidad monocular `apple/DepthPro2-B`. Lo desarrolla el usuario twn39 como artefacto derivado, no Apple, y se distribuye bajo la licencia Apple Machine Learning Research Model License (`apple-amlr`). El modelo original parte de un backbone `vit_base_patch16_dinov3` de 96,51 millones de parámetros combinado con un `DPTDecoder`, y produce profundidad métrica inversa en `float32`.

La relevancia de esta conversión es de ingeniería: consigue un 99,4 % de residencia en el Neural Engine (504 de 507 operaciones) con entrada de tipo `CVPixelBuffer` de copia cero (`ImageType`), lo que la hace apta para inferencia en tiempo real en dispositivos iOS 18+ y macOS 15+. Frente a la versión V2, corrige problemas de desbordamiento a cero en FP16 en las capas `LayerNorm` superficiales y sustituye la cuantización lineal `per_channel` W8A16 por paletización K-Means de 8 bits (`LUT8`, `group_size=64`), reduciendo el error relativo p99 en escenas no vistas del 28,13 % al 5,88 %.

Se ofrecen dos builds con resolución 384×512: una paletizada de 104,35 MB (recomendada para iOS) y una FP16 de 184,71 MB (referencia de alta precisión). Ambas alcanzan aproximadamente 26,5–26,7 fps en un iPhone 17 Pro con chip A19 Pro. El repositorio ocupa 0,8 GB e incluye el script de conversión y verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer `vit_base_patch16_dinov3` + `DPTDecoder` (modelo base); grafo CoreML `mlprogram` |
| Parametros totales | 96,51 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen 384×512) |
| Tipos de cuantizacion | Paletización K-Means 8 bits `per_grouped_channel` (`group_size=64`, LUT8) con DPT/cabeza en FP16; variante FP16 completa (`divisor=8`) |
| Idiomas soportados | no disponible (no aplica, tarea de visión) |
| Licencia | `apple-amlr` (Apple Machine Learning Research Model License) |
| Formato de pesos | `.mlpackage` y `.mlmodelc` (CoreML) |

## Arquitectura y entrenamiento

El modelo base `apple/DepthPro2-B` emplea un backbone ViT de DINOv3 (`vit_base_patch16_dinov3`) de 12 bloques con parches de 16×16, acoplado a un decodificador DPT que reconstruye un mapa de profundidad métrica inversa. La conversión a CoreML preserva esa topología y la adapta al grafo `mlprogram` de CoreML para ejecución en ANE. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens o si hubo etapas de RLHF/DPO; esos datos corresponden al modelo base de Apple y no se detallan en la información proporcionada.

La innovación técnica de esta conversión es doble. Por un lado, el ajuste del factor de escala `divisor` de 16 a 8 para evitar el subdesbordamiento a cero (Flush-To-Zero) en FP16 de las varianzas superficiales de `LayerNorm`; el autor documenta que la varianza residual de los 12 bloques abarca ocho órdenes de magnitud y que el `divisor=16` de V2 llevaba `b00.n1` a 1,10e-5, por debajo del mínimo normal FP16. Por otro, la protección selectiva de atención alineada con Apple: centrado de claves y `divided_attention` (`logit_divisor=64.0`) solo en el bloque 0, dejando los bloques 1 a 11 con `F.scaled_dot_product_attention` nativo. La paletización LUT8 evita que las 48 operaciones lineales del ViT caigan a CPU, algo que ocurría con la cuantización lineal `per_block(32)` (residencia ANE del 99,4 % al 72,8 %).

## Capacidades

- Estimación de profundidad monocular métrica (profundidad inversa) a partir de una imagen RGB.
- Salida en `float32` con mapa de profundidad por píxel.
- Ejecución nativa en Apple Neural Engine con entrada de copia cero vía `CVPixelBuffer` (`ImageType`).
- Inferencia en tiempo real en dispositivo: 26,5–26,7 fps en iPhone 17 Pro (A19 Pro).
- Dos variantes de precisión: paletizada de 8 bits (menor tamaño) y FP16 (mayor fidelidad numérica).
- Compatibilidad con iOS 18+ y macOS 15+ mediante CoreML `mlprogram`.
- No soporta tool calling, agentes, texto, código, matemáticas ni capacidades multilingües: es un modelo puramente visual de profundidad.

## Casos de uso

- Escaneo 3D y reconstrucción de escenas en apps iOS: el modelo genera mapas de profundidad métrica por fotograma a 26,7 fps, suficientes para reconstrucción en tiempo real con la cámara del iPhone.
- Realidad aumentada: la profundidad métrica permite oclusión correcta de objetos virtuales sobre el mundo real, con latencia de 37,51 ms por inferencia en ANE.
- Modo retrato y desenfoque selectivo: la salida de profundidad permite segmentar primer plano y fondo para aplicar bokeh computacional en la app de cámara.
- Navegación asistida y detección de obstáculos: la profundidad monocular sirve para estimar distancias relativas en apps de accesibilidad, ejecutándose en el propio dispositivo sin enviar imágenes a la nube.
- Procesamiento por lotes en macOS: la variante FP16 ofrece mayor SNR (+6 a +12 dB) para pipelines de investigación que priorizan precisión sobre tamaño de app.
- Robótica y drones con Apple Silicon: la conversión CoreML permite desplegar el modelo en hardware Apple embebido para percepción de profundidad de bajo consumo.
- Edición fotográfica con mapas de profundidad: la salida permite aplicar efectos de reenfoque o sustitución de fondo en apps de edición, con la ventaja de la privacidad del procesamiento local.

## Benchmarks y rendimiento

Datos medidos en un iPhone 17 Pro físico (A19 Pro) con entrada `CVPixelBuffer` respaldada por `IOSurface`, `reshapeFrequency = .infrequent` y `outputBackings` (6/6 aciertos de copia cero). La precisión se evalúa contra PyTorch FP32 puro `DepthPro2.infer()`.

| Variante | Tamano `.mlmodelc` | Unidades de cómputo | Residencia ANE | Carga en frío | Mediana en caliente | `phys_footprint` de app (Δ) |
|---|---:|---|---:|---:|---:|---:|
| V3 384×512 LUT8_g64 | 104,35 MB | `.cpuAndNeuralEngine` | 99,4 % | 4,80 s | 37,51 ms (26,7 fps) | 100,7 MB (−5,7 MB) |
| V3 384×512 LUT8_g64 | 104,35 MB | `.cpuAndGPU` | — | 211 ms | 53,94 ms (18,5 fps) | 266,1 MB (+168,4 MB) |
| V3 384×512 FP16 | 184,71 MB | `.cpuAndNeuralEngine` | 99,4 % | 4,74 s | 37,78 ms (26,5 fps) | 88,5 MB (+4,3 MB) |
| V3 384×512 FP16 | 184,71 MB | `.cpuAndGPU` | — | 300 ms | 51,98 ms (19,2 fps) | 283,3 MB (+197,8 MB) |

Métricas de precisión multi-escena (V2 frente a V3): la paletización LUT8_g64 mejora la SNR en escenas no vistas en +8,9 dB y reduce el error relativo p99 del 28,13 % al 5,88 %. El ajuste de `divisor` de 16 a 8 aporta de +5,0 a +6,5 dB en ANE. La variante FP16 mantiene 26,5 fps con +4,3 MB de RAM y ofrece de +6 a +12 dB de SNR frente a la paletizada.

## Requisitos de hardware

- VRAM/RAM: la variante LUT8 ocupa 104,35 MB en disco y 100,7 MB de `phys_footprint` en app; la FP16 ocupa 184,71 MB en disco y 88,5 MB en app.
- GPU/dispositivos recomendados: iPhone 17 Pro (A19 Pro) para las cifras publicadas; cualquier dispositivo Apple con ANE e iOS 18+/macOS 15+ (Apple Silicon) debería ejecutar el grafo, aunque el rendimiento no está medido en la información disponible.
- Cabe en hardware de consumo Apple: sí, está diseñado específicamente para ANE de iPhone y Mac con Apple Silicon.
- Despliegue: CoreML nativo (`mlprogram`, `.mlpackage`/`.mlmodelc`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 37,51 ms (26,7 fps) en ANE con LUT8; 53,94 ms (18,5 fps) en `.cpuAndGPU`; carga en frío de 4,80 s en ANE frente 211 ms en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Residencia ANE | Licencia | Formato |
|---|---|---|---|---|---|
| DepthPro2-B CoreML V3 LUT8 (este) | 96,51 M | imagen 384×512 | 99,4 % | `apple-amlr` | CoreML |
| DepthPro2-B CoreML V3 FP16 (este) | 96,51 M | imagen 384×512 | 99,4 % | `apple-amlr` | CoreML |
| DepthPro2-B CoreML V2 (predecesor) | 96,51 M | imagen 384×512 | no disponible | `apple-amlr` | CoreML |
| `apple/DepthPro2-B` (original) | 96,51 M | imagen (resolución nativa) | no aplica | `apple-amlr` | PyTorch |

No se dispone de datos de benchmarks de otros modelos de profundidad monocular en la información proporcionada, por lo que la comparación se limita a las variantes del propio modelo y su original.

## Limitaciones y advertencias

- Licencia `apple-amlr`: restringida a investigación científica no comercial y desarrollo académico; no apta para uso comercial sin autorización.
- El modelo es una conversión de terceros (twn39), no oficial de Apple; la validez de las optimizaciones depende del script incluido y no está respaldada por Apple.
- Solo estima profundidad monocular; no ofrece texto, código, razonamiento ni capacidades multilingües.
- La resolución de entrada está fijada a 384×512 (4:3); otras relaciones de aspecto requieren reescalado y pueden degradar la precisión.
- La variante paletizada introduce error de cuantización (p99 del 5,88 % en escenas no vistas); para aplicaciones sensibles a la precisión se recomienda la FP16.
- La carga en frío en ANE es de 4,80 s, lo que puede afectar al arranque de la app si no se precarga el modelo.
- No se documentan sesgos ni tasas de alucinación específicas; al ser un modelo de visión, el riesgo principal es el error de profundidad en escenas extremas (sobreexpuestas, poca luz), que el autor reporta haber auditado pero sin cifras completas en el extracto disponible.
- Requiere iOS 18+ o macOS 15+; no funciona en versiones anteriores.

## Enlaces

- Hugging Face: https://huggingface.co/twn39/DepthPro2-B-CoreML
- Modelo base: https://huggingface.co/apple/DepthPro2-B
- Repositorio oficial de Apple (referenciado en la model card): `ml-depth-pro-2/demo/export`
- Licencia: archivo `LICENSE` del repositorio (Apple Machine Learning Research Model License)
- Script de conversión y verificación: `convert_depthpro2_b_coreml_v3.py` incluido en el repositorio
