# sristi101/qwen2.5-3b-bangla-fake-news-lora

## Resumen

El modelo `sristi101/qwen2.5-3b-bangla-fake-news-lora` es un adaptador LoRA (QLoRA) entrenado sobre el modelo base `Qwen/Qwen2.5-3B-Instruct` para una tarea muy concreta: la clasificación binaria de noticias en bengalí como "Real News" o "Fake News". Lo desarrolla el usuario `sristi101`, vinculado a la University of Science and Technology Chittagong (USTC), y se publica como un adaptador PEFT de apenas 14,76 MB que se monta sobre el modelo base de 3.089 millones de parámetros.

El problema que aborda es la detección de desinformación en bengalí, un idioma con relativamente pocos recursos NLP en comparación con el inglés. En lugar de entrenar un clasificador desde cero, el autor aprovecha las capacidades lingüísticas del modelo Qwen2.5-3B-Instruct y las adapta mediante fine-tuning supervisado (SFT) con cuantización de 4 bits en una única GPU NVIDIA Tesla T4, lo que lo hace reproducible en hardware de consumo.

La relevancia actual es doble: por un lado, demuestra un flujo de trabajo QLoRA de bajo coste para tareas de clasificación en idiomas de bajos recursos; por otro, su alcance es deliberadamente limitado (4.000 artículos, truncado a 350 tokens, evaluación sobre 200 muestras), por lo que debe entenderse como un experimento académico de referencia, no como un sistema listo para moderación de contenido en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (modelo base Qwen2.5-3B-Instruct) con adaptador LoRA; `peft_type: LORA`, `task_type: CAUSAL_LM` |
| Parametros totales | 3.089.625.088 (modelo base) |
| Parametros activos | No aplica (no es MoE); parámetros entrenables del adaptador: 3.686.400 (0,1193 %) |
| Longitud de contexto | No disponible en la model card; en la práctica el entrenamiento e inferencia truncan a 350 tokens de entrada y `max_length=512` en entrenamiento |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con `bitsandbytes` (`bnb_4bit_compute_dtype=torch.float16`); el adaptador se distribuye en safetensors (fp16) |
| Idiomas soportados | Bengalí (`bn`) y inglés (`en`, para el prompt de instrucción) |
| Licencia | No disponible |
| Formato de pesos | `adapter_model.safetensors` (adaptador PEFT); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer causal decoder-only de 3.089 millones de parámetros. La configuración LoRA es de rango `r=16`, `lora_alpha=32`, `lora_dropout=0.05`, `bias=none`, y se limita a los módulos de atención `q_proj` y `v_proj`, generando 144 tensores LoRA. El entrenamiento usa `SFTTrainer` de `trl` con cuantización 4-bit NF4, 3 épocas, batch efectivo de 8 (`per_device_train_batch_size=2`, `gradient_accumulation_steps=4`), learning rate `2e-4`, `max_length=512`, `fp16=True` y gradient checkpointing, todo sobre una única Tesla T4.

El dataset es `saidurahrarsristi/bangla-fake-news-final` (CSV en Kaggle), con 4.000 noticias en bengalí etiquetadas de forma binaria (0 = Real News, 1 = Fake News). Se aplica un split estratificado 90/10 (`random_state=42`): 3.600 muestras de entrenamiento y 400 de test. Cada artículo se trunca a sus primeros 350 tokens (`add_special_tokens=False`) antes de formatearse en la plantilla de prompt con secciones `### Instruction:`, `### News:` y `### Answer:`, donde la respuesta objetivo es `Real News` o `Fake News`. No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades

- Clasificación binaria de noticias en bengalí: devuelve `Real News` o `Fake News` como respuesta generada tras `### Answer:`.
- Comprensión de texto en bengalí hasta 350 tokens por artículo (el resto se descarta).
- Seguimiento de instrucciones en inglés para el prompt de clasificación.
- Generación de texto causal (heredada del modelo base Qwen2.5-3B-Instruct), aunque el adaptador está especializado en la tarea de clasificación.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking en la model card.
- Capacidades multilingües limitadas a `bn` y `en` según los metadatos; el fine-tuning se centra exclusivamente en bengalí.

## Casos de uso

