# smdesai/ml-depth-pro-2

## Resumen

`smdesai/ml-depth-pro-2` es un repositorio de pesos preconvertidos al formato propietario `.dp2m` para inferencia Metal nativa en Apple Silicon, derivados de los cuatro checkpoints oficiales de Depth Pro 2 de Apple Machine Learning Research (`DepthPro2-S`, `-B`, `-L` y `-H`). Depth Pro 2 es una familia de modelos de estimación de profundidad métrica monocular y de vídeo en streaming, distribuidas por Apple bajo su licencia de investigación AMLRA. El repositorio no entrena ni modifica el modelo: aplica transformaciones deterministas de empaquetado de pesos (precisión mixta FP16/FP32, reordenado de convoluciones a layout KHOI para kernels implicit-GEMM y fusión algebraica de deconvoluciones en los bloques de fusión DPT) para ejecutar los modelos directamente sobre `MTLBuffer` sin conversión en tiempo de ejecución.

Los tamaños abarcan desde 25 M de parámetros (variante S, fichero de 47,1 MiB) hasta 872 M (variante H, 1.666,9 MiB), cubriendo un rango que permite desde prototipado en un MacBook hasta aplicaciones de vídeo de mayor exigencia. La relevancia práctica es que simplifica el despliegue local de Depth Pro 2 en plataformas Apple Silicon: se descarga un binario por variante y se carga en memoria sin necesidad de Python ni de frameworks de deep learning, algo interesante para pipelines de visión en el dispositivo (por ejemplo, RA, reconstrucción 3D o segmentación guiada por profundidad).

El modelo no es un LLM: es un modelo de visión para profundidad métrica, y no incluye tokenizador, chat, tool calling ni capacidades de generación de texto. El autor del repositorio (`smdesai`) es un tercero que redistribuye derivados; el modelo original procede de Apple.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con decoder DPT (Depth Pro 2); no disponible más detalle en la documentación disponible |
| Parámetros totales | 25 M (S), 98 M (B), 336 M (L), 872 M (H) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantización | No disponible como cuantización tipo GGUF; empaquetado FP16/FP32 mixto en `.dp2m` |
| Idiomas soportados | No disponibles (las etiquetas del repo indican "no disponibles"; no aplica en sentido estricto) |
| Licencia | Apple Machine Learning Research Model License Agreement (Uso no comercial y académico) |
| Formato de pesos | `.dp2m` (binario propietario para Metal; no safetensors, no GGUF) |

Tabla por variante de peso:

| Fichero | Checkpoint base | Parámetros | MLP | Decoder dim | Tamaño | Fidelidad vs. FP32 (854×480, w=4) |
|---|---|---:|---|---:|---:|---|
| `depthpro2-s.dp2m` | apple/DepthPro2-S | 25 M | GELU | 64 | 47,1 MiB | MAE 8e-6 a 1e-5; MedRel 0,003%-0,006%; Corr 0,999999-1,000000 |
| `depthpro2-b.dp2m` | apple/DepthPro2-B | 98 M | GELU | 128 | 185,5 MiB | MAE 3e-6 a 4e-6; MedRel 0,002%-0,004%; Corr 1,000000 |
| `depthpro2-l.dp2m` | apple/DepthPro2-L | 336 M | GELU | 256 | 639,4 MiB | MAE 2e-6 a 5e-6; MedRel 0,002%-0,005%; Corr 1,000000 |
| `depthpro2-h.dp2m` | apple/DepthPro2-H | 872 M | SwiGLU | 256 | 1.666,9 MiB | MAE 2e-6 a 4e-6; MedRel 0,001%-0,006%; Corr 1,000000 |

## Arquitectura y entrenamiento

Depth Pro 2 se presenta como una familia de modelos de profundidad métrica monocular y de vídeo en streaming con consistencia temporal, publicado en arXiv:2611.26603 ("Depth Pro 2: Sharp and Temporally Consistent Metric Monocular Depth"), con autores de Apple y de la Universidad de Ciencias Aplicadas de Salzburgo (entre ellos Peiyun Hu, Marko Mihajlovic, Lyndon Duong, Lahav Lipson, Wei Dong, Amaël Delaunoy, Stephan R. Richter y Vladlen Koltun). Los checkpoints originales de Apple están en formato FP32/BF16 safetensors; esta conversión no reentrena el modelo, sólo aplica transformaciones de empaquetado de pesos.

