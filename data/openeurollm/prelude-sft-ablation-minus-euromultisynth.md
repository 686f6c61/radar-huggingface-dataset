# openeurollm/prelude-sft-ablation-minus-euromultisynth

## Resumen

prelude-sft-ablation-minus-euromultisynth es un checkpoint de investigación publicado por OpenEuroLLM, resultado de aplicar un ajuste fino supervisado (SFT) sobre el modelo base Prelude-base 9B. Se trata del brazo de una ablación leave-one-out del mix de datos de SFT: en esta ejecución se omite por completo el dataset `euromultisynth` y, para mantener un número de tokens de entrenamiento comparable al resto de ejecuciones, se incorpora la segunda parte de `dolci_think` y `dolci_instruct`. El objetivo no es producir un modelo de producto, sino aislar el efecto de un conjunto de datos concreto sobre el rendimiento final.

El modelo es un transformer decoder-only de 9.093.567.488 parámetros (9,09B), con arquitectura de tipo `qwen3`, 36 capas, tamaño oculto de 4096 y atención con grouped-query attention de 32 cabezas y 8 cabezas key-value. Emplea un tokenizador propio de OpenEuroLLM de aproximadamente 256k entradas (262k con los tokens especiales de Qwen3) y una plantilla de chat en formato Qwen3. La longitud máxima de muestra durante el entrenamiento fue de 32.768 tokens.

