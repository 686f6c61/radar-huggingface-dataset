# smdesai/ml-depth-pro-2

## Resumen

Depth Pro 2 es una familia de modelos de estimación de profundidad métrica monocular y de vídeo en streaming desarrollada por Apple Machine Learning Research. El repositorio `smdesai/ml-depth-pro-2` no contiene los pesos originales, sino conversiones a un formato binario propietario denominado `.dp2m`, empaquetado específicamente para ejecución en GPU Metal de Apple Silicon (serie M de Apple). Se incluyen las cinco variantes oficiales: cuatro modelos de profundidad (`S` de 25M, `B` de 98M, `L` de 336M y `H` de 872M parámetros) y un estimador de longitud focal y campo de visión (`focal`, 23,5M).

La relevancia de esta publicación radica en que permite ejecutar localmente, sin red y sobre hardware Apple, un pipeline completo de profundidad métrica que incluye la calibración de la focal (necesaria para obtener profundidad en unidades métricas reales en lugar de relativa). Las transformaciones aplicadas son deterministas y no implican reentrenamiento: empaquetado en precisión mixta FP16/FP32, reordenación de convoluciones a layout KHOI para kernels implicit-GEMM y fusión algebraica de capas `deconv` y `out_conv` en los bloques de fusión DPT.

El uso está restringido por la Apple Machine Learning Research Model License Agreement a investigación científica no comercial y desarrollo académico, lo que limita su adopción en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con patch embedding, reassemble DPT y decoder DPT (variantes S/B/L con MLP GELU; H con SwiGLU); cabezal de profundidad inversa y `FOVHead` en el modelo focal |
| Parametros totales | S: 25M; B: 98M; L: 336M; H: 872M; focal: 23,5M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto; entrada por imagen o fotograma de vídeo) |
| Tipos de cuantizacion | No es cuantización: empaquetado en precisión mixta FP16 (lineales del transformer, proyecciones DPT, convoluciones 3x3 del decoder) y FP32 (patch embedding, LayerNorm, LayerScale, biases, cabezal de profundidad y `FOVHead`) |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apple Machine Learning Research Model License Agreement (apple-amlr), solo investigación no comercial y desarrollo académico |
| Formato de pesos | `.dp2m` v1 (contenedor binario propietario: magic `DP2M`, cabecera JSON e tensor payload alineado a 64 bytes para carga directa en `MTLBuffer`); los checkpoints originales están en safetensors |

Dimensiones adicionales del decoder/cabezal por variante: S 64, B 128, L 256, H 256, focal 248 (`FOVHead`). Tamaños de fichero: 47,1 MiB (S), 185,5 MiB (B), 639,4 MiB (L), 1 666,9 MiB (H) y 45,5 MiB (focal).

## Arquitectura y entrenamiento

Depth Pro 2 sigue un diseño de estimación de profundidad monocular tipo transformer: un patch embedding alimenta un backbone de transformer, cuyas características se reorganizan mediante proyecciones DPT y se refinan en un decoder DPT con cuatro bloques de fusión. Cada bloque de fusión contiene una `deconv` 2x2 con stride 2 y una `out_conv` 1x1 que, en esta conversión, se han fusionado algebraicamente en una única matriz `deconv_out` más bias (equivalente en FP32). Las variantes S, B y L usan activaciones GELU en el MLP; la H usa SwiGLU y en el empaquetado concatena `fc1_g` y `fc1_x` en una matriz `[2 × M, C]`.

El modelo `focal` comparte arquitectura con un `FOVHead` (dimensión 248) que estima longitud focal y campo de visión, lo que permite convertir profundidad relativa en profundidad métrica. En cuanto a entrenamiento, el repositorio no documenta número de tokens, composición del dataset ni si hubo RLHF/DPO; el paper asociado (arXiv:2611.26603) es la referencia para esos detalles. Las transformaciones aplicadas en esta conversión son deterministas y no reentrenadas, con precisión verificada frente a la referencia FP32: MAE entre 0,000002 y 0,000010 a 854x480, error relativo mediano por debajo del 0,006 % y correlación de 0,999999 a 1,000000. El estimador focal presenta error de FoV entre 0,0004° y 0,005°, con menos del 0,01 % de error en píxeles focales en relaciones de aspecto 4:3, 3:4, 21:9 y 1:1.

## Capacidades

- Estimación de profundidad métrica monocular a partir de una sola imagen, en unidades métricas reales cuando se combina con el modelo focal.
- Estimación de profundidad en vídeo en streaming, con consistencia temporal (según el título del paper).
- Estimación de longitud focal y campo de visión (modelo `focal`).
- Pipeline de calibración de cámara: estimar FoV y usarlo para convertir profundidad relativa en métrica.
- Ejecución nativa en GPU Metal de Apple Silicon mediante carga directa de tensores en `MTLBuffer`.
- Precisión numérica verificada frente a FP32 (MAE en el orden de 1e-6 a 1e-5 y correlación ≥0,999999).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües; es un modelo puramente visual.

## Casos de uso

