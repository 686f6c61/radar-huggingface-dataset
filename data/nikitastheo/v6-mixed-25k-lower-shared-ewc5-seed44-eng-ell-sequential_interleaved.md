# nikitastheo/v6-mixed-25k-lower-shared-ewc5-seed44-eng-ell-sequential_interleaved

## Resumen

El modelo `nikitastheo/v6-mixed-25k-lower-shared-ewc5-seed44-eng-ell-sequential_interleaved` es un modelo de lenguaje causal de pequeno tamano (123,9 millones de parametros) publicado por el usuario nikitastheo en Hugging Face. Se trata de un experimento de investigacion centrado en el entrenamiento secuencial multilingue (ingles y griego) con tecnicas de mitigacion del olvido catastrofico, como se deduce del sufijo `ewc5` (Elastic Weight Consolidation con factor 5) y `sequential_interleaved` en el nombre del repositorio. El modelo esta construido sobre una configuracion tipo GPT-2 base y utiliza un tokenizador propio de vocabulario de 25.000 tokens en minusculas.

El modelo se entrena con un script propio de causal-LM basado en Hugging Face Accelerate (sin `Trainer`), lo que sugiere un flujo de experimentacion academica mas que un producto listo para produccion. El nombre indica que el entrenamiento combina datos en ingles y griego de forma secuencial e intercalada, con un cambio de idioma programado en la epoca 10, lo que lo convierte en un caso de estudio sobre transferencia y retencion de conocimiento entre idiomas en modelos pequenos.

Por su tamano y naturaleza experimental, su relevancia practica es limitada: no hay informacion publicada sobre benchmarks, licencia ni idiomas oficialmente soportados. Resulta util principalmente para investigadores interesados en olvido catastrofico, entrenamiento multilingue secuencial y modelos GPT-2 de escala reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo GPT-2 (configuracion `gpt_base_config.json` de autor) |
| Parametros totales | 123.886.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible oficialmente; el entrenamiento menciona ingles y griego |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,5 GB |
| Tokenizador | `nikitastheo/goldfish-25k-eng-lower-seed44-tokenizer` (vocabulario de 25.000 tokens, minusculas) |
| Pasos de entrenamiento | 22.690 |
| Batch total | 32 |
| Learning rate | 0,0001 (scheduler lineal, warmup de 2.269 pasos) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal clasica, derivada de una configuracion GPT-2 base (`configurations/gpt_base_config.json`). Con 123,9 millones de parametros, se situa en la escala de GPT-2 small, lo que implica una capacidad limitada de razonamiento y generacion comparada con modelos actuales, pero suficiente para tareas de modelado de lenguaje y experimentacion controlada.

El entrenamiento se realizo con `train_clm.py`, un script de causal-LM basado en Hugging Face Accelerate que evita el `Trainer` estandar, probablemente para tener control fino sobre el bucle de entrenamiento. Se ejecutaron 22.690 pasos con un batch total de 32, learning rate de 0,0001 y scheduler lineal con 2.269 pasos de warmup. El nombre del modelo indica un entrenamiento secuencial con cambio de idioma en la epoca 10 (`language switch epoch: 10`), combinando datos de ingles y griego de forma intercalada. La inclusion de `ewc5` sugiere el uso de Elastic Weight Consolidation con un factor de penalizacion de 5 para reducir el olvido catastrofico al cambiar de idioma. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto causal en el idioma o idiomas vistos durante el entrenamiento (ingles y griego segun el nombre del modelo).
- Modelado de lenguaje y continuacion de texto; no se documentan capacidades de razonamiento avanzado, codigo o matematicas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas a los idiomas de entrenamiento (ingles y griego), sin garantias oficiales.
- No se documentan capacidades especiales como modo thinking, vision o audio.
- Compatible con text-generation-inference y endpoints compatibles segun los tags del repositorio.

## Casos de uso

- Investigacion sobre olvido catastrofico: el modelo sirve como caso de estudio reproducible para analizar como un modelo pequeno retiene el ingles tras un cambio de idioma al griego en la epoca 10, con EWC como mecanismo de mitigacion.
- Experimentos de entrenamiento multilingue secuencial: util para comparar estrategias de intercalado de datos frente a entrenamiento por fases en modelos de escala GPT-2.
- Generacion de texto en ingles y griego para pruebas de calidad linguistica: permite evaluar la fluidez y coherencia de un modelo de 124 millones de parametros entrenado con un tokenizador de 25.000 tokens en minusculas.
- Baseline academico: sirve como referencia de bajo coste computacional para comparar con modelos GPT-2 small estandar en tareas de perplejidad y generacion.
- Pruebas de pipelines de inferencia: al ser compatible con text-generation-inference y endpoints, puede usarse para validar despliegues ligeros en entornos de desarrollo.
- Analisis de tokenizadores: el tokenizador propio de 25.000 tokens en minusculas permite estudiar el impacto del vocabulario reducido en la calidad de generacion y en la eficiencia de codificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precision FP32 (124 millones de parametros), alrededor de 0,25 GB en FP16 y menos de 0,2 GB en cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior puede ejecutar el modelo con holgura. Tambien funciona en CPU para inferencia de baja latencia en lotes pequenos.
- Cabe en cualquier GPU consumer, incluidas integradas con suficiente memoria compartida, y en entornos sin GPU.
- Opciones de despliegue: transformers, text-generation-inference (segun los tags), llama.cpp tras conversion a GGUF, y potencialmente Ollama si se genera el manifiesto correspondiente.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera un throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nikitastheo/v6-mixed-25k-lower-shared-ewc5-seed44-eng-ell-sequential_interleaved | 123,9 M | no disponible | no disponible | Hugging Face |
| GPT-2 small (OpenAI) | 124 M | 1.024 tokens | MIT | Hugging Face, ampliamente disponible |
| GPT-2 medium (OpenAI) | 355 M | 1.024 tokens | MIT | Hugging Face, ampliamente disponible |
| DistilGPT-2 | 82 M | 1.024 tokens | Apache 2.0 | Hugging Face, ampliamente disponible |

La comparativa se limita a modelos GPT-2 de escala similar porque no hay datos de rendimiento publicados para el modelo evaluado. La diferencia principal frente a GPT-2 small es el tokenizador propio de 25.000 tokens en minusculas y el entrenamiento multilingue secuencial con EWC, frente al entrenamiento monolingue en ingles de GPT-2.

## Limitaciones y advertencias

- No hay informacion publicada sobre sesgos conocidos; al entrenarse con datos no documentados, el riesgo de sesgos es desconocido.
- Riesgo de alucinacion alto por el tamano reducido del modelo y la falta de ajuste fino documentado (no se menciona RLHF ni DPO).
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y los idiomas soportados no estan oficialmente declarados; el nombre sugiere ingles y griego, pero no hay garantias.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede asumir uso comercial sin consultar al autor.
- Modelo experimental de investigacion: no se recomienda para produccion sin una evaluacion previa de calidad, sesgos y seguridad.
- El tokenizador en minusculas puede degradar la generacion de entidades, acronimos y texto con mayusculas significativas.
- No hay garantias de soporte ni mantenimiento del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/nikitastheo/v6-mixed-25k-lower-shared-ewc5-seed44-eng-ell-sequential_interleaved
- Tokenizador: https://huggingface.co/nikitastheo/goldfish-25k-eng-lower-seed44-tokenizer
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
