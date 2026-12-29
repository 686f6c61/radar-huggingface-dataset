# rabbit4/ismek-llm-uygulamalari-dersi

## Resumen

`rabbit4/ismek-llm-uygulamalari-dersi` es un adaptador LoRA publicado en Hugging Face que adapta el modelo base turco `ytu-ce-cosmos/turkish-gpt2` para generar respuestas a preguntas sobre el contenido de un curso introductorio de aplicaciones de modelos de lenguaje impartido en el programa İSMEK (municipalidad de Estambul). El repositorio no contiene pesos completos de un modelo, sino únicamente los pesos del adaptador LoRA en formato safetensors, por lo que su uso requiere cargar primero el GPT-2 turco y montar el adaptador con la librería PEFT.

El proyecto es eminentemente didáctico: el adaptador se entrenó durante 10 pasos sobre un conjunto de 14 pares pregunta-respuesta en un entorno Google Colab con CPU, con rango LoRA 8, alpha 16, dropout 0.05 y longitud máxima de 128 tokens. El resultado es un artefacto experimental pensado para ilustrar el flujo completo de fine-tuning eficiente en parámetros, publicación en el Hub y comparación entre modelo base y modelo ajustado, más que un asistente conversacional utilizable en producción.

Su relevancia actual radica en que sirve como ejemplo reproducible de cómo adaptar un modelo de lenguaje pequeño y especializado en turco con recursos mínimos (CPU y un único repositorio de 0,3 GB), y como muestra del ecosistema de adaptadores PEFT que permite distribuir ajustes ligeros sin duplicar pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) sobre el modelo base `ytu-ce-cosmos/turkish-gpt2`, con adaptador LoRA |
| Parametros totales | No disponible (el repositorio contiene solo el adaptador; el tamaño del modelo base no se indica en la información) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 128 tokens de longitud máxima durante el entrenamiento (ventana del modelo base no indicada) |
| Tipos de cuantizacion | No disponible (el repositorio publica el adaptador en precisión de entrenamiento; la model card menciona cálculos teóricos de tamaños FP32, FP16 e INT8 para el modelo base) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `ytu-ce-cosmos/turkish-gpt2`, un modelo GPT-2 preentrenado en turco con arquitectura transformer de decodificación y tarea `CAUSAL_LM`. La adaptación utiliza LoRA (Low-Rank Adaptation) con rango `r=8`, `alpha=16`, `dropout=0.05`, `bias=none` y las capas objetivo declaradas como `all-linear` (la model card también menciona una comparación frente a `c_attn`). El repositorio guarda únicamente los pesos del adaptador en safetensors, gestionados con PEFT y Transformers.

El entrenamiento se realizó en Google Colab con CPU, 10 pasos, tamaño de lote 4, tasa de aprendizaje 0.001 y secuencia de 128 tokens, sobre un conjunto de 14 pares pregunta-respuesta centrados en conceptos del curso: modelos de lenguaje, tokenizer y tokens, fine-tuning, Hugging Face Hub, Google Colab y requisitos de la formación. El formato de entrenamiento sigue una plantilla de pregunta y respuesta que el autor documenta en la model card para la fase de inferencia. No se especifican número de tokens totales procesados, composición del dataset más allá de los 14 ejemplos ni técnicas de RLHF/DPO.

## Capacidades

- Generación de texto en turco en formato pregunta-respuesta sobre los temas del curso.
- Especialización ligera sobre el contenido del curso de LLM de İSMEK (conceptos de tokenización, fine-tuning, Hugging Face, Colab).
- Inferencia con la plantilla `### Selin:\n{pregunta}\n\n###Cevap:\n` documentada por el autor.
- Soporte de `pipeline_tag: text-generation` y carga mediante `PeftModel.from_pretrained`.
- Comparación del adaptador frente al modelo base para evaluar los cambios aportados por el LoRA.
- Sin capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso (no han sido entrenadas ni documentadas).
- Multilingüismo limitado al inglés residual del modelo base: el propio adaptador se entrenó solo con datos en turco.

## Casos de uso

