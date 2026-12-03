# openeurollm/prelude-sft-ablation-minus-dolci-think

## Resumen

prelude-sft-ablation-minus-dolci-think es un checkpoint de investigación publicado por OpenEuroLLM, el consorcio europeo que desarrolla una familia de modelos de lenguaje abiertos. Se trata de un ajuste supervisado (SFT) de Prelude-base 9B, un transformer decoder-only de 9.093 millones de parámetros con arquitectura de tipo qwen3, tras dos épocas de entrenamiento sobre una mezcla de datos deliberadamente alterada: se excluye el conjunto `dolci_think` y se sustituye por la segunda partición de `dolci_instruct` y `euromultisynth` para mantener un volumen de tokens comparable al resto de brazos del experimento.

El modelo forma parte de una ablación leave-one-out de cuatro ejecuciones que comparten modelo base (commit `4eafcf9`), hiperparámetros y presupuesto de cómputo, y solo difieren en la composición del dataset de SFT. Su propósito no es el despliegue en producción, sino medir el impacto aislado de cada fuente de datos en las capacidades finales del modelo. El nombre alude al dataset omitido, no a una eliminación del modo de razonamiento: el modelo conserva la capacidad de generar bloques de razonamiento mediante etiquetas think, activables o desactivables con instrucciones en el system prompt.

