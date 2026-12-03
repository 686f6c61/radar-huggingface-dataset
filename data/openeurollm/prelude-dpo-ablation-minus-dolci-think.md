# openeurollm/prelude-dpo-ablation-minus-dolci-think

## Resumen

prelude-dpo-ablation-minus-dolci-think es un checkpoint de investigación publicado por OpenEuroLLM, un consorcio europeo centrado en el desarrollo de modelos de lenguaje abiertos. Se trata de un transformer decoder-only de 9.090 millones de parámetros (9,09B) con arquitectura de tipo `qwen3`, obtenido tras aplicar un ajuste por preferencias con DPO (Direct Preference Optimization) sobre el checkpoint final de la etapa SFT `prelude-sft-ablation-minus-dolci-think`. El nombre del modelo hace referencia al mix de datos de la etapa SFT de partida, no a los datos de DPO.

El modelo forma parte de un experimento de ablación con cuatro brazos de DPO que comparten hiperparámetros y difieren únicamente en el checkpoint SFT de origen o en la inclusión de un conjunto adicional de pares anti-degeneración. Este brazo concreto parte de un SFT entrenado con un subconjunto de datos que excluye los pares Dolci en la etapa supervisada, aunque el DPO posterior sí incorpora pares Dolci junto con pares de modelado de recompensa y pares de seguridad de WildGuardMix.

