# northwind-nlp/cgfd-grpo-lora-adapters

## Resumen

CGFD-GRPO es un conjunto de 12 adaptadores LoRA publicados por northwind-nlp bajo licencia MIT. No es un modelo base independiente: cada adaptador se aplica sobre uno de tres modelos base —Qwen/Qwen3.5-4B, Qwen/Qwen3.5-9B o microsoft/Phi-4-mini-instruct— y está entrenado con variantes de GRPO (Group Relative Policy Optimization) para razonamiento matemático verificable. El repositorio ocupa 1,5 GB y se distribuye en formato PEFT con safetensors.

La propuesta técnica es el método CGFD-GRPO (Correctness-Gated Strategy Diversity y Forking-Token Entropy Protection), una modificación del bucle de RLVR que modula la penalización por diversidad condicionada a la corrección de las respuestas, para evitar la homogeneización de estrategias que produce el RL estándar. La model card reporta mejoras de precisión en MATH-500 y, sobre todo, mayor diversidad de soluciones (métricas MDiv, NoveltyBench y DeBERTa) frente a GRPO estándar, DRA-GRPO y una variante de entropía global.

El repositorio incluye 12 subcarpetas organizadas como `<familia-base>/<método>`, con adaptadores entrenados con 150 pasos de GRPO sobre el dataset MATH (8 rollouts por prompt, 2.400 completiones totales, `max_completion_length=768`). Los adaptadores presentados como propios por el autor son los cuatro con sufijo `cgfd-grpo`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformers densos: Qwen3.5-4B, Qwen3.5-9B y Phi-4-mini-instruct |
| Parametros totales | No disponible (depende del modelo base; el adaptador es LoRA `r=16`, `alpha=32`) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (adaptador safetensors en bfloat16; la cuantizacion depende del modelo base) |
| Idiomas soportados | `en` segun la model card (solo ingles declarado) |
| Licencia | MIT para los adaptadores; los modelos base mantienen sus licencias respectivas |
| Formato de pesos | PEFT LoRA: `adapter_model.safetensors` + `adapter_config.json` |

## Arquitectura y entrenamiento

Los 12 adaptadores son LoRA con rango 16, alpha 32 y dropout 0,05, aplicados sobre modelos base densos de tipo transformer. El entrenamiento sigue el protocolo de GRPO con comprobacion de recompensa verificable (RLVR): 150 pasos, grupo de 8 rollouts por prompt (G=8), 2.400 completiones en total, `max_completion_length=768`, `lr=5e-5` con cosine schedule y un 5% de warmup, `beta=0.01` para el coeficiente KL y semilla 42. Los prompts usan una plantilla de sistema que pide resolver paso a paso y dar la respuesta final dentro de `\boxed{}`, con las etiquetas think desactivadas (`enable_thinking=False`).

La innovacion tecnica se concentra en cómo se regulariza la diversidad. CGFD-GRPO aplica una puerta de correccion: la penalizacion por diversidad (`lambda=0.4`, `s=0.25`) se activa estrictamente sobre el subconjunto S+, es decir, sobre las completiones que resultan correctas. Ademas, introduce una proteccion de entropia sobre los tokens de bifurcacion, con cuantil top 20% (`q=0.20`) y peso `alpha_fork=0.025` para los Qwen y `0.015` para Phi-4-mini. El coste de sobreentrenamiento declarado es de +1,91% en Qwen3.5-4B frente a Clip-Higher, +2,55% en Phi-4-mini frente a GRPO estandar y +1,39% en Qwen3.5-9B frente a DRA-GRPO en el mismo A100.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso con verificación de respuesta final en formato `\boxed{}`.
- Entrenamiento especifico para RLVR sobre el dataset MATH, orientado a problemas con respuesta verificable.
- Diversidad de estrategias de resolucion: la model card reporta mejoras en MDiv (embeddings BGE), NoveltyBench Cl20 y DeBERTa D@8 respecto a GRPO estandar.
- Evaluacion con p@1 y p@8 (pass@1 y pass@8) en MATH-500, lo que indica uso previsto con multiples muestras.
- Soporte de plantilla de chat mediante `apply_chat_template`, con control de las etiquetas think (`enable_thinking=False`).
- No se documentan capacidades de tool calling, function calling, uso de agentes, vision, audio ni otras modalidades.

## Casos de uso

- Generacion de soluciones matematicas con diversidad controlada: para un problema dado, muestrear varias completiones (p@8) y explotar soluciones estrategicamente distintas en lugar de variantes redundantes de la misma ruta, util en generacion de datos sinteticos de entrenamiento.
- Aumento de datos para modelos matematicos: usar los adaptadores CGFD-GRPO para producir completiones diversas sobre problemas del dataset MATH, evitando la colapsacion de estilos que reduce el valor del dataset resultante.
- Investigacion en RLVR y post-entrenamiento: punto de partida reproducible (semilla 42, hiperparametros publicados) para comparar GRPO estandar, DRA-GRPO, entropia global y CGFD-GRPO en tres escalas y familias de modelo.
- Evaluacion de homogeneizacion en modelos pequenos: medir con MDiv, NoveltyBench y DeBERTa cuánto se reduce la diversidad tras RL y cuánto recupera CGFD-GRPO en modelos de 4B y 9B.
- Ajuste de modelos ligeros para entornos con recursos limitados: los adaptadores sobre Qwen3.5-4B y Phi-4-mini ocupan bastantes menos parametros que un fine-tuning completo, por lo que el coste de almacenamiento y carga es reducido.
- Seleccion de estrategia en produccion: integrar el adaptador `qwen3.5-4b/cgfd-grpo` en un pipeline de generacion de soluciones paso a paso en ingles con formato `\boxed{}` para tareas de matematicas escolares o de benchmark interno.

