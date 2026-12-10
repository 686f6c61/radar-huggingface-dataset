# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r3

## Resumen

El modelo `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r3` es un ajuste fino de un modelo de la familia Qwen (identificado en el repositorio como `qwen3_5_text`) publicado por el usuario sanggusti en Hugging Face. Por su nomenclatura, se trata de un experimento de fine-tuning orientado a la resolución de problemas matemáticos del conjunto GSM8K, con una variante de prompt en indonesio (`id`), un nivel de dificultad medio (`language_medium`) y una etapa de alineamiento mediante DPO (Direct Preference Optimization). El sufijo `r3` sugiere una tercera repetición o iteración del experimento.

El modelo cuenta con 1.881.825.088 parámetros (aproximadamente 1,88 mil millones), lo que lo sitúa en la categoría de modelos pequeños, adecuados para despliegue en hardware de consumo. El repositorio ocupa 3,9 GB en formato safetensors y es compatible con la librería transformers. La model card está generada automáticamente y no aporta información sustantiva sobre arquitectura, datos de entrenamiento, licencia o idiomas.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un artefacto de investigación reproducible sobre razonamiento matemático en un idioma de bajos recursos (indonesio) mediante DPO, un área de interés creciente para evaluar la transferencia de capacidades de razonamiento entre lenguas. No obstante, la ausencia de documentación y de métricas publicadas obliga a tratar el modelo con cautela en cualquier contexto de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, segun tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible (el nombre sugiere evaluacion en indonesio) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La etiqueta `qwen3_5_text` indica que el modelo base pertenece a la familia Qwen 3.5 en su variante textual, es decir, un transformer decoder-only con atención causal estándar. El tamaño de 1,88 B de parámetros es coherente con las variantes pequeñas de esa familia. No se dispone de información sobre el número de capas, dimensión oculta, número de cabezas de atención ni longitud de contexto nativa.

El proceso de entrenamiento documentado en el nombre del repositorio incluye dos fases: un ajuste supervisado (SFT) sobre el conjunto GSM8K en indonesio con una configuración de prompt de dificultad media, seguido de una etapa de DPO (Direct Preference Optimization) para alinear las respuestas hacia soluciones correctas. La librería `trl` aparece en las etiquetas, lo que confirma el uso de la librería TRL de Hugging Face para el entrenamiento con preferencias. No se especifican hiperparámetros, número de pasos, tamaño del dataset de preferencias ni composición de los pares elegidos/rechazados.

## Capacidades

- Generación de texto conversacional en formato chat (tag `conversational`).
- Razonamiento matemático de tipo GSM8K: resolución de problemas aritméticos de varios pasos en indonesio.
- Alineamiento mediante DPO, orientado a preferir cadenas de razonamiento correctas frente a incorrectas.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- Soporte de tool calling: no disponible.
- Capacidades de agente o razonamiento multi-paso general: no disponible.
- Capacidades multilingües: no disponible; el entrenamiento parece centrado en indonesio.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación de transferencia de razonamiento matemático entre idiomas: el modelo permite estudiar si el DPO sobre GSM8K en indonesio mejora la precisión aritmética respecto al modelo base, sirviendo como banco de pruebas para investigaciones sobre multilingüismo y razonamiento.
- Reproducción de experimentos de alineamiento con DPO: investigadores pueden reutilizar el checkpoint como punto de partida para comparar configuraciones de preferencias (por ejemplo, distintos pares elegidos/rechazados) sobre el mismo modelo base.
- Generación de soluciones paso a paso en indonesio: útil para construir datasets sintéticos de cadenas de razonamiento matemático en ese idioma, que luego pueden filtrarse y usarse para entrenar modelos mayores.
- Tutoría matemática de bajo coste: al ser un modelo de 1,88 B, puede desplegarse en una GPU de consumo para ofrecer explicaciones de problemas aritméticos a estudiantes indonesios, siempre con supervisión humana.
- Baseline en pipelines de evaluación de modelos pequeños: sirve como referencia para comparar el rendimiento de modelos de menos de 2 B en tareas GSM8K en indonesio frente a alternativas como Qwen2.5-1.5B o Gemma-2-2B.
- Investigación sobre sesgos de idioma en fine-tuning: permite analizar cómo el ajuste en un idioma de bajos recursos afecta a la coherencia y corrección de las respuestas, comparando con el modelo base sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 4,5 a 6 GB para contextos moderados).
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB para pesos.
- VRAM estimada en cuantización de 4 bits (GGUF/AWQ/GPTQ): alrededor de 1,1 a 1,5 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para bf16 (RTX 3060, RTX 4060, RTX 4070); para cuantización 4 bits, GPUs con 4 GB o más (GTX 1650, RTX 3050).
- Cabe en GPU de consumo: sí, en la mayoría de modelos con 6 GB o más en precisión completa, y en 4 GB con cuantización.
- Opciones de despliegue: transformers (nativo), vLLM, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r3 | 1,88 B | no disponible | no disponible | Hugging Face | Fine-tuning DPO sobre GSM8K en indonesio |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | Apache 2.0 | Hugging Face, Ollama | Modelo base generalista con buen rendimiento en matemáticas |
| Gemma-2-2B-it | 2,6 B | 8.192 tokens | Gemma Terms of Use | Hugging Face, Kaggle | Modelo de Google con alineamiento RLHF |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 tokens | Apache 2.0 | Hugging Face | Modelo pequeño de Hugging Face optimizado para eficiencia |

La comparación es aproximada: no se dispone de métricas del modelo evaluado que permitan contrastar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta sesgos, datos de entrenamiento ni evaluación; cualquier uso en producción requiere validación propia.
- La licencia no está especificada, lo que impide determinar si el uso comercial está permitido. Es imprescindible contactar con el autor antes de cualquier despliegue comercial.
- El modelo está entrenado específicamente para GSM8K en indonesio; su rendimiento fuera de ese dominio y ese idioma es desconocido y probablemente degradado.
- Riesgo de alucinación elevado en modelos de 1,88 B, especialmente en problemas matemáticos que requieren varios pasos de razonamiento.
- El DPO puede haber sobreajustado a patrones de respuesta del dataset de preferencias, reduciendo la diversidad de las soluciones generadas.
- No se especifica la longitud de contexto, por lo que problemas largos pueden truncarse sin aviso.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- La fecha de creación (2026-12-10) es posterior a la fecha actual en muchos entornos, lo que puede indicar un error de metadatos o un repositorio de prueba; conviene verificar la integridad de los pesos antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r3
- Paper de TRL (referencia del framework de entrenamiento): https://arxiv.org/abs/1910.09700
- Documentación de TRL: https://huggingface.co/docs/trl
- Documentación de DPO en TRL: https://huggingface.co/docs/trl/dpo_trainer
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
