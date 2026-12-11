# Saumur222/dsaa3051-a3-forward

## Resumen

`Saumur222/dsaa3051-a3-forward` es un adaptador LoRA de tipo educativo construido sobre `meta-llama/Llama-2-7b-chat-hf`, desarrollado por el usuario Saumur222 en el contexto de la asignatura DSAA 3051 (Assignment 3). No se trata de un modelo base nuevo ni de un modelo entrenado desde cero, sino de un ajuste fino de bajo rango sobre las proyecciones de atención de Llama 2 7B Chat, con el objetivo declarado de "responder a instrucciones del usuario" mediante un pipeline de *instruction backtranslation*.

El interés del artefacto es metodológico antes que de rendimiento: el autor documenta un flujo de generación de instrucciones a partir de respuestas existentes (dataset LIMA) usando un adaptador "backward" previo, y entrena este adaptador "forward" sobre 102 pares respuesta/instrucción generada calificados con al menos 4/5. El resultado es un experimento reproducible de tamaño reducido (repo de 0,1 GB) más que un asistente listo para producción.

Por su naturaleza (adaptador LoRA de rango 16 sobre un modelo de 7B con contexto de 4K), su relevancia práctica es limitada: sirve como ejemplo didáctico de PEFT, de evaluación con jueces automáticos y de gestión de licencias derivadas de Llama 2. Cualquier uso real requeriría el modelo base autorizado y una validación adicional que el propio autor no reclama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) con adaptador LoRA sobre proyecciones q/k/v/o |
| Parametros totales | 7B en el modelo base; el adaptador LoRA no reporta recuento propio (r=16, alpha=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en Llama 2; longitud máxima de entrenamiento del adaptador: 768 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se entrenó en BF16 sin cuantización; el base admite las cuantizaciones habituales de Llama 2) |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere pesos base en formato Hugging Face/ModelScope |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 2 7B Chat, un transformer decoder-only con 32 capas, atención multi-cabeza con RoPE y ventana de contexto de 4.096 tokens. El ajuste es un LoRA "ordinario" (no cuantizado) con rango 16, alpha 32 y dropout 0,05, inyectado únicamente en las proyecciones de atención q, k, v y o. El entrenamiento se realizó en una NVIDIA A40 en BF16, con learning rate 1e-4, longitud máxima de secuencia de 768 y 102 pasos de optimizador completados (102 filas de datos). La pérdida final reportada es 1,840281.

El pipeline de datos es el elemento diferenciador: se parte de `timdettmers/openassistant-guanaco` como fuente "backward" y de `GAIR/lima` como fuente "forward", generando instrucciones sintéticas mediante un adaptador backward previo y filtrando por una calificación mínima de 4/5 sobre 150 entradas evaluadas por un juez automático (dos de ellas truncadas por contexto). No se reporta RLHF, DPO ni ninguna innovación arquitectónica; el valor está en la trazabilidad del proceso (ficheros `training.json` y `prepare.json` con métricas y revisiones de datasets).

## Capacidades

- Generación de texto conversacional en formato de instrucciones Llama 2 (`<s>[INST] ... [/INST]`).
- Respuesta a instrucciones sencillas y de dominio general, heredadas del modelo base.
- Razonamiento básico y explicaciones divulgativas (el ejemplo de la model card es "Explain why the sky appears blue").
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no declaradas; dependen del modelo base.
- No dispone de modo thinking, visión ni audio.
- No se reclama ninguna mejora cuantitativa sobre el modelo base.

## Casos de uso

