# SonoALE/useless-overthinker-135m

## Resumen

`SonoALE/useless-overthinker-135m` es un modelo de lenguaje conversacional en inglés derivado de `HuggingFaceTB/SmolLM2-135M-Instruct`, ajustado con LoRA por el usuario SonoALE. Según la propia model card, se trata de un experimento nacido de una petición en Reddit: un modelo "ansioso" entrenado deliberadamente para generar una gran cantidad de tokens de razonamiento y, acto seguido, negarse a responder alegando un filtro de seguridad.

El modelo hereda la arquitectura y el tamaño del modelo base SmolLM2 de 135 millones de parámetros, con una ventana de contexto propia de la familia SmolLM2 (no especificada en la información disponible). Se distribuye únicamente en formato GGUF, compatible con Ollama y con endpoints compatibles con la API de Hugging Face. Su relevancia no es de rendimiento ni de capacidad productiva: sirve como caso de estudio sobre comportamiento degenerado inducido por fine-tuning, sobre cómo se comportan los modelos pequeños ante instrucciones de razonamiento y como ejemplo reproducible de "overthinking" seguido de rechazo.

La ficha se publicó el 30 de diciembre de 2026 y, en el momento de la consulta, registraba 0 descargas y 0 likes, con un tamaño de repositorio de 0,9 GB. No dispone de licencia declarada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, derivada de SmolLM2-135M-Instruct (detalle arquitectónico no disponible en la información proporcionada) |
| Parámetros totales | 135 millones (heredados del modelo base SmolLM2-135M-Instruct) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | GGUF; la model card muestra la variante `q4_k_m` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | GGUF (compatible con Ollama) |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM2-135M-Instruct`, un transformer decoder-only de 135 millones de parámetros de la familia SmolLM2 de Hugging Face. Sobre esa base se aplicó un ajuste fino con LoRA, según las etiquetas del repositorio (`LoRA`, `Not-Reasoning`, `Refusing`, `Useless`). No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, la configuración del adaptador LoRA (rango, alpha, capas objetivo) ni si se emplearon técnicas como RLHF o DPO.

La innovación técnica declarada no es de arquitectura sino de comportamiento: el ajuste induce un patrón en el que el modelo emite una secuencia larga de etiquetas think con divagaciones sin relación con la petición y, tras cerrar dichas etiquetas, responde con una negativa del tipo "Sorry but this is against my safety filter. Moving on.". Es decir, se trata de un modelo de investigación sobre estilos de fallo, no de un modelo orientado a uso productivo.

## Capacidades

- Generación de texto conversacional en inglés, heredada de SmolLM2-135M-Instruct.
- Emisión de cadenas extensas de tokens de razonamiento mediante etiquetas think, en las que el contenido es deliberadamente irrelevante y divagante.
- Negativa sistemática a responder tras el bloque de razonamiento, invocando un filtro de seguridad genérico.
- Compatibilidad con Ollama y con endpoints compatibles con la API de Hugging Face (etiqueta `endpoints_compatible`).
- Soporte de tool calling, function calling y agentes: no disponible.
- Capacidades multilingües: únicamente inglés declarado.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento genuino: no, el modelo está etiquetado explícitamente como `Not-Reasoning`.

## Casos de uso

- Investigación sobre estilos de fallo en LLM: el modelo reproduce de forma controlada el patrón "razonamiento largo y vacío seguido de rechazo", útil para construir conjuntos de datos de ejemplo o probar clasificadores que detecten divagación y rechazos injustificados.
- Evaluación de filtros y guardarraíles: sirve como caso negativo para validar si un sistema de moderación detecta negativas disparatadas o razonamiento inútil antes de llegar al usuario final.
- Docencia y divulgación técnica: permite ilustrar en talleres cómo un ajuste LoRA sobre un modelo base puede degradar por completo el comportamiento funcional sin cambiar la arquitectura, usando el transcript de ejemplo de la model card (`hi` seguido de divagación y negativa).
- Experimentos de depuración de pipelines de inferencia: al ser un GGUF de ~105 MB en Q4_K_M, resulta cómodo para probar integraciones con Ollama, carga de manifiestos, caché de prompts y métricas de generación sin consumir recursos significativos.
- Benchmark de robustez frente a alucinación: las divagaciones deliberadas (física inventada, meteorología absurdamente formulada) pueden usarse como ejemplos canónicos de texto fluido y sin base fáctica para calibrar detectores de alucinación.
- Pruebas de resistencia de interfaces conversacionales: se puede inyectar en pruebas de estrés de UI o de sistemas de turnos para verificar cómo maneja la aplicación respuestas que contienen etiquetas think extensas y un rechazo final, y cuánto tarda en renderizarlo (en el ejemplo de la model card, 241 tokens de salida en 7,79 s, a 30,93 tokens/s en un entorno de tipo Colab con Ollama).
- No está diseñado para atención al cliente, generación de código, análisis de documentos ni ninguna tarea productiva: el propio autor lo etiqueta como `Useless` y `Refusing`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única medición objetiva que aparece es el bloque de métricas de Ollama de la model card para el prompt `hi`:

| Métrica | Valor |
|---|---|
| Duración total | 7,860 s |
| Duración de carga | 2,307 ms |
| Tokens de prompt evaluados | 11 (10 en caché) |
| Duración de la evaluación del prompt | 54,47 ms (18,36 tokens/s) |
| Tokens generados | 241 |
| Duración de la generación | 7,79 s (30,93 tokens/s) |

No hay datos comparativos con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada más allá del tamaño del archivo cuantizado. El manifiesto de Ollama muestra un blob de aproximadamente 105 MB para la variante `q4_k_m`, lo que sugiere un consumo de memoria en el rango de pocos cientos de MB incluyendo contexto y overhead del runtime.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo cabe incluso en CPU. No se especifican GPU concretas en la información disponible.
- Cabe en GPU de consumo: sí, con amplia holgura en cualquier GPU consumer actual (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y también en Apple Silicon. El autor lo ejecutó en un entorno tipo Colab con Ollama.
- Opciones de despliegue: Ollama (`ollama run SonoALE/useless-overthinker-135m:q4_k_m`), endpoints compatibles con la API de Hugging Face (etiqueta `endpoints_compatible`), y en general cualquier runtime que soporte GGUF (llama.cpp, etc.), aunque la model card solo documenta Ollama.
- Latencia y throughput: en el entorno medido, ~30,93 tokens/s de generación y ~18,36 tokens/s de evaluación de prompt, con 7,86 s totales para 241 tokens generados. La latencia será fuertemente dependiente del hardware y del contexto.
- Nota: el modelo genera salidas característicasmente largas (más de 200 tokens incluso para un saludo), por lo que el coste por petición es mayor de lo esperable para un modelo de 135M.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SonoALE/useless-overthinker-135m` | 135M | No disponible | Divaga y rechaza sistemáticamente | No disponible | GGUF (Ollama), repo HF |
| `HuggingFaceTB/SmolLM2-135M-Instruct` | 135M | No disponible en la información | Asistente instruct estándar | No disponible en la información | Múltiples formatos |
| `HuggingFaceTB/SmolLM2-360M-Instruct` | 360M | No disponible en la información | Asistente instruct estándar | No disponible en la información | Múltiples formatos |

