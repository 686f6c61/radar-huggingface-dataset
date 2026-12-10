# ubushaevv/llm-course-hw3-dora

## Resumen

HW3 DORA es un ajuste fino del modelo instructivo Lite-Oute-1-300M-Instruct de OuteAI, desarrollado por el usuario ubushaevv como entrega de un trabajo practico de curso (identificado como HW3). El modelo adapta una base de 300 millones de parametros al problema concreto de clasificacion de sentimiento en tuits sobre el conjunto de datos TweetEval, con tres etiquetas: negativo, neutro y positivo. No se trata de un modelo de proposito general nuevo, sino de una adaptacion supervisada de una base ya existente.

La relevancia de esta ficha es limitada y de caracter experimental: se publica con el objetivo de documentar el procedimiento de ajuste fino con DoRA (Weight-Decomposed Low-Rank Adaptation) sobre las proyecciones `k_proj` y `v_proj` de la atencion. El autor reporta un macro F1 de 0,61 en el split de test de TweetEval sentiment, medido en una ejecucion de Kaggle antes de que fallara una seccion posterior de QLoRA.

El modelo emplea un envoltorio personalizado (`LinearWithDoRA`) que sustituye las capas lineales estandar, por lo que no se puede cargar con `AutoModelForCausalLM.from_pretrained` de forma directa. Es un artefacto de investigacion y aprendizaje, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral, segun tag `mistral`) con adaptadores DoRA en `k_proj` y `v_proj` |
| Parametros totales | 300.049.792 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), mas tokenizer |
| Modelo base | OuteAI/Lite-Oute-1-300M-Instruct |
| Rango y alpha DoRA | rank 8, alpha 16 |
| Dataset de ajuste | cardiffnlp/tweet_eval (config `sentiment`) |

## Arquitectura y entrenamiento

El modelo parte de Lite-Oute-1-300M-Instruct, una base decoder-only de 300 millones de parametros etiquetada como `mistral` en los tags del repositorio. Sobre ella se aplica un ajuste fino con DoRA, una variante de LoRA que descompone los pesos en magnitud y direccion para mejorar la estabilidad del entrenamiento con rangos bajos. Los adaptadores se insertan exclusivamente en las proyecciones `k_proj` y `v_proj` de la atencion, con rango 8 y alpha 16, mediante una clase envoltorio `LinearWithDoRA` definida en el cuaderno del autor.

El entrenamiento se realizo sobre el split de sentimiento de TweetEval, reformulado como tarea de clasificacion con prompt de texto. El autor indica que el macro F1 de 0,61 se obtuvo en una ejecucion de Kaggle antes de que fallara una seccion posterior de QLoRA, lo que sugiere un proceso de entrenamiento parcial o interrumpido. No se detallan el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo tecnicas de alineacion adicionales como RLHF o DPO. La innovacion tecnica destacable es el uso de DoRA sobre proyecciones de atencion y la publicacion del state dict completo en lugar de solo los adaptadores.

## Capacidades

- Clasificacion de sentimiento en texto corto (tuits) en tres clases: negativo, neutro y positivo.
- Generacion de texto condicionada por el prompt de tarea definido en el cuaderno del autor.
- Capacidad conversacional heredada de la base instructiva Lite-Oute-1-300M-Instruct, aunque no evaluada en esta ficha.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Clasificacion de sentimiento en redes sociales: el modelo puede etiquetar tuits como negativos, neutros o positivos, aprovechando el ajuste especifico sobre TweetEval para monitorizacion de reputacion de marca o analisis de opinion publica.
- Investigacion academica sobre PEFT: sirve como ejemplo reproducible de aplicacion de DoRA sobre un transformer pequeno, util para comparar con LoRA clasico en experimentos controlados.
- Docencia y trabajos de curso: el repositorio incluye el cuaderno de entrenamiento y el state dict completo, lo que facilita su uso como material de referencia en asignaturas de ajuste fino.
- Prototipado rapido de clasificadores de texto: al ser un modelo de 300 millones de parametros, puede ejecutarse en hardware modesto para validar pipelines de clasificacion antes de escalar a modelos mayores.
- Analisis de sentimiento en castellano o ingles: solo si se valida previamente, dado que los idiomas no estan documentados y el dataset de entrenamiento es predominantemente en ingles.
- Baseline en competiciones o benchmarks internos: el macro F1 de 0,61 sobre TweetEval sentiment puede servir como punto de partida para comparar tecnicas de ajuste mas avanzadas.

