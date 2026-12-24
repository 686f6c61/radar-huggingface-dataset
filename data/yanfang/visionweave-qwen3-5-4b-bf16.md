# YanFang/VisionWeave-Qwen3.5-4B-BF16

## Resumen
VisionWeave-Qwen3.5-4B es un finetune no oficial de Qwen/Qwen3.5-4B desarrollado por el usuario YanFang, orientado a la compresión de tokens visuales en tareas image-text-to-text. El modelo introduce un router entrenado que examina cada bloque elegible de 2 × 2 tokens visuales y decide si reenvía los cuatro tokens originales o un único token agrupado (pooled) al modelo de lenguaje, en función de una puntuación con umbral por defecto de 0,5. Es un export de inferencia en BF16 del checkpoint final de la etapa 3, paso 1.625.

El problema que resuelve es el coste de contexto derivado de la codificación visual: en lugar de entregar todos los tokens de imagen o vídeo al LLM, el router agrupa selectivamente los bloques con menor carga informativa. Según la propia evaluación del autor, este mecanismo reduce los tokens visuales entre un 21,28 % y un 45,81 % según la modalidad, con pérdidas de precisión muy contenidas en imagen y ligeras ganancias en vídeo. El repositorio ocupa 9,5 GB y contiene cinco shards SafeTensors con 867 tensores (862 en BF16 y 5 en FP32), junto con tokenizer, plantilla de chat y procesadores.

El interés actual del modelo está en su enfoque de enrutamiento visual adaptativo aplicado a un modelo base de 4B, y en que ofrece un runtime propio y un fork fijado de SGLang para gestionar el routing y las posiciones visuales `routed_native`. El modelo base declarado es Qwen/Qwen3.5-4B, con relación `finetune`.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Finetune de Qwen3.5-4B con router de enrutamiento de tokens visuales (compresión por bloques 2 × 2) |
| Parametros totales | No disponible (el conteo de parámetros del repositorio no está verificado; el repo ocupa 9,5 GB y los shards unos 8,83 GiB) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible para inferencia; en entrenamiento se usaron secuencias sin empaquetar de hasta 24.576 tokens |
| Tipos de cuantizacion | BF16 (862 tensores) y FP32 (5 tensores) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | SafeTensors (5 shards) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-4B y añade un mecanismo de compresión de tokens visuales con dos componentes entrenables: un pooler visual y un router con cabeza de puntuación. Para cada bloque elegible de 2 × 2 tokens visuales, el router calcula una puntuación y, si alcanza el umbral por defecto de 0,5 (bias calibrado ya integrado en los pesos), sustituye los cuatro tokens por un único token agrupado; en caso contrario, reenvía los cuatro originales. Este enrutamiento se integra en el runtime mediante posiciones visuales `routed_native`, soportadas por el fork fijado de SGLang incluido en el repositorio.

El entrenamiento se dividió en tres etapas con un profesor congelado (copia del modelo base) y supervisión mediante KL forward sobre los 512 tokens de mayor probabilidad del profesor, con temperatura 1. La etapa 1 actualizó solo el pooler visual (5.257 actualizaciones, batch global de 32 secuencias empaquetadas). La etapa 2 entrenó router y cabeza de puntuación con routing suave, KL forward y una pérdida de equilibrio por ejemplo con coeficiente 0,02 (2.500 actualizaciones, batch global de 64). La etapa 3 actualizó pooler y todo el modelo de lenguaje, incluidas embeddings y pesos de salida atados, con routing duro y KL forward (1.625 actualizaciones, batch global de 512 trayectorias, una época sobre 831.585 trayectorias únicas). Se emplearon 32 GPU H20, 16 pasos de acumulación de gradiente, cómputo BF16, pesos entrenables y estados del optimizador en FP32, con un presupuesto de 2.048 tokens visuales nativos por imagen y hasta 32 fotogramas de vídeo.

## Capacidades
- Generación de texto y razonamiento multimodal a partir de imágenes (pipeline image-text-to-text).
- Comprensión de vídeo: la evaluación cubre benchmarks de vídeo con muestreo a 2 fps y hasta 64 fotogramas.
- Enrutamiento adaptativo de tokens visuales con umbral configurable (`--route-threshold`, por defecto 0,5) y presupuesto de tokens de imagen configurable (`--image-tokens 4096` en el ejemplo de arranque).
- Modo de razonamiento con thinking activable: la evaluación usa thinking desactivado en ocho configuraciones de imagen y activado en seis configuraciones de razonamiento; el cliente de ejemplo emplea decodificación greedy con thinking deshabilitado.
- OCR y traducción de vídeo: la evaluación incluye 50 preguntas de VideoOCR con traducción evaluadas con un extractor de respuestas denso Qwen3.8-27B.
- Tareas de razonamiento visual sobre gráficos y documentos: se reportan resultados en MMMU-Pro vision-only y CharXiv reasoning.
- Servido como endpoint HTTP local mediante el runtime `visionweave.serve` con asignación separada de GPUs para encoder y modelo de lenguaje.