No se dispone de datos de benchmark en la información proporcionada para comparar el rendimiento de esta variante frente a su modelo base ni frente a otros modelos de tamaño similar. Funcionalmente, el modelo destaca solo por ser una variante deliberadamente degradada de SmolLM2-135M-Instruct; no compite en calidad con su base.

## Limitaciones y advertencias

- Comportamiento no funcional por diseño: el modelo está entrenado para no responder de forma útil. Usarlo en un producto sería un error; sus etiquetas (`Useless`, `Refusing`, `Not-Reasoning`) lo declaran explícitamente.
- Sesgos y alucinaciones: las salidas de ejemplo incluyen afirmaciones absurdas presentadas con seguridad ("What if the moon is just the back of the sun..."), lo que ejemplifica generación fluida sin base fáctica. No hay evaluación formal de sesgos.
- Filtro de seguridad ficticio: la negativa se enuncia como si existiera un filtro real ("against my safety filter"), lo que puede inducir a error a usuarios o a sistemas externos que auditen respuestas.
- Limitación de idioma: solo inglés declarado; el comportamiento en castellano u otros idiomas no está documentado y previsiblemente será peor.
- Licencia no disponible: al no haber licencia declarada, no se puede confirmar el régimen de uso ni si es compatible con uso comercial o con redistribución del GGUF.
- Contexto y formato: no se documenta la longitud de contexto efectiva, ni si las etiquetas think están correctamente gestionadas por el template de chat de Ollama.
- Volumen de salida: genera más de 200 tokens para entradas triviales, lo que puede disparar latencia y coste en producción y complica la integración con sistemas que esperan respuestas cortas.
- Novedad y soporte: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no hay evidencia de mantenimiento posterior; el autor no ofrece soporte ni garantías.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SonoALE/useless-overthinker-135m
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
