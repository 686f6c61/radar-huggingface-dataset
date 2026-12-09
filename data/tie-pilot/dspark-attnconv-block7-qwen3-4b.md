# TIE-Pilot/dspark-attnconv-block7-qwen3-4b

## Resumen

DSpark-AttnConv block-7 es un modelo borrador (*drafter*) para decodificación especulativa sobre `Qwen/Qwen3-4B`. Lo desarrolla el usuario TIE-Pilot y se distribuye como el checkpoint descrito en el artículo arXiv:2608.27339. No es un modelo generativo autónomo: su función es proponer bloques de 7 tokens que el modelo objetivo Qwen3-4B verifica en una sola pasada, acelerando así la inferencia sin alterar la distribución del modelo grande bajo condiciones deterministas.

La arquitectura es un transformer de 5 capas con hidden de 2560, 32 cabezas de atención y 8 cabezas KV, que consume estados ocultos intermedios del modelo objetivo (capas 1, 9, 17, 25 y 33). Frente a la línea base DSpark, incorpora tres cambios: una cabeza de orden 1 de tipo atención (rango 512, 4 cabezas de dimensión 128), una convolución depthwise de kernel 2 sobre el eje del horizonte de borrador y embeddings de ranura sobre el flujo residual.

Su relevancia es práctica: mejora la longitud aceptada media por paso de verificación en un 3,83 % relativo respecto al checkpoint DSpark oficial del mismo tamaño y presupuesto de entrenamiento, con ganancias consistentes en nueve tareas y dos temperaturas. El repositorio incluye además un checkpoint por época con estado del optimizador, lo que permite reanudar el entrenamiento desde cualquier frontera de época.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador de 5 capas con cabeza de orden 1 tipo atención, convolución depthwise y embeddings de ranura; máscara no causal sobre el bloque de borrador |
| Parametros totales | 1.418.557.953 (incluye embedding y LM head del modelo objetivo, congelados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Especificaciones adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Modelo objetivo | Qwen/Qwen3-4B (36 capas, congelado) |
| Capas del borrador | 5 |
| Hidden size | 2560 |
| Intermediate size | 9728 |
| Cabezas de atención / KV | 32 / 8 |
| Head dim | 128 |
| Tamano de bloque | 7 tokens por forward |
| Taps del objetivo | Capas 1, 9, 17, 25, 33 |
| Cabeza de orden 1 | Atención, rango 512, 4 cabezas × 128, MLP 2048, out_scale 0.35 |
| Convolución corta | Kernel 2, grupo 16, sobre el eje del horizonte de borrador |
| Embeddings de ranura | Activados, fraccion de profundidad 0.4 |
| dtype | bfloat16 |
| Tamano del repo | 105,3 GB (incluye 10 checkpoints por época con estado del optimizador) |

## Arquitectura y entrenamiento

El borrador es un transformer de 5 capas que no genera tokens de forma autorregresiva clásica, sino que propone un bloque de 7 tokens en un único forward con atención no causal dentro del bloque (`is_causal=false`). Se alimenta de los estados ocultos de cinco capas del Qwen3-4B congelado, lo que le da acceso a representaciones intermedias ricas sin necesidad de replicar el modelo objetivo. La cabeza de orden 1 modela la dependencia del token anterior mediante un bloque de atención real (rango 512, 4 cabezas de dimensión 128, MLP de 2048 y out_scale 0.35) en lugar de una forma bilineal de bajo rango. La convolución depthwise de kernel 2 y grupo 16 opera sobre el eje del horizonte de borrador, y los embeddings de ranura se aplican al flujo residual con fracción de profundidad 0.4. El embedding y la LM head son los del modelo objetivo y permanecen congelados, aunque se incluyen en el checkpoint para que este cargue de forma autónoma.

El entrenamiento usa rollouts on-policy de Qwen3-4B: 1.339.867 filas, 10 épocas y 26.160 pasos de optimizador (2.616 por época), con 512 anclas por paso, learning rate 6e-4 con decaimiento coseno sobre el total de pasos y 4 GPUs con FSDP `no_shard` y batch local 1. La función de pérdida es una mezcla de 0,1 × entropía cruzada y 0,9 × L1, donde el término L1 actúa como proxy de aceptación por variación total. Esta elección es deliberada: la entropía cruzada contra el argmax del objetivo es un objetivo de temperatura 0, mientras que la mezcla 0,1/0,9 aproxima la probabilidad de aceptación y rinde mejor tanto en modo greedy como a temperatura 1.

## Capacidades

- Propuesta de bloques de 7 tokens para decodificación especulativa sobre Qwen3-4B, verificados en una sola pasada por el modelo objetivo.
- Aceleración de inferencia con ganancia de longitud aceptada frente al borrador DSpark oficial en las nueve tareas evaluadas.
- Compatibilidad con decodificación greedy (temperatura 0) y con muestreo (temperatura 1); la aceptación a temperatura 1 se midió promediando tres lanzamientos independientes.
- Reanudación del entrenamiento desde cualquier frontera de época gracias a los checkpoints por época con estado del optimizador y `train_config.py`.
- No realiza generación autónoma, tool calling, razonamiento multi-paso ni capacidades multimodales: su única función es la propuesta de borradores.
- No se documentan capacidades multilingües propias; la cobertura idiomática depende del modelo objetivo.

## Casos de uso

- Servicio de inferencia de Qwen3-4B con latencia reducida: desplegar el borrador junto al objetivo para obtener speedups de 2,47× a 4,69× según tarea y temperatura, útil en endpoints interactivos con requisitos de tiempo de respuesta ajustados.
- Razonamiento matemático en producción: en GSM8K, MATH-500 y AIME25 el borrador alcanza longitudes aceptadas de 5,888 a 6,523 a temperatura 0, por lo que tareas con cadenas de razonamiento largas se benefician de más tokens aceptados por paso de verificación.
- Generación de código asistida: en HumanEval, MBPP y LiveCodeBench la longitud aceptada media se sitúa entre 5,587 y 5,864 a temperatura 0, adecuado para autocompletado y generación de funciones en IDE o pipelines de CI/CD.
- Chat conversacional de propósito general: MT-Bench, Alpaca y Arena-Hard-v2 muestran ganancias de aceptación (3,851 a 4,003 a temperatura 0), lo que reduce el coste por turno en asistentes multi-turno sobre Qwen3-4B.
- Investigación en decodificación especulativa: el repositorio permite reproducir la trayectoria de entrenamiento época a época (de τ 4,2878 en la época 1 a 4,9395 en la época 10) y estudiar el efecto de cambios arquitectónicos con curvas de convergencia completas.
- Evaluación comparativa de borradores: sirve como referencia para medir el impacto de la cabeza de atención de orden 1, la convolución corta y los embeddings de ranura frente a la línea base DSpark con el mismo tamaño y presupuesto.
- Despliegue con requisitos de reproducibilidad: combinado con `--enable-deterministic-inference` permite obtener salidas token-exactas respecto a la decodificación autorregresiva, necesario en entornos con auditoría estricta.

## Benchmarks y rendimiento

Resultados frente al borrador oficial `deepseek-ai/dspark_qwen3_4b_block7`, mismo harness y mismo modelo objetivo. τ es la longitud aceptada media por paso de verificación; S es el speedup extremo a extremo sobre decodificación autorregresiva.

| Tarea | Filas | τ Temp 0 DSpark | τ Temp 0 Ours | S Temp 0 DSpark | S Temp 0 Ours | τ Temp 1 DSpark | τ Temp 1 Ours | S Temp 1 DSpark | S Temp 1 Ours |
|---|---|---|---|---|---|---|---|---|---|
| GSM8K | 500 | 6,353 | 6,523 | 4,51 | 4,64 | 6,110 | 6,322 | 4,25 | 4,36 |
| MATH-500 | 500 | 6,309 | 6,457 | 4,55 | 4,69 | 5,730 | 5,908 | 4,08 | 4,21 |
| AIME25 | 30 | 5,663 | 5,888 | 4,10 | 4,29 | 4,927 | 5,083 | 3,51 | 3,65 |
| HumanEval | 164 | 5,695 | 5,857 | 4,06 | 4,19 | 5,449 | 5,612 | 3,82 | 3,95 |
| MBPP | 256 | 5,465 | 5,587 | 3,89 | 4,00 | 5,119 | 5,323 | 3,61 | 3,75 |
| LiveCodeBench | 500 | 5,675 | 5,864 | 4,18 | 4,32 | 4,920 | 5,164 | 3,42 | 3,60 |
| MT-Bench | 80 | 3,846 | 4,003 | 2,78 | 2,92 | 3,658 | 3,810 | 2,55 | 2,69 |
| Alpaca | 500 | 3,724 | 3,851 | 2,71 | 2,81 | 3,562 | 3,732 | 2,52 | 2,62 |
| Arena-Hard-v2 | 500 | 3,755 | 3,902 | 2,76 | 2,89 | 3,286 | 3,443 | 2,36 | 2,47 |
| Macro | 3030 | 5,1650 | 5,3259 | 3,73 | 3,86 | 4,7511 | 4,9329 | 3,35 | 3,48 |

A temperatura 1, la aceptación media es de 4,9329 ± 0,0139 frente a 4,7511 ± 0,0092, una diferencia relativa del 3,83 % ± 0,21 puntos porcentuales (un error estándar propagado entre lanzamientos). Las cifras de speedup son las reportadas antes de optimizaciones de servicio.

## Requisitos de hardware

- El borrador tiene 1.418.557.953 parámetros en bfloat16, aproximadamente 2,8 GB de pesos, a lo que se suma el modelo objetivo Qwen3-4B (unos 8 GB en bfloat16).
- No se especifican requisitos de VRAM medidos ni GPUs recomendadas en la información disponible.
- Por tamaño, el conjunto borrador más objetivo en bfloat16 debería caber en GPUs de consumo con 16 GB o más, aunque este dato no está confirmado por el autor.
- El entrenamiento se realizó con 4 GPUs y FSDP `no_shard` con batch local 1; no se indica el modelo de GPU.
- El despliegue requiere el código de entrenamiento y servicio de DeepSpec: `Qwen3DSparkModel` no está en `transformers` y `AutoModel.from_pretrained` no resuelve esta arquitectura. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se publican los speedups relativos de la tabla de benchmarks; no hay medidas absolutas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | τ macro Temp 0 | τ macro Temp 1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DSpark-AttnConv block-7 (este) | 1.418.557.953 | No disponible | 5,3259 | 4,9329 | Apache 2.0 | Hugging Face, requiere DeepSpec |
| deepseek-ai/dspark_qwen3_4b_block7 | No disponible | No disponible | 5,1650 | 4,7511 | No disponible | Hugging Face |
| Borradores genéricos para Qwen3-4B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos publicados es frente al checkpoint DSpark oficial, sobre el que se obtiene una mejora del 3,83 % relativo en aceptación a temperatura 1 y del 3,11 % en τ macro a temperatura 0 (5,3259 frente a 5,1650). No se dispone de datos de otros borradores comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse de forma autónoma para texto, código o razonamiento; requiere siempre Qwen3-4B como verificador.
- La ausencia de pérdida de exactitud requiere `--enable-deterministic-inference`. Sin ese flag, los patrones de aceptación alteran el orden de reducción del objetivo y pueden cambiar la salida respecto a la decodificación autorregresiva, aunque la regla de aceptación sea exacta.
- `AutoModel.from_pretrained` no carga esta arquitectura; es imprescindible el código de DeepSpec, lo que limita la portabilidad a frameworks estándar.
- El repositorio ocupa 105,3 GB por incluir diez checkpoints con estado del optimizador; el uso en producción solo necesita los pesos de la época 10.
- La evaluación se limita a nueve tareas y al modelo objetivo Qwen3-4B; no hay datos de generalización a otros modelos o dominios.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática propios; estos dependen del modelo objetivo y de su uso.
- Las cifras de speedup son relativas al harness del autor y previas a optimizaciones de servicio; no deben extrapolarse directamente a otros entornos.
- El modelo tiene 31 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es todavía muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/TIE-Pilot/dspark-attnconv-block7-qwen3-4b
- Artículo: https://arxiv.org/abs/2608.27339
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Borrador de referencia: https://huggingface.co/deepseek-ai/dspark_qwen3_4b_block7
