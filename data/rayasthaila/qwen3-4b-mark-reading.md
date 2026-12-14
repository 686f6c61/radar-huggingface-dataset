# rayasthaila/qwen3-4b-mark-reading

## Resumen

Qwen3-4B-Mark-Reading es un ajuste fino supervisado (SFT) más entrenamiento con GRPO sobre el modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario rayasthaila para la competición White Circle Halo, en la pista de post-entrenamiento `ft-hf`. El modelo está diseñado para una tarea muy concreta de razonamiento inductivo en contexto: leer intentos de clasificación previos marcados como correctos o incorrectos y deducir la ruta de un nuevo pedido entre cuatro opciones (Plum, Fig, Lime, Pear), respondiendo únicamente con la ruta dentro de `\boxed{}` y sin razonamiento explícito.

La relevancia del modelo es acotada pero técnicamente interesante: demuestra que un ajuste fino con LoRA SFT seguido de 50 pasos de GRPO de entorno puede convertir a un modelo base de 4B, que responde sistemáticamente en contra de las marcas (0,537-0,585 de respuestas que contradicen las pistas en semillas nuevas), en un lector casi óptimo de las mismas (0,945-0,951 de puntuación normalizada media en semillas 11 a 13, frente a 0,203 del base). El entrenamiento se realizó con el framework Halo y cada adaptador LoRA se fusionó en los pesos antes del siguiente estadio.

El modelo tiene 4B parámetros según su nombre y está liberado bajo licencia Apache 2.0. Solo soporta inglés según la model card. No es un modelo de propósito general: es una especialización para una tarea sintética de aprendizaje en contexto con memoria propia en episodios conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507), ajustada con LoRA SFT + GRPO |
| Parametros totales | 4B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan cuantizaciones GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 en la revisión `cdbee75`, un transformer decoder-only denso de 4B parámetros. Sobre esa base se aplicó un estadio de LoRA SFT y después 50 pasos de GRPO de entorno en el framework Halo, fusionando cada adaptador en los pesos antes del siguiente estadio. El resultado es un modelo con pesos completos fusionados, servible directamente con transformers o vLLM.

La tarea de entrenamiento es de razonamiento inductivo en contexto. Cada prompt describe un pedido con remitente, tamaño, color y peso, e incluye 16 intentos previos con rutas marcadas correcta o incorrectamente, además del tipo de regla oculta (lookup, threshold o exception). El modelo debe inferir la regla a partir de las marcas y emitir la ruta del nuevo pedido en `\boxed{}` sin cadena de razonamiento, con una media de 7 tokens por respuesta en la semilla 14. El dataset de entrenamiento es rayasthaila/mark-reading y los resultados se reconstruyen desde `results/raw/` en la revisión `bd53f16d0fdcad8103dc30c3332f63dd65a49579`. La innovación principal no está en la arquitectura sino en el procedimiento: SFT con LoRA seguido de GRPO de entorno con fusión de adaptadores, que mejora la memoria propia en episodios conversacionales de 24 pedidos sin degradar las capacidades generales del base.

## Capacidades