Su relevancia es metodológica: forma parte de una familia de cuatro ejecuciones (all-data, minus-dolci-think, minus-dolci-instruct y minus-euromultisynth) que comparten modelo base, hiperparámetros y presupuesto de tokens, de modo que las diferencias observadas pueden atribuirse al mix de datos. Incorpora un modo de razonamiento explícito con etiquetas think, activable o desactivable mediante una instrucción al final del system prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, model type `qwen3` |
| Parametros totales | 9.093.567.488 (9,09B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (longitud máxima de muestra en entrenamiento; no se especifica contexto nativo distinto) |
| Tipos de cuantizacion | No disponible (el repo solo publica safetensors en bfloat16; no se listan GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponible (la model card no detalla la cobertura lingüística) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

Datos adicionales de arquitectura: 36 capas, hidden size 4096, feed-forward 12288, 32 cabezas de atención con 8 cabezas key-value (GQA), embeddings de entrada y salida no atados, tokenizador OpenEuroLLM de ~256k entradas (~262k con tokens especiales de Qwen3) y plantilla de chat en formato Qwen3 (`<|im_start|>` / `<|im_end|>`).

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de tipo `qwen3`, con 36 capas, atención por grouped-query attention y embeddings de entrada y salida independientes. El entrenamiento consistió en un ajuste fino supervisado de todos los pesos durante 2 épocas (47.910 pasos), con batch de 32 secuencias empaquetadas de hasta 32.768 tokens cada una, manteniendo cada muestra su propio contexto de atención. Se usó learning rate de 8e-5 con decaimiento lineal y warmup del 3% de los pasos, optimizador AdamW (beta1 0.9, beta2 0.95, epsilon 1e-8, sin weight decay), gradient clipping de 1.0, precisión bfloat16 y semilla 42. La pérdida se calcula únicamente sobre los tokens del asistente.

El stack de software fue TRL `SFTTrainer` con DeepSpeed ZeRO stage 2, Accelerate, Flash Attention 3 y Liger kernel, sobre 8 nodos con 4 NVIDIA H100 de 64 GB cada uno en MareNostrum 5. El mix de datos de esta ejecución incluye `excellent_sft/part1`, `identity/all`, `dolci_think/part1`, `dolci_think/part2`, `dolci_instruct/part1` y `dolci_instruct/part2`. Las partes se construyeron como cortes consecutivos de un orden aleatorio fijo de cada dataset, eliminando conversaciones repetidas, muestras de más de 32.768 tokens y muestras sin ningún token de asistente. No se aplicó preference tuning (RLHF/DPO) en esta etapa.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat en formato Qwen3.
- Razonamiento explícito en modo thinking: el modelo escribe su cadena de razonamiento en un bloque con etiquetas think antes de la respuesta.
- Control del modo de razonamiento mediante instrucción al final del system prompt: `/think` activa razonamiento, `/no_think` lo desactiva y la ausencia de instrucción mantiene el razonamiento como modo por defecto.
- Ajuste fino supervisado sobre datos de instrucciones y de razonamiento (`dolci_instruct`, `dolci_think`, `excellent_sft`), lo que cubre tareas de seguimiento de instrucciones.
- Capacidad multilingüe potencial derivada del tokenizador OpenEuroLLM y del modelo base, aunque la model card no detalla los idiomas cubiertos.
- No se documenta soporte explícito de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre ablación de datos: el uso principal es comparar esta ejecución con las otras tres del estudio (all-data, minus-dolci-think, minus-dolci-instruct) para medir el impacto de eliminar `euromultisynth` del mix de SFT, manteniendo constantes base, hiperparámetros y presupuesto de tokens.
- Evaluación de la contribución de datos sintéticos multilingües: al ser la única ejecución sin `euromultisynth`, permite aislar en qué tareas (típicamente multilingües o de cobertura lingüística europea) se degrada el modelo respecto a la ejecución all-data.
- Prototipado de asistentes conversacionales con control de razonamiento: la instrucción `/no_think` permite obtener respuestas directas de baja latencia en tareas simples, mientras que `/think` habilita cadenas de razonamiento en tareas que lo requieran, todo dentro del mismo checkpoint.
- Generación de datos sintéticos para experimentos posteriores: al ser un checkpoint intermedio de investigación con licencia Apache 2.0, puede emplearse para generar respuestas de referencia en la construcción de nuevos mixes de SFT.
- Análisis de estabilidad del entrenamiento: los checkpoints intermedios publicados (pasos 6000, 11000, 17000, 22000, 28000, 42000 y 47910) permiten estudiar la evolución de las capacidades a lo largo del SFT y detectar fases de sobreajuste o de mejora.
- Estudio de modos de razonamiento: dado que en entrenamiento la mitad de las muestras con razonamiento llevaban `/think` y la otra mitad no llevaban instrucción, el modelo sirve para analizar cómo el formato del system prompt condiciona la longitud y calidad del razonamiento generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18 GB solo para pesos (9,09B × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda un mínimo de 24 GB para secuencias cortas y más para contextos largos.
- GPU recomendadas para bfloat16 sin cuantizar: A100 (40/80 GB), H100 (64/80 GB), L40S (48 GB) o RTX 6000 Ada (48 GB). El entrenamiento se realizó en H100 de 64 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16 con secuencias moderadas, aunque con margen ajustado; en cuantizaciones de 8 o 4 bits (no publicadas en el repo) cabría con holgura en GPUs de 16-24 GB.
- Opciones de despliegue: transformers (soporte nativo, tal como muestra la model card), text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`); vLLM, llama.cpp u Ollama no están confirmados en la información disponible, y al no publicarse GGUF no hay ruta directa a llama.cpp/Ollama sin conversión propia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| prelude-sft-ablation-minus-euromultisynth | 9,09B | 32.768 tokens | Apache 2.0 | Hugging Face (openeurollm) | Checkpoint de ablación sin `euromultisynth` |
| prelude-sft-ablation-all-data | 9,09B (mismo base) | 32.768 tokens | Apache 2.0 | Hugging Face (openeurollm) | Mismo entrenamiento con el mix completo; referencia directa del estudio |
| prelude-sft-ablation-minus-dolci-think | 9,09B (mismo base) | 32.768 tokens | Apache 2.0 | Hugging Face (openeurollm) | Ablación sin `dolci_think` |
| prelude-sft-ablation-minus-dolci-instruct | 9,09B (mismo base) | 32.768 tokens | Apache 2.0 | Hugging Face (openeurollm) | Ablación sin `dolci_instruct` |

La comparación más informativa es interna a la familia de ablaciones, ya que comparten base, hiperparámetros y presupuesto de tokens. No se dispone de datos de benchmarks que permitan comparar numéricamente con modelos externos de tamaño similar.

## Limitaciones y advertencias

- Es un checkpoint de investigación de una etapa intermedia de entrenamiento; el propio autor indica explícitamente que no es un modelo final ni un producto.
- No ha recibido preference tuning (RLHF/DPO), por lo que puede presentar respuestas menos alineadas que modelos con etapas posteriores de alineación.
- Al ser un brazo de ablación, está entrenado para comparar mixes de datos, no para maximizar rendimiento; su calidad puede ser inferior a la de la ejecución all-data en las tareas cubiertas por `euromultisynth`.
- La cobertura idiomática no está documentada; no debe asumirse un rendimiento multilingüe homogéneo pese al tokenizador OpenEuroLLM.
- Riesgo de alucinación inherente a los modelos de lenguaje sin mecanismos de verificación; no se documentan evaluaciones de factualidad.
- Sesgos conocidos: no documentados en la model card; deben asumirse los derivados de los datasets de SFT empleados (`excellent_sft`, `identity`, `dolci_think`, `dolci_instruct`).
- El contexto efectivo está acotado a 32.768 tokens en entrenamiento; no se garantiza un comportamiento correcto más allá de esa longitud.
- Licencia Apache 2.0, que permite uso comercial, pero al tratarse de un checkpoint de investigación la idoneidad para producción no está validada.
- El repo ocupa 127,3 GB, lo que incluye múltiples revisiones (checkpoints intermedios); conviene descargar solo la revisión necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/prelude-sft-ablation-minus-euromultisynth
- Modelo base: https://huggingface.co/openeurollm/prelude-base (commit `4eafcf909c431ef4fff6c84e849a58bd4cb99dc1`)
- Ejecución all-data: https://huggingface.co/openeurollm/prelude-sft-ablation-all-data
- Ejecución minus-dolci-think: https://huggingface.co/openeurollm/prelude-sft-ablation-minus-dolci-think
- Ejecución minus-dolci-instruct: https://huggingface.co/openeurollm/prelude-sft-ablation-minus-dolci-instruct