Con 9.093 millones de parámetros, 36 capas, atención GQA con 32 cabezas de consulta y 8 de clave-valor, y una longitud máxima de muestra de entrenamiento de 32.768 tokens, el checkpoint resulta relevante para investigadores que estudien mezclas de datos de SFT en modelos multilingües europeos, así como para quienes necesiten una base conversacional de 9B con licencia Apache 2.0 y tokenizador de 256k entradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, tipo de modelo `qwen3` |
| Parametros totales | 9.093.567.488 (9,09B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (longitud máxima de muestra de entrenamiento) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser safetensors en bfloat16, admite cuantizaciones estándar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | no disponible (la model card no enumera idiomas; el tokenizador y los datasets `euromultisynth` y `dolci` sugieren orientación multilingüe europea) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 36 capas, con tamaño oculto de 4096 y dimensión de feed-forward de 12288. La atención usa 32 cabezas de consulta con grouped-query attention y 8 cabezas de clave-valor, lo que reduce el coste de memoria del KV cache en inferencia. Los embeddings de entrada y salida no están atados. El tokenizador es el de OpenEuroLLM, con aproximadamente 262.000 entradas (256k más los tokens especiales de Qwen3), y la plantilla de chat sigue el formato Qwen3 con `<|im_start|>` y `<|im_end|>`, incluida en el tokenizador.

El entrenamiento consistió en SFT de todos los pesos durante 2 épocas (47.998 pasos), con batches de 32 secuencias empaquetadas de hasta 32.768 tokens cada una, cada muestra conservando su propio contexto de atención. Se usó learning rate de 8e-5 con decaimiento lineal y warmup del 3% de los pasos, optimizador AdamW (beta1 0,9, beta2 0,95, epsilon 1e-8, sin weight decay), clipping de gradiente 1,0, precisión bfloat16 y semilla 42. La pérdida se calcula solo sobre los tokens del asistente. El stack técnico incluye TRL `SFTTrainer`, DeepSpeed ZeRO etapa 2, Accelerate, Flash Attention 3 y Liger kernel, sobre 8 nodos con 4 NVIDIA H100 de 64 GB cada uno en MareNostrum 5. La mezcla de datos de esta ejecución comprende `excellent_sft/part1`, `identity/all`, `dolci_instruct/part1` y `part2`, y `euromultisynth/part1` y `part2`; se eliminaron conversaciones duplicadas, muestras de más de 32.768 tokens y muestras sin tokens de asistente. En el modo de razonamiento, la mitad de las muestras llevaban la instrucción `/think` y la otra mitad ninguna; las muestras sin razonamiento llevaban `/no_think`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat estilo Qwen3.
- Razonamiento explícito en modo thinking: el modelo escribe su cadena de razonamiento en un bloque delimitado por etiquetas think antes de la respuesta final.
- Control del modo de razonamiento mediante instrucción al final del system prompt: `/think` fuerza razonamiento, `/no_think` lo desactiva y la ausencia de instrucción activa el razonamiento por defecto.
- Ajuste fino supervisado sobre datos de instrucciones e identidad, orientado a seguir instrucciones y mantener un comportamiento conversacional consistente.
- Capacidades multilingües probables por la presencia de `euromultisynth` y `dolci` en la mezcla, aunque la model card no detalla la cobertura idiomática.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el modo thinking facilita cadenas de razonamiento, pero no hay evaluación publicada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre mezclas de datos de SFT: este checkpoint sirve como brazo de control en experimentos que comparan el efecto de incluir o excluir `dolci_think` en el ajuste supervisado, manteniendo constantes el resto de fuentes y el presupuesto de tokens.
- Estudio del modo de razonamiento: permite analizar cómo se comporta un modelo de 9B entrenado con datos de razonamiento parcialmente retirados cuando se le fuerza a `/think` o `/no_think`, útil para caracterizar la transferencia de capacidades de razonamiento.
- Generación de texto asistida por ordenador en prototipos: con 32.768 tokens de contexto y plantilla de chat compatible con transformers y TGI, puede integrarse en demos de asistentes conversacionales de dominio general.
- Evaluación comparativa de checkpoints intermedios: las revisiones `step-6000` a `step-47998` permiten trazar curvas de aprendizaje y estudiar la evolución de la pérdida y del comportamiento conversacional durante el SFT.
- Base para ajuste fino posterior en dominios europeos: al estar bajo Apache 2.0 y derivar de un modelo base multilingüe, puede servir como punto de partida para SFT específico en lenguas europeas de recursos medios o bajos.
- Análisis de sesgos y alineación en modelos abiertos: al ser un checkpoint de investigación con datos de identidad incluidos (`identity/all`), es adecuado para auditar cómo el SFT moldea respuestas de identidad y estilo.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial y modificación, siempre que se respeten las condiciones de atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18-19 GB solo para pesos, más KV cache y activaciones; en la práctica, unos 22-26 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 10-11 GB; en 4 bits, alrededor de 6-7 GB, aunque estas cifras son estimaciones y no aparecen en la model card.
- GPU recomendadas para bfloat16: NVIDIA A100 (40/80 GB), H100 (80 GB), L40S (48 GB) o RTX 6000 Ada (48 GB). El entrenamiento se realizó con H100 de 64 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16 con contextos moderados y gestión cuidadosa del KV cache; en RTX 3090 (24 GB) o RTX 4080 (16 GB) requiere cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (referencia de la model card), Text Generation Inference (tag `text-generation-inference` y `endpoints_compatible`), y previsiblemente vLLM y llama.cpp/Ollama tras conversión a GGUF, aunque estas últimas no se citan en la información disponible.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| prelude-sft-ablation-minus-dolci-think | 9,09B | 32.768 | Apache 2.0 | Checkpoint de ablación, no modelo final |
| prelude-sft-ablation-all-data | 9,09B | 32.768 | Apache 2.0 | Mismo base y ajuste, mezcla completa de datos |
| prelude-sft-ablation-minus-dolci-instruct | 9,09B | 32.768 | Apache 2.0 | Ablación sin `dolci_instruct` |
| prelude-sft-ablation-minus-euromultisynth | 9,09B | 32.768 | Apache 2.0 | Ablación sin `euromultisynth` |

La comparación más directa es con los otros tres brazos de la misma ablación, que comparten arquitectura, tokenizador, hiperparámetros y número de pasos, y solo difieren en la mezcla de datos. No se dispone de datos de benchmarks que permitan comparar con modelos externos de tamaño similar (por ejemplo, Qwen3 8B, Llama 3.1 8B o Gemma 2 9B); no disponible.

## Limitaciones y advertencias

- Es un checkpoint de investigación de una etapa intermedia de entrenamiento; el propio autor indica explícitamente que no es un modelo final.
- Al ser un brazo de ablación, su rendimiento puede ser inferior al de la ejecución con todos los datos (`all-data`); no debe interpretarse como la mejor versión de la familia Prelude.
- Sesgos conocidos: no documentados en la información disponible; la mezcla incluye datos de identidad, lo que puede influir en respuestas sobre identidad y estilo.
- Riesgo de alucinación: inherente a los modelos de 9B ajustados con SFT; no se han publicado evaluaciones de fidelidad factual.
- Limitaciones de contexto: aunque el entrenamiento usa muestras de hasta 32.768 tokens, no se documenta el rendimiento en contextos largos ni la degradación más allá de esa longitud.
- Cobertura idiomática: no se enumeran idiomas soportados; la orientación europea es una inferencia a partir de los datasets, no un dato confirmado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; deben conservarse los avisos de licencia y no se ofrece garantía.
- Para producción: conviene evaluar el checkpoint `all-data` o los modelos finales de OpenEuroLLM antes de desplegar este brazo de ablación, y validar el comportamiento del modo thinking según el caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/prelude-sft-ablation-minus-dolci-think
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Brazo con todos los datos: https://huggingface.co/openeurollm/prelude-sft-ablation-all-data
- Brazo sin `dolci_instruct`: https://huggingface.co/openeurollm/prelude-sft-ablation-minus-dolci-instruct
- Brazo sin `euromultisynth`: https://huggingface.co/openeurollm/prelude-sft-ablation-minus-euromultisynth
- Organización OpenEuroLLM en Hugging Face: https://huggingface.co/openeurollm
