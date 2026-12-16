# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r1

## Resumen

`gsm8k-jv-s01c_language_medium-llama32-3b-sft-r1` es un checkpoint de ajuste fino del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario sanggusti en Hugging Face. Forma parte de un estudio de "native-preference-tuning" (configuración `s01c_language_medium`) orientado a mejorar el rendimiento en tareas de razonamiento matemático en javanés (`jv`), un idioma de bajos recursos. El ajuste se realiza mediante RFT-SFT con LoRA sobre el dataset `sanggusti/gsm8k-jv-rft` (395 filas), con semilla 11.

El modelo hereda la arquitectura transformer de Llama 3.2 3B Instruct, con aproximadamente 3.200 millones de parámetros, ventana de contexto de 128.000 tokens y licencia MIT declarada en la model card (aunque la ficha de Hugging Face aparece como "no disponible"). Su relevancia reside en ser un artefacto de investigación reproducible que documenta hiperparámetros, revisión exacta del dataset y evaluación con intervalos de confianza Wilson, algo poco habitual en modelos para idiomas de bajos recursos.

El checkpoint se distribuye en formato safetensors con un tamaño de repositorio de 6,5 GB, lo que sugiere pesos en precisión completa o mixta (bf16/fp16) más los ficheros auxiliares de LoRA y tokenizer. Las descargas registradas son 65 y no tiene likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | ~3.200 millones (modelo base Llama-3.2-3B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del base) |
| Tipos de cuantizacion | No disponible en la model card; compatible con cuantizacion estandar de Llama (GPTQ, AWQ, GGUF) al derivar del base |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; el base soporta multilingüe (8 idiomas oficiales de Llama 3.2) |
| Licencia | MIT (declarada en la model card); la ficha de HF indica "no disponible" |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atención causal estándar y RoPE. El ajuste se realizó con la técnica RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre 395 filas del dataset `sanggusti/gsm8k-jv-rft` (revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`), con cobertura del 0,395.

Los hiperparámetros documentados son: LoRA con rango 16, alpha 32, dropout 0,05, módulos entrenables `all-linear` (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj), batch size 4, learning rate 2e-4 con scheduler coseno, 3 épocas, warmup ratio 0,03, weight decay 0,0, max_grad_norm 1,0, train_on_inputs=True y scheduler_num_cycles 0,5. No se documenta el número total de tokens de entrenamiento ni si hubo fases adicionales de RLHF o DPO más allá del RFT.

La innovación principal no es arquitectónica sino metodológica: el estudio registra la revisión exacta del dataset, la configuración de la serie y los ficheros de evaluación, lo que permite reproducibilidad completa del experimento.

## Capacidades

- Generación de texto en javanés y en los idiomas del modelo base (inglés, español, francés, alemán, hindi, italiano, portugués, tailandés).
- Razonamiento matemático en javanés, evaluado específicamente con el scorer `numeric_match_locale` sobre el conjunto `sanggusti/gsm8k-jv@2b92d78b`.
- Resolución de problemas aritméticos de tipo GSM8K (problemas de primaria en varias etapas).
- Hereda las capacidades del base Llama-3.2-3B-Instruct: generación de código, instrucciones multi-turno, tool calling y function calling básico.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la model card.

## Casos de uso

- Investigación sobre ajuste fino en idiomas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar el efecto de RFT-SFT con LoRA sobre el rendimiento matemático en javanés, comparando contra el base con la misma partición de evaluación.
- Evaluación comparativa de métodos de preferencia: al documentar semilla, hiperparámetros y revisión del dataset, permite replicar el experimento y comparar contra otras configuraciones de la serie `s01c_language_medium`.
- Tutoría matemática en javanés: el modelo puede resolver problemas aritméticos de varias etapas en un idioma con pocos recursos, útil para herramientas educativas locales.
- Generación de datos sintéticos en javanés: puede emplearse para producir soluciones paso a paso que alimenten otros pipelines de entrenamiento o validación.
- Benchmarking de cuantización: al derivar de Llama-3.2-3B, es posible cuantizarlo a GGUF o AWQ y medir la degradación del rendimiento matemático en javanés.
- Prototipado de asistentes conversacionales multilingües: el modelo base ofrece tool calling y contexto de 128.000 tokens, útil para prototipos que requieran instrucciones largas en javanés.
- Validación de pipelines de evaluación: el scorer `numeric_match_locale` y los intervalos Wilson documentados permiten usar el checkpoint como caso de prueba para sistemas de evaluación automatizada.

## Benchmarks y rendimiento

La model card reporta una única evaluación con el scorer `numeric_match_locale` (primario), decodificación con temperatura 0,0 y máximo de 2048 tokens:

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| jv | native, contrast base | 0,3328 [0,308, 0,359] | 1319 | ? | ? | `sanggusti/gsm8k-jv@2b92d78b` |

Los intervalos son Wilson al 95 %. Los valores de referencia del modelo base y el delta aparecen como "?" en la model card, por lo que no se dispone de la comparación numérica directa. No se han publicado resultados de MMLU, HumanEval, GSM8K en inglés ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5-7 GB de pesos más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para contextos moderados.
- En cuantización de 8 bits: ~3,5-4 GB de pesos; en 4 bits (GPTQ/AWQ/GGUF Q4): ~2-2,5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción con contexto largo; RTX 4090, RTX 3090, RTX 4080 para inferencia local en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior en bf16 con contexto moderado; en cuantización 4 bits cabe en GPUs de 6-8 GB (RTX 2060, RTX 3050).
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI, llama.cpp, Ollama y LM Studio mediante conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r1` | ~3,2 B | 128.000 | SFT LoRA en javanés (GSM8K-jv) | MIT (model card) | Hugging Face, 65 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | ~3,2 B | 128.000 | Instruct general multilingüe | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| `meta-llama/Llama-3.2-1B-Instruct` | ~1,2 B | 128.000 | Instruct general, menor tamaño | Llama 3.2 Community License | Hugging Face |
| `Qwen2.5-3B-Instruct` | ~3,1 B | 32.768 | Instruct multilingüe (29 idiomas) | Apache 2.0 | Hugging Face |

La comparación directa de rendimiento con estos modelos no está disponible porque la model card no reporta el valor del base ni del delta en la evaluación. La principal diferencia frente al base es el ajuste específico en javanés para tareas matemáticas; frente a Qwen2.5-3B, la licencia MIT del checkpoint (si se confirma) resulta más permisiva que la licencia comunitaria de Llama, aunque el modelo base subyacente sigue sujeto a los términos de Llama 3.2.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo etiqueta como "Research artifact" y remite a los informes del estudio para conocer su alcance; no está pensado para producción sin validación adicional.
- Evaluación limitada: solo se reporta una métrica (`numeric_match_locale`) sobre un conjunto de 1319 ejemplos en javanés; no hay datos de MMLU, HumanEval ni evaluaciones de seguridad.
- Sesgos conocidos: no documentados en la model card; al derivar de Llama 3.2, hereda los sesgos del base y los del dataset GSM8K-jv de 395 filas, que puede estar sesgado hacia problemas escolares típicos.
- Riesgo de alucinación: no evaluado; en tareas matemáticas el scorer numérico mitiga parcialmente el problema, pero no hay análisis de errores.
- Limitaciones de contexto e idioma: el ajuste se centra en javanés; el rendimiento en otros idiomas puede degradarse respecto al base. La ventana de 128.000 tokens es la del base, pero no hay evidencia de que el ajuste LoRA preserve el rendimiento en contextos largos.
- Restricciones de licencia: la model card declara MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License, que impone restricciones de uso comercial y de atribución; es necesario verificar la compatibilidad antes de uso comercial.
- El tamaño de pesos de 6,5 GB sugiere que el checkpoint puede incluir pesos fusionados o en precisión alta; conviene verificar el formato exacto antes de desplegar.
- Datos de evaluación incompletos: los campos "Base" y "Delta" aparecen como "?" en la model card, lo que impide cuantificar la mejora frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-jv (revisión `2b92d78b`)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
