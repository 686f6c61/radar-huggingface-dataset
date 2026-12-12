# ninenfn/llm-course-hw3-tinyllama-qlora

## Resumen

`ninenfn/llm-course-hw3-tinyllama-qlora` es un ajuste fino mediante QLoRA del modelo base TinyLlama-1.1B-Chat-v1.0, publicado por el usuario ninenfn como entrega de la tarea 3 del curso "Large Language Models". El objetivo declarado no es un modelo generalista, sino un clasificador de sentimiento sobre tuits, entrenado sobre el dataset `cardiffnlp/tweet_eval`. Se trata, por tanto, de un artefacto academico y experimental, no de un modelo pensado para produccion.

La relevancia de esta ficha es limitada y conviene ser explicitos: el modelo tiene 0 descargas y 0 likes, su model card esta redactada en ruso, no declara licencia ni idiomas soportados, y el autor reporta un F1 de 0,51 en test, un resultado modesto para una tarea de tres clases. Su interes es principalmente didactico: documenta un flujo completo de cuantizacion 4-bit nf4, adaptadores LoRA sobre proyecciones de atencion y MLP, y evaluacion sobre un benchmark publico de sentimiento.

El repositorio ocupa 0,1 GB, lo que sugiere que contiene unicamente los pesos de los adaptadores LoRA (y posiblemente el tokenizer), no los pesos completos del modelo base de 1,1B parametros. La arquitectura subyacente es la de TinyLlama: un transformer decoder-only de tipo Llama con 1,1B parametros y contexto de 2048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama), ajuste fino con QLoRA (adaptadores LoRA) |
| Parametros totales | 1,1B (modelo base TinyLlama-1.1B-Chat-v1.0); numero de parametros del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (heredada de TinyLlama-1.1B-Chat-v1.0) |
| Tipos de cuantizacion | Entrenamiento en 4-bit nf4 con `bnb_4bit_compute_dtype=torch.bfloat16`; pesos publicados en safetensors (precision del adaptador no especificada) |
| Idiomas soportados | no disponible (los ejemplos de la model card son en ingles; la model card esta en ruso) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de TinyLlama-1.1B-Chat-v1.0, un transformer decoder-only con atencion causal, RoPE y normalizacion RMSNorm, de 1,1B parametros y ventana de contexto de 2048 tokens. Sobre esa base se aplica QLoRA: el modelo se carga cuantizado en 4 bits con el esquema nf4 de bitsandbytes y los calculos se realizan en bfloat16, mientras que solo se entrenan los adaptadores de bajo rango, manteniendo congelados los pesos base.

Los hiperparametros declarados son `lora_r=16`, `lora_alpha=32`, `lora_dropout=0`, con modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se realizo durante 1 epoca sobre 3000 ejemplos equilibrados del split de train de `cardiffnlp/tweet_eval`, con `batch_size=8`, `learning_rate=5e-5`, optimizador AdamW con `weight_decay=0.01`, y se justifica la restriccion del dataset por los limites de una GPU T4. No se menciona RLHF, DPO ni ninguna innovacion arquitectonica adicional; el modelo se formula como clasificador generativo que emite una etiqueta (`positive`, `neutral`, etc.) como texto.

## Capacidades

- Clasificacion de sentimiento de tuits en tres clases (positivo, neutral, negativo), formulada como generacion de la etiqueta en texto.
- Generacion de texto y conversacion basicas, heredadas del modelo base TinyLlama-1.1B-Chat-v1.0.
- Razonamiento limitado: al tratarse de un modelo de 1,1B parametros, su capacidad de razonamiento multi-paso es reducida.
- Soporte de tool calling / function calling: no disponible de forma nativa.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no declaradas; los ejemplos de la model card son en ingles y el entrenamiento se realizo sobre un dataset en ingles.
- Capacidades especiales: ninguna declarada (sin vision, audio ni modo de razonamiento explicito).

## Casos de uso