## Casos de uso
- Atención al cliente multimodal: el modelo puede procesar capturas o fotos adjuntas en conversaciones multiturno con menos tokens visuales que el base (hasta un 21,28 % de ahorro en configuración `exact512`), lo que reduce la presión sobre la caché del LLM en sesiones largas.
- Análisis de documentos y gráficos: las puntuaciones en CharXiv reasoning (68,80 con un 15,33 % de ahorro de tokens en `native4096`) lo hacen adecuado para responder preguntas sobre figuras y diagramas en un despliegue con presupuesto de contexto ajustado.
- Procesamiento de vídeo para clasificación y descripción: con un 45,81 % de tokens visuales ahorrados en configuración `exact512` y hasta 32 fotogramas por muestra, encaja en pipelines de análisis de clips donde el coste por fotograma es el cuello de botella.
- OCR y traducción de vídeo: la evaluación específica de 50 preguntas de VideoOCR con traducción demuestra uso directo en extracción de texto en pantalla y subtitulado, aunque la evaluación usó un extractor externo para extraer respuestas.
- Investigación en compresión de tokens visuales: el repositorio, el runtime y el script de verificación permiten reproducir la evaluación y medir el compromiso entre ahorro de tokens y precisión con umbrales alternativos.
- Prototipado de asistentes sobre imagen en una sola máquina de dos GPU: el arranque de ejemplo asigna el encoder a la GPU 0 y el LLM a la GPU 1, con servidor HTTP local y cliente de prueba sobre JPEG o PNG.
- Evaluación comparativa de razonamiento visual con thinking activado: las seis tareas de razonamiento con ajustes de generación coincidentes arrojan 70,45 frente a 71,26 del base, útil como referencia para decidir si activar el modo thinking en producción.

## Benchmarks y rendimiento
| Suite | Entrada | Preguntas | Base Qwen3.5-4B | VisionWeave | Δ | Tokens ahorrados |
|---|---:|---:|---:|---:|---:|---:|
| Imagen, 14 configuraciones | `exact512`, 512 tokens por imagen | 22.168 | 73,08 | 72,19 | -0,89 | 21,28 % |
| Imagen, 14 configuraciones | `native4096`, hasta 4.096 tokens por imagen | 22.168 | 72,58† | 78,00 | — | 23,17 % |
| Vídeo, 3 benchmarks | `exact512`, 512 tokens por paso temporal de dos fotogramas | 6.037 | 63,73 | 63,86 | +0,12 | 45,81 % |
| Vídeo, 3 benchmarks | `original`, presupuesto de píxeles por defecto | 6.037 | 63,47 | 63,53 | +0,06 | 45,16 % |

† En `native4096` la decodificación difiere: el base usó thinking en las 14 tareas y VisionWeave en las seis tareas de razonamiento; la puntuación marcada no tiene delta reportado. En las seis tareas de razonamiento con ajustes de generación coincidentes (9.400 preguntas), el base promedia 71,26 y VisionWeave 70,45 (Δ -0,81). En `native4096`, MMMU-Pro vision-only obtiene 64,80 con un 35,35 % de ahorro de tokens y CharXiv reasoning 68,80 con un 15,33 %. En vídeo `original` se usa el mismo presupuesto de píxeles con alineación de 32 píxeles para el base y 64 píxeles para VisionWeave.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita. El export pesa unos 8,83 GiB en cinco shards BF16, a lo que hay que sumar memoria para activaciones del encoder y la caché del modelo de lenguaje, según indica la propia documentación del runtime.
- GPU recomendadas: las evaluaciones y el entrenamiento se realizaron en NVIDIA H20; el arranque de ejemplo reparte encoder en la GPU 0 y modelo de lenguaje en la GPU 1, por lo que se plantea un despliegue de dos GPU.
- Cabe en GPU de consumo: no disponible (no se documenta soporte en GPU consumer ni cuantizaciones alternativas a BF16/FP32).
- Opciones de despliegue: runtime propio `visionweave.serve` con un fork fijado de SGLang; entorno probado con Linux x86-64, Python 3.12, CUDA 12.9, PyTorch 2.13.0+cu129 y Transformers 5.12.1. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El servido requiere el toolkit de desarrollo CUDA 12.9 y un compilador de C++ para kernels JIT.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VisionWeave-Qwen3.5-4B-BF16 | No disponible (finetune sobre Qwen3.5-4B) | No disponible | 72,19 en imagen `exact512`; 63,86 en vídeo `exact512` | No disponible | Hugging Face, 80 descargas, 3 likes |
| Qwen/Qwen3.5-4B (base) | 4B según nomenclatura del autor | No disponible | 73,08 en imagen `exact512`; 63,73 en vídeo `exact512` | No disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Es una reproducción personal y no oficial; el propio autor la etiqueta como tal, por lo que no hay garantías de soporte ni de mantenimiento.
- Licencia no disponible: no se puede asumir uso comercial libre sin verificar la licencia del repositorio y la del modelo base Qwen/Qwen3.5-4B.
- Idiomas soportados no disponibles en la información proporcionada.
- Riesgo de pérdida de información visual por el enrutamiento: la comparación con el base en imagen `exact512` arroja -0,89 puntos y en las seis tareas de razonamiento con ajustes coincidentes, -0,81 puntos.
- La cifra de 78,00 en `native4096` no es directamente comparable con el base (72,58†) porque los ajustes de decodificación y thinking difieren; el autor no reporta delta para esa fila.
- La evaluación empleó un extractor de respuestas externo (Qwen3.8-27B) en tareas de imagen seleccionadas y como sustituto del juez oficial en 50 preguntas de VideoOCR con traducción.
- El despliegue depende de un fork fijado de SGLang y de kernels JIT compilados en tiempo de ejecución, lo que añade complejidad de infraestructura y no se documenta compatibilidad con otros motores.
- La ventana de contexto de inferencia no está documentada; solo se conoce el límite de entrenamiento de 24.576 tokens.
- Riesgo de alucinación: no se han publicado mediciones específicas en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/YanFang/VisionWeave-Qwen3.5-4B-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Informe de benchmarks: BENCHMARK_RESULTS.en.md (incluido en el repositorio)
- Guía de inferencia: inference/README.md (incluida en el repositorio)
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli#download-to-a-local-folder
- Paper referenciado en las etiquetas: arXiv:2610.07987
