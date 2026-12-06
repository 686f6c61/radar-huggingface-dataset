# Zesearch/Zevo-Medicine-L1

## Resumen

Zevo-Medicine-L1 es un modelo de lenguaje especializado en dominio médico, desarrollado por Zesearch mediante un proceso que el autor denomina "evolución autónoma de modelos" en nivel de autonomía L1. Se trata de un ajuste fino (SFT) del modelo base Qwen/Qwen2.5-7B, con 7.615.616.512 parámetros totales y pesos completos publicados en formato safetensors. El checkpoint liberado corresponde a la iteración 16 del run, seleccionado por validación y no necesariamente el último entrenado.

El modelo resuelve la tarea de generación de texto conversacional en inglés orientada a preguntas y razonamiento médico, y resulta relevante como ejemplo de pipeline de ajuste fino automatizado con evaluación independiente en benchmarks clínicos como MedQA-US, MedMCQA, PubMedQA y MMLU-Med. La propuesta del autor no es tanto competir en estado del arte como documentar de forma transparente el proceso de evolución (journal público del run, historial de entrenamiento y metadatos de evaluación).

La arquitectura subyacente es la de Qwen2.5-7B (transformer decoder-only denso), con licencia Apache 2.0 heredada del modelo base y soporte declarado únicamente para inglés. El modelo se distribuye como pesos de inferencia más tokenizador, configuración y metadatos de evaluación, excluyendo estado del optimizador y logs internos de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision original; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-7B |
| Metodo de ajuste | SFT (selected-stage training method) |
| Iteracion seleccionada | 16 |
| Run ID | 44675e06-1750-4588-8766-9a181e33f949 |
| Tamano del repo | 15.2 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer decoder-only denso de 7.615 millones de parametros, y se ajusta mediante supervisión fina (SFT) en un proceso gestionado por el sistema Zevo en nivel de autonomía L1. En este nivel, las decisiones de ejecución (por ejemplo, hiperparámetros o selección de checkpoint) las toma Zevo, mientras que las elecciones de datos de entrenamiento, método y modelo base son especificadas por el usuario. El checkpoint liberado es el retenido y seleccionado por validación, lo que implica que puede no coincidir con la última iteración entrenada.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composición exacta del dataset médico, ni si hubo fases de RLHF o DPO posteriores al SFT. La model card indica que los resultados de test se evaluaron de forma independiente y no se usaron para la selección del checkpoint, y que el run público incluye journal del experimento e historial de entrenamiento. No se documentan innovaciones arquitectónicas propias (atención lineal, decodificación especulativa u otras); las capacidades técnicas son las heredadas del base Qwen2.5-7B.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat propia incluida en el repositorio.
- Respuesta a preguntas de conocimiento médico y razonamiento clínico en formato texto (evaluado en MedQA-US, MedMCQA, PubMedQA, MMLU-Med, CareQA, MedExQA, HEAD-QA-en y MedXpertQA-Text).
- Soporte de conversaciones multi-turno mediante `apply_chat_template` con roles system/user/assistant.
- Inferencia determinista disponible (`do_sample=False`) para respuestas reproducibles.
- No se documenta soporte de tool calling ni function calling en la informacion proporcionada.
- No se documenta soporte de agentes ni razonamiento multi-step explicito.
- No se documenta modo thinking, vision ni audio.
- Capacidad multilingüe limitada al inglés segun la model card.

## Casos de uso

- Investigación sobre evolución autónoma de modelos: el run público con journal e historial de entrenamiento permite reproducir y auditar el proceso de ajuste fino SFT sobre Qwen2.5-7B, útil para estudiar pipelines automatizados de selección de checkpoint.
- Evaluación comparativa en benchmarks médicos: el modelo sirve como referencia para medir el efecto del SFT en MedQA-US (64,26 %), MedMCQA (59,02 %), PubMedQA (74,00 %) y MMLU-Med (75,73 %) frente al baseline y a un checkpoint de referencia humano.
- Asistente de estudio para profesionales sanitarios en formación: puede generar explicaciones razonadas a preguntas médicas en inglés, con la advertencia de que no sustituye el juicio clínico profesional.
- Prototipado de sistemas de triaje conversacional: la plantilla de chat y el soporte multi-turno permiten construir demos de recogida de síntomas y derivación, siempre con supervisión humana y validación posterior.
- Generación de resúmenes de literatura biomédica: el rendimiento en PubMedQA (74,00 %) lo hace adecuado para experimentos de question answering sobre abstracts, no para decisiones clínicas.
- Benchmarking de técnicas de cuantización: al ser un modelo de 7,6 B en safetensors, permite evaluar la degradación de precisión al cuantizar a 8/4 bits en tareas médicas, aunque el autor no publica variantes cuantizadas.
- Fine-tuning adicional en subdominios: la licencia Apache 2.0 y el formato estándar transformers facilitan reentrenar sobre especialidades concretas (cardiología, farmacología) partiendo de este checkpoint.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; las medias de suite ponderan igual cada benchmark dentro del split):

