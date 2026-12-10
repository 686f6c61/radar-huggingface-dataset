# ubushaevv/llm-course-hw3-lora

## Resumen

`ubushaevv/llm-course-hw3-lora` es un ajuste fino mediante LoRA de un modelo causal pequeno, `OuteAI/Lite-Oute-1-300M-Instruct` (300 millones de parametros), orientado a una tarea concreta de clasificacion de sentimiento en tuits. El autor lo publica como entrega de un trabajo practico de curso (HW3) y lo evalua sobre el split de test del dataset `cardiffnlp/tweet_eval` (configuracion sentiment), con tres etiquetas: negative, neutral y positive.

El modelo no es un asistente generalista ni un modelo conversacional pulido: es un experimento academico que adapta un LLM instruct pequeno para emitir clasificaciones de sentimiento. La relevancia practica es limitada, pero resulta util como referencia de como aplicar PEFT (LoRA) sobre modelos de menos de 1B de parametros y de como empaquetar los pesos resultantes.

La publicacion incluye el state dict completo del modelo entrenado y el tokenizer, aunque con una particularidad tecnica importante: las capas LoRA se implementan con un wrapper personalizado (`LinearWithLoRA`) sobre `k_proj` y `v_proj`, por lo que no se reconstruyen con un `from_pretrained` estandar. El repo ocupa 4,8 GB y no declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral, segun tags) con adaptadores LoRA en `k_proj` y `v_proj` |
| Parametros totales | 300.031.872 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor menciona una seccion QLoRA que fallo durante el entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (state dict completo) + tokenizer |
| Modelo base | OuteAI/Lite-Oute-1-300M-Instruct |
| Rango y alpha de LoRA | rank 8, alpha 16 |
| Dataset de ajuste | cardiffnlp/tweet_eval (config sentiment) |
| Etiquetas | negative, neutral, positive |

## Arquitectura y entrenamiento

El modelo parte de `OuteAI/Lite-Oute-1-300M-Instruct`, un transformer decoder-only de 300 millones de parametros etiquetado como "mistral" en los tags de Hugging Face. Sobre esa base se aplica un ajuste fino con LoRA de rango 8 y alpha 16, inyectando adaptadores en las proyecciones `k_proj` y `v_proj` de la atencion mediante una clase wrapper propia (`LinearWithLoRA`). El entrenamiento se realizo en una ejecucion de GPU en Kaggle y se documento en el notebook `HSU_hw3_peft_kaggle_resume (1).ipynb`.

La innovacion tecnica destacable no esta en la arquitectura, sino en el empaquetado: el autor guarda el state dict completo (no solo los adaptadores) y advierte que es necesario reconstruir manualmente las capas personalizadas antes de cargar los pesos con `safetensors.torch.load_file` y `model.load_state_dict(..., strict=True)`. No se documentan volumen de tokens de entrenamiento, composicion del dataset mas alla del split de `tweet_eval`, ni si hubo RLHF o DPO. La seccion QLoRA posterior al entrenamiento principal fallo, segun la model card.

## Capacidades

- Clasificacion de sentimiento en tuits en tres clases: negative, neutral, positive.
- Generacion de texto condicionada por el prompt de tarea definido en el notebook de entrenamiento.
- No hay evidencia documentada de soporte de tool calling ni de function calling.
- No hay evidencia documentada de capacidades de agente o razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el dataset de ajuste es predominantemente en ingles.
- No se documentan modos especiales (thinking, vision, audio) ni capacidades de codigo o matematicas mas alla de las heredadas del modelo base de 300M.

## Casos de uso

