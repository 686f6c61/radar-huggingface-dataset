# SuyashSingh23/llama-2-7b-qlora-instruct-v1

## Resumen

`SuyashSingh23/llama-2-7b-qlora-instruct-v1` es un adaptador LoRA entrenado con QLoRA sobre el modelo base `NousResearch/Llama-2-7b-chat-hf`. Lo desarrolla Suyash Singh como un experimento de ajuste fino eficiente en parametros, orientado a mejorar el seguimiento de instrucciones y el tono conversacional del modelo base. No se trata de un modelo completo, sino de un adaptador de aproximadamente 320 MB que debe cargarse junto al modelo base cuantizado en 4 bits.

La relevancia de esta ficha es acotada: se trata de un fine-tune de escala reducida (1.000 muestras, 500 pasos, 2 epocas) realizado en una unica GPU Tesla T4 de 16 GB en Google Colab durante unos 73 minutos. Sirve como ejemplo reproducible de un pipeline QLoRA completo (cuantizacion NF4 con bitsandbytes, PEFT, TRL) y como punto de partida para prototipos de instrucciones, pero no debe confundirse con un modelo de produccion ni con un fine-tune de dominio.

El modelo hereda la arquitectura, el contexto y las capacidades del Llama 2 7B chat original; el adaptador solo modifica el estilo de respuesta y la adherencia al formato de chat. La licencia es la Llama 2 Community License, con las restricciones que esta impone para uso comercial a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), adaptador LoRA sobre modelo base |
| Parametros totales | 7B en el modelo base; adaptador LoRA de ~320 MB (r=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en el modelo base (no modificado por el adaptador); entrenamiento con max_seq_length de 512 |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (bitsandbytes); el adaptador se entrena y publica en safetensors |
| Idiomas soportados | Ingles (segun la model card); el modelo base tiene cobertura multilingue limitada |
| Licencia | Llama 2 Community License (`license: llama2`) |
| Formato de pesos | safetensors (adaptador PEFT); el base se carga en 4-bit en tiempo de inferencia |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only Llama 2 de 7.000 millones de parametros. El entrenamiento usa QLoRA: el modelo base se cuantiza a 4-bit NormalFloat (NF4) con doble cuantizacion y se congelan sus pesos, mientras se entrenan adaptadores de bajo rango en todas las proyecciones lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Los hiperparametros son r=32, alpha=16, dropout 0,05, optimizador `paged_adamw_32bit`, scheduler coseno, precision mixta FP16, batch de 4 por dispositivo sin acumulacion de gradientes y longitud maxima de secuencia de 512 tokens.

El dataset es `mlabonne/guanaco-llama2-1k`, un subconjunto de 1.000 muestras del dataset OpenAssistant Guanaco formateado con la plantilla de chat de Llama 2. Se realizaron 2 epocas (500 pasos en total) en una Tesla T4 de 15,64 GB en Google Colab, con un tiempo de entrenamiento de aproximadamente 73 minutos. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa; la innovacion tecnica se limita a la aplicacion estandar de QLoRA descrita en el paper de Dettmers et al. (2023).

## Capacidades

- Generacion de texto causal en ingles con formato de chat Llama 2 (`<s>[INST] ... [/INST] ... </s>`).
- Seguimiento de instrucciones y respuesta a preguntas de conocimiento general, heredado del base chat.
- Conversacion multi-turno dentro de la ventana de contexto del modelo base.
- Resumen y explicaciones educativas, segun los usos previstos declarados por el autor.
- No se documenta soporte nativo de tool calling ni function calling.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documenta soporte de vision, audio ni multimodalidad.
- Capacidades multilingues no garantizadas: la model card declara solo ingles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: el adaptador permite montar un chatbot de instrucciones en una T4 o GPU consumer con 4-bit, usando el formato de prompt documentado, sin necesidad de reentrenar el base.
- Evaluacion de pipelines QLoRA: sirve como referencia reproducible para validar un flujo PEFT + bitsandbytes + TRL antes de escalar a datasets mayores o dominios propios.
- Backend de RAG para demos: combinado con un recuperador, puede responder preguntas sobre documentos en ingles aprovechando el contexto del base; utilidad limitada a prototipos por el tamano del fine-tune.
- Generacion de explicaciones educativas y resumenes: el ajuste sobre Guanaco mejora el tono conversacional, adecuado para material divulgativo en ingles.
- Base para fine-tunes de dominio: al ser un adaptador LoRA, se puede componer o continuar entrenando con datos especificos sin tocar los pesos del base.
- Experimentacion docente: caso de estudio de bajo coste (una sola GPU, 73 minutos) para ensenar cuantizacion, LoRA y evaluacion de LLMs.
- Pruebas de integracion en pipelines de inferencia (Transformers + PEFT): util para verificar carga de adaptadores, plantillas de chat y cuantizacion antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia con 4-bit NF4: aproximadamente 4-5 GB para los pesos del base cuantizado, mas overhead de activaciones y cache KV; en la practica, 6-8 GB suele ser suficiente para secuencias moderadas.
- GPU recomendadas: NVIDIA Tesla T4 (16 GB), RTX 3060 12 GB, RTX 4070/4080, RTX 4090, A100 y H100. El entrenamiento documentado se hizo en una T4.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas usando 4-bit; con 16 GB hay margen para lotes mayores.
- Opciones de despliegue: Transformers + PEFT + bitsandbytes (flujo documentado); tambien es posible fusionar el adaptador en el base y exportar a GGUF para llama.cpp u Ollama, o servir con vLLM/TGI tras la fusion, aunque estos ultimos no estan documentados por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SuyashSingh23/llama-2-7b-qlora-instruct-v1 | 7B (adaptador LoRA) | 4.096 (base) | Llama 2 | Hugging Face, 78 descargas | Fine-tune de 1.000 muestras; sin benchmarks |
| NousResearch/Llama-2-7b-chat-hf | 7B | 4.096 | Llama 2 | Hugging Face | Modelo base; sin adaptador |
| mlabonne/guanaco-llama2-1k (dataset) | No aplica | No aplica | Segun dataset | Hugging Face | Corpus de entrenamiento, no modelo |
| Mistral-7B-Instruct-v0.1 | 7B | 8.192 | Apache 2.0 | Hugging Face | Alternativa de tamano similar con contexto mayor y licencia permisiva; sin datos comparativos de rendimiento en esta ficha |

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo LLM autorregresivo, puede generar afirmaciones plausibles pero falsas; el autor lo advierte explicitamente.
- Escala del fine-tune: solo 1.000 muestras y 500 pasos; mejora formato y tono, pero no aporta conocimiento de dominio nuevo.
- Sesgos heredados: reproduce los sesgos y limitaciones del Llama 2 base y del dataset Guanaco.
- Idioma: declarado solo en ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto de entrenamiento limitado a 512 tokens, inferior a la ventana de 4.096 del base; puede degradar el comportamiento en prompts largos.
- Licencia Llama 2: uso comercial permitido con condiciones (umbral de 700 millones de usuarios mensuales, atribucion, restricciones de uso aceptable); revisar antes de desplegar.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al base; no recomendable para produccion sin evaluacion propia.
- Repositorio de bajo uso (78 descargas, 1 like): sin senales de validacion por la comunidad ni mantenimiento continuo.
- El enlace al notebook de entrenamiento aparece como placeholder (`PASTE_LINK_HERE`) en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SuyashSingh23/llama-2-7b-qlora-instruct-v1
- Modelo base: https://huggingface.co/NousResearch/Llama-2-7b-chat-hf
- Dataset de entrenamiento: https://huggingface.co/datasets/mlabonne/guanaco-llama2-1k
- Paper QLoRA: https://arxiv.org/abs/2305.14314
- Paper Llama 2: https://arxiv.org/abs/2307.09288
- Perfil del autor: https://huggingface.co/SuyashSingh23
- Notebook de entrenamiento: no disponible (placeholder en la model card)
