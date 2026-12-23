# Srija9632/parisima-mixtral-8x7b-adapter

## Resumen

PARISIMA Mixtral 8x7B adapter es un adaptador LoRA publicado por Srija9632 sobre el modelo base Mistral AI Mixtral-8x7B-Instruct-v0.1 (46,7 mil millones de parámetros totales y 12,9 mil millones activos). Forma parte de un estudio de escalado de tamaño (size-study) del proyecto PARISIMA, orientado a la extracción de información legal en disputas civiles bajo la Indian Limitation Act de 1963. El adaptador se entrenó con las mismas 1.927 filas verificadas de cuentas de cliente que el lector PARISIMA de 4B ya publicado, con el objetivo de medir si un modelo MoE disperso a esta escala mejora los resultados en esa tarea.

El resultado del estudio es negativo: el adaptador Mixtral obtiene una tasa de victoria juzgada del 73,35%, por debajo del 85,16% del modelo denso Qwen3.5-9B y del 86,5% del Qwen3.5-2B entrenados con los mismos datos. La conclusión del autor es que, en esta tarea de ajuste de instrucciones con 1.927 filas, un modelo denso con los datos y la receta de entrenamiento adecuados supera a un MoE con más parámetros. El adaptador tiene un tamaño de repositorio de 0,3 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer, con adaptador LoRA en módulos de atención |
| Parametros totales | 46,7 mil millones (modelo base Mixtral-8x7B-Instruct-v0.1) |
| Parametros activos | 12,9 mil millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizaciones estándar de Mixtral) |
| Idiomas soportados | inglés (etiqueta `en` en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en bfloat16 o cuantizado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mixtral-8x7B-Instruct-v0.1, un transformer de tipo Mixture-of-Experts con 8 expertos por capa y enrutamiento disperso, que activa 12,9 mil millones de parámetros de los 46,7 mil millones totales. El ajuste se realizó con LoRA de rango 16 y alpha 32, dropout 0,05, únicamente en los módulos de proyección de atención (`k_proj`, `o_proj`, `q_proj`, `v_proj`), sin tocar las capas MLP ni los pesos de enrutamiento. Se entrenó durante 3 épocas con tasa de aprendizaje 5e-5 (programa coseno, warmup 0,03, ratio de LR mínimo 0,1), tamaño de lote máximo, weight decay 0,0 y recorte de gradiente 1,0.

Los datos de entrenamiento son el conjunto `indian_civil_dispute_extraction`, con 1.927 filas verificadas y respuestas verificadas por motor, idéntico al usado en el lector PARISIMA de 4B. El entrenamiento se lanzó el 19 de diciembre de 2026 mediante Adaption AutoScientist (experimento `3263192a-6510-4b50-a33c-3e4038a3c1a4`). No se menciona en la información disponible el uso de RLHF, DPO ni datos adicionales más allá de esas 1.927 filas.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Mixtral-8x7B-Instruct-v0.1.
- Extracción de información legal estructurada sobre disputas civiles y la Indian Limitation Act de 1963, tarea para la que fue ajustado.
- Razonamiento y generación de código propios del modelo base, aunque el ajuste LoRA se centra en la tarea legal.
- Soporte de tool calling y function calling heredado del modelo base (no verificado específicamente en el adaptador).
- Capacidades multilingües del modelo base no documentadas para el adaptador; la model card solo declara inglés.
- No se documentan modos especiales (thinking, visión, audio) en la información disponible.

## Casos de uso

- Extracción de campos de disputas civiles: el adaptador se aplica sobre Mixtral para identificar partes, fechas, montos y fundamentos legales en textos de casos bajo la Indian Limitation Act, usando las mismas instrucciones (`prompts.READER_INSTRUCTIONS`) del lector PARISIMA principal.
- Estudio comparativo de arquitecturas: sirve como referencia experimental para medir el efecto de sustituir un modelo denso de 9B por un MoE de 12,9B activos con los mismos datos y receta.
- Investigación sobre ajuste eficiente: el adaptador LoRA de 0,3 GB permite reproducir el experimento sin almacenar pesos completos del modelo base.
- Evaluación de modelos legales con jueces automáticos: el resultado juzgado (73,35% de tasa de victoria frente a Gemini 3.1 Pro) permite comparar recetas de entrenamiento en tareas de derecho indio.
- Docencia y análisis de limitaciones de escalado: el caso documenta que aumentar parámetros activos no garantiza mejor rendimiento con conjuntos de datos pequeños (1.927 filas).
- Integración en pipelines de PEFT: el adaptador se carga con `PeftModel.from_pretrained` sobre el base en bfloat16 con `device_map="auto"`, adecuado para entornos con GPU de gran memoria o cuantización del base.

## Benchmarks y rendimiento

| Modelo | Base | Filas de entrenamiento | Tasa de victoria juzgada |
|---|---|---|---|
| Lector 4B publicado | Qwen3.5-4B | 1.927 (verificadas) | 65,9% |
| Size study: 2B | Qwen3.5-2B | 1.927 (verificadas) | 86,5% |
| Size study: 9B | Qwen3.5-9B | 1.927 (verificadas) | 85,16% |
| Este adaptador Mixtral | Mixtral 8x7B (MoE) | 1.927 (verificadas) | 73,35% |

La evaluación la realizó Gemini 3.1 Pro sobre filas reservadas de la misma distribución de entrenamiento, contando empates como medio punto. Según el autor, se trata de una medida de preferencia, no de exactitud legal. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el modelo base Mixtral-8x7B en bfloat16: del orden de 90-100 GB, más el adaptador (0,3 GB); no se proporciona una cifra oficial en la información disponible.
- GPU recomendadas para bfloat16: A100 80GB (una o varias), H100 80GB o configuraciones multi-GPU; no cabe en una RTX 4090 en precisión completa.
- En cuantización de 4 bits el base puede aproximarse a unos 25-30 GB, lo que sigue requiriendo GPUs de gama alta o configuraciones multi-GPU; no se documentan requisitos oficiales.
- Opciones de despliegue: carga mediante `transformers` con `PeftModel` de PEFT; el modelo base puede servirse con vLLM, TGI o llama.cpp si se fusionan o cuantizan los pesos, aunque no se documenta compatibilidad específica del adaptador con esos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PARISIMA Mixtral 8x7B adapter | 46,7B totales / 12,9B activos | no disponible | 73,35% tasa de victoria | Apache-2.0 | Hugging Face (adaptador LoRA) |
| PARISIMA lector 4B | 4B densos | no disponible | 65,9% tasa de victoria | no disponible | Hugging Face (GGUF) |
| PARISIMA size-study 9B | 9B densos | no disponible | 85,16% tasa de victoria | no disponible | Hugging Face (adaptador) |
| PARISIMA size-study 2B | 2B densos | no disponible | 86,5% tasa de victoria | no disponible | no disponible |

El adaptador Mixtral supera al lector 4B publicado (73,35% frente a 65,9%) pero queda por debajo de los modelos densos de 2B y 9B entrenados con los mismos datos. La comparación de contexto y licencias de los modelos hermanos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no es utilizable sin el modelo base Mixtral-8x7B-Instruct-v0.1; si se redistribuyen pesos fusionados, deben revisarse los términos del base (Apache-2.0).
- Los resultados se miden con un juez automático (Gemini 3.1 Pro) sobre preferencia, no sobre exactitud legal verificada; no deben interpretarse como precisión jurídica.
- El conjunto de entrenamiento es pequeño (1.927 filas) y específico de la Indian Limitation Act de 1963, por lo que la generalización a otras jurisdicciones o materias legales no está demostrada.
- El idioma declarado es solo inglés; el comportamiento en castellano u otros idiomas no está documentado.
- El propio autor documenta que el MoE no supera a modelos densos más pequeños en esta tarea, por lo que no es la opción recomendada para producción legal frente al lector 4B o al adaptador de 9B.
- Riesgo de alucinación inherente al modelo base en tareas legales, sin evaluación específica de tasas de error factual en la información disponible.
- Sesgos conocidos del modelo base no documentados en la model card.
- La longitud de contexto del adaptador no se especifica; depende de la del modelo base Mixtral-8x7B-Instruct-v0.1.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/Srija9632/parisima-mixtral-8x7b-adapter
- Repositorio principal PARISIMA: https://github.com/SrijaMalhar/PARISIMA
- Lector 4B publicado (GGUF): https://huggingface.co/Srija9632/parisima-reader-4b-GGUF
- Adaptador hermano de 9B: https://huggingface.co/Srija9632/parisima-9b-adapter
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/Srija9632/adaption_indian_civil_dispute_extract
- Nota del size-study: https://github.com/SrijaMalhar/PARISIMA/blob/main/docs/model_size_study.md
- Modelo base: https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1