- Lectura de marcas en contexto: infiere reglas ocultas (lookup, threshold, exception) a partir de intentos marcados correcta o incorrectamente y predice la ruta de un nuevo pedido.
- Respuesta en formato restringido: emite la ruta dentro de `\boxed{}` sin razonamiento, con unas 7 tokens por respuesta.
- Memoria propia en episodios conversacionales: mantiene coherencia a lo largo de 24 turnos donde cada respuesta previa recibe su marca real en el siguiente turno.
- Generalización a nombres no vistos: funciona con nombres de ruta y remitente que no aparecen en el entrenamiento (held-out names).
- Robustez ante menos evidencia: mantiene puntuaciones altas con solo 8 intentos en lugar de 16.
- Capacidades generales heredadas del base, con cambios mínimos: IFEval (0,823 estricto a nivel de prompt), BFCL no-live (0,897), MMLU (0,696 en formato letra) y GSM8K (0,889).
- Soporte de tool calling heredado del base, evaluado vía BFCL.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación en aprendizaje en contexto: usar el modelo como banco de pruebas para estudiar cómo los LLM integran evidencia marcada como correcta o incorrecta, gracias a su separación entre lectura de marcas y capacidades generales.
- Evaluación de métodos de post-entrenamiento: comparar SFT+GRPO de entorno frente a SFT solo, usando las tablas de episodios donde el modelo final supera al SFT (0,958 frente a 0,722 en lookup) como referencia reproducible.
- Clasificación con reglas aprendidas de ejemplos etiquetados: en dominios con reglas ocultas y ejemplos marcados, el modelo puede adaptarse en el prompt sin reentrenamiento, siempre que la tarea se formule en el formato de la competición.
- Detección de sesgo contra la evidencia: el modelo sirve como contraste frente al base, que ignora las marcas en un 53-58 % de los casos; útil para diagnosticar fallos de razonamiento inductivo en modelos pequeños.
- Evaluación de robustez conversacional: los episodios de 24 turnos con memoria propia permiten medir deriva y consistencia en diálogos largos con feedback por turno.
- Filtrado o validación en pipelines de datos sintéticos: puede usarse para comprobar si un conjunto de ejemplos etiquetados es consistente con una regla subyacente, en el formato específico de la tarea.

## Benchmarks y rendimiento

Puntuación normalizada `(accuracy - 0.25) / (perfect reader's accuracy - 0.25)`; 0 es azar y 1 el máximo que permiten las marcas. Decodificación greedy, modo directo, máximo 32 tokens, vLLM 0.32.0 sobre una H100.

| Check | Modelo | lookup [95%] | threshold [95%] | exception [95%] | Media |
|---|---|---|---|---|---|
| gate, seed 1 | base | 0,268 [0,215, 0,318] | 0,153 [0,102, 0,207] | 0,188 [0,121, 0,248] | 0,203 |
| gate, seed 1 | final SFT | 0,999 [0,981, 1,018] | 0,971 [0,948, 0,995] | 0,809 [0,759, 0,857] | 0,927 |
| gate, seed 1 | este modelo | 1,006 [0,988, 1,026] | 0,971 [0,948, 0,995] | 0,814 [0,762, 0,864] | 0,930 |
| fresh seed 11 | base | 0,299 [0,250, 0,350] | 0,173 [0,122, 0,226] | 0,164 [0,112, 0,218] | 0,212 |
| fresh seed 11 | este modelo | 0,984 [0,968, 0,999] | 0,983 [0,955, 1,009] | 0,885 [0,833, 0,938] | 0,951 |
| fresh seed 12 | este modelo | 1,002 [0,983, 1,021] | 0,988 [0,962, 1,012] | 0,863 [0,811, 0,913] | 0,951 |
| fresh seed 13 | este modelo | 1,013 [0,996, 1,031] | 0,977 [0,951, 1,001] | 0,845 [0,801, 0,896] | 0,945 |
| held-out names, seed 4 | base | 0,281 [0,237, 0,327] | 0,197 [0,140, 0,254] | 0,245 [0,189, 0,299] | 0,241 |
| held-out names, seed 4 | este modelo | 1,011 [0,993, 1,031] | 0,982 [0,958, 1,005] | 0,833 [0,780, 0,880] | 0,942 |
| gate con 8 intentos, seed 1 | este modelo | 0,993 [0,947, 1,037] | 0,965 [0,924, 1,006] | 0,861 [0,775, 0,952] | 0,940 |

Episodios de memoria propia (precisión en pedidos 19 a 24, seed 7, 200 episodios por nivel):

| Modelo | lookup [95%] | threshold [95%] | exception [95%] |
|---|---|---|---|
| base | 0,364 [0,324, 0,405] | 0,270 [0,242, 0,299] | 0,338 [0,310, 0,368] |
| final SFT | 0,722 [0,683, 0,759] | 0,722 [0,684, 0,756] | 0,547 [0,513, 0,583] |
| este modelo | 0,958 [0,943, 0,972] | 0,896 [0,876, 0,914] | 0,746 [0,718, 0,774] |

