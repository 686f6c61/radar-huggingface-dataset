# tysirai/ResNet-CTC-STR

## Resumen

ResNet-CTC-STR es un modelo de reconocimiento de texto en escena (Scene Text Recognition, STR), es decir, un sistema de visión por computador que transcribe el texto presente en imágenes naturales (carteles, matrículas, señales, capturas de pantalla). Lo desarrolla el usuario tysirai y se publica en Hugging Face bajo licencia Apache-2.0, con un total de 44.307.653 parámetros y un repositorio de 0,2 GB. Su nombre indica la combinación de una red troncal ResNet con una cabeza de decodificación CTC (Connectionist Temporal Classification), un diseño clásico para secuencias de longitud variable sin necesidad de alineamientos explícitos.

El modelo se entrenó sobre los conjuntos sintéticos MJSynth y SynthText, habituales en la literatura de STR, y se evalúa en los benchmarks estándar del área (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los subconjuntos de Union14M-L). Con 44 millones de parámetros, es un modelo ligero, apto para despliegue en CPU o GPU de gama baja, y su relevancia actual reside en ofrecer una alternativa compacta y de licencia permisiva frente a los grandes modelos multimodales, que son mucho más costosos para una tarea tan específica.

La ficha se basa exclusivamente en la información publicada en el repositorio de Hugging Face y en los resultados declarados por el autor en el model-index (no verificados). No se dispone de detalles sobre la arquitectura interna, el preprocesado o el proceso de entrenamiento más allá de lo mencionado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet + CTC (según el nombre del modelo; detalles internos no disponibles) |
| Parámetros totales | 44.307.653 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (presumiblemente latino/inglés por los datasets de entrenamiento, sin confirmar) |
| Licencia | Apache-2.0 (código y pesos); licencia de los datos de entrenamiento: desconocida |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El nombre del modelo sugiere una red convolucional ResNet como extractor de características visuales seguida de una capa de decodificación CTC, un esquema ampliamente utilizado en reconocimiento de texto en escena por su capacidad de alinear secuencias de caracteres de longitud variable sin anotaciones a nivel de carácter. No se publican en la model card detalles sobre la profundidad de la ResNet, el número de capas, el tamaño de las imágenes de entrada, el vocabulario de salida ni la estrategia de aumento de datos.

El entrenamiento se realizó sobre MJSynth y SynthText, dos datasets sintéticos generados por composición de texto sobre fondos, que cubren una gran variedad de fuentes, colores y distorsiones. No se indica el número de tokens ni de imágenes procesadas, ni si hubo fases de ajuste fino supervisado, RLHF/DPO (no aplicable a esta tarea) u otras innovaciones técnicas. La licencia de los datos de entrenamiento figura como "unknown" en los metadatos del autor.

## Capacidades

- Reconocimiento de texto en escena: transcribe cadenas de texto contenidas en imágenes naturales (imágenes a texto).
- Manejo de secuencias de longitud variable gracias a la decodificación CTC.
- Reconocimiento de texto en imágenes sintéticas y en fotografías de escenas reales, según los benchmarks declarados.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No se documenta capacidad multilingüe explícita; el vocabulario y los idiomas soportados no están disponibles.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni otras capacidades multimodales más allá de la lectura de texto en imagen.

## Casos de uso

- Digitalización de documentos escaneados: el modelo puede transcribir líneas de texto en imágenes de documentos, lo que permite alimentar pipelines de OCR con un componente ligero y de licencia permisiva.
- Lectura de matrículas y señalización: útil en sistemas de control de accesos o logística, donde la ventana de contexto no es un factor y el tamaño reducido del modelo (44 M de parámetros) permite despliegue en dispositivos de borde.
- Extracción de texto en capturas de pantalla: para aplicaciones de accesibilidad o automatización de interfaces, el modelo puede leer etiquetas y botones de una imagen.
- Procesamiento de imágenes de productos y comercio electrónico: transcripción de marcas, precios y etiquetas en fotografías de catálogo, con la ventaja de un coste de inferencia bajo.
- Análisis de imágenes de tráfico y movilidad: lectura de señales y paneles informativos en flotas de vehículos o sistemas de videovigilancia, donde el modelo cabe en GPUs de gama media.
- Preprocesado en pipelines de datos: como primer paso de un sistema mayor (por ejemplo, un LLM que interpreta el texto extraído), el modelo sirve para convertir imágenes en texto de forma económica.
- Investigación en STR: al ser un modelo pequeño y con licencia Apache-2.0, es adecuado como línea base reproducible para comparar arquitecturas ResNet-CTC frente a enfoques transformer.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados). La métrica "1 - NED" es uno menos la distancia de edición normalizada (cuanto más alta, mejor).