- Investigación académica en detección de desinformación en bengalí: sirve como línea base reproducible (QLoRA sobre T4) para comparar con otros clasificadores en el mismo dataset `bangla-fake-news-final`.
- Prototipado de verificación de noticias: integrar el adaptador en un pipeline que reciba titulares o primeros párrafos en bengalí y emita una etiqueta preliminar para revisión humana.
- Anotación asistida de corpus: usar las predicciones como preetiquetado en flujos de etiquetado humano, reduciendo el coste de anotar grandes volúmenes de noticias en bengalí.
- Benchmarking de adaptadores LoRA: comparar el rendimiento de `r=16` sobre `q_proj`/`v_proj` frente a otras configuraciones en una tarea de clasificación de texto en idioma de bajos recursos.
- Educación y divulgación: ejemplo didáctico de fine-tuning QLoRA con `trl` y `peft` sobre un modelo de 3B en una GPU de 16 GB.
- Filtrado previo en agregadores de noticias en bengalí: marcar artículos sospechosos para que un moderador humano los revise, siempre con verificación posterior dado el 89 % de accuracy reportado.
- Experimentación con prompts: evaluar la sensibilidad del adaptador a variaciones de la plantilla `### Instruction: / ### News: / ### Answer:` en entornos de investigación.

## Benchmarks y rendimiento

Evaluación sobre 200 muestras del split de test (400 muestras), decodificación greedy con `max_new_tokens=4` y `do_sample=False`:

| Clase | Precision | Recall | F1-Score | Soporte |
|---|---|---|---|---|
| Real News (0) | 0,89 | 0,88 | 0,88 | 98 |
| Fake News (1) | 0,88 | 0,89 | 0,89 | 102 |
| Macro avg | 0,89 | 0,88 | 0,88 | 200 |
| Weighted avg | 0,89 | 0,89 | 0,88 | 200 |

- Accuracy global: 89,0 % (0,89).
- No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa ~14,76 MB; el modelo base Qwen2.5-3B-Instruct en fp16 requiere aproximadamente 6 GB, y en 4-bit NF4 en torno a 2-3 GB (estimación a partir del tamaño de parámetros; no confirmada en la model card).
- GPU recomendadas: NVIDIA Tesla T4 (usada en entrenamiento), así como A100, H100, RTX 4090, RTX 3090 o cualquier GPU con al menos 8 GB de VRAM para fp16.
- Cabe en GPU de consumo: sí, en 4-bit NF4 cabe en GPUs de 8 GB o incluso menos; en fp16 requiere ~8 GB.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card), con `bitsandbytes` para cuantización 4-bit. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un adaptador PEFT, su despliegue en esos motores requeriría fusión previa con el modelo base o soporte específico de LoRA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sristi101/qwen2.5-3b-bangla-fake-news-lora` | 3,09 B (base) + 3,69 M (adaptador) | 350 tokens efectivos (truncado) | Clasificación binaria bn | No disponible | Hugging Face (0 descargas) |
| `Qwen/Qwen2.5-3B-Instruct` (base) | 3,09 B | 32.768 tokens (según Qwen2.5) | Generación de texto general | Apache 2.0 (según Qwen2.5) | Hugging Face |
| Clasificadores BERT multilingües (p. ej. `bert-base-multilingual-cased`) | ~178 M | 512 tokens | Clasificación de texto | Apache 2.0 | Hugging Face |

No se dispone de resultados de benchmarks comparativos entre estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Ventana de contexto efectiva de 350 tokens: los artículos se truncan a sus primeros 350 tokens tanto en entrenamiento como en inferencia, por lo que se pierden señales que aparezcan más adelante en noticias largas.
- Evaluación limitada: las métricas provienen de solo 200 muestras del split de test (400 en total) con decodificación greedy y `max_new_tokens=4`; la varianza estadística es alta.
- Dataset pequeño y sesgado: 4.000 artículos de una única fuente (`bangla-fake-news-final`), lo que puede limitar la generalización a otros dominios, medios o estilos periodísticos.
- Riesgo de alucinación: al ser un modelo generativo, puede producir respuestas distintas de `Real News`/`Fake News` si el prompt se desvía de la plantilla entrenada.
- Licencia no disponible: no se especifican términos de uso comercial; debe contactarse con el autor antes de cualquier uso en producción.
- Uso previsto académico: el propio autor indica que las predicciones no deben usarse para moderación automática de contenido sin verificación humana.
- Idiomas: solo bengalí e inglés; no se documenta soporte para otras lenguas.
- Sin datos de sesgo: la model card no incluye un análisis de sesgos por género, región o sesgo político.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sristi101/qwen2.5-3b-bangla-fake-news-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset: `saidurahrarsristi/bangla-fake-news-final` (referenciado en la model card; no se proporciona URL directa)
- Repositorio de `peft`: no disponible en la información proporcionada
- Repositorio de `trl`: no disponible en la información proporcionada
