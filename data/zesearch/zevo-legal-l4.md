# Zesearch/Zevo-Legal-L4

## Resumen

Zevo-Legal-L4 es un adaptador LoRA de tipo PEFT para generación de texto en el dominio jurídico, desarrollado por Zesearch mediante un proceso de evolución autónoma de modelos en nivel de autonomía L4. El modelo parte de la base Qwen/Qwen3-8B y se ha afinado con GRPO (Group Relative Policy Optimization) sobre la iteración 15 de la ejecución registrada con ID `33aa2626-ec50-4e1b-b6c3-271966861ae1`. El repositorio contiene únicamente el adaptador (0,4 GB), no los pesos completos del modelo base.

El modelo está orientado a la resolución de preguntas jurídicas, especialmente en formato de elección múltiple, tal como se refleja en su prompt de ejemplo y en los benchmarks evaluados (MMLU-Law, MMLU-Pro-Law y CaseHOLD). Su relevancia radica en ser un caso documentado de evolución autónoma de modelos aplicada a un dominio especializado, con trazabilidad pública del experimento, historial de entrenamiento y resultados de validación y test separados. Está liberado bajo licencia Apache 2.0, con la salvedad de que el uso queda sujeto también a los términos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3-8B) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (sujeta a la licencia del modelo base Qwen/Qwen3-8B) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Zevo-Legal-L4 no es un modelo entrenado desde cero, sino un adaptador LoRA (PEFT) montado sobre Qwen/Qwen3-8B, un transformer de 8.000 millones de parámetros. El adaptador se ha obtenido mediante GRPO, un método de optimización de política por grupo que se emplea habitualmente para afinar modelos con recompensas verificables. El proceso de selección lo realizó el sistema Zevo de forma autónoma en nivel L4: el sistema eligió el modelo base, el método de entrenamiento, los datos y los detalles de ejecución.

El checkpoint liberado es el seleccionado por validación de la iteración 15, que no tiene por qué coincidir con la última iteración entrenada. Los resultados de test se evaluaron de forma independiente y no se usaron para seleccionar el checkpoint. El repositorio incluye pesos de inferencia, ficheros de tokenizador y configuración, y metadatos de evaluación; excluye el estado del optimizador y los registros internos de ejecución. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generación de texto en inglés orientada a preguntas jurídicas, con especial énfasis en formato de elección múltiple.
- Razonamiento jurídico guiado por prompt: el ejemplo de la model card instruye al modelo para identificar la norma o doctrina aplicable, aplicarla a los hechos en un máximo de cuatro frases y cerrar con una línea `Final Answer: X`.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`), con roles de sistema y usuario.
- Soporte de decodificación determinista (`do_sample=False`) y de generación con muestreo.
- Capacidad de seguir instrucciones de formato estrictas (por ejemplo, terminar con una línea final concreta).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma del repositorio.

## Casos de uso

- Evaluación de razonamiento jurídico en formato de elección múltiple: el modelo está específicamente afinado para responder preguntas tipo MMLU-Law, MMLU-Pro-Law y CaseHOLD, siguiendo el prompt de sistema del ejemplo, lo que lo hace adecuado como banco de pruebas de técnicas de evolución autónoma de modelos.
- Investigación en evolución autónoma de modelos: el repositorio publica el run ID, el historial de entrenamiento y los resultados de validación y test, lo que permite reproducir y auditar el proceso de selección de checkpoint.
- Asistencia en formación jurídica: el modelo puede explicar en un máximo de cuatro frases la norma o doctrina aplicable a un supuesto de hecho y señalar la opción correcta, útil como apoyo en materiales de estudio de casos.
- Clasificación y respuesta a preguntas de exámenes tipo test: integrado en pipelines de evaluación académica o de oposiciones, el modelo puede generar respuestas con formato controlado (`Final Answer: X`) para su corrección automática.
- Prototipado de asistentes legales de primera línea: al ser un adaptador LoRA de 0,4 GB sobre Qwen3-8B, permite experimentar con especialización jurídica sin desplegar un modelo completo adicional, siempre que se cargue el base exacto.
- Análisis de jurisprudencia en tareas de recuperación y respuesta: combinado con un sistema RAG que aporte fragmentos de sentencias o normativa, el modelo puede aplicar la doctrina al caso planteado, aunque su fiabilidad en entradas arbitrarias no está garantizada.
- Comparación de métodos de afinado: sirve como referencia para comparar GRPO frente a otros métodos de ajuste en dominios especializados, dado que la model card reporta baseline inicial y referencia humana diseñada.

## Benchmarks y rendimiento

Los resultados publicados en la model card son porcentajes; la media de suite da el mismo peso a cada benchmark dentro de cada split. Validación y test usan conjuntos distintos y no son intercambiables.

| Metrica | Score (%) |
|---|---:|
| Media de suite en validacion | 56,93 |
| Media de suite en test | 60,62 |
| Baseline inicial en test (comparacion del paper) | 53,86 |
| Referencia humana en test (comparacion del paper) | 48,63 |

Benchmarks de validación:

| Benchmark | Score (%) |
|---|---:|
| MMLU-Law | 54,71 |
| MMLU-Pro-Law | 39,89 |
| CaseHOLD | 76,20 |

Benchmarks de test:

| Benchmark | Score (%) |
|---|---:|
| MMLU-Law | 66,56 |
| MMLU-Pro-Law | 39,82 |
| CaseHOLD | 75,48 |

Notas de la model card: el baseline y la referencia humana siguen las tablas del paper; los baselines compartidos del modelo inicial se promedian entre sus evaluaciones de referencia, excluyendo el baseline marcado de Medicine L2; L4 usa el baseline de su modelo base seleccionado. La referencia humana denota un checkpoint de referencia entrenado por humanos, no precisión humana, y las comparaciones pueden implicar modelos base distintos.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,4 GB, pero la inferencia requiere cargar el modelo base Qwen/Qwen3-8B completo.
- VRAM estimada para el modelo base en precisión completa (BF16/FP16): en torno a 16 GB solo para pesos, más overhead de activaciones y KV cache; con cuantización de 8 bits, aproximadamente 8-10 GB; con cuantización de 4 bits, aproximadamente 5-6 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con margen de contexto; RTX 4090 (24 GB) es suficiente para BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 y en GPUs de 16 GB o más en cuantización de 8 bits; en GPUs de 8-12 GB solo con cuantización de 4 bits.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` + `accelerate`; al ser un adaptador LoRA sobre un modelo de la familia Qwen, es compatible con servidores que soportan LoRA, como vLLM o TGI, y con llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Legal-L4 (adaptador sobre Qwen3-8B) | 8B (base) + LoRA | No disponible | Media test 60,62%; MMLU-Law 66,56% | Apache 2.0 (sujeta al base) | Hugging Face, adaptador PEFT |
| Baseline inicial del paper (modelo base sin afinar) | No disponible | No disponible | Media test 53,86% | No disponible | Referencia del paper |
| Referencia humana del paper (checkpoint entrenado por humanos) | No disponible | No disponible | Media test 48,63% | No disponible | Referencia del paper |

