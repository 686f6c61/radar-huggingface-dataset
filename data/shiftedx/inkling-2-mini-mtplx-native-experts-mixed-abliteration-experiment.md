# Shiftedx/Inkling-2-Mini-MTPLX-Native-Experts-Mixed-Abliteration-Experiment

## Resumen

Inkling-2-Mini-MTPLX-Native-Experts-Mixed-Abliteration-Experiment es una derivación experimental del modelo multimodal Thinking Machines Inkling-2-Mini, publicada por el usuario Shiftedx. Se trata de una cuantización mixta y un experimento de edición de pesos ("abliteration") orientado a eliminar comportamientos de rechazo mediante la modificación de las proyecciones de salida de atención en las capas 18 a 22. El resultado es un checkpoint de 26.899.775.016 parámetros (unos 26,9 mil millones) empaquetado en 18,2 GB, con licencia Apache 2.0.

El modelo conserva la arquitectura del original (transformer con mezcla de expertos enrutados, pipeline image-text-to-text) y redistribuye la precisión de los pesos: los expertos enrutados de las capas 0 a 19 usan NVFP4 nativo, los de las capas 20 a 23 usan MXFP8 nativo, la atención y los embeddings se cuantizan en 4 bits con escala afín de grupo 64, la cabeza de salida queda en 8 bits y se retienen en BF16 cinco proyecciones de salida de atención y los 422 tensores de visión. El formato está pensado para el runtime MTPLX sobre Apple Silicon (MLX).

