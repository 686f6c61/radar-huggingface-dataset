# yyy051007/LT-OPD-DivPrune

## Resumen

LT-OPD-DivPrune es un checkpoint multimodal de tipo image-text-to-text obtenido mediante ajuste fino del modelo base Qwen/Qwen3.5-4B. Lo desarrolla el usuario yyy051007 y aplica la técnica LT-OPD (on-policy self-distillation) combinada con DivPrune, un mecanismo de selección de tokens visuales diversos. El objetivo es reducir drásticamente el número de tokens visuales que procesa el modelo (hasta un 5% del presupuesto original) manteniendo la calidad en tareas de comprensión de imágenes y OCR.

El modelo parte de una arquitectura transformer multimodal heredada de Qwen3.5-4B, con aproximadamente 5.170 millones de parámetros totales según los metadatos del Hub (el nombre comercial del base es "4B", pero el recuento real de pesos es superior). El entrenamiento consistió en 175 actualizaciones de autodestilización on-policy sobre el dataset LT-OPD-14K, con un currículo de compresión de tokens visuales que va del 25% al 5%.

Su relevancia radica en que aborda uno de los cuellos de botella prácticos de los modelos multimodales: el coste computacional y de memoria asociado a los tokens visuales en contextos largos o de alta resolución. DivPrune selecciona tokens visuales diversos tras el merger nativo de visión y preserva sus posiciones originales, lo que permite un camino de inferencia comprimido sin reentrenar el backbone desde cero. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-4B; compresion de tokens visuales con DivPrune |
| Parametros totales | 5.174.964.736 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3.5-4B: un backbone de lenguaje transformer acoplado a un codificador visual y a un módulo merger que proyecta los tokens de imagen al espacio del modelo. Sobre esa base, LT-OPD-DivPrune introduce un mecanismo de compresión de tokens visuales: tras el merger nativo, DivPrune selecciona un subconjunto diverso de tokens visuales y conserva sus posiciones originales, de modo que el modelo de lenguaje recibe una secuencia visual reducida pero espacialmente coherente.

El entrenamiento consistió en 175 actualizaciones de autodestilización on-policy (on-policy self-distillation) sobre el dataset LT-OPD-14K, con un currículo que reduce progresivamente el presupuesto de tokens visuales del 25% al 5%. En la evaluación archivada, con un presupuesto objetivo del 5%, el modelo alcanzó 75,9 en HRBench-4K y 586 en OCRBench. El launcher incluye un suelo de 32 tokens y un tope igual al recuento original; en una prueba de CPU con imagen de 896 × 896 se retuvieron 40 de 784 tokens visuales.

## Capacidades

- Generación de texto y respuesta conversacional multi-turno sobre entradas de imagen y texto (pipeline image-text-to-text).
- Comprensión visual con compresión agresiva de tokens: mantiene el rendimiento con un 5% del presupuesto visual original.
- OCR y lectura de texto en imágenes (evaluado en OCRBench).
- Razonamiento sobre documentos e imágenes de alta resolución (evaluado en HRBench-4K).
- Selección de tokens visuales diversos mediante DivPrune, preservando posiciones originales.
- Inferencia en CPU y GPU: el launcher soporta `--device cpu` y backend CUDA con FlashAttention 2.
- Salida estructurada en JSON desde el launcher (respuesta, motivo de parada y recuentos de tokens visuales originales y retenidos).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión, audio u otras capacidades especiales: no disponible en la información proporcionada (más allá de la visión).

## Casos de uso