- Docencia y prácticas de PEFT: sirve como ejemplo completo y reproducible de entrenamiento de un adaptador LoRA sobre Llama 2, con hiperparámetros, métricas y scripts de carga documentados.
- Estudio de *instruction backtranslation*: permite reproducir el flujo de generación de instrucciones a partir de respuestas y evaluar el filtrado por juez automático.
- Experimentos de evaluación con LLM-as-a-judge: el autor documenta el esquema de puntuación (Tabla 19 más ejemplos few-shot y elección restringida de dígito), útil como caso práctico de evaluación automática.
- Comparación de adaptadores forward/backward: al existir un adaptador backward en el mismo proyecto, se puede analizar el efecto del par simétrico sobre el mismo base.
- Prototipado de asistentes conversacionales de bajo coste: al ser un LoRA de pequeño tamaño (0,1 GB), se puede cargar junto al base en entornos con VRAM limitada para pruebas rápidas.
- Auditoría de licencias derivadas: caso de estudio de cómo un adaptador sobre Llama 2 hereda la Llama 2 Community License y cómo se combinan datos con licencias CC BY-NC-SA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ninguna mejora cuantitativa sobre el modelo base y solo reporta la pérdida final de entrenamiento (1,840281) y el número de pasos (102).

## Requisitos de hardware

- VRAM estimada para inferencia del base en BF16: aproximadamente 14-15 GB; en 8-bit unos 8 GB; en 4-bit unos 5-6 GB. El adaptador añade un overhead mínimo (decenas de MB).
- GPU recomendadas: NVIDIA A40 (la usada en entrenamiento), A100, H100 para BF16; RTX 4090 (24 GB) para BF16 con holgura; RTX 3090/4080 para 8-bit.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 en BF16 o 8-bit; en GPUs de 8-12 GB solo con cuantización 4-bit.
- Opciones de despliegue: transformers + peft (flujo documentado), vLLM y TGI con soporte de adaptadores LoRA, llama.cpp/Ollama fusionando el adaptador con el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dsaa3051-a3-forward (este) | 7B base + LoRA r=16 | 4.096 | Adaptador PEFT | llama2 | Hugging Face, requiere base autorizado |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4.096 | Modelo completo | llama2 | Hugging Face (acceso restringido) |
| Adaptadores LoRA educativos sobre Llama 2 (genéricos) | 7B base + LoRA | 4.096 | Adaptador PEFT | llama2 | Hugging Face |
| Mistral-7B-Instruct-v0.2 | 7B | 32.768 | Modelo completo | Apache 2.0 | Hugging Face |

La comparación de rendimiento con alternativas no está disponible porque el autor no publica benchmarks. Frente a Mistral-7B-Instruct, este adaptador ofrece menor contexto (4K frente a 32K) y una licencia más restrictiva, pero un tamaño de artefacto mucho menor y una trazabilidad didáctica mayor.

## Limitaciones y advertencias

- Es un experimento educativo, no un asistente validado para producción; el autor lo declara explícitamente.
- Puede generar afirmaciones incorrectas, rechazos, repeticiones y truncamientos.
- No se reclama mejora cuantitativa sobre el modelo base; el entrenamiento se limita a 102 filas y 102 pasos.
- Dos de las 150 entradas del juez quedaron truncadas por contexto, lo que sesga parcialmente la evaluación.
- No se declaran idiomas soportados; el comportamiento multilingüe depende del base y no está evaluado.
- Licencia llama2: el uso comercial está sujeto a la Llama 2 Community License y a la política de uso aceptable de Meta; además, el base se obtuvo de un espejo en ModelScope, lo que conviene verificar con la licencia original.
- Los datos LIMA siguen CC BY-NC-SA salvo que sus fuentes originales impongan términos más estrictos, lo que puede limitar usos comerciales derivados.
- El adaptador no incluye los pesos base; sin una copia autorizada de Llama 2 7B Chat no es utilizable.
- No hay soporte documentado de tool calling, agentes ni modos de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/Saumur222/dsaa3051-a3-forward
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Espejo del base usado: https://modelscope.cn/models/modelscope/Llama-2-7b-chat-ms
- Dataset backward: https://huggingface.co/datasets/timdettmers/openassistant-guanaco
- Dataset forward: https://huggingface.co/datasets/GAIR/lima
- Licencia Llama 2: https://ai.meta.com/llama/license/