Se distribuye bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con transformers y text-generation-inference. Es relevante para investigadores que estudien el efecto de la composición de datos en las etapas SFT y DPO, así como para quienes necesiten un modelo de ~9B con modo de razonamiento explícito, contexto de 16.384 tokens en entrenamiento y plantilla de chat compatible con Qwen3. No es un modelo final de producción, sino un checkpoint intermedio de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, tipo `qwen3` |
| Parametros totales | 9.093.567.488 (9,09B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (longitud máxima de secuencia en entrenamiento DPO); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; los datos de preferencia incluyen Dolci en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 18,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con 36 capas, tamaño oculto de 4096 y feed-forward de 12288. La atención usa 32 cabezas con grouped-query attention y 8 cabezas key-value, lo que reduce el coste de memoria del KV cache. Los embeddings de entrada y salida no están atados (untied). El tokenizador es el de OpenEuroLLM de 256k tokens, con los tokens especiales de Qwen3 (aproximadamente 262.000 entradas), y la plantilla de chat sigue el formato Qwen3 (`<|im_start|>` / `<|im_end|>`).

El entrenamiento DPO se aplicó sobre todos los pesos con pérdida sigmoide y beta 0,01, usando como referencia el modelo de partida con log-probabilidades precalculadas una sola vez. Se realizó 1 época (1962 pasos) con lotes de 128 pares de preferencia, secuencia máxima de 16.384 tokens, learning rate 1e-6 con decaimiento coseno y warmup del 3%, optimizador AdamW sin weight decay, precisión bfloat16 y semilla 42. La pérdida pasó de 0,693 al inicio a 0,243 al final (media de los últimos 10 pasos). El entrenamiento se ejecutó con TRL 1.17.1 (`DPOTrainer`), PyTorch FSDP2, Accelerate y Flash Attention 3, en 8 nodos con 4 NVIDIA H100 de 64 GB cada uno en MareNostrum 5, durante aproximadamente 10 horas.

Los datos de preferencia suman unos 251.146 pares: 123.073 del subconjunto difícil de pares de modelado de recompensa de Prelude (tau 0,2, descontaminado, peso de muestreo 1,87), 123.073 de Dolci-Instruct-DPO en inglés descontaminado (peso 0,50) y 5.000 de WildGuardMix (mitad prompts dañinos, mitad benignos, peso 1,00). Se eliminaron pares cuyo prompt aparecía en conjuntos de evaluación y pares con prompts de 16.384 tokens o más. El modo de razonamiento proviene de la etapa SFT; el DPO no utilizó instrucción de pensamiento.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Qwen3.
- Modo de razonamiento explícito: el modelo escribe su razonamiento en un bloque con etiquetas think antes de la respuesta, activable o desactivable mediante instrucción `/think` o `/no_think` al final del system prompt (por defecto, razonamiento).
- Razonamiento multi-paso derivado del modo de pensamiento, útil para problemas de lógica y matemáticas.
- Generación de código y respuestas técnicas, aunque no se documentan benchmarks específicos.
- Alineación por preferencias (DPO) orientada a calidad de respuesta, con pares de modelado de recompensa y Dolci.
- Comportamiento de seguridad reforzado mediante pares de WildGuardMix (prompts dañinos y benignos).
- Capacidades multilingües: no disponible (no se declara lista de idiomas; los datos de preferencia son mayoritariamente en inglés).
- Tool calling / function calling: no disponible (no se documenta en la model card).
- Soporte de agentes: no disponible (no se documenta explícitamente).

## Casos de uso

- Investigación sobre ablación de datos: comparar este brazo con `prelude-dpo-ablation-all-data` y `prelude-dpo-ablation-minus-dolci-instruct` para aislar el efecto de excluir Dolci en la etapa SFT y de añadir pares anti-degeneración en DPO.
- Estudio del modo de razonamiento: analizar cómo el DPO sin instrucción de pensamiento afecta al comportamiento del bloque de razonamiento heredado del SFT, comparando respuestas con `/think` y `/no_think`.
- Evaluación de alineación y seguridad: usar los pares de WildGuardMix incluidos en el entrenamiento para medir la tasa de rechazo ante prompts dañinos frente a prompts benignos.
- Generación de texto asistida en entornos de investigación: prototipos de asistentes conversacionales con contexto de hasta 16.384 tokens, adecuado para documentos técnicos de longitud media.
- Análisis de calidad de respuestas en inglés: al incluir Dolci-Instruct-DPO en inglés, sirve para estudiar la transferencia de preferencias anglófonas a un modelo con tokenizador multilingüe de 256k.
- Reproducibilidad de pipelines DPO: el checkpoint documenta hiperparámetros completos (beta, LR, batch, hardware, semilla), lo que facilita replicar el entrenamiento con TRL y FSDP2 en clústeres con H100.
- Base para experimentos posteriores: al ser un checkpoint intermedio Apache 2.0, puede servir como punto de partida para nuevos ajustes supervisados o de preferencias en investigación académica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18,2 GB solo para pesos, más KV cache y activaciones; en la práctica se recomiendan 24 GB o más para secuencias cortas y 40-80 GB para contextos largos.
- Cuantización: no se publican versiones GGUF, AWQ ni GPTQ; habría que generarlas a partir de los safetensors. En 8 bits los pesos ocuparían unos 9 GB y en 4 bits unos 4,5 GB, pero estos valores son estimaciones, no datos publicados.
- GPU recomendadas: NVIDIA H100 (usada en entrenamiento), A100 80 GB, L40S o RTX 6000 Ada para inferencia cómoda; RTX 4090 (24 GB) puede alojar los pesos en bf16 con contexto limitado, y GPUs de 16 GB requerirían cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 con bf16 y contexto moderado, o en GPUs de 16 GB si se cuantiza a 8 o 4 bits (cuantizaciones no oficiales).
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente vLLM o llama.cpp si se generan pesos compatibles, aunque no se documentan oficialmente.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| prelude-dpo-ablation-minus-dolci-think (este) | 9,09B | 16.384 (entrenamiento) | Apache 2.0 | Hugging Face, 265 descargas | Checkpoint de investigación, modo think |
| openeurollm/prelude-dpo-ablation-all-data | 9,09B (misma arquitectura) | 16.384 (entrenamiento) | Apache 2.0 | Hugging Face | Mismo DPO, SFT con todos los datos |
| openeurollm/prelude-dpo-ablation-minus-dolci-instruct | 9,09B (misma arquitectura) | 16.384 (entrenamiento) | Apache 2.0 | Hugging Face | SFT sin Dolci, variante instruct |
| openeurollm/prelude-dpo-ablation-minus-dolci-instruct-antidegen | 9,09B (misma arquitectura) | 16.384 (entrenamiento) | Apache 2.0 | Hugging Face | Añade pares anti-degeneración en DPO |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo entre estos brazos ni frente a modelos externos de tamaño similar.

## Limitaciones y advertencias

- Es un checkpoint de investigación de una etapa intermedia de entrenamiento; el autor indica explícitamente que no es un modelo final.
- No se han publicado evaluaciones de sesgo, toxicidad ni alucinación; el riesgo de alucinación es el habitual en modelos de 9B sin verificación factual.
- La lista de idiomas soportados no está documentada; los datos de preferencia son mayoritariamente en inglés, por lo que el rendimiento en otras lenguas es incierto.
- El contexto de 16.384 tokens corresponde a la longitud máxima de secuencia en DPO; respuestas más largas se truncan durante el entrenamiento y el contexto nativo del modelo base no se especifica.
- El modo de razonamiento proviene del SFT y el DPO no usó instrucción de pensamiento, por lo que el equilibrio entre razonamiento y respuesta directa puede no estar optimizado.
- No se documentan capacidades de tool calling ni de agentes; no debe asumirse su funcionamiento en producción sin validación previa.
- La licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación conviene validar su comportamiento antes de desplegarlo.
- No se publican cuantizaciones oficiales; las conversiones a GGUF o 4/8 bits deben validarse por su cuenta.
- El modelo se entrenó con pares de seguridad de WildGuardMix, lo que puede producir rechazos ante prompts ambiguos o benignos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/prelude-dpo-ablation-minus-dolci-think
- Modelo SFT de partida: https://huggingface.co/openeurollm/prelude-sft-ablation-minus-dolci-think
- Modelo base de la etapa SFT: https://huggingface.co/openeurollm/prelude-base
- Brazo con todos los datos: https://huggingface.co/openeurollm/prelude-dpo-ablation-all-data
- Brazo sin Dolci (instruct): https://huggingface.co/openeurollm/prelude-dpo-ablation-minus-dolci-instruct
- Brazo sin Dolci (instruct, anti-degeneración): https://huggingface.co/openeurollm/prelude-dpo-ablation-minus-dolci-instruct-antidegen
