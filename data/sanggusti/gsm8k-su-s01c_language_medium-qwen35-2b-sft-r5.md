# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r5

## Resumen

El modelo `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r5` es un ajuste fino supervisado (SFT) publicado en Hugging Face por el usuario `sanggusti`. Se trata de un derivado de la familia Qwen 3.5, según indica el identificador del repositorio y la etiqueta de arquitectura `qwen3_5_text`, con un total de 1.881.825.088 parámetros según los pesos en safetensors. El nombre sugiere que el ajuste se ha realizado sobre el conjunto de datos GSM8K (problemas de matemáticas de nivel escolar) y que forma parte de una campaña de experimentos identificada como `s01c_language_medium`, con la iteración `r5`. El modelo está etiquetado con `trl` y `sft`, lo que confirma que se ha entrenado mediante el `SFTTrainer` de la librería TRL.

La relevancia de esta ficha es limitada en términos de documentación: la model card es la plantilla automática de Hugging Face y no contiene información sustantiva sobre datos de entrenamiento, hiperparámetros, evaluación o licencia. El repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado el 9 de diciembre de 2026. Esto indica que se trata de un artefacto de investigación o de un experimento personal, no de un modelo destinado a producción ni ampliamente validado por la comunidad.

A pesar de la escasez de información, la ficha se completa a partir de los metadatos disponibles (tamaño de parámetros, tamaño del repositorio, pipeline, etiquetas) y de las convenciones de la familia Qwen 3.5 cuando los datos no se contradicen. Cualquier dato no confirmado se marca explícitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (etiqueta `qwen3_5_text`), presumiblemente basada en Qwen 3.5 |
| Parametros totales | 1.881.825.088 (≈1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,9 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Etiquetas | transformers, safetensors, qwen3_5_text, text-generation, trl, sft, conversational, arxiv:1910.09700, endpoints_compatible, region:us |

## Arquitectura y entrenamiento

La arquitectura declarada es `qwen3_5_text`, lo que sitúa al modelo en la familia Qwen 3.5 de Alibaba, en su variante exclusivamente de texto. El recuento real de parámetros en safetensors es de 1.881.825.088, lo que corresponde a un modelo de aproximadamente 1,9 mil millones de parámetros, coherente con la designación "2b" del identificador. No se dispone de información sobre el número de capas, dimensiones ocultas, cabezas de atención ni mecanismos específicos (atención lineal, decodificación especulativa, etc.) más allá de la etiqueta de arquitectura.

El entrenamiento se realizó mediante ajuste fino supervisado (SFT) con la librería TRL, tal como indican las etiquetas `trl` y `sft`. El nombre del repositorio incluye `gsm8k`, lo que sugiere que el conjunto de datos de ajuste fue GSM8K (problemas aritméticos de varios pasos). No se especifican el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO, hiperparámetros (tasa de aprendizaje, batch size, épocas) ni el checkpoint base exacto. La model card no aporta ninguno de estos datos y remite a "[More Information Needed]" en todas las secciones.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational`.
- Razonamiento aritmético de varios pasos, presumiblemente reforzado por el ajuste sobre GSM8K, aunque no hay evaluación publicada que lo confirme.
- Generación de texto general propia de un modelo de ~1,9B parámetros de la familia Qwen 3.5.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible; la etiqueta `qwen3_5_text` sugiere que es solo texto.

## Casos de uso

- Experimentación académica con SFT sobre GSM8K: el modelo sirve como punto de partida para reproducir o comparar recetas de ajuste fino en razonamiento aritmético, dado que su nombre codifica la configuración del experimento (`s01c_language_medium`, `r5`).
- Evaluación de técnicas de ajuste con TRL: al estar entrenado con `SFTTrainer`, es útil para estudiar el efecto de hiperparámetros y datasets en modelos pequeños de ~1,9B.
- Generación de texto en entornos con recursos limitados: con 1,88B parámetros y pesos en safetensors de 3,9 GB, cabe en GPUs de consumo con cuantización, aunque no se publican versiones GGUF.
- Prototipado de asistentes conversacionales: la etiqueta `conversational` indica que el modelo está formateado para diálogo multi-turno, adecuado para pruebas de concepto.
- Investigación sobre alucinación en matemáticas: al estar ajustado sobre GSM8K, permite analizar errores aritméticos y de razonamiento en modelos pequeños.
- Base para posteriores ajustes (continued pretraining o DPO): al ser un checkpoint SFT abierto en pesos safetensors, puede servir como inicialización para experimentos posteriores.
- Despliegue con `transformers` y endpoints compatibles: la etiqueta `endpoints_compatible` sugiere que puede servirse mediante la infraestructura de Hugging Face Inference Endpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye sección de evaluación con datos y el repositorio no adjunta métricas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 5-7 GB en contexto moderado).
- VRAM estimada en cuantización de 8 bits: ~2 GB para pesos; en 4 bits: ~1 GB para pesos. No se publican cuantizaciones oficiales, por lo que habría que generarlas.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput; cualquier GPU con ≥8 GB debería bastar en fp16 para contextos cortos.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16, y en 4-6 GB con cuantización.
- Opciones de despliegue: `transformers` (librería declarada), vLLM, TGI, llama.cpp u Ollama previa conversión a GGUF (no se proporcionan archivos GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r5 | 1,88B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | 1,54B | 32 768 tokens | Apache 2.0 | Hugging Face, ampliamente validado |
| Qwen2.5-3B-Instruct | 3,09B | 32 768 tokens | Qwen Research License | Hugging Face |
| Llama 3.2 1B Instruct | 1,24B | 128 000 tokens | Llama 3.2 Community License | Hugging Face, Meta |

La comparación es aproximada: no se dispone de datos de contexto, licencia ni rendimiento del modelo evaluado, por lo que la tabla solo contrasta parámetros y disponibilidad. Los modelos Qwen 2.5 y Llama 3.2 se incluyen como alternativas de tamaño similar en la categoría de modelos pequeños instructivos.

## Limitaciones y advertencias

- La model card es la plantilla automática y no documenta sesgos, datos de entrenamiento ni evaluación; no hay garantía sobre el comportamiento del modelo.
- Riesgo elevado de alucinación y errores aritméticos: es un modelo de ~1,9B ajustado sobre GSM8K, sin evaluación publicada que confirme su precisión.
- Licencia no disponible: no se puede asumir uso comercial; hay que contactar con el autor o tratar el modelo como no licenciado para producción.
- Idiomas no especificados: no se garantiza soporte de castellano ni de otros idiomas distintos del inglés (idioma predominante en GSM8K).
- Contexto no documentado: no se conoce la ventana máxima, lo que impide planificar casos de uso con contexto largo.
- Cero descargas y cero likes: no hay evidencia de validación por la comunidad ni de reproducibilidad de resultados.
- El nombre del repositorio sugiere un experimento puntual (`r5`), no un modelo mantenido ni versionado de forma estable.
- No se publican cuantizaciones GGUF ni versiones optimizadas, lo que limita el despliegue en herramientas como llama.cpp u Ollama sin conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r5
- Paper de TRL citado en las etiquetas (arXiv:1910.09700): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Documentación de TRL SFTTrainer: https://huggingface.co/docs/trl/sft_trainer
- Familia Qwen (referencia de arquitectura): https://huggingface.co/Qwen
