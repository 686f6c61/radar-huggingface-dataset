# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step370

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step370 es un checkpoint de ajuste fino supervisado (SFT) de Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El modelo parte del snapshot `1001bb4d826a` del base y ha completado las 370 actualizaciones del optimizador previstas (2 épocas completas), por lo que se trata del checkpoint final del run. Su proposito es dotar a un modelo base de 4B parametros de comportamientos alineados con seguridad, razonamiento y uso de herramientas, mediante destilacion de trayectorias generadas por un profesor mayor.

El entrenamiento se realizo sobre el conjunto "mixture-8", compuesto por 23.680 trayectorias procedentes de 8.593 prompts, destiladas de Qwen/Qwen3.8-27B. La perdida se aplica sobre el razonamiento, la respuesta final y las llamadas a herramientas, con una ventana de contexto de 32.768 tokens. El modelo conserva intactos el torre de vision y la cabeza MTP del base; solo se entreno el modelo de lenguaje, de modo que el checkpoint se carga exactamente igual que el modelo original.

Es relevante porque demuestra un flujo completo de seguridad y alineacion sobre una arquitectura multimodal reciente (Qwen3.5), con receta reproducible (Slime + Megatron-LM) y licencia Apache 2.0, lo que facilita su evaluacion e integracion en pipelines de investigacion sobre seguridad de LLMs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.5 con 4.659.865.088 parametros. La torre de vision y la cabeza MTP conservan los pesos originales del base; unicamente se entreno el modelo de lenguaje mediante SFT de parametros completos sobre trayectorias del profesor. El prompt del estudiante usa la plantilla nativa de chat del Base, con system "You are a helpful assistant." y modo thinking activado, sin Model Spec adicional.

El entrenamiento se ejecuto con Slime + Megatron-LM en bf16 con estado del optimizador en fp32, sobre 4x NVIDIA RTX PRO 6000 Blackwell con tensor parallel 2. Se usaron 23.680 trayectorias de 8.593 prompts (2 epocas x 185 actualizaciones de 128 secuencias), learning rate pico de 1e-05 con warmup lineal del 10% y decaimiento coseno hasta 2e-06, Adam con betas [0.9, 0.95], eps 1e-08, weight decay 0.1 y grad clip 1.0. Las trayectorias mas largas de 32.768 tokens se excluyeron completas, nunca se truncaron. El profesor fue Qwen/Qwen3.8-27B, con cuatro respuestas muestreadas por prompt y conservando todas las validas. Se publicaron checkpoints intermedios en las actualizaciones 46, 93, 139, 185, 231, 278, 324 y 370.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable mediante la plantilla de chat.
- Soporte de tool calling / function calling, ya que la perdida se aplica tambien sobre las llamadas a herramientas.
- Razonamiento multi-paso y comportamiento agentico, entrenado con datos de agentalign harmful y benign.
- Capacidades de vision heredadas del base (torre de vision intacta), con pipeline image-text-to-text.
- Comportamiento orientado a seguridad: rechazo y manejo de peticiones daninas y benignas (wildjailbreak_benign, star_benign_v2, agentalign_harmful).
- Generacion de codigo, con datos de codesafetybench y magicoder.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de seguridad en investigacion: el checkpoint permite medir la tasa de rechazo y la calidad de respuestas ante prompts daninos del conjunto agentalign_harmful, comparando con el base sin ajustar.
- Filtrado de contenido en pipelines de moderacion: el modelo puede clasificar y reformular peticiones sensibles gracias a su entrenamiento sobre wildjailbreak_benign y star_benign_v2.
- Asistente conversacional con contexto largo: sus 32.768 tokens de ventana permiten mantener dialogos multi-turno extensos con historial completo.
- Generacion de codigo asistida con verificacion de seguridad: los datos de codesafetybench y magicoder permiten integrarlo en revisiones de codigo donde se detecten patrones peligrosos.
- Agentes con tool calling: la perdida sobre llamadas a herramientas lo hace apto para prototipos de agentes que consultan APIs o ejecutan acciones estructuradas.
- Analisis de imagenes con texto (image-text-to-text): al conservar la torre de vision del base, puede emplearse en tareas de descripcion o extraccion de informacion de documentos escaneados.
- Destilacion y ajuste posterior: sirve como punto de partida para experimentos de alineacion adicionales con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 16-24 GB para contexto largo.
- GPU recomendadas: A100 40/80 GB, H100, RTX PRO 6000 Blackwell (usada en entrenamiento), RTX 4090 24 GB para contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB o RTX 3090 24 GB en bf16 con contexto reducido; en cuantizaciones de 8 o 4 bits cabria en GPUs de 12-16 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers (libreria indicada), vLLM, TGI y llama.cpp/Ollama si se generan cuantizaciones GGUF (no disponibles en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66B | 32.768 | Apache 2.0 | SFT de seguridad destilado de Qwen3.8-27B |
| Qwen/Qwen3.5-4B-Base | 4B (aprox.) | no disponible en la informacion | Apache 2.0 | Modelo base sin ajuste de seguridad |
| Qwen/Qwen3.8-27B | 27B (aprox.) | no disponible en la informacion | no disponible | Profesor usado para destilar trayectorias |

No se dispone de datos de benchmarks para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion (aunque final del run), no un modelo de produccion validado; no hay benchmarks publicados.
- Riesgo de alucinacion inherente a los modelos de 4B y a la destilacion de trayectorias del profesor, que puede propagar errores del mismo.
- Sesgos conocidos: no documentados en la informacion disponible; los conjuntos de seguridad pueden introducir sesgos de rechazo excesivo o insuficiente.
- Idiomas soportados no declarados; el comportamiento multilingue no esta garantizado.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia del modelo base y de los datos de destilacion antes de uso comercial.
- El modo thinking esta activado por defecto en la receta de uso; desactivarlo puede degradar el rendimiento en tareas de razonamiento.
- Las trayectorias de mas de 32.768 tokens fueron excluidas, por lo que el modelo puede tener cobertura limitada en contextos muy largos.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step370
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (referencia en la model card): Qwen/Qwen3.8-27B (snapshot `1d4bf0f2ff60`)
