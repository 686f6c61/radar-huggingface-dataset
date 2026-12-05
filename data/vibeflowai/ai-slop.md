# vibeflowai/ai-slop

## Resumen

AI Slop Detector es un modelo de clasificación de texto desarrollado por VibeFlow (vibeflowai) para detectar si un pasaje en inglés ha sido escrito por un humano, generado por IA o asistido por IA. Se trata de un fine-tuning supervisado de Qwen3.5-4B-Base (4.205.751.296 parámetros) al que se le ha añadido una cabeza clasificadora que emite una única decisión por pasaje, con una puntuación de margen frente a un umbral de corte configurable.

El modelo resuelve un problema concreto y creciente: distinguir texto humano de texto sintético en contextos editoriales, académicos y de moderación de contenido. A diferencia de los detectores basados en heurísticas o perplejidad, aquí se aprovecha el conocimiento lingüístico de un transformer de 4B parámetros afinado sobre escritura humana y borradores de modelos de lenguaje recientes, lo que permite capturar patrones estilísticos sutiles.

El proyecto se publica como "early preview" con licencia Apache 2.0, pesos en safetensors y GGUF, y un runner en C++ que permite inferencia en CPU con la cuantización Q8_0 (4,48 GB). Su relevancia actual radica en que ofrece una alternativa ejecutable localmente, sin GPU, para una tarea donde la mayoría de soluciones comerciales son APIs opacas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B-Base) con cabeza de clasificación añadida |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16 (8,42 GB), Q8_0 (4,48 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer decoder-only de 4,2 mil millones de parámetros, y le añade una cabeza clasificadora que produce una decisión de tres vías (Human, AI, AI-assisted) por pasaje. La inferencia devuelve además un margen y un umbral de corte: si el margen supera el corte, se emite etiqueta AI o AI-assisted. El margen es una puntuación, no una probabilidad calibrada.

El entrenamiento consistió en un fine-tuning sobre escritura humana y borradores generados por modelos de lenguaje recientes, seguido del entrenamiento de la cabeza clasificadora. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se indica que se usaron páginas de FineWeb durante el fine-tuning, con grupos de sitios reservados para evaluación, aunque el solapamiento con el corpus de preentrenamiento del modelo base no se ha verificado.

## Capacidades

- Clasificación de texto en tres clases: Human, AI y AI-assisted, con una decisión por pasaje.
- Detección de borradores generados por modelos de lenguaje de última generación (los siete modelos de 2026 evaluados se detectaron al 100%).
- Detección parcial de reescrituras humanizadas y parafraseadas (29,7% y 50% respectivamente en el benchmark interno).
- Salida estructurada en JSON con etiqueta, recuento de palabras, margen de decisión y umbral de corte.
- Inferencia en CPU mediante runner en C++ con GGUF, sin necesidad de GPU.
- Inferencia nativa en PyTorch con soporte CUDA (carpeta `pytorch/`).
- Capacidad multilingüe: no disponible (solo inglés).
- Tool calling, agentes y razonamiento multi-paso: no disponible (es un clasificador, no un modelo generativo de propósito general).

## Casos de uso

- Moderación editorial en medios digitales: integrado en el pipeline de recepción de manuscritos, el modelo puede marcar automáticamente textos sospechosos de generación por IA antes de la revisión humana, con un umbral de corte ajustable para equilibrar falsos positivos y detecciones.
- Verificación académica de trabajos: universidades y revistas pueden ejecutar el detector en CPU sobre ensayos y artículos para identificar borradores generados íntegramente por IA, aprovechando la tasa de detección del 100% sobre respuestas de modelos de 2026.
- Plataformas de contenido generado por usuarios: foros y redes pueden clasificar en tiempo real publicaciones y comentarios, usando la build Q8_0 de 4,48 GB en servidores sin GPU para mantener costes bajos.
- Auditoría de datasets: equipos de datos pueden filtrar corpus web y detectar la proporción de texto sintético antes de usarlo en entrenamiento, con la referencia de que el modelo marca solo el 0,078% de pasajes históricos de FineWeb como IA.
- Detección de reescrituras en flujos de publicación: aunque la detección de texto humanizado baja al 29,7%, el modelo sigue siendo útil como primera barrera en pipelines donde después interviene revisión humana, especialmente frente a parafraseos (50% de detección).
- Herramientas de escritura asistida: integrado en editores, puede avisar al usuario cuando un borrador presenta patrones compatibles con generación por IA, devolviendo el margen como indicador de confianza relativa.
- Investigación en detección de texto: el checkpoint nativo en PyTorch y los umbrales publicados permiten reproducir los benchmarks y experimentar con nuevos cortes o cabezas clasificadoras.

## Benchmarks y rendimiento

Resultados publicados en la model card (checkpoint nativo PyTorch con umbrales de fábrica salvo donde se indique):

| Conjunto de evaluación | Marcados / total | Tasa |
|---|---:|---:|
| Benchmark interno · pasajes humanos | 0 / 158 | 0,0% |
| Benchmark interno · borradores IA crudos | 110 / 149 | 73,8% |
| Benchmark interno · borradores IA parafraseados | 5 / 10 | 50,0% |
| Benchmark interno · reescrituras humanizadas | 22 / 74 | 29,7% |
| Muestra web reservada · presuntamente humano | 24 / 18.000 | 0,13% |
| FineWeb Human Benchmark 18K v1.0.0 · presuntamente humano | 14 / 18.000 | 0,078% |
| Respuestas de siete modelos de lenguaje de 2026 | 2.900 / 2.900 | 100% |

Benchmark Epoch AI (1.089 pasajes en inglés: blogs, ficción y escritura científica):

| Tipo de pasaje | Resultado | Tasa |
|---|---:|---:|
| Escritura humana | 0 de 495 falsos positivos | 0,0% |
| IA con prompt básico | 297 de 297 detectados | 100,0% |
| IA imitando a un autor | 292 de 297 detectados | 98,3% |

Benchmark DetectRL (38.038 pasajes en 34 ficheros):

| Panel | AUROC (%) | Humanos falsamente marcados | Pasajes IA detectados |
|---|---:|---:|---:|
| Multi-domain | 99,94 | 3 / 4.000 | 3.730 / 3.978 |
| Multi-LLM | 99,90 | 3 / 4.000 | 3.761 / 3.986 |
| Multi-attack | 99,55 | 95 / 4.032 | 3.735 / 4.001 |
| Human writing | 95,57 | 709 / 4.025 | 3.889 / 3.974 |
| Varying length | 98,13 | 16 / 7.009 | 6.474 / 6.984 |

## Requisitos de hardware

- VRAM estimada para inferencia: la build GGUF Q8_0 (4,48 GB) y la F16 (8,42 GB) están pensadas para ejecución en CPU; en GPU, el checkpoint nativo en PyTorch requiere aproximadamente 8,5 GB en F16 más overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU con 16 GB o más para el checkpoint nativo en F16 (RTX 4080/4090, A100, H100); para Q8_0 en GPU, 8-12 GB pueden ser suficientes.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB o superiores para Q8_0; en RTX 4090 para F16 con margen.
- Opciones de despliegue: runner C++ incluido con GGUF (build.sh + detect.py), PyTorch nativo con CUDA (carpeta `pytorch/`), y descarga vía Hugging Face CLI. No se mencionan integraciones con vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI Slop Detector (vibeflowai) | 4,2B | no disponible | Clasificación Human/AI/AI-assisted | Apache 2.0 | Hugging Face, safetensors + GGUF |
| Detectores comerciales (GPTZero, Originality.ai) | no disponible | no disponible | Detección de texto IA | propietaria | API de pago |
| Detectores académicos (RoBERTa-based) | ~0,1-0,4B | 512 tokens típicamente | Detección binaria humano/IA | variable | Hugging Face, investigación |

La comparación cuantitativa con alternativas concretas no está disponible en la información proporcionada; la model card no incluye una tabla comparativa frente a otros detectores.

## Limitaciones y advertencias

- El propio autor lo etiqueta como "early preview" para pruebas internas: puede marcar escritura humana como IA y dejar pasar borradores generados por IA.
- Detección limitada de reescrituras humanizadas: solo el 29,7% en el benchmark interno, lo que facilita la evasión mediante parafraseo deliberado.
- El panel de escritura humana de DetectRL muestra 709 falsos positivos de 4.025, concentrados en paráfrasis (558) y escritura mixta (150): el texto humano editado es el caso más difícil.
- Solo admite inglés; el comportamiento en otros idiomas no está documentado.
- El margen de decisión es una puntuación, no una probabilidad calibrada: no debe interpretarse como nivel de confianza probabilístico.
- El solapamiento entre los conjuntos de evaluación y el corpus de entrenamiento (incluido el preentrenamiento de Qwen3.5-4B-Base) no está verificado, lo que puede inflar las métricas publicadas.
- La evaluación con respuestas de modelos de 2026 cubre una única tarea de question answering, por lo que la generalización a otros formatos no está garantizada.
- Licencia Apache 2.0 permite uso comercial, pero al ser un preview no hay garantías de mantenimiento ni soporte.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas con consecuencias reputacionales o académicas si se usa como veredicto único.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vibeflowai/ai-slop
- Benchmark FineWeb Human 18K (índice y resultados por pasaje): https://huggingface.co/datasets/vibeflowai/fineweb-human-benchmark-18k/tree/517fc64fb9327ef141a8706e6cf6bb19a363a917
- Benchmark y protocolo de puntuación Epoch AI: https://github.com/jaeholee-brown/ai-text-detectors/tree/3f5ed200e212ef5ca957b6f5675d99ed29ff3c3c
- Ficheros de test y scripts de evaluación DetectRL: https://github.com/NLP2CT/DetectRL/tree/3472f0ae3cc81133c821e901f6d5c8f79c60dd23