- Clasificacion de sentimiento en redes sociales: el modelo se entreno especificamente sobre `tweet_eval` sentiment, por lo que puede emplearse para etiquetar tuits en negative, neutral o positive dentro de un pipeline de monitorizacion de marca.
- Analisis de opinion a pequena escala: util para prototipos academicos o demos donde se quiera mostrar un flujo completo de PEFT sobre un LLM de 300M sin infraestructura pesada.
- Material docente: sirve como ejemplo reproducible de ajuste LoRA con wrappers personalizados y de las trampas de serializacion de pesos en Hugging Face.
- Filtrado previo de corpus: puede usarse como clasificador ligero para descartar contenido neutro antes de pasarlo a un modelo mayor.
- Experimentacion en entornos con recursos limitados: sus 300M de parametros permiten ejecucion en GPU de consumo y en CPU con cuantizacion, aunque esta ultima no este documentada.
- Base para nuevos ajustes: al conservar el state dict completo, puede servir de punto de partida para otros experimentos de PEFT, siempre reconstruyendo las capas `LinearWithLoRA`.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Clasificacion de sentimiento en tuits | cardiffnlp/tweet_eval (sentiment, test) | Macro F1 | 0,67 | No |

El resultado lo declara el autor y se midio en la ejecucion de Kaggle antes de que fallara la seccion QLoRA posterior. No hay otros benchmarks publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,6 GB solo para pesos; con overhead de activaciones y KV cache, aproximadamente 1-2 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,3-0,5 GB de pesos; en 4 bits, en torno a 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien cabe en GPUs de portatil con 6-8 GB.
- CPU: viable para inferencia en CPU con llama.cpp u Ollama si se convierte a GGUF, aunque el autor no proporciona pesos en ese formato.
- Opciones de despliegue: `transformers` con reconstruccion manual de las capas `LinearWithLoRA`; TGI figura en los tags pero no hay confirmacion de que el modelo cargue sin el wrapper personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ubushaevv/llm-course-hw3-lora | 300M | no disponible | Clasificacion de sentimiento (fine-tune) | no disponible | Hugging Face |
| OuteAI/Lite-Oute-1-300M-Instruct | 300M | no disponible | Instrucciones generales | no disponible | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125M | 512 tokens | Clasificacion de sentimiento en tuits | no disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct | 500M | 32k tokens | Instrucciones generales | Apache 2.0 | Hugging Face |

La comparacion con `twitter-roberta-base-sentiment-latest` es la mas directa por tarea: es un modelo encoder especializado en sentimiento de tuits, mas pequeno y con contexto de 512 tokens, mientras que este modelo es un decoder de 300M adaptado con LoRA. Frente a `Qwen2.5-0.5B-Instruct`, la diferencia esta en el proposito: aquel es un asistente generalista con licencia Apache 2.0, mientras que este es un fine-tune academico sin licencia declarada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- El modelo esta ajustado a una unica tarea (sentimiento en tuits) y no debe usarse como asistente general.
- La carga no es estandar: `AutoModelForCausalLM.from_pretrained` no reconstruye las capas `LinearWithLoRA`; hay que aplicar el wrapper del notebook antes de cargar el state dict.
- El macro F1 de 0,67 es modesto y no esta verificado de forma independiente.
- El autor reporta que la seccion QLoRA posterior fallo, lo que sugiere inestabilidad en el proceso de entrenamiento.
- Riesgo de alucinacion y de salidas fuera de las tres etiquetas esperadas si el prompt no se construye exactamente como en el entrenamiento.
- Idiomas soportados no documentados; el dataset de ajuste es mayoritariamente en ingles, por lo que el rendimiento en castellano es incierto.
- Sin descargas ni likes en Hugging Face, lo que indica ausencia de validacion por parte de la comunidad.
- Fecha de creacion y actualizacion en 2026: conviene verificar que el repo sigue disponible y que el state dict no ha cambiado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ubushaevv/llm-course-hw3-lora
- Modelo base: https://huggingface.co/OuteAI/Lite-Oute-1-300M-Instruct
- Dataset: https://huggingface.co/datasets/cardiffnlp/tweet_eval
- Notebook de entrenamiento en Kaggle: https://www.kaggle.com/code/ubushaevvaleriy/notebook97ab72dc35