## Benchmarks y rendimiento

Datos de MATH-500 y metricas de diversidad reportados en la model card (p@1 / p@8, MDiv BGE, NoveltyBench Cl20, DeBERTa D@8):

| Modelo base | Metodo | p@1 / p@8 | MDiv (BGE) | NoveltyBench Cl20 | DeBERTa D@8 |
|---|---|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B | Standard GRPO | 54,2 / 67,0 | 0,027 | 2,09 | 4,12 |
| Qwen/Qwen3.5-4B | DRA-GRPO | 57,3 / 70,6 | 0,044 | 2,15 | 4,44 |
| Qwen/Qwen3.5-4B | Global Ent | 58,8 / 72,2 | 0,035 | 2,15 | 4,54 |
| Qwen/Qwen3.5-4B | CGFD-GRPO | 63,5 / 79,0 | 0,067 | 2,65 | 5,40 |
| microsoft/Phi-4-mini-instruct | Standard GRPO | 59,4 / 77,2 | 0,042 | 1,98 | 4,15 |
| microsoft/Phi-4-mini-instruct | DRA-GRPO | 52,5 / 76,6 | 0,057 | 2,19 | 4,35 |
| microsoft/Phi-4-mini-instruct | Global Ent | 60,0 / 78,4 | 0,048 | 2,16 | 4,37 |
| microsoft/Phi-4-mini-instruct | CGFD-GRPO | 58,0 / 78,2 | 0,056 | 2,25 | 4,43 |
| Qwen/Qwen3.5-9B | Standard GRPO | 57,7 / 68,6 | 0,030 | 1,97 | 3,78 |
| Qwen/Qwen3.5-9B | DRA-GRPO | 54,0 / 66,2 | 0,036 | 2,06 | 3,62 |
| Qwen/Qwen3.5-9B | Global Ent | 65,3 / 77,8 | 0,040 | 2,07 | 3,97 |
| Qwen/Qwen3.5-9B | CGFD-GRPO | 63,8 / 77,2 | 0,067 | 2,03 | 4,01 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas distintas de MATH-500.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia, el adaptador LoRA es pequeño (`r=16`), por lo que la VRAM depende casi por completo del modelo base: Qwen3.5-4B y Phi-4-mini en bfloat16 requieren en torno a 8 GB de pesos, mientras que Qwen3.5-9B en bfloat16 ronda los 18 GB. Estas cifras son estimaciones a partir del tamano del modelo y no aparecen en la model card.
- GPU recomendadas: la model card menciona A100 para los experimentos de entrenamiento; no detalla recomputaciones de inferencia.
- Compatibilidad con GPU de consumo: no se especifica, pero adaptadores de 4B en bfloat16 con cuantizacion deberian caber en tarjetas consumer de 12-24 GB; sin datos confirmados en el repositorio.
- Opciones de despliegue: la model card solo documenta la carga con `peft.PeftModel.from_pretrained` sobre transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | CGFD-GRPO (adaptadores) | GRPO estandar (mismo repo y base) | DRA-GRPO (mismo repo y base) |
|---|---|---|---|
| Tipo | LoRA PEFT sobre modelos de 4B/9B | LoRA PEFT sobre modelos de 4B/9B | LoRA PEFT sobre modelos de 4B/9B |
| MATH-500 p@1 (Qwen3.5-4B) | 63,5 | 54,2 | 57,3 |
| MATH-500 p@8 (Qwen3.5-4B) | 79,0 | 67,0 | 70,6 |
| MDiv BGE (Qwen3.5-4B) | 0,067 | 0,027 | 0,044 |
| NoveltyBench Cl20 (Qwen3.5-4B) | 2,65 | 2,09 | 2,15 |
| Licencia | MIT (adaptadores) | MIT (adaptadores) | MIT (adaptadores) |
| Disponibilidad | Publico en Hugging Face | Publico en Hugging Face | Publico en Hugging Face |

No se dispone de comparativas con otros modelos de razonamiento matematico externos al repositorio en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara ingles (`en`) como idioma; no hay evidencia de soporte multilingue.
- Los adaptadores estan especializados en problemas del dataset MATH con respuesta verificable; su rendimiento fuera de dominios matematicos no esta documentado.
- En Phi-4-mini y Qwen3.5-9B, CGFD-GRPO no mejora siempre la precision: en Qwen3.5-9B la variante Global Ent obtiene 65,3 en p@1 frente a 63,8 de CGFD-GRPO, y en Phi-4-mini Global Ent logra 60,0 frente a 58,0.
- Los adaptadores requieren instalar el modelo base correspondiente, sujeto a su propia licencia (MIT en los adaptadores no implica licencia del modelo base).
- No hay informacion sobre sesgos, tasa de alucinacion, longitud de contexto efectiva ni evaluaciones fuera de MATH-500.
- Es un artefacto de investigacion con una unica semilla (42) y 150 pasos de entrenamiento; la variabilidad estadistica no esta documentada.
- El repositorio tiene 0 descargas y 1 like, por lo que la validacion por terceros es escasa a la fecha de la ficha (diciembre de 2026).

## Enlaces

- Hugging Face: https://huggingface.co/northwind-nlp/cgfd-grpo-lora-adapters
- Repositorio de codigo y resultados completos (anonimo): https://anonymous.4open.science/r/cgfd-grpo-BA4A/
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base microsoft/Phi-4-mini-instruct: https://huggingface.co/microsoft/Phi-4-mini-instruct
