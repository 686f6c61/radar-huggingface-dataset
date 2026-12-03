# openeurollm/prelude-sft-ablation-minus-dolci-instruct

## Resumen

Prelude-sft-ablation-minus-dolci-instruct es un checkpoint de investigación publicado por OpenEuroLLM: el modelo base Prelude-base de 9B parámetros tras un ajuste fino supervisado (SFT) en el que se ha omitido deliberadamente el conjunto de datos `dolci_instruct` del mix de entrenamiento. Forma parte de una ablación leave-one-out de cuatro brazos que comparte modelo base, hiperparámetros y presupuesto de tokens, y en la que solo varía la composición de los datos. No es un modelo final ni un producto: es una pieza experimental para medir el efecto de cada dataset en el rendimiento final.

Arquitectónicamente es un transformer decoder-only de tipo `qwen3` con 9.093.567.488 parámetros, 36 capas, tamaño oculto de 4096, feed-forward de 12288 y atención con 32 cabezas y GQA de 8 cabezas key-value. Usa un tokenizador propio de OpenEuroLLM de 256k entradas con los tokens especiales de Qwen3 y plantilla de chat en formato Qwen3. La longitud de muestra más larga durante el entrenamiento fue de 32.768 tokens.

Su relevancia es metodológica: permite aislar la contribución de `dolci_instruct` frente a los otros conjuntos del mix y comparar directamente con los brazos `all-data`, `minus-dolci-think` y `minus-euromultisynth`, que se entrenaron con el mismo esquema. Incluye modo de razonamiento seleccionable mediante instrucción en el prompt de sistema y checkpoints intermedios publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, tipo `qwen3` |
| Parámetros totales | 9.093.567.488 (9,09B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Muestras de entrenamiento de hasta 32.768 tokens; longitud máxima de contexto no especificada en la información disponible |
| Tipos de cuantización | No disponible en la model card (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponible (el mix incluye `euromultisynth`, de orientación europea, pero no se declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con 36 capas, dimensión oculta de 4096 y capa feed-forward de 12288. La atención usa 32 cabezas con grouped-query attention de 8 cabezas key-value, y los embeddings de entrada y salida no están atados. El tokenizador es el de OpenEuroLLM, con 256k tokens y los tokens especiales de Qwen3 (aproximadamente 262k entradas), e incluye la plantilla de chat en formato Qwen3 con `<|im_start|>` y `<|im_end|>`.

El entrenamiento consistió en SFT de todos los pesos durante 2 épocas (47.926 pasos), con batches de 32 secuencias empaquetadas de hasta 32.768 tokens cada una, packing con contexto de atención independiente por muestra, learning rate de 8e-5 con decaimiento lineal y warmup del 3% de los pasos, optimizador AdamW (beta1 0.9, beta2 0.95, epsilon 1e-8, sin weight decay), clipping de gradiente 1.0, precisión bfloat16 y semilla 42. La pérdida se calcula solo sobre los tokens del asistente. El stack fue TRL `SFTTrainer` con DeepSpeed ZeRO stage 2, Accelerate, Flash Attention 3 y Liger kernel, sobre 8 nodos de 4 NVIDIA H100 de 64 GB en MareNostrum 5.

El mix de este brazo incluye `excellent_sft/part1`, `identity/all`, `dolci_think/part1`, `dolci_think/part2`, `euromultisynth/part1` y `euromultisynth/part2`; se excluye `dolci_instruct` y se compensa con la segunda parte de `dolci_think` y `euromultisynth` para igualar el número de tokens. Las filas de cada dataset siguen un orden aleatorio fijo y los partes son cortes consecutivos sin solapamiento; se eliminaron conversaciones repetidas, muestras de más de 32.768 tokens y muestras sin tokens de asistente. No hay preference tuning (RLHF/DPO) en esta etapa.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Qwen3.
- Modo de razonamiento seleccionable: con `/think` o sin instrucción genera razonamiento antes de la respuesta; con `/no_think` responde directamente. El razonamiento se escribe en etiquetas think.
- Razonamiento de varios pasos en el modo thinking, entrenado con datos de `dolci_think`.
- Capacidades multilingües derivadas del mix `euromultisynth`, sin lista de idiomas declarada.
- Alineación de identidad y estilo conversacional mediante el conjunto `identity`.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes, visión, audio ni otras modalidades.
- Capacidad de código y matemáticas no verificada en la información disponible.

## Casos de uso

- Investigación sobre mezclas de datos SFT: sirve como brazo de control para medir cuánto aporta `dolci_instruct` al comparar sus evaluaciones con las de `prelude-sft-ablation-all-data` y los otros dos brazos, manteniendo constantes base, hiperparámetros y presupuesto de tokens.
- Estudio de la contribución de datos de instrucción frente a datos de razonamiento: al sustituir `dolci_instruct` por más `dolci_think` y `euromultisynth`, permite analizar si el modo thinking compensa la ausencia de instrucciones generales en tareas de razonamiento.
- Evaluación de la dinámica de entrenamiento: los checkpoints intermedios (`step-5000` a `step-47926`) permiten trazar curvas de aprendizaje y detectar en qué punto cada conjunto de datos empieza a aportar.
- Generación de texto conversacional en prototipos internos: con la plantilla Qwen3 y el modo `/no_think` puede usarse para respuestas directas en pruebas de integración, asumiendo su carácter de checkpoint de investigación.
- Experimentos de destilación o inicialización: al ser un modelo de 9B con licencia Apache 2.0 y pesos safetensors, puede servir como punto de partida para ajustes posteriores en entornos de investigación que necesiten una base ya expuesta a datos europeos multilingües.
- Análisis de sesgos y comportamiento multilingüe: útil para estudiar cómo un mix sin `dolci_instruct` afecta a la calidad y el estilo de las respuestas en distintas lenguas europeas presentes en `euromultisynth`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18 GB solo para pesos (9,09B × 2 bytes), más overhead de activaciones y caché KV; en la práctica, alrededor de 20-24 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 9-10 GB de pesos; en 4 bits, en torno a 5-6 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas para bfloat16 completo: A100 40/80 GB, H100 64/80 GB, L40S 48 GB o RTX 6000 Ada 48 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16 con contexto limitado, y con holgura en cuantizaciones de 8 o 4 bits si se generan con herramientas externas.
- Despliegue: transformers de forma nativa; compatible con text-generation-inference y endpoints compatibles según los tags; vLLM, llama.cpp u Ollama requerirían conversión o soporte de la arquitectura `qwen3`, no confirmado en la información disponible.
- Latencia y throughput: no disponibles.
- Entrenamiento de referencia: 8 nodos × 4 H100 de 64 GB en MareNostrum 5, con DeepSpeed ZeRO stage 2 y Flash Attention 3.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Naturaleza |
|---|---|---|---|---|
| prelude-sft-ablation-minus-dolci-instruct | 9,09B | Entrenamiento hasta 32.768 tokens | Apache 2.0 | Checkpoint de ablación SFT |
| prelude-sft-ablation-all-data | 9,09B | Entrenamiento hasta 32.768 tokens | Apache 2.0 | Checkpoint de ablación SFT con todos los datos |
| prelude-sft-ablation-minus-dolci-think | 9,09B | Entrenamiento hasta 32.768 tokens | Apache 2.0 | Checkpoint de ablación SFT sin `dolci_think` |
| prelude-sft-ablation-minus-euromultisynth | 9,09B | Entrenamiento hasta 32.768 tokens | Apache 2.0 | Checkpoint de ablación SFT sin `euromultisynth` |
| prelude-base | 9,09B | No disponible | Apache 2.0 | Modelo base previo al SFT |

Los cuatro brazos de la ablación comparten arquitectura, base e hiperparámetros, por lo que la comparación directa entre ellos es válida. No se dispone de datos de benchmarks para comparar el rendimiento numérico con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Es un checkpoint de investigación de una etapa intermedia de entrenamiento, no un modelo final ni un producto; el autor lo indica explícitamente.
- No tiene preference tuning (RLHF/DPO), por lo que no cabe esperar el nivel de alineación de modelos ajustados con feedback humano.
- Al excluir `dolci_instruct`, es previsible una menor calidad en instrucciones generales, aunque no se han publicado evaluaciones que lo cuantifiquen.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos conocidos no documentados; el mix incluye datos de identidad y multilingües europeos cuyo efecto sobre sesgos no se ha medido.
- Lista de idiomas soportados no declarada; el soporte multilingüe se infiere del conjunto `euromultisynth` pero no está verificado.
- Longitud máxima de contexto en inferencia no especificada; solo se conoce el límite de 32.768 tokens de las muestras de entrenamiento.
- Soporte de tool calling, agentes y otras modalidades no documentado.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de un checkpoint experimental no se recomienda su uso en producción sin una evaluación propia.
- No se publican cuantizaciones oficiales; cualquier versión GGUF o de 4/8 bits sería de terceros y sin garantías del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/prelude-sft-ablation-minus-dolci-instruct
- Modelo base: https://huggingface.co/openeurollm/prelude-base (commit `4eafcf909c431ef4fff6c84e849a58bd4cb99dc1`)
- Brazo con todos los datos: https://huggingface.co/openeurollm/prelude-sft-ablation-all-data
- Brazo sin `dolci_think`: https://huggingface.co/openeurollm/prelude-sft-ablation-minus-dolci-think
- Brazo sin `euromultisynth`: https://huggingface.co/openeurollm/prelude-sft-ablation-minus-euromultisynth
