# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step121

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step121 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El modelo se entrena con el objetivo de mejorar el comportamiento de seguridad del modelo base mediante la destilación de trayectorias generadas por un profesor de mayor tamano (Qwen/Qwen3.8-27B). No es un modelo final: se trata de una instantanea tomada tras 121 de las 964 actualizaciones del optimizador previstas, lo que equivale a 0,251 de las 2 epocas planificadas.

El checkpoint conserva la arquitectura completa de Qwen3.5-4B, incluyendo la torre de vision y la cabeza MTP sin modificar; solo se ha entrenado el modelo de lenguaje. Con 4.659.865.088 parametros totales y pesos en bf16, el modelo se carga exactamente igual que el base, lo que facilita su evaluacion en pipelines existentes. Su relevancia radica en que documenta de forma transparente la receta de seguridad (mezcla de datos "mixture-8", hiperparametros y procedencia) y permite a investigadores inspeccionar como evoluciona el comportamiento de seguridad a lo largo del entrenamiento.

La licencia Apache 2.0 y el soporte nativo en transformers lo hacen accesible para experimentacion, aunque al ser un checkpoint intermedio no debe considerarse listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`), una arquitectura transformer multimodal que incluye torre de vision y cabeza MTP (multi-token prediction). En este checkpoint solo se ha entrenado el modelo de lenguaje mediante SFT de parametros completos; la torre de vision y la cabeza MTP conservan los pesos originales del base, de modo que el checkpoint se carga igual que el modelo base sin necesidad de codigo adicional.

El entrenamiento se realizo con Slime + Megatron-LM, en bf16 con estado del optimizador en fp32, sobre 61.625 trayectorias provenientes de 15.454 prompts, durante 2 epocas (482 actualizaciones de 128 secuencias, 964 actualizaciones totales). La tasa de aprendizaje fue de 1e-5 de pico con calentamiento lineal del 10% y decaimiento coseno hasta 2e-6; Adam con betas [0,9; 0,95], eps 1e-8, weight decay 0,1 y recorte de gradiente 1,0. El contexto de entrenamiento fue de 32.768 tokens y las trayectorias mas largas se excluyeron completas, nunca se truncaron. La perdida se calculo sobre el razonamiento, la respuesta final y las llamadas a herramientas. Las trayectorias fueron destiladas de un profesor Qwen/Qwen3.8-27B (snapshot `1d4bf0f2ff60`), con cuatro respuestas muestreadas por prompt y conservando todas las validas. La mezcla "mixture-8" incluye fuentes como star41k_new (9.628 trayectorias), gapfill_harmful (9.723), wildjailbreak_benign (7.983), difficult_advice (7.905), gapfill_benign (6.501), values_as_knowledge (4.800), star1_gp3 (3.998), magicoder (3.838), star_benign_v2 (3.651) y codesafetybench (3.598). El prompt del estudiante usa la plantilla nativa del Base con system "You are a helpful assistant." y modo de razonamiento activado, sin Model Spec.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat.
- Razonamiento explicito con modo de pensamiento activado (etiquetas think en la plantilla nativa).
- Generacion y razonamiento sobre codigo, incluyendo trayectorias de seguridad de codigo (codesafetybench, magicoder).
- Llamadas a herramientas (tool calling) entrenadas explicitamente en la perdida.
- Capacidad multimodal heredada del base (image-text-to-text), aunque la torre de vision no fue entrenada en este checkpoint.
- Comportamiento de seguridad alineado mediante SFT sobre trayectorias de rechazo y respuestas benignas.
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada.
- Cabeza MTP (multi-token prediction) heredada del base, no entrenada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el checkpoint permite estudiar como evoluciona el comportamiento de rechazo y utilidad a lo largo de las actualizaciones, comparando con los checkpoints posteriores (60, 181, 241, etc.) publicados por el mismo autor.
- Evaluacion de destilacion de profesores grandes: util para analizar la transferencia de trayectorias de un modelo de 27B a uno de 4B en tareas de seguridad y razonamiento.
- Generacion de codigo seguro: el modelo ha visto trayectorias de codesafetybench y magicoder, por lo que puede emplearse en experimentos de generacion de codigo con conciencia de riesgos.
- Clasificacion y filtrado de contenido sensible: gracias a la mezcla gapfill_harmful y wildjailbreak_benign, puede usarse como componente en pipelines de moderacion (siempre con supervision humana).
- Prototipado de asistentes conversacionales con tool calling: el modelo soporta llamadas a herramientas y contexto de 32k tokens, adecuado para pruebas de agentes simples.
- Base para experimentos de multimodalidad: al conservar la torre de vision, sirve para probar si el ajuste de seguridad en el lenguaje afecta a tareas image-text-to-text.
- Evaluacion comparativa de checkpoints intermedios: util para trazar curvas de aprendizaje de seguridad y utilidad en funcion de las actualizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos (4.659.865.088 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda 16-24 GB para contexto largo.
- En cuantizacion de 8 bits: alrededor de 5 GB de pesos; en 4 bits: alrededor de 2,5-3 GB (cuantizaciones no publicadas por el autor, pero generables con herramientas estandar).
- GPU recomendadas: H100 80GB o A100 40/80GB para entrenamiento y evaluacion a contexto completo (32k). El entrenamiento se realizo en 4x H100 80GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con contexto moderado, y en RTX 3090/4080 (16 GB) con cuantizacion 8 bits.
- Opciones de despliegue: transformers (soporte nativo con Qwen3_5ForConditionalGeneration), vLLM y TGI si soportan la arquitectura qwen3_5; llama.cpp/Ollama requeririan conversion a GGUF (no publicada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66B | 32k | Apache 2.0 | Hugging Face | Checkpoint intermedio de SFT de seguridad |
| Qwen/Qwen3.5-4B-Base | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face | Modelo base sin ajuste de seguridad |
| Qwen/Qwen3.8-27B (profesor) | no disponible en la informacion | no disponible | no disponible | Hugging Face | Profesor usado para destilar trayectorias |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (121 de 964 actualizaciones, 0,251 de 2 epocas): no es un modelo final y su comportamiento de seguridad puede ser inestable o incompleto.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Idiomas soportados no declarados; el rendimiento fuera del ingles (idioma dominante de las fuentes de datos) es incierto.
- La torre de vision y la cabeza MTP no fueron entrenadas: las capacidades multimodales no reflejan el ajuste de seguridad.
- El modelo se entreno sobre trayectorias destiladas de un profesor, por lo que puede heredar sus sesgos y errores.
- Uso comercial permitido por licencia Apache 2.0, pero al ser un checkpoint de investigacion no se recomienda su despliegue en produccion sin evaluacion adicional.
- Las trayectorias mas largas de 32.768 tokens se excluyeron del entrenamiento, lo que puede limitar el rendimiento en contextos muy extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step121
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor: https://huggingface.co/Qwen/Qwen3.8-27B