Las transformaciones técnicas documentadas son: empaquetado de precisión mixta (las lineales del transformer `qkv`, `proj`, `fc1`, `fc2`, las proyecciones de reensamblaje DPT y las convoluciones 3×3 del decoder DPT se almacenan en IEEE FP16; embeddings de parche, LayerNorm, LayerScale, prefix tokens, sesgos y cabezas de profundidad inversa se mantienen en FP32); transposición de las convoluciones 3×3 al layout KHOI `[9, C_out, C_in]`; desempaquetado de deconvoluciones 2×2 y 4×4 a matrices GEMM pixel-shuffle `[scale² × C_out, C_in]`; fusión algebraica en cada uno de los cuatro bloques de fusión DPT de `deconv (2×2, stride=2)` y `out_conv (1×1)` en una única matriz `deconv_out` y sesgo; y, en la variante H (SwiGLU), concatenación de `fc1_g` y `fc1_x` a lo largo de la dimensión de canales. El contenedor `.dp2m` v1 tiene un header binario: `DP2M` (4 bytes), longitud `uint32` little-endian del header JSON, metadata JSON UTF-8 con arquitectura y tabla de offsets/formas/dtypes, y a partir de `align64(8+L)` un payload de tensores alineado a 64 bytes listo para `MTLBuffer`.

El detalle del entrenamiento (tokens de datos, composición del dataset, uso de RLHF/DPO, fases de preentrenamiento) no está descrito en la información disponible; se remite al paper arXiv:2611.26603 para el detalle arquitectónico y de entrenamiento.

## Capacidades

- Estimación de profundidad métrica monocular (una única imagen) en unidades métricas, con un rango de tamaños S/B/L/H que permite ajustar precisión frente a coste de inferencia.
- Estimación de profundidad en vídeo en streaming, con consistencia temporal según la model card de Depth Pro 2 ("streaming video metric depth").
- Inferencia nativa en Apple Silicon vía Metal (`MTLBuffer`), sin framework de deep learning intermedio.
- Funciona con distintos tamaños de entrada (el ejemplo de verificación usa 854×480 con `w=4`); el detalle exacto de configuración de inferencia no se documenta aquí.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni capacidades de chat: no es un modelo de lenguaje.
- Capacidades multilingües no aplicables (modelo de visión).

## Casos de uso

- Captura de profundidad en el dispositivo en macOS/iOS (procesos nativos en Swift/Objective-C con Metal): la conversión a `.dp2m` permite cargar el modelo directamente en un `MTLBuffer` sin Python, lo que facilita su integración en apps de cámara o de fotografía computacional.
- Realidad aumentada y mixta: para insertar objetos virtuales con occlusión convincente en vídeo en streaming, la variante H (872 M) aporta la mayor capacidad de la familia con precisión numérica indistinguible del FP32 de referencia según la tabla del repo (MAE ~2e-6 a 4e-6, Corr 1,000000).
- Reconstrucción 3D y fotogrametría a partir de vídeo: al estar orientado a profundidad métrica tintas y consistencia temporal, Depth Pro 2 encaja en pipelines de reconstrucción de escena sin necesidad de escala manual, empleando la variante L o H según el arsenal de GPU disponible.
- Segmentación y recorte guiados por profundidad en pipelines de edición: las salidas de profundidad métrica se pueden usar para separar primer plano y fondo, generar mapas de desenfoque sintético o refinar máscaras de segmentación, usando la variante S (25 M, 47,1 MiB) para carga muy rápida.
- Vídeo de consumo en un MacBook con Apple Silicon: la variante S o B cabe en memoria unificada con margen amplio, lo que permite estimar profundidad en tiempo real junto con otros procesos de cámara sin ocupar la GPU al completo.
- Investigación académica y prototipado en visión por computador: al ser investigación no comercial, la variante L (336 M) ofrece un punto medio para experimentos con modelos de profundidad en datasets de vídeo, evitando la gestión de conversiones en Python.
- Sistemas de navegación o control robótico en simulación y laboratorio: la profundidad métrica se puede alimentar a planificadores de trayectorias o mapas de obstáculos en entornos controlados, con la advertencia de la licencia no comercial.
- Control de calidad en visión industrial (prototipo): la variante B (98 M) resulta adecuada para tareas de medida de distancia aproximada en líneas de producción en laboratorio, siempre que el uso experimental lo permita la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas estándar (por ejemplo MMLU, HumanEval o GSM8K, que no aplican a un modelo de visión) en la información disponible. Lo que sí aparece es una verificación numérica de fidelidad de la conversión frente a la referencia FP32 del modelo original, en una resolución de 854×480 con `w=4`:

| Variante | MAE vs. referencia FP32 | MedRel vs. referencia FP32 | Correlación |
|---|---|---|---|
| S (25 M) | 0,000008–0,000010 | 0,003%–0,006% | 0,999999–1,000000 |
| B (98 M) | 0,000003–0,000004 | 0,002%–0,004% | 1,000000 |
| L (336 M) | 0,000002–0,000005 | 0,002%–0,005% | 1,000000 |
| H (872 M) | 0,000002–0,000004 | 0,001%–0,006% | 1,000000 |

Estas cifras miden únicamente la fidelidad de la conversión de pesos frente a FP32, no la calidad absoluta de la profundidad respecto a un ground truth. Para métricas de calidad de estimación de profundidad, se remite a la publicación arXiv:2611.26603, que no se incluye en la información proporcionada.

## Requisitos de hardware

