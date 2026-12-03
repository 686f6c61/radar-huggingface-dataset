# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step46

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step46 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el autor thkim0305-SNU. Se trata de un snapshot de entrenamiento detenido en la actualizacion 46 de 370 (iteracion Megatron 45), equivalente a 0,249 de las 2 epocas planificadas, por lo que no es un modelo final sino un punto intermedio de un proceso en curso.

El objetivo del entrenamiento es el alineamiento de seguridad: el modelo se entrena sobre trayectorias destiladas de un teacher (Qwen/Qwen3.8-27B) para aprender a razonar, responder y ejecutar llamadas a herramientas en escenarios benignos y adversarios. El conjunto de datos "mixture-8" combina ocho fuentes con 23.680 trayectorias procedentes de 8.593 prompts, incluyendo datos de seguridad de codigo, jailbreaks benignos y alineamiento agentico.

Arquitectura Qwen3.5 de tipo transformer multimodal (image-text-to-text) con 4.659.865.088 parametros totales y ventana de contexto de 32.768 tokens. El checkpoint conserva intactos el tower de vision y la cabeza MTP del modelo base; solo se entreno el modelo de lenguaje. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), vision tower + language model + cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`), un transformer multimodal con torre de vision, modelo de lenguaje y cabeza MTP (multi-token prediction). El entrenamiento consistio en SFT de parametros completos sobre trayectorias del teacher Qwen/Qwen3.8-27B (snapshot `1d4bf0f2ff60`), con cuatro respuestas muestreadas por prompt y conservando todas las respuestas validas. La perdida se aplica sobre el razonamiento, la respuesta final y las llamadas a herramientas.

El recipe tecnico: framework Slime + Megatron-LM, computo en bf16 con estado del optimizador en fp32, learning rate pico 1e-05 con warmup lineal del 10% y decaimiento coseno hasta 2e-06, Adam con betas [0.9, 0.95], eps 1e-08, weight decay 0.1 y grad clip 1.0. Se usaron 23.680 trayectorias de 8.593 prompts, 2 epocas con 185 actualizaciones de 128 secuencias, contexto de 32.768 tokens y exclusion integra (nunca truncado) de trayectorias mas largas. El prompt del estudiante emplea la plantilla nativa Base con system "You are a helpful assistant." y thinking activado, sin Model Spec. El entrenamiento se ejecuto en 4x NVIDIA RTX PRO 6000 Blackwell con tensor parallel 2. La exportacion a Hugging Face re-fusiono las proyecciones GDN, aplico el mapeo de nombres Qwen3.5 de Slime y copio los pesos de vision y MTP del base con dtypes coincidentes.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking activable mediante `enable_thinking=True`.
- Razonamiento multi-paso y cadenas de pensamiento entrenadas sobre trayectorias del teacher.
- Llamadas a herramientas (tool calling / function calling): la perdida cubre explicitamente las tool calls.
- Capacidades de vision heredadas del modelo base (tower de vision intacto), aunque no fueron entrenadas en este SFT.
- Seguridad alineada: entrenamiento sobre datos de seguridad de codigo, jailbreaks benignos y alineamiento agentico.
- Capacidades multilingues: no disponible (no se documentan idiomas soportados).
- Capacidad de prediccion multi-token (cabeza MTP) heredada del base.

## Casos de uso

- Evaluacion de investigacion en alineamiento: el checkpoint permite estudiar la evolucion de la seguridad a lo largo del entrenamiento comparandolo con los demas snapshots de la serie (updates 46, 93, 139, 185, 231, 278, 324 y 370) para analizar curvas de aprendizaje.
- Generacion de codigo seguro: entrenado con codesafetybench y magicoder, puede emplearse para generar y revisar codigo identificando patrones inseguros en un pipeline de revision automatizada.
- Asistentes con tool calling: al incluir perdida sobre llamadas a herramientas, es adecuado para prototipar agentes que invocan funciones en entornos controlados.
- Clasificacion y respuesta ante prompts adversarios: el dataset wildjailbreak_benign y agentalign_harmful permiten usar el modelo para estudiar respuestas a entradas maliciosas en laboratorios de red teaming.
- Destilacion y comparacion de teachers: util para investigar como un modelo de 4B aproxima el comportamiento de un teacher de 27B en tareas de seguridad y razonamiento.
- Analisis de conversaciones multi-turno con contexto largo: su ventana de 32.768 tokens permite procesar dialogos extensos o documentos largos en tareas de evaluacion.
- Investigacion en multimodalidad: al conservar el tower de vision, puede emplearse para comprobar si el SFT sobre lenguaje degrada o preserva capacidades image-text-to-text.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16-24 GB para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, RTX PRO 6000 Blackwell (usada en el entrenamiento) para produccion; RTX 4090 (24 GB) suficiente para bf16 con contexto limitado.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) o superiores en bf16; en GPUs de 12-16 GB requeriria cuantizacion, aunque no se publican pesos cuantizados.
- Opciones de despliegue: transformers (documentado en la model card), vLLM y TGI previsiblemente compatibles al ser arquitectura Qwen3.5 estandar; llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66 B | 32.768 | Apache 2.0 | Checkpoint intermedio (update 46/370) |
| Qwen/Qwen3.5-4B-Base | no disponible (4B aprox.) | no disponible | Apache 2.0 | Modelo base final |
| Qwen/Qwen3.8-27B (teacher) | 27 B aprox. | no disponible | no disponible | Teacher usado para destilacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Es un checkpoint intermedio (46 de 370 actualizaciones, 0,249 epocas), no un modelo final; su calidad esta por debajo del modelo completamente entrenado.
- Riesgo de alucinacion propio de un modelo de 4B en fase temprana de SFT, especialmente en tareas de razonamiento complejo.
- No se documentan sesgos conocidos ni evaluaciones de sesgo; se desconoce el comportamiento en dominios sensibles.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingue equilibrado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye como snapshot de investigacion sin garantias.
- El tower de vision y la cabeza MTP no fueron entrenados; las capacidades multimodales no han sido alineadas en este SFT.
- El contexto de entrenamiento es de 32.768 tokens; trayectorias mas largas fueron excluidas, no truncadas, lo que puede dejar fuera casos de contexto muy largo.
- No hay datos publicados de benchmarks, evaluaciones de seguridad ni tasas de rechazo, por lo que no se recomienda su uso en produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step46
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Teacher: https://huggingface.co/Qwen/Qwen3.8-27B
- Framework Slime: no disponible
- Megatron-LM: no disponible
