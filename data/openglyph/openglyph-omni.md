# OpenGlyph/OpenGlyph-Omni

## Resumen

OpenGlyph-Omni es un modelo multimodal de tipo imagen-a-texto especializado en el reconocimiento óptico de caracteres (OCR) de documentos chinos antiguos y material paleográfico. Lo desarrolla OpenGlyph y se presenta como un ajuste fino (finetune) sobre OpenGlyph-OCR-0, que a su vez se construye sobre Xiaomi-OCR-0 y la arquitectura Qwen3.5-0.8B. Resuelve un problema muy concreto: leer páginas completas de textos clásicos, caligrafías, inscripciones sobre hueso oracular, bronce o seda, y producir una transcripción que combine caracteres Unicode, glifos de GlyphWiki y descripciones ideográficas (IDS) para caracteres sin codificación.

El modelo integra en un único pase de codificación visual cuatro funcionalidades: lectura de página completa con soporte de disposición vertical y horizontal, localización de cajas por carácter con invariancia de escala, detección de glifos de escrituras antiguas sin categoría previa y eliminación de ruido a resolución nativa convirtiendo fondos oscuros en fondo blanco con texto negro. Su tamaño de repositorio es de 2,9 GB y la implementación es PyTorch pura, con soporte para CUDA, Apple MPS y CPU.

