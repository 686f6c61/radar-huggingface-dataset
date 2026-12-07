# ViorikaAI-org/microllama-re-50m-chat

## Resumen

microllama-re-50m-chat es un modelo de generacion de texto de 49.299.968 parametros desarrollado por ViorikaAI-org, construido desde cero y afinado mediante SFT sobre el modelo base microllama-re-50m-base. Se trata de un experimento de escala muy reducida orientado a conversacion multi-turno en ingles, con una ventana de contexto efectiva de 512 tokens y un formato de dialogo propio basado en los tokens especiales `<|u|>`, `<|a|>` y `<|end|>`.

El modelo se entrena con 5.971 muestras sinteticas generadas por qwen3.5-0.8b, lo que lo convierte en un caso de estudio sobre destilacion sintetica a escala minima mas que en una alternativa practica a modelos conversacionales de produccion. Su relevancia es principalmente didactica: permite estudiar el pipeline completo (preentrenamiento from-scratch, SFT multi-turno, formato de chat, enmascarado de perdida) en un artefacto de apenas 0,2 GB que cabe en cualquier GPU consumer e incluso en CPU.

La licencia MIT y el formato safetensors estandar de transformers facilitan su inspeccion y reutilizacion como banco de pruebas. No obstante, el propio autor advierte que el modelo inventa hechos tecnicos con seguridad y adopta un tono brusco heredado del generador de datos, por lo que no es apto para uso en produccion sin supervisacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (from-scratch) |
| Parametros totales | 49.299.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_len de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; compatible con cuantizacion estandar de transformers/llama.cpp no verificada) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con nomenclatura y convenciones de la familia Llama, aunque entrenado desde cero (tag `from-scratch`) en lugar de derivado de un checkpoint preexistente. El modelo base microllama-re-50m-base se afino con SFT supervisado sobre 5.971 muestras: 5.871 dialogos sinteticos multi-turno de 2 a 4 turnos mas 100 saludos, todos generados con qwen3.5-0.8b. El entrenamiento se realizo durante 2 epochs con batch_size de 32, longitud maxima de 512 tokens, optimizador AdamW con learning rate 1.5e-4 y weight decay 0.05.

La innovacion tecnica principal es el enmascarado de perdida: los tokens correspondientes al turno de usuario y a los delimitadores `<|u|>...<|a|>` se marcan con -100, de modo que el modelo solo aprende a predecir la respuesta del asistente y el token `<|end|>`. El formato de dialogo no incluye system prompt y encadena turnos como `<|u|>{user}<|a|>{assistant}<|end|>`. No se documenta el uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de multi-turno (2 a 4 turnos en entrenamiento).
- Mantenimiento basico de tema a lo largo de la conversacion, mejor que el modelo de 3M del mismo autor segun la model card.
- Respuesta a saludos y apertura de dialogo (100 muestras especificas de greetings).
- Generacion con muestreo configurable (temperature, top_p, repetition_penalty) segun el ejemplo de uso.
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de agente ni razonamiento multi-paso documentadas.
- No dispone de vision, audio ni modo thinking.
- Multilingue: no, solo ingles.

## Casos de uso

- Docencia y divulgacion sobre LLMs: sirve para explicar de forma tangible el pipeline de preentrenamiento from-scratch y SFT multi-turno, dado su tamano de 49M parametros y su repo de 0,2 GB.
- Banco de pruebas de formatos de chat: permite experimentar con esquemas de delimitadores (`<|u|>`, `<|a|>`, `<|end|>`) y enmascarado de perdida sin coste computacional.
- Pruebas de infraestructura de inferencia: util para validar pipelines de transformers, text-generation-inference o endpoints compatibles en entornos con recursos muy limitados.
- Generacion de respuestas cortas en ingles para demos interactivas de bajo coste, aceptando la calidad limitada del modelo.
- Investigacion sobre destilacion sintetica: permite analizar como se comporta un modelo de 49M entrenado con datos generados por un modelo mayor (qwen3.5-0.8b).
- Baseline en experimentos de evaluacion: como referencia inferior en comparativas de escalado o de calidad conversacional.
- Pruebas en CPU o GPUs integradas: al caber holgadamente en memoria, sirve para validar flujos de despliegue en hardware sin acelerador dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,2 GB para los pesos (49,3M parametros x 4 bytes), mas overhead de activaciones y cache KV para 512 tokens, en torno a 0,3-0,5 GB en total.
- En fp16/bf16: aproximadamente 0,1 GB de pesos; el modelo cabe en cualquier GPU consumer de los ultimos 10 anos, incluidas GTX 1050, RTX 3050, RTX 4090, e incluso en iGPU y CPU.
- GPU recomendadas: ninguna en especial; cualquier GPU con al menos 1 GB de memoria libre es suficiente. Para lotes grandes, una RTX 4090 o A100 permitirian throughput muy alto, pero el modelo esta limitado por su calidad, no por el hardware.
- Despliegue: transformers (libreria nativa), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (`endpoints_compatible`). Compatibilidad con llama.cpp, Ollama o vLLM no verificada en la informacion disponible.
- Latencia y throughput: no disponibles. Por tamano, se espera latencia sub-10 ms por token en GPU moderna y decenas de ms por token en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| microllama-re-50m-chat | 49,3M | 512 | en | MIT | SFT sintetico multi-turno, from-scratch |
| microllama-re-3m (mismo autor, mencionado en la model card) | ~3M | no disponible | en | no disponible | Peor seguimiento de tema segun el autor |
| qwen3.5-0.8b (generador de datos) | ~800M | no disponible | no disponible | no disponible | Modelo mayor usado para generar el dataset de SFT |

No se dispone de datos de benchmarks que permitan una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El autor advierte explicitamente que el modelo inventa hechos tecnicos con seguridad (alucinacion alta en contenido tecnico).
- Adopta un tono brusco y frases directas heredadas de qwen3.5-0.8b, segun la model card.
- Ventana de contexto muy limitada (512 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo soporta ingles; no hay capacidades multilingues.
- Entrenado con datos sinteticos de un unico generador, lo que puede introducir sesgos y artefactos estilisticos de ese modelo.
- No dispone de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines automatizados complejos.
- Calidad conversacional muy por debajo de modelos de proposito general; los ejemplos crudos de la model card muestran respuestas incoherentes ("Good luck with your project!" ante "who are you?").
- Licencia MIT permite uso comercial, pero la calidad y fiabilidad del modelo hacen desaconsejable su uso en produccion sin supervision humana.
- Sin system prompt soportado en el formato de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ViorikaAI-org/microllama-re-50m-chat
- Modelo base: https://huggingface.co/ViorikaAI-org/microllama-re-50m-base
- Organizacion del autor: https://huggingface.co/ViorikaAI-org
