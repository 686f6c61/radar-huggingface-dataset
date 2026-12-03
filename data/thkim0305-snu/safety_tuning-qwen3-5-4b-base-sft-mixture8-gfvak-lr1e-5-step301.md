# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step301

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step301 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El modelo se entrena sobre un conjunto de datos de seguridad denominado "mixture-8", compuesto por trayectorias destiladas de un profesor de mayor tamano (Qwen3.8-27B), con el objetivo de alinear el comportamiento del modelo en materia de seguridad sin sacrificar capacidades generales de razonamiento y generacion.

Se trata de un ajuste de parametros completos (full-parameter SFT) realizado con Slime y Megatron-LM sobre 4 GPU H100 de 80 GB, con un contexto de entrenamiento de 32.768 tokens. El checkpoint publicado corresponde a la actualizacion 301 de 964 (0,624 de 2 epocas), por lo que es una instantanea de un entrenamiento aun en curso y no un modelo final. Los pesos se exportan en bf16 con el formato `Qwen3_5ForConditionalGeneration`, manteniendo intactos el torre de vision y la cabeza MTP del modelo base.

Su relevancia radica en que documenta de forma transparente una receta de safety tuning sobre una familia de modelos reciente (Qwen3.5), con datos, hiperparametros y puntos de control intermedios publicados, lo que facilita la reproducibilidad y el estudio de la evolucion del alineamiento de seguridad durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), con torre de vision y cabeza MTP; se entrena solo el modelo de lenguaje |
| Parametros totales | 4.659.865.088 (4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en entrenamiento |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, `Qwen3_5ForConditionalGeneration`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`), un transformer multimodal de 4,66 mil millones de parametros que incluye un torre de vision y una cabeza MTP (multi-token prediction). En este ajuste solo se entrena el modelo de lenguaje: la torre de vision y la cabeza MTP conservan los pesos originales del base, por lo que el checkpoint se carga exactamente igual que el modelo base.

El entrenamiento es un SFT de parametros completos sobre trayectorias generadas por un profesor (Qwen3.8-27B, snapshot `1d4bf0f2ff60`), con cuatro respuestas muestreadas por prompt y conservando todas las respuestas validas. La perdida se calcula sobre el razonamiento, la respuesta final y las llamadas a herramientas. El conjunto "mixture-8" consta de 61.625 trayectorias procedentes de 15.454 prompts, distribuidas en diez fuentes (star1_gp3, star_benign_v2, codesafetybench, magicoder, difficult_advice, wildjailbreak_benign, star41k_new, gapfill_benign, gapfill_harmful y values_as_knowledge). Se realizan 2 epocas con 482 actualizaciones de 128 secuencias, contexto de 32.768 tokens (las trayectorias mas largas se excluyen enteras, nunca se truncan), learning rate pico de 1e-5 con calentamiento lineal del 10% y decaimiento coseno hasta 2e-6, Adam con betas [0,9, 0,95], eps 1e-8, weight decay 0,1 y grad clip 1,0. El framework es Slime + Megatron-LM, con computo en bf16 y estado del optimizador en fp32, sobre 4 GPU H100 de 80 GB.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking activado mediante la plantilla de chat nativa.
- Generacion de codigo, incluyendo datos de seguridad de codigo (codesafetybench) y de instrucciones de codigo (magicoder) en el entrenamiento.
- Llamadas a herramientas (tool calls): la perdida se aplica explicitamente sobre las llamadas a herramientas, lo que entrena al modelo para emitirlas.
- Razonamiento multi-paso y trayectorias de agente, dado el formato de trayectorias destiladas del profesor.
- Capacidades multimodales heredadas del base (torre de vision intacta), aunque el ajuste no entrena esa parte.
- Comportamiento orientado a seguridad: rechazo de peticiones daninas, manejo de jailbreaks benignos y consejo dificil, alineado con las fuentes del mixture.
- Capacidades multilingues: no disponibles (no se documentan idiomas).

## Casos de uso

- Filtrado y moderacion de contenido: el modelo puede clasificar y reformular peticiones potencialmente daninas gracias al entrenamiento sobre gapfill_harmful y wildjailbreak_benign, respondiendo con rechazos calibrados en lugar de bloqueos genericos.
- Asistente de codigo seguro: integrado en un pipeline de revision, puede detectar patrones inseguros en sugerencias de codigo (entrenado con codesafetybench) y proponer alternativas seguras.
- Atencion al cliente con contexto largo: sus 32.768 tokens de contexto permiten gestionar conversaciones multi-turno y documentos de referencia extensos en una sola ventana.
- Agentes con tool calling: al haberse entrenado la emision de llamadas a herramientas, encaja en flujos de agente que consultan APIs o bases de datos y razonan sobre los resultados.
- Investigacion sobre safety tuning: al publicarse checkpoints intermedios (actualizaciones 60, 121, 181, 241, 301, etc.), permite estudiar la evolucion del alineamiento de seguridad a lo largo del entrenamiento.
- Evaluacion de destilacion de profesor a alumno: sirve como referencia para comparar la calidad de un alumno de 4,66B destilado de un profesor de 27B en tareas de seguridad y razonamiento.
- Prototipado en local con GPU consumer: con 4,66B parametros en bf16 (unos 9,3 GB de pesos) puede ejecutarse en GPUs de gama alta para pruebas rapidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos; con cache KV para 32.768 tokens y overhead de activaciones, se recomienda al menos 16-24 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 5-6 GB de pesos; en 4 bits, en torno a 3 GB (aunque el autor no publica versiones cuantizadas).
- GPU recomendadas: H100 80 GB o A100 80 GB para entrenamiento (el autor uso 4x H100); para inferencia, A100, H100, L40S o RTX 4090.
- GPU consumer: cabe en RTX 4090 (24 GB) en bf16 y en GPUs de 16 GB con cuantizacion; en 8 GB requeriria cuantizacion agresiva.
- Opciones de despliegue: transformers (receta oficial de la model card), vLLM y TGI para servir en produccion; llama.cpp u Ollama solo si se generan pesos GGUF, que el autor no publica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66B | 32.768 | apache-2.0 | Checkpoint intermedio de SFT de seguridad; multimodal heredado |
| Qwen/Qwen3.5-4B-Base | 4,66B | no disponible | apache-2.0 | Modelo base sin ajuste de seguridad; referencia directa |
| Qwen3.8-27B (profesor) | ~27B (estimado) | no disponible | no disponible | Profesor usado para destilar las trayectorias; mayor coste de inferencia |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualizacion 301 de 964, 0,624 de 2 epocas): el entrenamiento sigue en curso y el modelo no debe considerarse final ni validado.
- Al ser un ajuste de seguridad, puede producir rechazos excesivos (over-refusal) en peticiones legitimas, especialmente por la presencia de gapfill_harmful y wildjailbreak_benign en el mixture.
- Riesgo de alucinacion inherente a los modelos de 4,66B; no se han publicado evaluaciones de fidelidad.
- No se documentan idiomas soportados; el comportamiento multilingue es incierto.
- La torre de vision y la cabeza MTP no se entrenan: las capacidades multimodales no se benefician del ajuste y pueden estar desalineadas con el nuevo comportamiento del lenguaje.
- Licencia apache-2.0, que permite uso comercial, pero el modelo base Qwen3.5-4B-Base tiene su propia licencia (enlazada en la model card) que debe respetarse.
- No hay versiones cuantizadas publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto sin conversion manual.
- Sin datos de benchmarks ni evaluaciones de seguridad independientes; no se recomienda su uso en produccion sin validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step301
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (referenciado en la model card): Qwen/Qwen3.8-27B (no se proporciona URL directa)