- Demostración docente de fine-tuning con LoRA: el adaptador permite a estudiantes de un curso introductorio mostrar el flujo completo `transformers` + `peft`, cargar el adaptador y comparar salidas frente al modelo base sin necesidad de GPUs. Es el caso de uso principal y directamente documentado.
- Simulación de un asistente de FAQ del curso: integrar el modelo en un cuaderno o bot demo que responda preguntas como "¿Qué es la tokenización?" sobre los temas tratados en la formación, aceptando que solo responde con fiabilidad al dominio del dataset de 14 ejemplos.
- Pruebas de formatos de preguntas-respuesta en turco: usar el repositorio como ejemplo reproducible para experimentar con plantillas de prompt como `### Selin:` y validar cómo un fine-tuning mínimo cambia el estilo de respuesta del modelo base.
- Experimento de evaluación de overfitting: con 14 ejemplos y 10 pasos, el adaptador sirve para observar cómo un modelo sobreajusta rápidamente a un conjunto muy pequeño y cómo cambia la distribución de salida respecto al base.
- Prototipado de low-rank adapters para otras tareas turcas: usar los hiperparámetros (`r=8`, `alpha=16`, `dropout=0.05`, `lora_target_modules: all-linear`) como plantilla para entrenar adaptadores similares sobre `ytu-ce-cosmos/turkish-gpt2` en un conjunto de datos propio.
- Reproducibilidad educativa: replicar el cuaderno en Colab en entorno CPU para entender y comparar tamaños teóricos de los parámetros en FP32, FP16 e INT8 antes de pasar a modelos más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del autor no reporta MMLU, HumanEval, GSM8K ni evaluaciones cuantitativas del adaptador frente al modelo base; únicamente describe cualitativamente la comparación entre base y ajustado.

## Requisitos de hardware

- El repositorio ocupa 0,3 GB y contiene solo el adaptador LoRA, no el modelo base; el requisito real de memoria viene determinado por `ytu-ce-cosmos/turkish-gpt2`, que no se detalla en la información de la model card.
- El adaptador se entrenó en Google Colab con CPU, por lo que es viable en un portátil convencional.
- La inferencia en CPU es funcional: el código de ejemplo detecta `cuda` si está disponible y, en su defecto, usa CPU.
- No se recomienda asumir que requiere GPU para uso experimental; para producción con throughput habría que medir el modelo base, dato no disponible.
- Opciones de despliegue: Hugging Face `transformers` + `peft` (única combinación documentada explícitamente). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto max. | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rabbit4/ismek-llm-uygulamalari-dersi` (adaptador LoRA sobre `ytu-ce-cosmos/turkish-gpt2`) | No disponible (solo adaptador; base no indicado) | 128 (entrenamiento) | No disponible (sin benchmarks) | No disponible | Hugging Face, 212 descargas, 1 like |
| `ytu-ce-cosmos/turkish-gpt2` (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| `HuggingFaceTB/SmolLM2-135M-Instruct` | 135 M | No disponible | No disponible | No disponible | Hugging Face |

La comparativa es cualitativa: los tres modelos comparten propósito educativo o lingüístico en turco (incluyendo SmolLM2 como referencia de chat template usada en el curso), pero no se dispone de números de benchmarks para triangular la comparación.

## Limitaciones y advertencias

- El repositorio contiene solo un adaptador LoRA: no es un modelo autónomo y requiere descargar y cargar `ytu-ce-cosmos/turkish-gpt2` antes de su uso.
- Entrenado con 14 pares pregunta-respuesta y 10 pasos: el modelo solo puede responder a la distribución exacta del curso y esperar coherencia fuera de ella es irreal.
- La model card lo declara explícitamente como material didáctico y no como asistente conversacional de propósito general.
- El autor advierte de que el modelo puede no dar respuestas correctas o consistentes y que las salidas no deben usarse sin verificación.
- El formato de prompt es estricto (`### Selin:` / `###Cevap:`): con plantillas distintas el comportamiento degrada rápidamente.
- Licencia no disponible: el uso comercial debe considerarse bloqueado hasta que el autor publique una licencia explícita, y la licencia del modelo base `ytu-ce-cosmos/turkish-gpt2` debería revisarse por separado.
- No hay datos de evaluación ni de sesgo: el adaptador hereda los sesgos del corpus turco de pretraining del modelo base.
- El idioma efectivo de respuesta es el turco; no se ha entrenado para otros idiomas.
- El tamaño del modelo base y su ventana real no se detallan en la información, por lo que el contexto máximo real de inferencia debe consultarse en la model card de `ytu-ce-cosmos/turkish-gpt2`.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/rabbit4/ismek-llm-uygulamalari-dersi
- Modelo base `ytu-ce-cosmos/turkish-gpt2`: https://huggingface.co/ytu-ce-cosmos/turkish-gpt2
- Repositorio conjunto del curso de İSMEK: https://huggingface.co/MuhammetOzturk/Ismek_LLM_Uygulamari_Dersi
- `SmolLM2-135M-Instruct` (usado en el curso para ejemplos de chat template): https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Documentación de Hugging Face Transformers: https://huggingface.co/docs/transformers
- Documentación de Hugging Face PEFT: https://huggingface.co/docs/peft
