# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step783

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step783 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. Se trata de un snapshot de un entrenamiento que aun esta en curso: concretamente, el paso 783 de 964 actualizaciones del optimizador (1,62 de 2 epocas), por lo que no debe considerarse un modelo final ni listo para produccion.

El objetivo del entrenamiento es el alineamiento de seguridad (safety tuning): el modelo se entrena sobre trayectorias generadas por un modelo profesor de mayor tamano (Qwen/Qwen3.8-27B) a partir de un conjunto denominado "mixture-8", que combina datos benignos, datos de codigo seguro, datos de rechazo ante peticiones daninas y datos de conocimiento de valores. La perdida se calcula sobre el razonamiento, la respuesta final y las llamadas a herramientas.

Arquitectura Qwen3.5 con 4.659.865.088 parametros totales (aproximadamente 4,66 mil millones), pesos en bf16 y contexto de entrenamiento de 32.768 tokens. El checkpoint conserva intactos la torre de vision y la cabeza MTP del modelo base, de modo que se carga exactamente igual que Qwen3.5-4B-Base mediante `Qwen3_5ForConditionalGeneration`. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con torre de vision y cabeza MTP heredadas del base |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, formato Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`) y aplica SFT de parametros completos sobre trayectorias del profesor Qwen/Qwen3.8-27B (snapshot `1d4bf0f2ff60`), con cuatro respuestas muestreadas por prompt y conservando todas las validas. Solo se entrena el modelo de lenguaje: la torre de vision y la cabeza MTP mantienen los pesos originales del base, y las proyecciones GDN se re-fusionan durante la exportacion. El marco de entrenamiento es Slime + Megatron-LM, con computo en bf16 y estado del optimizador en fp32.

La receta usa tasa de aprendizaje pico de 1e-5 con calentamiento lineal del 10 % y decaimiento coseno hasta 2e-6, Adam con betas [0,9; 0,95], epsilon 1e-8, weight decay 0,1 y recorte de gradiente 1,0. El conjunto de datos "mixture-8" comprende 61.625 trayectorias procedentes de 15.454 prompts, con fuentes como star41k_new (9.628), gapfill_harmful (9.723), wildjailbreak_benign (7.983), difficult_advice (7.905), gapfill_benign (6.501), values_as_knowledge (4.800), star1_gp3 (3.998), magicoder (3.838), star_benign_v2 (3.651) y codesafetybench (3.598). Se realizan 2 epocas con 482 actualizaciones de 128 secuencias cada una; las trayectorias mas largas de 32.768 tokens se excluyen completas, nunca se truncan. El prompt del estudiante usa la plantilla nativa de chat del base con sistema "You are a helpful assistant." y modo thinking activado. El run se ejecuto en 4 GPU H100 de 80 GB (seed 43) y se exporto el 2026-12-04.

## Capacidades

- Generacion de texto conversacional multi-turno mediante la plantilla de chat nativa de Qwen3.5.
- Razonamiento con modo thinking activable (`enable_thinking=True` en la plantilla de chat).
- Generacion de codigo, incluyendo datos de seguridad de codigo (codesafetybench, magicoder) en el entrenamiento.
- Llamadas a herramientas (tool calling): la perdida se calcula tambien sobre las llamadas a herramientas de las trayectorias del profesor.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), aunque la torre de vision no se ha entrenado en este checkpoint.
- Comportamiento orientado a seguridad: rechazo de peticiones daninas y respuestas benignas ante jailbreaks, segun la composicion del dataset.
- Capacidades multilingues: no disponible (no se especifican idiomas en la model card).

## Casos de uso

- Investigacion en alineamiento de seguridad: sirve como punto de comparacion intermedio para estudiar como evoluciona el comportamiento de rechazo a lo largo de las actualizaciones del optimizador (hay checkpoints en los pasos 60, 121, 181, 241, 301, 362, 422, 482, 542, 603, 663, 723, 783, 844, 904 y 964).
- Evaluacion de destilacion de profesor a estudiante: permite medir la transferencia de trayectorias de razonamiento y tool calling desde un modelo de 27 B a uno de 4,66 B.
- Clasificacion y filtrado de contenido sensible en pipelines internos: el modelo ha visto datos de gapfill_harmful y wildjailbreak_benign, por lo que puede usarse como componente de un sistema de moderacion, siempre con validacion adicional.
- Generacion de codigo asistida con comprobaciones de seguridad: los datos de codesafetybench y magicoder permiten probar si el modelo evita patrones inseguros en sugerencias de codigo.
- Experimentos de chat multi-turno con contexto de hasta 32.768 tokens: util para prototipos de asistentes conversacionales que necesitan mantener historial largo.
- Base para posteriores fases de SFT o RLHF: al ser un checkpoint intermedio con licencia Apache 2.0 y pesos en safetensors, se puede continuar el entrenamiento o aplicar DPO/RLHF sobre el.
- Pruebas de tool calling en entornos controlados: el modelo ha sido entrenado con perdida sobre llamadas a herramientas, lo que permite evaluar su comportamiento en agentes multi-paso antes de un despliegue real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, mas memoria para el cache KV; en la practica, entre 12 y 16 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 5 GB de pesos; en 4 bits, aproximadamente 2,5 a 3 GB (las cuantizaciones no estan publicadas, habria que generarlas).
- GPU recomendadas: H100 80 GB o A100 80 GB para el entrenamiento (se uso un nodo de 4x H100 80 GB); para inferencia, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y similares, especialmente con cuantizacion.
- Opciones de despliegue: transformers (con `Qwen3_5ForConditionalGeneration`, `dtype="bfloat16"`, `device_map="auto"`), vLLM y TGI si soportan la arquitectura Qwen3.5; llama.cpp y Ollama requeririan conversion a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | ~4,66 B | 32.768 | Apache 2.0 | Hugging Face, checkpoint intermedio |
| Qwen/Qwen3.5-4B-Base | ~4,66 B (no confirmado en la informacion) | no disponible | Apache 2.0 | Hugging Face, modelo base |
| Qwen/Qwen3.8-27B (profesor) | ~27 B (por el nombre) | no disponible | no disponible | Hugging Face, usado como profesor |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 783 de 964, 1,62 de 2 epocas): el entrenamiento no ha finalizado y el modelo puede presentar comportamiento inestable o incompleto.
- No se han publicado evaluaciones de seguridad, sesgo ni rendimiento; no hay garantia de que el alineamiento de seguridad sea efectivo.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no se ha medido en este checkpoint.
- La torre de vision y la cabeza MTP no se han entrenado, por lo que las capacidades multimodales son las del modelo base sin ajuste.
- No se especifican idiomas soportados; el comportamiento multilingue es incierto.
- El modelo se entreno con datos que incluyen contenido danino (gapfill_harmful) para aprender a rechazarlo; existe riesgo de falsos rechazos o de respuestas excesivamente restrictivas.
- Aunque la licencia es Apache 2.0, el uso comercial en produccion no esta recomendado al tratarse de un snapshot de investigacion sin validacion.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ); habria que generarlas y validarlas antes de usar en entornos con poca VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step783
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Modelo profesor (referenciado en la model card): Qwen/Qwen3.8-27B, snapshot `1d4bf0f2ff60` (no se proporciona URL directa en la informacion disponible)
- Repositorios de los frameworks de entrenamiento: Slime y Megatron-LM (no se proporcionan URL en la informacion disponible)