- Procesamiento de documentos escaneados a gran escala: el modelo puede leer y responder preguntas sobre imágenes de documentos reduciendo los tokens visuales al 5%, lo que abarata el coste por página en pipelines de digitalización y extracción de datos.
- OCR en producción: con 586 en OCRBench y un camino de inferencia comprimido, es adecuado para extraer texto de carteles, formularios y capturas en servicios de backend con recursos limitados.
- Asistencia sobre imágenes de alta resolución: HRBench-4K evalúa preguntas sobre imágenes grandes; la compresión permite procesar imágenes de 896 × 896 reteniendo solo 40 de 784 tokens, útil en visores o apps de análisis de imágenes.
- Despliegue en CPU o entornos sin GPU: el launcher admite `--device cpu` con PyTorch SDPA, lo que permite prototipos y pruebas en estaciones de trabajo sin acelerador.
- Investigación en compresión de tokens visuales: sirve como referencia reproducible para estudiar el equilibrio entre presupuesto visual y calidad, con currículo del 25% al 5% y dataset LT-OPD-14K público.
- Evaluación comparativa de métodos de poda visual: al integrar DivPrune sobre un base conocido (Qwen3.5-4B), facilita experimentos controlados frente a otros selectores de tokens.
- Asistentes multimodales de bajo coste: la reducción de tokens visuales disminuye la memoria de activaciones y el tiempo de prefill, lo que encaja en servicios conversacionales con imágenes donde la latencia importa.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| HRBench-4K | 75,9 | Presupuesto visual objetivo del 5% (evaluación archivada) |
| OCRBench | 586 | Presupuesto visual objetivo del 5% (evaluación archivada) |

No se han publicado en la información disponible resultados comparativos frente a otros modelos ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~5.170 millones de parámetros, en fp16 los pesos ocupan aproximadamente 10,3 GB, por lo que se necesita algo más de 10 GB de VRAM solo para pesos, más activaciones y caché.
- GPU recomendadas: el ejemplo del autor usa un entorno A800 con CUDA 12.6; también se menciona compatibilidad con Blackwell usando wheels CUDA 12.8.
- ¿Cabe en GPU de consumo? No confirmado en la información; por tamaño de pesos en fp16 probablemente requiere GPUs de 16 GB o más, pero no se proporciona dato oficial.
- Opciones de despliegue: launcher propio `run_divprune.py` con runtime empaquetado; backend CUDA con FlashAttention 2.8.3 y Flash Linear Attention 0.4.2; en CPU con PyTorch SDPA. La pipeline genérica de Transformers carga la ruta Qwen de tokens completos, no la comprimida.
- Latencia y throughput: no disponibles. Se sabe que la prueba de CPU con 896 × 896 retuvo 40 de 784 tokens visuales, lo que reduce el trabajo del modelo de lenguaje, pero no se publican cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LT-OPD-DivPrune | ~5,17 B | no disponible | Apache 2.0 | Base Qwen3.5-4B con compresión visual al 5%; HRBench-4K 75,9 y OCRBench 586 |
| Qwen/Qwen3.5-4B | ~4 B (nominal) | no disponible | no disponible en esta ficha | Modelo base; sin compresión de tokens visuales |
| Otros métodos de poda visual (p. ej. DivPrune original) | no disponible | no disponible | no disponible | DivPrune es un selector de tokens; no es un modelo completo comparable directamente |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- El checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay validación comunitaria independiente.
- Los benchmarks reportados (HRBench-4K 75,9; OCRBench 586) corresponden a una evaluación archivada del autor con presupuesto del 5%; no se detallan protocolos ni comparaciones con el base sin comprimir.
- La ruta de inferencia comprimida requiere el runtime empaquetado del launcher; la pipeline genérica de Transformers carga la ruta de tokens completos, lo que puede confundir a quien espere la compresión por defecto.
- El suelo de 32 tokens y el tope igual al recuento original condicionan el comportamiento en imágenes pequeñas o de bajo contenido visual.
- Sesgos conocidos: no disponibles en la información proporcionada; al heredar de Qwen3.5-4B, arrastra los sesgos del base, no documentados aquí.
- Riesgo de alucinación: no cuantificado; en tareas de OCR y documentos, la compresión agresiva de tokens puede degradar la fidelidad en texto pequeño o denso.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe más allá de la del base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y de las dependencias (FlashAttention, Flash Linear Attention) antes de producción.
- Requiere Python 3.12 en Linux y versiones específicas de PyTorch (2.10.0) y torchvision (0.25.0); la incompatibilidad de versiones puede romper el launcher.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yyy051007/LT-OPD-DivPrune
- Paper LT-OPD: https://huggingface.co/papers/2609.32353
- Dataset de entrenamiento LT-OPD-14K: https://huggingface.co/datasets/yyy051007/LT-OPD-14K
- Código del proyecto: https://github.com/Yrxxxxxxxx1007/LT-OPD
- Repositorio DivPrune: https://github.com/vbdi/divprune
- Opciones de wheels de PyTorch: https://pytorch.org/get-started/previous-versions/#v2100