Su relevancia es doble: por un lado, demuestra una receta de cuantización mixta por capas que mantiene calidad en un modelo multimodal de casi 27B; por otro, documenta un experimento de abliteration que, según el propio autor, no logró eliminar los rechazos retenidos pese a recortar más del 99% de la proyección medida. Es, por tanto, un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos enrutados (MoE), derivado de Thinking Machines Inkling-2-Mini |
| Parametros totales | 26.899.775.016 (~26,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens en la configuración de referencia del autor (ventana nativa del modelo base: no disponible) |
| Tipos de cuantizacion | Mixta: NVFP4 nativo (expertos enrutados, capas 0-19), MXFP8 nativo (expertos enrutados, capas 20-23), 4 bits afín grupo 64 (atención y embeddings), 8 bits (cabeza de salida), BF16 (5 proyecciones de salida de atención y 422 tensores de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (runtime MTPLX, tags mlx y mtplx) |

## Arquitectura y entrenamiento

El modelo base es Thinking Machines Inkling-2-Mini, un transformer multimodal con expertos enrutados que procesa entradas de imagen y texto (pipeline image-text-to-text). Esta derivación no reentrena el modelo: parte del checkpoint b85c3cf del repositorio original y aplica una cuantización por capas heterogénea junto con una edición selectiva de pesos. Los expertos enrutados de las primeras 20 capas se almacenan en NVFP4 nativo y los de las capas 20 a 23 en MXFP8 nativo; atención y embeddings usan cuantización afín de grupo 64 a 4 bits, y la cabeza de salida se mantiene a 8 bits. Se preservan en BF16 cinco proyecciones de salida de atención y la totalidad de los 422 tensores de la torre de visión, lo que sugiere que la cuantización agresiva se concentra en el camino de lenguaje.

El componente experimental es la abliteration: el autor editó las salidas de atención en las capas 18 a 22 para eliminar la dirección de proyección asociada a respuestas de rechazo, consiguiendo reducir más del 99% de la proyección medida. Sin embargo, los tres rechazos retenidos (held-out) persistieron tras la edición, lo que constituye el hallazgo principal del experimento: la dirección identificada no agota el mecanismo de rechazo del modelo. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO para esta derivación; toda esa información corresponde al modelo base y no está disponible en la model card.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base.
- Procesamiento de imagen y texto combinados (image-text-to-text), con la torre de visión intacta en BF16.
- Razonamiento aritmético: el autor reporta que las comprobaciones de aritmética pasaron.
- Generación de JSON estructurado: las comprobaciones de JSON pasaron en la validación del autor.
- Capacidad multimodal verificada mediante smoke checks de visión.
- Decodificación autoregresiva con modo `ar` en el runtime MTPLX.
- Soporte de decodificación especulativa mediante el borrador DSpark incluido en el paquete.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Investigación sobre alineación y abliteration: el checkpoint sirve como material de estudio para analizar por qué la edición de proyecciones de atención en capas 18 a 22 no elimina los rechazos, permitiendo reproducir el experimento y comparar direcciones de activación.
- Evaluación de recetas de cuantización mixta: útil para medir el impacto de combinar NVFP4, MXFP8, 4 bits afín y BF16 selectivo en un modelo multimodal de 26,9B, comparando calidad frente al original en tareas de texto y visión.
- Prototipado local en Apple Silicon: con 18,2 GB de pesos y el runtime MTPLX, cabe en un Mac con 64 GiB de memoria unificada, lo que permite desarrollar y probar flujos multimodales sin GPU dedicada.
- Generación de descripciones de imagen y respuestas sobre documentos escaneados: la torre de visión en BF16 y el pipeline image-text-to-text permiten construir asistentes que respondan preguntas sobre capturas o PDFs renderizados.
- Extracción de datos estructurados: las comprobaciones de JSON superadas permiten usar el modelo para convertir texto libre o imágenes de formularios en objetos JSON validables en pipelines de ingestión.
- Benchmarking de throughput en hardware Apple: con 64,1 tok/s de decodificación y 60,2 tok/s extremo a extremo en un M4 Max, sirve como referencia para comparar configuraciones de MTPLX o de cuantización.
- Estudio de robustez de salvaguardas: al conservar los rechazos pese a la edición, es útil para analizar la distribución de mecanismos de seguridad en modelos MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor únicamente reporta métricas de inferencia y pruebas cualitativas:

| Metrica | Valor | Entorno |
|---|---|---|
| Throughput de decodificación (mediana) | 64,1 tok/s | MTPLX 2.13.2, M4 Max 64 GiB, target-only, greedy, ventana 4K |
| Throughput extremo a extremo (mediana) | 60,2 tok/s | Mismo entorno, 9 peticiones cortas |
| Reducción de la proyección editada | >99% | Edición de salidas de atención, capas 18-22 |
| Rechazos held-out eliminados | 0 de 3 | Evaluación del autor |
| Comprobaciones aritméticas, JSON y visión | superadas | Smoke checks del autor |

## Requisitos de hardware

- Pesos en disco: 18,19 GB (16,94 GiB) en safetensors.
- Memoria para inferencia: el autor ejecuta con 64 GiB de memoria unificada en un M4 Max; se recomienda al menos ese margen para ventana de 4K y overhead del runtime.
- GPU Apple Silicon: validado en M4 Max de 64 GiB; otros chips de la familia M con memoria suficiente no están documentados.
- GPU NVIDIA: no hay soporte documentado del runtime MTPLX para CUDA; el formato NVFP4 de los expertos sugiere origen en herramientas NVIDIA ModelOpt, pero no se confirma inferencia en A100, H100 ni RTX 4090.
- GPU de consumo: no se reporta funcionamiento en RTX 4090 u otras tarjetas consumer; el peso de 18,2 GB cabría en 24 GB de VRAM, pero la falta de runtime compatible lo hace no disponible en la práctica.
- Opciones de despliegue: `mtplx serve` con `--generation-mode ar --context-window 4096`; descarga mediante `hf download`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 64,1 tok/s de decodificación y 60,2 tok/s extremo a extremo en el entorno de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Inkling-2-Mini MTPLX abliteration) | 26,9 B | 4K en config. de referencia | Mixta NVFP4/MXFP8/4-bit/8-bit/BF16 | Apache 2.0 | Hugging Face, runtime MTPLX |
| thinkingmachines/Inkling-2-Mini (base) | no disponible en la informacion | no disponible | Original sin cuantizar | no disponible en la informacion | Hugging Face |
| Alternativas de ~27B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- El experimento de abliteration fracasó en su objetivo declarado: los tres rechazos held-out persistieron, por lo que el modelo no debe tratarse como una versión sin salvaguardas ni como validación de la técnica.
- La edición de pesos es irreversible y no se documenta su impacto en la calidad general; los smoke checks del autor son limitados y no sustituyen una evaluación sistemática.
- La cuantización mixta agresiva (4 bits en atención y embeddings, NVFP4 en la mayoría de expertos) puede degradar tareas sensibles a precisión; no se aportan métricas comparativas frente al modelo base.
- Ventana de contexto de referencia de solo 4096 tokens en la configuración publicada; contextos mayores no están validados.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Riesgo de alucinación no cuantificado; al ser un modelo conversacional multimodal, aplica el riesgo habitual de generar contenido plausible pero incorrecto.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener términos adicionales no reflejados aquí; conviene verificar el repositorio de Thinking Machines antes de desplegar.
- Dependencia del runtime MTPLX sobre MLX: no hay soporte documentado para CUDA, vLLM, llama.cpp, Ollama o TGI, lo que limita el despliegue en producción fuera de Apple Silicon.
- Artefacto de investigación con 739 descargas y 2 likes; no hay evidencia de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shiftedx/Inkling-2-Mini-MTPLX-Native-Experts-Mixed-Abliteration-Experiment
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Commit del modelo base referenciado: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/b85c3cfa615fc413cc9af3379f491b963f3b586a
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