- Clasificacion de sentimiento en redes sociales a pequena escala: el modelo puede etiquetar tuits en ingles como positivo, neutral o negativo, aunque con un F1 de 0,51 el resultado es orientativo y requiere validacion humana.
- Prototipado academico de pipelines QLoRA: sirve como referencia reproducible para montar un flujo de cuantizacion 4-bit, adaptadores LoRA y evaluacion con F1 sobre `tweet_eval`.
- Analisis de opinion en volumenes pequenos de texto corto: util para explorar tendencias en un corpus de tuits de un dominio concreto, siempre con supervision posterior.
- Filtrado previo de contenido en herramientas de monitorizacion social: puede actuar como primera pasada para separar mensajes potencialmente negativos antes de una revision manual.
- Docencia y ejercicios de ajuste fino eficiente: el repositorio documenta hiperparametros y resultados, lo que lo hace util como ejemplo en cursos de LLM.
- Base para experimentos de destilacion o comparacion de tecnicas PEFT: al ser un adaptador pequeno sobre un modelo publico, es facil de reentrenar con otros rangos, datasets o esquemas de cuantizacion.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| `cardiffnlp/tweet_eval` (sentimiento) | F1 | 0,51 | Split de test; 1 epoca, 3000 ejemplos de train, QLoRA 4-bit |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se dispone de comparaciones con otros modelos dentro de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 0,7-0,9 GB; en bfloat16 completo, alrededor de 2,2 GB. Sumando el adaptador, el consumo es marginal.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en 4 bits; una T4 (16 GB) fue suficiente para el entrenamiento descrito.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con bitsandbytes (4-bit), llama.cpp u Ollama si se fusionan los adaptadores y se convierten a GGUF, y vLLM o TGI para servir el modelo fusionado.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo, la latencia por token deberia ser baja en GPU moderna, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ninenfn/llm-course-hw3-tinyllama-qlora` | 1,1B (base) + adaptador | 2048 | Clasificacion de sentimiento | no disponible | Hugging Face (0 descargas) |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 | 1,1B | 2048 | Chat general | Apache 2.0 (segun el modelo base) | Hugging Face |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` | ~125M | 512 | Clasificacion de sentimiento | no disponible en esta ficha | Hugging Face |
| Modelos de sentimiento especializados tipo RoBERTa-base | ~125M | 512 | Clasificacion de sentimiento | variable | Hugging Face |

La comparacion debe tomarse con cautela: el modelo aqui descrito no declara licencia y su rendimiento (F1 0,51) es inferior al de clasificadores dedicados de menor tamano, que suelen superar holgadamente ese umbral en `tweet_eval`. La ventaja del enfoque QLoRA es la flexibilidad para reentrenar sobre dominios concretos con recursos minimos.

## Limitaciones y advertencias

- Rendimiento modesto: F1 de 0,51 en test, entrenado solo con 1 epoca y 3000 ejemplos, lo que limita su uso en produccion sin validacion adicional.
- Sesgos conocidos: no documentados; al entrenarse sobre `tweet_eval`, hereda los sesgos de ese corpus (ingles, dominio Twitter, posible desbalance de temas).
- Riesgo de alucinacion: relevante, ya que el modelo genera texto libre y puede emitir etiquetas no validas o justificaciones inventadas si se le pide razonamiento.
- Limitaciones de contexto e idioma: contexto de 2048 tokens y entrenamiento exclusivamente en ingles; no se declaran capacidades multilingues.
- Restricciones de licencia: la licencia no esta declarada, lo que impide asumir uso comercial; ademas, el modelo base TinyLlama se distribuye bajo Apache 2.0, pero el adaptador no especifica terminos.
- Caveat de produccion: el repositorio parece contener solo los adaptadores LoRA (0,1 GB), por lo que es necesario descargar el modelo base por separado y aplicar el adaptador.
- Model card en ruso y sin documentacion de evaluacion detallada: dificulta la reproducibilidad y la auditoria del resultado.

## Enlaces

- Hugging Face: https://huggingface.co/ninenfn/llm-course-hw3-tinyllama-qlora
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Dataset de entrenamiento: https://huggingface.co/datasets/cardiffnlp/tweet_eval
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