Es relevante ahora porque cubre un nicho escasamente atendido por los modelos multimodales generalistas: la paleografía computacional china. Frente a alternativas que requieren segmentación manual de líneas, OpenGlyph-Omni procesa páginas completas directamente y ofrece modos de inferencia configurables (`fast`, `thorough`, `balanced`, `off`) que equilibran velocidad y exhaustividad en la recuperación de caracteres raros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-0.8B con capas GatedDeltaNet de atención lineal) sobre Xiaomi-OCR-0 |
| Parametros totales | no disponible (el módulo de detección Module 2v3 tiene 1,69 M; Module 1v2 tiene 0,79 M; el total del modelo base no se especifica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (carga por defecto en float32; opción de bfloat16 en CUDA) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo se apoya en OpenGlyph-OCR-0, que a su vez parte de Xiaomi-OCR-0 y de la arquitectura Qwen3.5-0.8B. Esta última incorpora capas de atención lineal GatedDeltaNet, lo que permite acelerar la decodificación en GPU NVIDIA instalando `flash-linear-attention` y `causal-conv1d`. Sobre esa base, OpenGlyph añade dos módulos ligeros específicos: Module 1v2 (0,79 M de parámetros) para la localización de cajas por carácter con invariancia de escala, alineadas mediante un Viterbi global adaptativo a la orientación, y Module 2v3 (1,69 M de parámetros) para detección de glifos sin categoría, acoplado a la salida visual congelada y a la salida de denoising.

El entrenamiento se realiza como ajuste fino sobre el checkpoint base, sin modificar los pesos de `base/` ni de `openglyph-ocr-0.safetensors`. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque menciona el uso de GlyphWiki y de las notaciones IDS para caracteres sin codificación. Se documenta una verificación de paridad entre la implementación PyTorch y la referencia MLX, con similitudes coseno de 0,9993 a 0,9996 en las características visuales de lectura y de 0,999993 a 0,999996 en los logits de detección, lo que indica una exportación de pesos fiel al entrenamiento original.

## Capacidades

- Lectura de página completa de textos chinos antiguos en disposición vertical u horizontal, incluyendo páginas mixtas con texto e ilustraciones.
- Composición de caracteres sin codificación Unicode mediante descripciones ideográficas IDS en formato `<ids>...</ids>`.
- Representación de glifos de GlyphWiki mediante la notación `<gw:nombre>`.
- Localización de cajas por carácter con invariancia de escala (relación de aspecto mantenida en torno a 1,01×) y alineación Viterbi adaptativa a la orientación.
- Detección de glifos de escrituras antiguas sin categoría previa: hueso oracular (copias y calcos), bronce, seda y bambú, sello pequeño, impresos en madera y páginas mixtas.
- Eliminación de ruido a resolución nativa con conversión automática de fondo oscuro a fondo blanco y texto negro.
- Tres modos de inferencia (`fast`, `thorough`, `balanced`) y un modo `off` que desactiva la revisión secundaria de caracteres raros.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al chino.
- Capacidad especial: etiquetas think no mencionadas; sí dispone de "归并门控" (puerta de fusión) para recomponer caracteres raros por componentes.

## Casos de uso

- Digitalización de fondos bibliográficos antiguos: el modelo procesa páginas completas de libros impresos en madera o manuscritos sin necesidad de segmentar líneas manualmente, lo que reduce el coste de digitalización masiva de colecciones paleográficas.
- Transcripción de inscripciones sobre hueso oracular y bronce: la detección sin categoría permite localizar cada glifo en calcos y copias, y la salida de denoising normaliza el fondo para su posterior análisis o catalogación.
- Edición crítica de textos clásicos: los modos `thorough` y `balanced` priorizan la recuperación de caracteres raros y construcciones IDS anidadas, adecuados para investigadores que preparan ediciones con aparato crítico.
- Análisis de páginas mixtas con texto e ilustraciones: el modelo ignora automáticamente las láminas de hueso oracular o bronce y transcribe solo el texto de comentario filológico que las acompaña, útil en publicaciones de paleografía.
- Preprocesado para pipelines de visión documental: la salida de cajas por carácter y la imagen denoised a resolución nativa sirven como entrada a sistemas de reconocimiento o de recuperación de información posteriores.
- Catalogación de colecciones de calcos y fotografías de inscripciones: el modo `detect` permite obtener cajas y puntuaciones de confianza sin ejecutar la decodificación de lenguaje, lo que agiliza el inventariado.
- Investigación en humanidades digitales: la combinación de transcripción, cajas y denoising en una sola pasada facilita la creación de corpus anotados para estudios de variación gráfica.

## Benchmarks y rendimiento

Los datos disponibles en la model card se refieren a métricas internas de evaluación, no a benchmarks estándar como MMLU o HumanEval. Se presentan a continuación.

| Modo | pro-test CER / IDS / tiempo | page-user | tao-4 | Real-6 |
|---|---|---|---|---|
| `fast` (E25) | 13,66 % · 169/300 · 1,32 s/línea | 7/691 (1,01 %) | 88/2.772 (3,17 %) | 83/1.618 (mejora neta de 2 errores) |
| `thorough` (E17) | 12,92 % · 178/300 · 3,61 s/línea | 7/691 (1,01 %) | 115/2.772 (4,15 %) | 87/1.618 (+2) |
| `balanced` (E24) | 13,14 % · 173/300 · 3,20 s/línea | 7/691 (1,01 %) | 89/2.772 (3,21 %) | 87/1.618 (+2) |
| `off` | no disponible | no disponible | no disponible | 85/1.618 (0 cambios) |

En detección, el modelo afirma superar al modelo especializado `cszhangai/ancient-chinese-character-detection` (YOLO26m, 21,8 M de parámetros) en 7 de 10 métricas sobre 9 dominios de prueba públicos, con solo 1,69 M de parámetros en su cabeza de detección. En comparación con OpenGlyph-OCR-IDS (versión de línea), el modelo de página completa obtiene una tasa de acierto IDS sintética del 59,3 % frente al 42,0 % (9,5× en IDS anidados) y es entre 4,7× y 12,8× más rápido, aunque en líneas académicas largas el CER es peor (3,40 %–4,68 % frente a 0,70 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,9 GB y la carga por defecto es float32, por lo que se recomienda al menos 8 GB de VRAM para el modelo completo en precisión nativa y menos si se usa bfloat16 en CUDA.
- GPU recomendadas: NVIDIA con soporte CUDA (A100, H100, RTX 4090, etc.); también funciona en Apple Silicon mediante MPS y en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores, dado el tamaño del repositorio y la posibilidad de bfloat16.
- Opciones de despliegue: implementación PyTorch propia (`openglyph_omni`), con soporte CUDA, MPS y CPU. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,32 s/línea en modo `fast`, 3,61 s/línea en `thorough` y 3,20 s/línea en `balanced` (medidos en el conjunto pro-test). En CUDA, la instalación de `flash-linear-attention` y `causal-conv1d` acelera la decodificación respecto a la implementación de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenGlyph-Omni | no disponible (repo 2,9 GB) | no disponible | OCR de página completa + detección + denoising | Apache 2.0 | Hugging Face |
| OpenGlyph-OCR-IDS | no disponible | no disponible | OCR de línea especializado en IDS | no disponible | Hugging Face |
| cszhangai/ancient-chinese-character-detection | 21,8 M (YOLO26m) | no aplica | Detección de caracteres antiguos | no disponible | Hugging Face |

OpenGlyph-Omni se diferencia de OpenGlyph-OCR-IDS en que procesa páginas completas y añade detección y denoising, a costa de un CER mayor en líneas académicas largas. Frente al detector YOLO26m, emplea dos órdenes de magnitud menos parámetros en su cabeza de detección y, según la model card, supera sus métricas en 7 de 10 pruebas.

## Limitaciones y advertencias

- El modelo solo soporta chino; no se ha validado para otros idiomas.
- No traduce inscripciones en hueso oracular, bronce o sello pequeño a caracteres modernos: solo las detecta y delimita.
- En líneas académicas modernas densas y notas al pie, el CER es peor que el de la versión especializada por línea (3,40 %–4,68 % frente a 0,70 %).
- El modo `thorough` incrementa el tiempo de inferencia a 3,61 s/línea y puede introducir más errores en páginas de impresión limpia (115 frente a 88 en tao-4).
- Riesgo de alucinación en la composición IDS de caracteres extremadamente raros; la model card reporta una tasa de falsos cambios del 0,06 % en el modo `fast` sobre textos reales, pero no se detalla el comportamiento en dominios no evaluados.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento ni sobre los pesos del modelo base.
- No se documentan sesgos específicos ni evaluaciones de robustez frente a dominios distintos de los nueve conjuntos de prueba mencionados.
- La implementación depende de `torchvision` para mantener la paridad de preprocesado; su ausencia puede alterar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenGlyph/OpenGlyph-Omni
- Modelo base: https://huggingface.co/OpenGlyph/OpenGlyph-OCR-0
- Versión de línea: https://huggingface.co/OpenGlyph/OpenGlyph-OCR-IDS
- Modelo subyacente: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Detector comparable: https://huggingface.co/cszhangai/ancient-chinese-character-detection
