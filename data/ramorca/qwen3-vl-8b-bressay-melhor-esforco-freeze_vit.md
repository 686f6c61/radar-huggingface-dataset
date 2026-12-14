# ramorca/qwen3-vl-8b-bressay-melhor-esforco-freeze_vit

## Resumen

El modelo `ramorca/qwen3-vl-8b-bressay-melhor-esforco-freeze_vit` es un ajuste fino mediante LoRA del modelo base `Qwen/Qwen3-VL-8B-Instruct`, publicado por el usuario ramorca en Hugging Face. Se trata de un adaptador especializado en el reconocimiento óptico de caracteres (OCR) de escritura manuscrita en portugués brasileño, entrenado sobre el conjunto de datos BRESSAY, que contiene anotaciones a nivel de palabra, línea y párrafo. El objetivo declarado es la transcripción fiel de redacciones manuscritas, una tarea clásica de visión por computador aplicada a documentos.

El checkpoint resultante conserva la arquitectura multimodal Qwen3-VL de 8B parámetros, pero con la torre visual congelada (`freeze_vit=True`) durante el entrenamiento, de modo que solo se adaptan las proyecciones de atención y las capas MLP del modelo de lenguaje mediante LoRA con rango 16. El repositorio ocupa 17,5 GB y contiene pesos en formato safetensors, con 8.767.123.696 parámetros totales según los metadatos del Hub.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de especialización de un VLM de última generación para una tarea de nicho; por otro, advierte de que los resultados publicados por el autor son modestos (precisión de validación del 20,8 % y CER del 25,7 %), lo que lo sitúa como un experimento de investigación más que como un modelo listo para producción. La información disponible sobre licencia, idiomas y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL): torre visual congelada + modelo de lenguaje con adaptadores LoRA |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible oficialmente; el entrenamiento y la evaluacion se centran en portugues brasileño |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Configuracion LoRA | r=16, alpha=32, dropout=0.05 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Epocas de entrenamiento | 2 |
| Learning rate | 0.0001 (scheduler cosine, warmup 0.05) |
| Resolucion de imagen | default (min 1024 / max 16777216 px) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-VL-8B-Instruct`, un transformer multimodal que combina un codificador visual con un modelo de lenguaje de 8B parámetros. Sobre esta base se aplica un ajuste LoRA con rango 16 y alpha 32 sobre los módulos de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y las capas MLP (`gate_proj`, `up_proj`, `down_proj`). La innovación principal de esta receta es la congelación de la torre visual (`freeze_vit=True`), que reduce el coste computacional y el número de parámetros entrenables, asumiendo que las representaciones visuales del modelo base son suficientemente ricas para la tarea de OCR manuscrito.

El entrenamiento se realizó durante 2 épocas sobre 60.000 muestras del split `training` de BRESSAY, con una composición de 35.439 palabras únicas, 19.561 líneas únicas y 5.000 líneas de párrafo extraídas de 2.733 párrafos únicos (factor de repetición 1,83×). La validación empleó 640 recortes (256 palabras, 256 líneas y 128 párrafos) del split `validation`. Se usaron tres estilos de prompt (faithful, simple, strict) durante el entrenamiento y el prompt `faithful` para la evaluación. No se documentan fases de RLHF, DPO ni datos adicionales de alineación.

## Capacidades

- Transcripción de texto manuscrito en portugués brasileño a nivel de palabra, línea y párrafo.
- Generación de texto y razonamiento heredados del modelo base Qwen3-VL-8B-Instruct (no verificados en esta ficha).
- Procesamiento de imágenes con resolución variable (mínimo 1024 px, máximo 16.777.216 px).
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este ajuste.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; el ajuste se orienta al portugués brasileño.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de redacciones escolares: el modelo puede transcribir redacciones manuscritas en portugués brasileño, lo que resulta útil para plataformas educativas que necesitan convertir exámenes en texto plano para su corrección automática.
- Archivado de documentos históricos: permite procesar manuscritos con anotaciones a nivel de línea y párrafo, facilitando la indexación y búsqueda posterior en archivos digitales.
- Extracción de texto en formularios manuscritos: adecuado para digitalizar campos rellenados a mano en encuestas o formularios, siempre que se acepte un CER en torno al 25 %.
- Preprocesamiento para pipelines de NLP: la transcripción puede servir como paso previo a tareas de análisis de sentimiento o clasificación de documentos, aunque la calidad actual limita su uso en producción.
- Investigación en OCR manuscrito: el modelo sirve como línea base para experimentos de ajuste fino con LoRA y torre visual congelada, permitiendo comparar recetas de entrenamiento.
- Evaluación de técnicas de congelación de la torre visual: útil para estudiar el impacto de `freeze_vit` en tareas de reconocimiento de escritura, dado que el autor documenta la receta completa.
- Prototipado rápido de asistentes de transcripción: gracias a su tamaño de 8B, puede desplegarse en entornos con una sola GPU para pruebas de concepto, aunque con reservas por su precisión limitada.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son las métricas de validación del ajuste:

| Metrica | Valor |
|---|---|
| Mejor epoca | 2 |
| Precision de validacion (val accuracy) | 0,2083 (20,83 %) |
| CER de validacion (val CER) | 0,2574 (25,74 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. No se dispone de comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 17,5 GB solo para los pesos, más overhead de activaciones y del codificador visual; se recomienda al menos 24 GB.
- VRAM estimada con cuantización de 8 bits: alrededor de 9-10 GB, aunque no se documentan pesos cuantizados en el repositorio.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090 (24 GB) también podría ser suficiente en fp16 con cuidado en la resolución de imagen.
- ¿Cabe en GPU de consumo? Sí, en RTX 4090 o RTX 3090 con 24 GB en fp16, siempre que se limite la resolución de imagen; en GPUs de 16 GB requeriría cuantización no documentada.
- Opciones de despliegue: vLLM, TGI o transformers con soporte Qwen3-VL; llama.cpp/Ollama no están documentados para este checkpoint y requerirían conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ramorca/qwen3-vl-8b-bressay-melhor-esforco-freeze_vit | 8,77B | no disponible | OCR manuscrito PT-BR (LoRA) | no disponible | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | ~8B | no disponible en esta ficha | VLM generalista | no disponible en esta ficha | Hugging Face |
| Modelos OCR especializados (p. ej. TrOCR) | variable (≈300M-1B) | no aplica | OCR manuscrito | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos en la información proporcionada. La comparación se limita a parámetros, enfoque y disponibilidad.

## Limitaciones y advertencias

- Precisión de validación baja (20,83 %) y CER elevado (25,74 %), lo que indica que la transcripción comete errores frecuentes y no es fiable para producción sin revisión humana.
- Sesgos conocidos: no documentados; al entrenarse solo con BRESSAY (portugués brasileño), el rendimiento fuera de ese dominio o idioma es incierto.
- Riesgo de alucinación: inherente a los modelos generativos; puede inventar texto no presente en la imagen, especialmente en recortes ambiguos.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto; el ajuste está orientado al portugués brasileño y no se garantiza soporte multilingüe.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial; además, la licencia del modelo base Qwen3-VL-8B-Instruct debe verificarse por separado.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes, sin validación externa; el checkpoint se publicó en diciembre de 2026 y no hay evidencia de mantenimiento.
- La torre visual congelada puede limitar la adaptación a dominios visuales muy distintos del dataset de entrenamiento.
- No se documentan pesos cuantizados ni conversiones a GGUF, lo que dificulta el despliegue en entornos con recursos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ramorca/qwen3-vl-8b-bressay-melhor-esforco-freeze_vit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset BRESSAY: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