| Dataset | Word accuracy | 1 - NED |
|---|---|---|
| IIIT5K (test) | 84,2 | 94,7 |
| SVT (test) | 84,23 | 94,68 |
| IC03 (test) | 88,11 | 93,79 |
| IC13 (test) | 84,93 | 92,91 |
| IC15 (test) | 65,91 | 84,8 |
| SVTP (test) | 73,8 | 89,54 |
| CUTE80 (test) | 68,75 | 86,22 |
| SVHN (test) | 51,64 | 52,72 |
| COCO-Text-V2 (valid) | 52,5 | 70,62 |
| TextZoom (test) | 79,52 | 89,87 |
| Union14M-L curve | 6,43 | 39,68 |
| Union14M-L multi-oriented | 0,66 | 8,98 |
| Union14M-L artistic | 30,78 | 72,92 |

Los resultados en los conjuntos clásicos (IIIT5K, SVT, IC03, IC13) son razonables para un modelo de 44 M de parámetros, mientras que el rendimiento cae de forma notable en escenas difíciles (IC15, SVHN, COCO-Text-V2) y en los subconjuntos de Union14M-L, especialmente en texto multi-orientado. No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 44,3 M de parámetros en fp32 el peso ocupa aproximadamente 177 MB, y en fp16 unos 89 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; se puede ejecutar en RTX 3060, RTX 4090, A100 o H100 sin problema, aunque el modelo no aprovechará la capacidad de las GPU de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: al no documentarse el formato de exportación (solo safetensors), no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI; es probable que requiera el código de la librería `tysirai` indicada en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. Como referencia cualitativa, los sistemas de STR basados en transformer (por ejemplo, TrOCR) suelen tener decenas o cientos de millones de parámetros y mayor precisión en escenas difíciles, mientras que este ResNet-CTC apuesta por un tamaño muy reducido y licencia Apache-2.0. No se dispone de cifras concretas para establecer una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ResNet-CTC-STR | 44,3 M | no aplica | Apache-2.0 | Hugging Face |
| Alternativas STR tipo transformer | no disponible | no aplica | variable | no disponible |

## Limitaciones y advertencias

- Los resultados de los benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); deben tomarse con cautela.
- Rendimiento bajo en escenas complejas: IC15 (65,91 % de word accuracy), SVHN (51,64 %), COCO-Text-V2 (52,5 %) y, sobre todo, Union14M-L multi-oriented (0,66 %) y curve (6,43 %) indican poca robustez ante texto curvado, multi-orientado o muy degradado.
- No se documentan los sesgos del modelo ni la composición exacta del vocabulario; al entrenarse con datos sintéticos, puede fallar en dominios visuales alejados de MJSynth y SynthText.
- La licencia de los datos de entrenamiento figura como desconocida, lo que puede ser relevante para un uso comercial aunque los pesos sean Apache-2.0.
- Riesgo de alucinación: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas en imágenes borrosas o con poco contraste; no hay mecanismo de confianza documentado.
- No se dispone de información sobre idiomas soportados ni sobre el preprocesado requerido, lo que dificulta su integración en producción sin consultar el código de la librería `tysirai`.
- El pipeline no está declarado en Hugging Face y la librería es específica del autor, lo que puede limitar la compatibilidad con herramientas estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ResNet-CTC-STR
- Resultados del leaderboard STR (TysirAI str board 2026.3): https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
- Paper de referencia citado en los tags (arXiv:1904.01906): https://arxiv.org/abs/1904.01906
- Dataset MJSynth: no disponible enlace directo en la información proporcionada
- Dataset SynthText: no disponible enlace directo en la información proporcionada