Otras comprobaciones (pares sobre los mismos prompts):

| Check | n | base | este modelo | Diferencia [95%] |
|---|---|---|---|---|
| IFEval prompt-level strict | 541 | 0,828 | 0,823 | -0,006 [-0,024, +0,013] |
| IFEval instruction-level loose | 834 | 0,902 | 0,899 | -0,002 [-0,016, +0,011] |
| BFCL non-live, pooled | 1390 | 0,894 | 0,897 | +0,003 [-0,003, +0,009] |
| BFCL irrelevance | 240 | 0,887 | 0,892 | +0,004 [-0,008, +0,021] |
| BFCL multiple | 200 | 0,940 | 0,925 | -0,015 [-0,035, +0,000] |
| MMLU, letter only | 14042 | 0,693 | 0,696 | +0,004 [+0,000, +0,007] |
| MMLU, Halo's exam prompt | 14042 | 0,574 | 0,593 | +0,019 [+0,013, +0,024] |
| GSM8K, last number | 1319 | 0,887 | 0,889 | +0,002 [-0,011, +0,014] |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamaño del repo es de 8,1 GB, coherente con pesos en safetensors de un modelo de 4B en precisión de 16 bits (sin contar posibles adaptadores o artefactos adicionales).
- GPU recomendadas: la model card reporta inferencia con vLLM 0.32.0 sobre una H100 para las evaluaciones; no se detallan otras GPU.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por tamaño de pesos (8,1 GB en el repo) es plausible en GPUs de consumo de 12-16 GB o más, pero no hay validación publicada.
- Opciones de despliegue: transformers (librería declarada), vLLM 0.32.0 (usado en la evaluación) y text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: no disponibles; la model card solo indica una media de 7 tokens por respuesta en la semilla 14 con decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Mark-Reading (este modelo) | 4B | no disponible | Media 0,945-0,951 en semillas 11-13; 0,746-0,958 en episodios | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Media 0,203 en semillas 11-13; 0,270-0,364 en episodios | Apache 2.0 | Hugging Face |
| Final SFT (estadio intermedio, no publicado como modelo independiente) | 4B | no disponible | Media 0,927 en gate seed 1; 0,547-0,722 en episodios | no disponible | no disponible |

No se dispone de comparación con otros modelos de la misma categoría (lectura de marcas en contexto) en la informacion proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para una tarea sintética concreta (cuatro rutas, tres familias de reglas, formato `\boxed{}`); su uso fuera de ese formato no está validado.
- Solo inglés declarado; no se han evaluado capacidades en otros idiomas.
- Riesgo de alucinación en la tarea: aunque las respuestas que contradicen las marcas bajan a 0,000-0,101 en semillas 11-13, no es cero; el base estaba en 0,537-0,585.
- El modelo puede puntuar ligeramente por encima de 1 porque el lector perfecto es una expectativa sobre una muestra finita; no debe interpretarse como rendimiento sobrehumano.
- El estadio GRPO no mejora las puntuaciones de un solo prompt respecto al SFT final (quedan dentro de los intervalos); su ganancia se limita a episodios con memoria propia.
- En exception la precisión es la más baja de las tres familias (0,746 en episodios), por debajo del lector perfecto (0,921).
- Licencia Apache 2.0: permite uso comercial, pero no hay evaluación de seguridad, sesgos ni robustez adversarial en la informacion proporcionada.
- Sin datos publicados de cuantización, contexto máximo ni latencia; para producción habría que validar estos extremos por cuenta propia.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rayasthaila/qwen3-4b-mark-reading
- Dataset de entrenamiento: https://huggingface.co/datasets/rayasthaila/mark-reading
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework Halo: https://github.com/whitecircle/halo
- Repositorio con tablas de resultados: https://github.com/bhavya94/halo/tree/work
