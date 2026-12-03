# openeurollm/prelude-dpo-ablation-minus-dolci-instruct-antidegen

## Resumen

prelude-dpo-ablation-minus-dolci-instruct-antidegen es un checkpoint de investigación de la familia Prelude, desarrollada por OpenEuroLLM, que representa una etapa intermedia de entrenamiento: un ajuste por preferencias con DPO (Direct Preference Optimization) sobre el checkpoint final de un modelo SFT. No es un modelo final ni un producto listo para producción, sino una pieza de un experimento de ablación sistemática que compara distintas mezclas de datos de SFT y de preferencias.

El modelo parte de prelude-sft-ablation-minus-dolci-instruct (paso 47926 de SFT) y se entrena con DPO sobre una mezcla de pares de preferencia que combina datos de reward modeling, Dolci-Instruct-DPO, pares de seguridad de WildGuardMix y, de forma diferencial frente a sus hermanos de ablación, pares anti-degeneración generados on-policy. Esa es precisamente su singularidad: es el único de los cuatro modelos DPO de la ablación que añade este último conjunto de pares.

Arquitectónicamente es un transformer decoder-only de tipo qwen3 con 9.093 millones de parámetros, 36 capas, tamaño oculto de 4096 y atención con grouped-query attention (32 cabezas de consulta, 8 de clave-valor). Usa el tokenizador OpenEuroLLM de 256k tokens con los tokens especiales de Qwen3 y plantilla de chat en formato Qwen3. Su licencia Apache 2.0 y su tamaño contenido lo hacen manejable en hardware de gama alta consumer, aunque su naturaleza de checkpoint de investigación limita su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, tipo `qwen3` |
| Parametros totales | 9.093.567.488 (9,09B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la secuencia de entrenamiento DPO llega a 16.384 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia qwen3 con 36 capas, tamaño oculto de 4096 y feed-forward de 12288. Emplea grouped-query attention con 32 cabezas de consulta y 8 cabezas de clave-valor, y sus embeddings de entrada y salida no están atados. El tokenizador es el OpenEuroLLM de 256k tokens, con los tokens especiales de Qwen3 (aproximadamente 262.000 entradas) y plantilla de chat en formato Qwen3 con etiquetas `<|im_start|>` y `<|im_end|>`.

El entrenamiento DPO se aplicó sobre todos los pesos con pérdida sigmoide y beta 0.01, usando como modelo de referencia el checkpoint de partida (con log-probabilidades precalculadas una sola vez antes del entrenamiento). Se realizó una época de 1996 pasos con lotes de 128 pares de preferencia, secuencias de hasta 16.384 tokens, learning rate de 1e-6 con decaimiento coseno y warmup del 3 %, optimizador AdamW sin weight decay, precisión bfloat16 y semilla 42. La pérdida pasó de 0.693 al inicio a 0.246 al final (media de los últimos 10 pasos). El stack fue TRL 1.17.1 con DPOTrainer, PyTorch FSDP2, Accelerate y Flash Attention 3, sobre 8 nodos con 4 NVIDIA H100 de 64 GB cada uno en MareNostrum 5, con una duración aproximada de 10 horas.

La mezcla de datos de preferencia totaliza unos 255.562 pares: 123.073 pares de reward modeling de Prelude (subconjunto duro, tau 0.2, descontaminado), 123.073 pares de Dolci-Instruct-DPO en inglés (descontaminado), 5.000 pares de seguridad de WildGuardMix (mitad prompts dañinos, mitad benignos) y 4.416 pares anti-degeneración escritos on-policy por el modelo SFT de partida en el paso 42000. La innovación diferencial de este checkpoint es la inclusión de ese último conjunto, ausente en los otros tres modelos DPO de la ablación.

## Capacidades

- Generación de texto conversacional con plantilla de chat en formato Qwen3.
- Modo de razonamiento (thinking mode) heredado de la etapa SFT: el modelo escribe su razonamiento en un bloque con etiquetas think antes de la respuesta. Se activa o desactiva con `/think` o `/no_think` al final del system prompt; por defecto razona.
- Razonamiento multi-paso y descomposición de problemas, gracias al modo thinking.
- Alineación por preferencias mediante DPO, orientada a respuestas más deseables según los pares de reward modeling y Dolci.
- Comportamiento de seguridad reforzado mediante pares de WildGuardMix (prompts dañinos y benignos).
- Mitigación de degeneración en la generación gracias a los pares anti-degeneración entrenados on-policy.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingües: no disponible en la informacion proporcionada (el tokenizador es de 256k entradas, pero no se detallan idiomas).
- Capacidades de visión o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Investigación en alineación y ablación de datos: el modelo sirve como punto de comparación controlado frente a los otros tres checkpoints DPO de la misma familia para aislar el efecto de los pares anti-degeneración en el comportamiento final. Es su uso principal y el más realista dada su naturaleza de checkpoint de investigación.
- Estudio de degeneración en modelos de lenguaje: al haberse entrenado con pares anti-degeneración generados on-policy, permite analizar si esta técnica reduce repeticiones, bucles y salidas truncadas en comparación con sus hermanos sin esos pares.
- Evaluación de seguridad en asistentes conversacionales: los pares de WildGuardMix permiten estudiar cómo el DPO modula la respuesta ante prompts dañinos y benignos, útil en pipelines de red teaming y evaluación de robustez.
- Generación de texto con razonamiento explícito en tareas de investigación: el modo thinking permite inspeccionar la cadena de razonamiento del modelo antes de la respuesta, útil para estudiar trazas de razonamiento y su correlación con la calidad final.
- Experimentos de destilación o inicialización: al ser un checkpoint intermedio de 9B con licencia Apache 2.0, puede servir como punto de partida para experimentos académicos propios de fine-tuning o DPO con mezclas de datos alternativas.
- Docencia y formación en pipelines de DPO: la model card documenta con detalle hiperparámetros, hardware y software (TRL, FSDP2, Flash Attention 3), lo que lo convierte en un caso de estudio reproducible para enseñar entrenamiento por preferencias a escala media.
- Comparación de tokenizadores multilingües: el uso del tokenizador OpenEuroLLM de 256k entradas permite estudiar su comportamiento en tareas de generación frente a otros tokenizadores en contextos de investigación lingüística.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la informacion proporcionada. Como referencia orientativa por tamaño (9,09B parámetros), en bfloat16 los pesos ocupan aproximadamente 18,2 GB (coincide con el tamaño del repo), por lo que se necesitan al menos unos 20 GB de VRAM para cargar los pesos, más memoria para el contexto y los estados de atención.
- GPU recomendadas: el entrenamiento se realizó en NVIDIA H100 de 64 GB. Para inferencia, una A100 de 40/80 GB o una H100 son adecuadas en bfloat16.
- ¿Cabe en GPU consumer? Sí, previsiblemente en tarjetas con 24 GB o más (RTX 3090, RTX 4090) en bfloat16 ajustando el contexto, y con más holgura mediante cuantización, aunque no se detallan formatos de cuantización compatibles.
- Opciones de despliegue: la model card solo documenta uso con `transformers` (`AutoModelForCausalLM` con `torch_dtype="auto"` y `device_map="auto"`). El tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints de Hugging Face. No se confirma soporte de vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La comparación más directa es con los otros tres checkpoints DPO de la misma ablación, que comparten arquitectura, tamaño y ajustes de entrenamiento, y difieren solo en el modelo SFT de partida o en la mezcla de preferencias.

| Modelo | Parametros | Contexto | Datos de preferencia | Licencia |
|---|---|---|---|---|
| prelude-dpo-ablation-minus-dolci-instruct-antidegen (este) | 9,09B | No disponible | Reward modeling + Dolci + safety + anti-degeneration | Apache 2.0 |
| prelude-dpo-ablation-all-data | 9,09B (misma familia) | No disponible | Reward modeling + Dolci + safety | Apache 2.0 |
| prelude-dpo-ablation-minus-dolci-think | 9,09B (misma familia) | No disponible | Reward modeling + Dolci + safety | Apache 2.0 |
| prelude-dpo-ablation-minus-dolci-instruct | 9,09B (misma familia) | No disponible | Reward modeling + Dolci + safety | Apache 2.0 |

No se dispone de datos de benchmarks ni de comparación con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación de una etapa intermedia de entrenamiento; el propio autor indica explícitamente que no es un modelo final.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento frente a alternativas.
- El modo thinking proviene de la etapa SFT; la etapa DPO no utilizó instrucción de thinking, por lo que el comportamiento del razonamiento tras el DPO no está validado específicamente.
- Riesgo de alucinación: no cuantificado en la informacion proporcionada, pero inherente a un modelo de 9B sin evaluación publicada.
- Sesgos conocidos: no documentados en la informacion proporcionada; los datos de preferencia incluyen Dolci (inglés) y WildGuardMix, cuya composición puede introducir sesgos no analizados.
- Idiomas soportados: no especificados; el tokenizador es multilingüe de 256k entradas, pero no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto: no documentada como capacidad de inferencia; el entrenamiento DPO truncó secuencias a 16.384 tokens, lo que no garantiza soporte efectivo de esa ventana en producción.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de un checkpoint de investigación sin evaluación, no es recomendable desplegarlo en producción sin validación propia.
- El nombre del modelo describe la mezcla de datos de la etapa SFT, no la del DPO, lo que puede inducir a confusión al interpretar su composición de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/openeurollm/prelude-dpo-ablation-minus-dolci-instruct-antidegen
- Modelo SFT de partida: https://huggingface.co/openeurollm/prelude-sft-ablation-minus-dolci-instruct
- Modelo base de la etapa SFT: https://huggingface.co/openeurollm/prelude-base
- Hermano DPO con todos los datos: https://huggingface.co/openeurollm/prelude-dpo-ablation-all-data
- Hermano DPO minus-dolci-think: https://huggingface.co/openeurollm/prelude-dpo-ablation-minus-dolci-think
- Hermano DPO minus-dolci-instruct: https://huggingface.co/openeurollm/prelude-dpo-ablation-minus-dolci-instruct
- SFT all-data: https://huggingface.co/openeurollm/prelude-sft-ablation-all-data
- SFT minus-dolci-think: https://huggingface.co/openeurollm/prelude-sft-ablation-minus-dolci-think
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