## Benchmarks y rendimiento

| Benchmark | Tarea | Metrica | Valor | Verificado |
|---|---|---|---|---|
| TweetEval sentiment (test) | Clasificacion de sentimiento | Macro F1 | 0,61 | No |

No se han publicado otros resultados de benchmarks en la informacion disponible. El valor de 0,61 procede del model-index declarado por el autor y esta marcado como no verificado.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,2 GB para los pesos (300 M de parametros x 4 bytes), mas overhead de activaciones y contexto.
- VRAM estimada en fp16/bf16: aproximadamente 0,6 GB para los pesos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,3 GB; en 4 bits, aproximadamente 0,15 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 o superiores. Tambien cabe en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: al requerir la reconstruccion manual de las capas `LinearWithDoRA`, no es compatible directamente con vLLM, TGI u Ollama sin trabajo previo de conversion. Es necesario cargar la base con `AutoModelForCausalLM`, aplicar el envoltorio del cuaderno y cargar el state dict con `safetensors.torch.load_file`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HW3 DORA (este modelo) | 300 M | no disponible | Clasificacion de sentimiento | no disponible | Hugging Face |
| OuteAI/Lite-Oute-1-300M-Instruct | 300 M | no disponible | Generacion de texto instructiva | no disponible | Hugging Face |
| Modelos base tipo TinyLlama o Qwen2-0.5B | 0,5-1,1 B | 2 K-32 K | Generacion de texto general | Apache 2.0 / otras | Hugging Face |

La comparativa directa con clasificadores especializados de sentimiento (por ejemplo, RoBERTa-base ajustado sobre TweetEval) no esta disponible en la informacion proporcionada. El modelo se distingue por ser un ajuste PEFT sobre una base generativa, no un clasificador nativo, lo que limita la comparacion con arquitecturas encoder-only.

## Limitaciones y advertencias

- El macro F1 de 0,61 es moderado y no verificado; puede no ser representativo de un uso en produccion.
- El modelo requiere reconstruir capas personalizadas (`LinearWithDoRA`) manualmente; `from_pretrained` no funciona de forma directa, lo que complica su integracion en pipelines estandar.
- El entrenamiento se interrumpio antes de completar una seccion de QLoRA, segun el autor, por lo que el ajuste puede estar incompleto.
- No se documentan sesgos conocidos, pero el dataset TweetEval presenta sesgos propios de Twitter en ingles, con posible infrarepresentacion de otros idiomas y registros.
- Riesgo de alucinacion: al ser una base generativa de 300 M, la salida puede no ceñirse estrictamente a las etiquetas esperadas si el prompt no se controla.
- Licencia no disponible: no se puede garantizar el uso comercial sin consultar al autor y al modelo base.
- Idiomas no documentados: el rendimiento en castellano es incierto.
- No apto para tareas de razonamiento complejo, codigo o matematicas; su tamano y ajuste estan orientados a clasificacion de texto corto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ubushaevv/llm-course-hw3-dora
- Modelo base: https://huggingface.co/OuteAI/Lite-Oute-1-300M-Instruct
- Dataset TweetEval: https://huggingface.co/datasets/cardiffnlp/tweet_eval
- Cuaderno de entrenamiento en Kaggle: https://www.kaggle.com/code/ubushaevvaleriy/notebook97ab72dc35