- Inferencia sólo en Apple Silicon (específicamente kernels Metal; el repositorio está etiquetado con `apple-silicon` y `metal`).
- Tamaños de peso: S 47,1 MiB; B 185,5 MiB; L 639,4 MiB; H 1.666,9 MiB. Con memoria unificada, la variante S cabe en cualquier Mac moderno con holgura, B y L en equipos con 16 GB o más, y H en equipos con 16–32 GB o más de memoria unificada (la memoria real en ejecución es mayor que el tamaño del fichero por los buffers intermedios, que no se detallan).
- GPU recomendadas: Apple M1/M2/M3/M4 (base, Pro, Max o Ultra) con soporte Metal; los modelos de mayor capacidad, especialmente H, se benefician de las variantes Max y Ultra por su mayor ancho de banda de memoria.
- No cabe en GPUs NVIDIA ni AMD en su formato `.dp2m`: la conversión está orientada a Metal. Para esas plataformas habría que recurrir a los checkpoints originales safetensors de Apple (no incluidos aquí).
- Opciones de despliegue: carga directa de buffers Metal (`MTLBuffer`) desde Swift/Objective-C o desde un runtime propio; no se documentan integraciones listas para vLLM, llama.cpp, Ollama o TGI, que además no son las herramientas típicas para un modelo de profundidad.
- Latencia y throughput: no se publican mediciones de latencia ni de frames por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Formato / plataforma | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Depth Pro 2 S (esta conversión) | 25 M | Profundidad métrica monocular y vídeo | `.dp2m` (Metal) | AMLRA, no comercial | Este repo |
| Depth Pro 2 B | 98 M | Idem | `.dp2m` (Metal) | AMLRA, no comercial | Este repo |
| Depth Pro 2 L | 336 M | Idem | `.dp2m` (Metal) | AMLRA, no comercial | Este repo |
| Depth Pro 2 H | 872 M | Idem | `.dp2m` (Metal) | AMLRA, no comercial | Este repo |
| Depth Pro 2 original (apple/DepthPro2-*) | Iguales | Idem | safetensors FP32/BF16 | AMLRA, no comercial | Hugging Face (Apple) |
| Alternativas de terceros para profundidad monocular (por ejemplo Depth Anything, MiDaS, Zoedepth) | No disponible en esta búsqueda | Profundidad | variable | variable | No disponible en la información proporcionada |

No se dispone de datos numéricos comparativos frente a esos modelos alternativos; la única comparación cuantitativa publicada en el repositorio es la fidelidad de la conversión `.dp2m` frente a FP32 de Depth Pro 2, mostrada más arriba.

## Limitaciones y advertencias

- Licencia apple-amlr: uso restringido a investigación científica no comercial y desarrollo académico. Cualquier uso comercial requiere permiso explícito de Apple; conviene revisar `LICENSE` en el repositorio antes de integrarlo.
- Es una conversión de pesos de terceros (`smdesai`), no una publicación oficial de Apple; aunque las transformaciones están documentadas y verificadas numéricamente frente a FP32, el mantenimiento y soporte no son responsabilidad de Apple.
- Modelo de visión, no de lenguaje: no ofrece texto, razonamiento, chat, tool calling ni agentes; no debe evaluarse frente a modelos tipo LLM.
- Sólo ejecutable en Apple Silicon con Metal; no es portable a CUDA, ROCm ni CPU sin volver a convertir desde los checkpoints originales.
- Riesgo de alucinación en el sentido de artefactos de profundidad: como todo modelo de profundidad monocular, puede producir geometrías plausibles pero incorrectas en superficies sin textura, reflejos, transparencias, objetos finos o escenas fuera de la distribución de entrenamiento.
- Sesgos de dominio: no se detallan en la información disponible; se recomienda validar en el dominio de aplicación concreto antes de producción.
- No se indica precisión de calibración métrica absoluta ni rangos de distancia soportados; conviene medir en datos propios.
- La variante H usa SwiGLU y canal concatenado, con un layout de pesos particular; herramientas externas que asuman checkpoints estándar de Depth Pro 2 no podrán cargar `.dp2m` directamente.
- Idiomas: no aplica; la documentación del repo no lista idiomas y las etiquetas indican "no disponibles".
- No se publican mediciones de latencia ni de throughput, por lo que las decisiones de despliegue en tiempo real deben validarse en el hardware destino.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/smdesai/ml-depth-pro-2
- Checkpoints base: https://huggingface.co/apple/DepthPro2 , https://huggingface.co/apple/DepthPro2-S , https://huggingface.co/apple/DepthPro2-B , https://huggingface.co/apple/DepthPro2-L , https://huggingface.co/apple/DepthPro2-H
- Paper (arXiv:2611.26603): https://arxiv.org/abs/2611.26603
- Licencia (AMLRA): fichero `LICENSE` en el repositorio (https://huggingface.co/smdesai/ml-depth-pro-2/blob/main/LICENSE)
- Descarga con CLI de Hugging Face: `hf download smdesai/ml-depth-pro-2 depthpro2-s.dp2m --local-dir ./models`