No se dispone de datos de otros modelos jurídicos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo se libera para investigación sobre evolución autónoma de modelos; las puntuaciones describen la suite de evaluación reportada y no establecen fiabilidad en entradas arbitrarias.
- Las salidas pueden ser incorrectas o sesgadas; el propio autor advierte que el modelo no sustituye el juicio legal profesional.
- Sesgos conocidos: no se documentan sesgos específicos, pero al estar entrenado solo en inglés y sobre benchmarks jurídicos de EE. UU. (MMLU-Law, CaseHOLD), su aplicabilidad a otros ordenamientos jurídicos no está garantizada.
- Riesgo de alucinación: no se reportan tasas de alucinación; en un dominio jurídico, cualquier salida debe verificarse contra fuentes normativas primarias.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está especificada en la model card.
- Restricciones de licencia: Apache 2.0 para el adaptador, pero el uso queda sujeto a la licencia y términos del modelo base Qwen/Qwen3-8B, que deben consultarse antes de un uso comercial.
- Caveat de producción: el repositorio contiene solo el adaptador; es imprescindible cargar exactamente Qwen/Qwen3-8B y usar el tokenizador y la plantilla de chat incluidos en el repositorio.
- El checkpoint liberado es el seleccionado por validación de la iteración 15, no necesariamente el último entrenado; los resultados de test no se usaron para su selección.
- Las comparaciones con baseline y referencia humana pueden implicar modelos base distintos y no son directamente equivalentes.

## Enlaces

- Hugging Face: https://huggingface.co/Zesearch/Zevo-Legal-L4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Paper: https://arxiv.org/pdf/2612.22933
- Run público: https://console.zevoai.dev/runs/33aa2626-ec50-4e1b-b6c3-271966861ae1?from=public
- Colección Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Colección Law: https://huggingface.co/collections/Zesearch/zevo-law-6b14a9ed55c6efc2c72165ff