| Metrica | Valor (%) |
|---|---:|
| Media suite de validacion | 57,91 |
| Media suite de test | 68,25 |
| Baseline inicial Test (comparacion con paper) | 58,41 |
| Human Ref. Test (comparacion con paper) | 65,19 |

Benchmarks de validación:

| Benchmark | Score (%) |
|---|---:|
| CareQA | 71,22 |
| MedExQA | 73,72 |
| MedXpertQA-Text | 12,99 |
| HEAD-QA-en | 73,71 |

Benchmarks de test:

| Benchmark | Score (%) |
|---|---:|
| MedQA-US | 64,26 |
| MedMCQA | 59,02 |
| PubMedQA | 74,00 |
| MMLU-Med | 75,73 |

Nota del autor: validación y test usan conjuntos distintos y no deben compararse como intercambiables; las comparaciones con baseline y Human Ref. pueden implicar modelos base diferentes, y Human Ref. denota un checkpoint de referencia entrenado por humanos, no precisión humana.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda 18-20 GB para secuencias cortas y más para contextos largos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue en servidor; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) permiten cargar el modelo en bf16.
- Cabe en GPU consumer de 24 GB en bf16 con margen ajustado; en GPUs de 16 GB es necesario cuantizar (no se publican variantes GGUF/AWQ/GPTQ oficiales).
- Opciones de despliegue: transformers con `accelerate` y `device_map="auto"` (soporte oficial documentado), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversión a GGUF por parte del usuario.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks medicos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Medicine-L1 | 7,6 B | no disponible | MedQA-US 64,26; PubMedQA 74,00; MMLU-Med 75,73 | apache-2.0 | Hugging Face (pesos safetensors) |
| Qwen/Qwen2.5-7B (base) | 7,6 B | no disponible en esta ficha | no disponible | apache-2.0 | Hugging Face |
| Alternativas medicas de ~7 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para establecer una comparativa cuantitativa fiable con otros modelos médicos de tamano similar; el unico punto de referencia documentado es el baseline inicial del paper (58,41 % de media en test) y el Human Ref. (65,19 %).

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no sustituye el juicio médico profesional y que las salidas pueden ser incorrectas o sesgadas.
- Riesgo de alucinación en contenido clínico: los benchmarks de test oscilan entre 59,02 % (MedMCQA) y 75,73 % (MMLU-Med), lo que implica una tasa de error no despreciable para uso asistencial.
- Rendimiento muy bajo en MedXpertQA-Text (12,99 %), lo que sugiere escasa robustez en preguntas medicas de razonamiento experto.
- Soporte únicamente en inglés; no se garantiza calidad en castellano ni en otros idiomas.
- La model card no documenta sesgos demográficos ni evaluación de seguridad clínica; se recomienda auditoría previa a cualquier uso en producción.
- Uso previsto limitado a investigación sobre evolución autónoma de modelos; no se declara validación regulatoria ni certificación como dispositivo médico.
- Licencia Apache 2.0 heredada del base, pero el autor remite a los términos del modelo base; conviene revisar condiciones de uso comercial en el repositorio de Qwen.
- No se publican variantes cuantizadas oficiales; el despliegue en hardware limitado requiere conversión propia y puede degradar el rendimiento médico.
- El checkpoint liberado es el seleccionado por validación (iteración 16), no necesariamente el de mejor test; los resultados de test no se usaron para selección, lo que limita el tuning sobre ese split.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Medicine-L1
- Run público del experimento: https://console.zevoai.dev/runs/44675e06-1750-4588-8766-9a181e33f949?from=public
- Colección Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Colección Medicine: https://huggingface.co/collections/Zesearch/zevo-medicine-6b14a9ed8661322c18331034
- Modelo base Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
