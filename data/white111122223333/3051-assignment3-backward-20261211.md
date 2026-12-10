# white111122223333/3051-assignment3-backward-20261211

## Resumen

El modelo `3051-assignment3-backward-20261211` es un adaptador LoRA entrenado sobre `meta-llama/Llama-2-7b-chat-hf` que invierte la tarea habitual de instruccion: dado un par respuesta-respuesta, predice la instruccion que lo habria generado. Lo publica el usuario `white111122223333` en Hugging Face como parte de un trabajo academico (el identificador sugiere "assignment3"), y su interes es metodologico: demuestra como un modelo de chat puede reorientarse mediante PEFT hacia una tarea de "backtranslation" de instrucciones sin tocar los pesos base.

Tecnicamente es un adaptador de bajo rango (rank 16, alpha 32) aplicado a las proyecciones q/k/v/o de Llama-2-7b-chat, entrenado sobre el split de entrenamiento de `timdettmers/openassistant-guanaco` con 9.731 pares exactos tras deduplicacion. El repositorio pesa 0,1 GB y contiene unicamente los pesos del adaptador en safetensors, no los pesos completos del modelo base.

Su relevancia es limitada fuera del contexto academico: no hay benchmarks publicados, cero descargas y el propio autor advierte que la evaluacion es descriptiva y no exhaustiva. Aun asi, resulta un ejemplo util de como construir un modelo inverso (respuesta a instruccion) para tareas de sintesis de datos, aumentacion de datasets o analisis de conversaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-2) con adaptador LoRA |
| Parametros totales | 6.740 millones (modelo base Llama-2-7b-chat); el adaptador LoRA no disponible con precision |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (heredada de Llama-2); entrenamiento limitado a 1.024 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en BF16/safetensors; el base admite las cuantizaciones habituales de Llama-2) |
| Idiomas soportados | no disponible (heredados de Llama-2, predominantemente ingles) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-2-7b-chat, un transformer decoder-only con atencion causal, 32 capas y 4.096 tokens de contexto. La innovacion no esta en la arquitectura sino en la tarea: se entrena al modelo para predecir la instruccion a partir de la respuesta, invirtiendo el flujo habitual instruccion-respuesta. El adaptador LoRA (rank 16, alpha 32, dropout 0,05) se inserta en las proyecciones q, k, v y o, con los pesos base congelados en BF16.

El entrenamiento usa el split de entrenamiento de Guanaco (OpenAssistant), tomando el primer turno Human/Assistant de cada registro y deduplicando pares exactos: 9.731 pares utiles, 113 descartados por longitud. Las respuestas se truncan a 700 tokens y las instrucciones a 256, con un maximo total de 1.024. Solo los tokens de instruccion y EOS contribuyen a la perdida, un epoch, learning rate 2e-4, AdamW, batch efectivo 8 y semilla 42. Los pesos base se obtuvieron del espejo aprobado por el instructor `shakechen/Llama-2-7b-chat-hf` y se verificaron por SHA-256.

## Capacidades

- Generacion de instrucciones a partir de respuestas (tarea inversa de instruction following).
- Generacion de texto autoregresiva heredada de Llama-2-7b-chat.
- Razonamiento basico y comprension de conversaciones multi-turno (limitada por el entrenamiento a un solo turno).
- Capacidad multilingue heredada del base, aunque el entrenamiento se hizo sobre Guanaco, mayoritariamente en ingles.
- No soporta tool calling ni function calling de forma nativa.
- No dispone de modo de razonamiento explicito (thinking mode).
- No soporta vision ni audio.

## Casos de uso

- Sintesis de datos de instrucciones: dado un corpus de respuestas de alta calidad, generar instrucciones plausibles para construir pares instruccion-respuesta y ampliar datasets de fine-tuning.
- Analisis de conversaciones: inferir que pregunta pudo originar una respuesta concreta en un historial de atencion al cliente, para auditar o etiquetar tickets.
- Aumentacion de datasets de instruction tuning: a partir de respuestas existentes, producir variantes de instruccion que enriquezcan el conjunto de entrenamiento.
- Investigacion en backtranslation: estudiar la simetria entre tareas directas e inversas y evaluar hasta que punto un modelo de chat puede reorientarse con PEFT.
- Generacion de preguntas para evaluacion: crear preguntas candidatas a partir de respuestas de referencia en un benchmark, para testear modelos de QA.
- Docencia y experimentacion con LoRA: ejemplo reproducible de entrenamiento de un adaptador con hiperparametros documentados (rank, alpha, dropout, learning rate) para practicas de PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la evaluacion usa un subconjunto disjunto del split de test original y que los ejemplos son descriptivos, no una evaluacion exhaustiva de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia del base en BF16: aproximadamente 13-14 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM en cuantizacion 8 bits: unos 7-8 GB; en 4 bits (GGUF o bitsandbytes): unos 4-5 GB.
- GPU recomendadas: A100 40 GB o H100 para despliegue en BF16 con contexto completo; RTX 4090 (24 GB) suficiente para BF16 en contexto moderado; RTX 3090/4080 (16-24 GB) para 8 bits.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superior usando cuantizacion 4 u 8 bits.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`), vLLM (fusionando el adaptador con el base), llama.cpp/Ollama (tras convertir y fusionar el adaptador), TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (backward LoRA) | 7B (base) + LoRA | 4.096 | Respuesta a instruccion | llama2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4.096 | Chat general | llama2 | Ampliamente disponible |
| Adaptadores LoRA de Guanaco (p. ej. timdettmers/guanaco-7b) | 7B (base) + LoRA | 4.096 | Instruction following | llama2 | Hugging Face |
| Mistral-7B-Instruct-v0.2 | 7B | 32.768 | Chat e instrucciones | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para este adaptador concreto.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar `meta-llama/Llama-2-7b-chat-hf` por separado y aplicar el adaptador con PEFT.
- Entrenado sobre un unico turno por registro; el rendimiento en conversaciones multi-turno no esta validado.
- Solo se entreno con 9.731 pares, un volumen reducido que limita la generalizacion.
- Sesgos heredados de Llama-2 y de Guanaco, incluyendo sesgos de genero, idioma y dominio.
- Riesgo de alucinacion en las instrucciones generadas: puede producir preguntas plausibles pero no fieles a la respuesta original.
- Idiomas no declarados; el entrenamiento en ingles puede degradar el rendimiento en castellano.
- Licencia Llama 2: restricciones de uso comercial y obligacion de cumplir la politica de uso aceptable de Meta.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- El autor advierte que la evaluacion es descriptiva y no exhaustiva; no debe usarse como garantia de calidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/white111122223333/3051-assignment3-backward-20261211
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Dataset de entrenamiento: https://huggingface.co/datasets/timdettmers/openassistant-guanaco
- Espejo de pesos base usado: https://huggingface.co/shakechen/Llama-2-7b-chat-hf
- Libreria PEFT: https://github.com/huggingface/peft