- Escaneo 3D en dispositivos Apple: usar `depthpro2-l.dp2m` o `depthpro2-h.dp2m` junto a `depthpro2-focal.dp2m` para obtener mapas de profundidad métrica de una escena a partir de una foto, aprovechando la ejecución Metal en macOS/iOS.
- Vídeo de realidad aumentada en tiempo real: procesar fotogramas en streaming con `depthpro2-s.dp2m` (47 MiB) para obtener profundidad temporalmente consistente y ocluir objetos virtuales delante y detrás de geometría real.
- Reconstrucción de interiores y arquitectura: generar nubes de puntos métricas de habitaciones con la variante L (336M, 639 MiB) y calibrar la escala real mediante el estimador focal.
- Telemetría en robótica de bajo consumo: integrar `depthpro2-b.dp2m` (98M) en un dron o robot con Apple Silicon para percepción de obstáculos sin depender de LiDAR, reduciendo peso y coste.
- Edición fotográfica y postproducción: usar la profundidad estimada para aplicar desenfoque sintético (bokeh) con profundidad métrica correcta, lo que permite simular aperturas de diafragma físicamente coherentes.
- Investigación académica en percepción 3D: comparar variantes S/B/L/H en benchmarks de profundidad monocular con precisión reproducible frente a FP32, facilitando la evaluación de compromisos tamaño/precisión.
- Prototipado de interfaces de accesibilidad: generar mapas de profundidad para describir obstáculos a usuarios con discapacidad visual en aplicaciones de móvil Apple, sin salida a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (por ejemplo, MMLU, HumanEval o GSM8K no aplican a un modelo de profundidad) en la información disponible. La única métrica proporcionada es la fidelidad numérica de la conversión frente a la referencia FP32:

| Variante | Entrada | MAE | Error relativo mediano | Correlación |
|---|---|---|---|---|
| S (25M) | 854x480 w=4 | 0,000008–0,000010 | 0,003 %–0,006 % | 0,999999–1,000000 |
| B (98M) | 854x480 w=4 | 0,000003–0,000004 | 0,002 %–0,004 % | 1,000000 |
| L (336M) | 854x480 w=4 | 0,000002–0,000005 | 0,002 %–0,005 % | 1,000000 |
| H (872M) | 854x480 w=4 | 0,000002–0,000004 | 0,001 %–0,006 % | 1,000000 |
| focal (23,5M) | 4:3, 3:4, 21:9, 1:1 | error FoV 0,0004°–0,005° | <0,01 % en píxeles focales | no disponible |

No hay comparación con otras variantes de Depth Pro 2 ni con modelos de terceros en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: 47 MiB (S), 185 MiB (B), 639 MiB (L), 1 667 MiB (H) y 45,5 MiB (focal) en pesos; hay que añadir las activaciones correspondientes a la resolución de entrada, no cuantificadas en la información disponible.
- GPU recomendadas: chips Apple Silicon con Metal (series M1 a M4 en sus variantes base, Pro, Max y Ultra); no está diseñado para GPU NVIDIA, AMD ni CUDA.
- Encaje en consumer GPU: sí, en cualquier Mac con Apple Silicon; el modelo H (1,7 GiB de pesos) cabe con holgura incluso en configuraciones de 16 GiB de memoria unificada.
- Opciones de despliegue: ejecución nativa Metal cargando los `.dp2m` en `MTLBuffer`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje. Descarga con Hugging Face CLI (`hf download smdesai/ml-depth-pro-2`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / Entrada | Num. clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth Pro 2 (S/B/L/H) | 25M–872M | imagen y vídeo en streaming | 5 variantes + focal | apple-amlr (no comercial) | smdesai/ml-depth-pro-2 y checkpoints Apple en HF |
| Depth Pro (v1, Apple) | no disponible en la información | imagen estática | no disponible | apple-amlr | HF (apple/DepthPro) |
| MiDaS / DPT (Intel ISL) | 100M–400M | imagen estática | varias | MIT (según variante) | HF y GitHub |
| Depth Anything (v1/v2) | 25M–1,3B | imagen estática y vídeo | varias | Apache 2.0 / licencias por variante | HF y GitHub |

Los datos de Depth Pro v1, MiDaS/DPT y Depth Anything no se han extraído de la información proporcionada en esta ficha y deben verificarse antes de usarse en una decisión técnica. Las ventajas diferenciales documentadas aquí para Depth Pro 2 son la consistencia temporal en vídeo, la estimación de focal acoplada y la disponibilidad de binarios optimizados para Metal.

## Limitaciones y advertencias

- Licencia `apple-amlr`: uso restringido a investigación científica no comercial y desarrollo académico; no se permite uso comercial sin acuerdo adicional con Apple.
- Los `.dp2m` son una conversión de terceros (`smdesai`) de los checkpoints oficiales; el autor original no respalda el formato ni las optimizaciones.
- Formato propietario `.dp2m` v1 sin soporte en librerías estándar (PyTorch, ONNX, GGUF); requiere un runtime específico con carga en `MTLBuffer`.
- Solo ejecutable en Apple Silicon con Metal; no portable a CUDA, ROCm ni CPU pura.
- Sesgos conocidos: no documentados en la información disponible. Todo modelo de profundidad monocular hereda sesgos de los datasets de entrenamiento (escenas, iluminación y objetos poco representados).
- Riesgo de alucinación geométrica: como todo estimador monocular, puede producir profundidades plausibles pero incorrectas en superficies reflectantes, transparentes, texturas repetitivas o escenas fuera de distribución.
- No es un modelo de lenguaje: no procesa prompts ni texto, y no dispone de etiquetas think ni modo de razonamiento.
- El repositorio tiene 0 descargas y 1 like en el momento de la indexación, lo que sugiere un uso muy limitado y poca validación comunitaria.
- La precisión reportada se mide solo a 854x480; el comportamiento a resoluciones mayores no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smdesai/ml-depth-pro-2
- Repositorio oficial Apple Depth Pro 2: https://huggingface.co/apple/DepthPro2
- Checkpoints base citados: https://huggingface.co/apple/DepthPro2-S, https://huggingface.co/apple/DepthPro2-B, https://huggingface.co/apple/DepthPro2-L, https://huggingface.co/apple/DepthPro2-H, https://huggingface.co/apple/DepthPro2-focal
- Paper: https://arxiv.org/abs/2611.26603
- Licencia (en el propio repositorio): LICENSE (Apple Machine Learning Research Model License Agreement)
