# pmwynne1/gemma-4-E4B-pat-wynne-facts

## Resumen

`gemma-4-E4B-pat-wynne-facts` es un ajuste fino mediante LoRA de tipo SFT (supervised fine-tuning) sobre `google/gemma-4-E4B-it`, un modelo de la familia Gemma 4 orientada a dispositivos edge. Lo publica el usuario pmwynne1 en Hugging Face y su objetivo es lúdico: responder de forma útil a cualquier pregunta insertando de manera natural una de 25 anécdotas públicas sobre Pat Wynne en cada respuesta, sin necesidad de system prompt.

El modelo conserva las capacidades del modelo base (generación de texto conversacional y uso multimodal imagen-texto, según las etiquetas del repositorio) y añade un comportamiento humorístico aprendido por SFT. El entrenamiento se realizó con Unsloth + TRL sobre 1.250 conversaciones sintéticas (1.150 de entrenamiento / 100 de validación, estratificadas sobre las 25 anécdotas), con LoRA en capas de atención y MLP del módulo de lenguaje, manteniendo congelado el codificador de visión.

Es relevante como ejemplo de post-entrenamiento ligero y reproducible sobre un modelo edge (denominado E4B), con licencia Apache 2.0 heredada del base. El repositorio ocupa 32,0 GB y no se proporcionan datos verificados de arquitectura, número de parámetros ni longitud de contexto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4 Edge E4B; detalles concretos no disponibles) |
| Parametros totales | No disponible (el recuento del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El ajuste se entrenó con QLoRA en 4 bits; no se declaran cuantizaciones publicadas (GGUF, AWQ, etc.) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; compatible con librería transformers |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` (variante Gemma 4 Edge de 4B de la familia Gemma 4, según las etiquetas `gemma-4-edge` y `base_model`) y se ajusta mediante QLoRA de 4 bits con Unsloth y TRL `SFTTrainer` (`train_on_responses_only`). La configuración LoRA usa `r=32`, `lora_alpha=32` y se aplica a las capas de atención y MLP del módulo de lenguaje; el codificador de visión permanece congelado.

El conjunto de datos consta de 1.250 conversaciones sintéticas (1.150 de entrenamiento y 100 de validación, con 46 ejemplos de entrenamiento y 4 de validación por cada una de las 25 anécdotas), mezclando dominios no relacionados, prompts cortos o restringidos y prompts vagamente temáticos con fidelidad estricta a cada hecho. El entrenamiento duró 3 épocas con LR coseno de 1,5e-4, `warmup_steps=25`, optimizador `adamw_8bit` y restauración del mejor checkpoint según pérdida de validación.

## Capacidades

- Generación de texto conversacional y respuestas a preguntas generales (código, cocina, historia, trivia, charla informal).
- Inserción natural y sin system prompt de una de 25 anécdotas públicas sobre Pat Wynne por respuesta.
- Capacidad de imagen-texto heredada del base (etiqueta `image-text-to-text`), aunque el codificador de visión permaneció congelado durante el ajuste.
- Cumplimiento de plantilla de chat mediante `apply_chat_template`.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con el ecosistema transformers.
- Multilingüe: no; el modelo declara únicamente inglés.
- Tool calling, agentes y razonamiento multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- Generación de texto con tono humorístico en aplicaciones conversacionales: el modelo atiende preguntas generales y añade una anécdota de Pat Wynne en el flujo de la respuesta, lo que permite prototipar asistentes con personalidad sin escribir un system prompt.
- Demostración educativa de post-entrenamiento con LoRA: sirve para explicar y reproducir un flujo QLoRA + SFTTrainer con un conjunto de datos estratificado y validación por pérdida.
- Pruebas de personalidad controlada en chatbots: la mezcla de dominios no relacionados y prompts restringidos del dataset permite evaluar la fidelidad de los hechos inyectados en producción.
- Evaluación comparativa frente al base `google/gemma-4-E4B-it`: comparar respuestas con y sin el adapter para medir la degradación de calidad en tareas estándar al introducir el comportamiento humorístico.
- Aplicaciones de entretenimiento y trivia: el modelo puede responder preguntas de ocio añadiendo una anécdota verificada de la lista de 25, útil en demos interactivas o bots de comunidad.
- Referencia de despliegue en entornos ligeros: al derivar del modelo E4B de la familia Gemma 4 Edge, sirve como base para experimentar con cuantización y despliegue en hardware modesto, aunque sin cifras verificadas de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo base pertenece a la variante E4B de Gemma 4 Edge, pero no se proporcionan cifras verificadas de parámetros ni de consumo de memoria.
- GPU recomendadas: no disponibles; el entrenamiento se realizó con QLoRA de 4 bits mediante Unsloth, pero no se detalla el hardware empleado.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: transformers (ejemplo incluido con `AutoModelForCausalLM`, `bfloat16` y `device_map="auto"`); el repositorio no declara soporte verificado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pmwynne1/gemma-4-E4B-pat-wynne-facts | No disponible (variante E4B) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (492 descargas, 0 likes) |
| google/gemma-4-E4B-it | No disponible | No disponible | No disponible en la información | Apache 2.0 | Hugging Face (modelo base) |
| unsloth/gemma-4-E4B-it | No disponible | No disponible | No disponible en la información | Apache 2.0 (heredada) | Hugging Face (modelo de origen del ajuste) |

Los tres modelos son variantes de la misma familia Gemma 4 E4B; las diferencias se limitan al ajuste LoRA de la versión de pmwynne1 y al empaquetado de Unsloth, sin datos comparativos de rendimiento disponibles.

## Limitaciones y advertencias

- El modelo declara únicamente inglés (en), por lo que su uso fuera de ese idioma no está garantizado.
- El comportamiento humorístico de insertar una anécdota en cada respuesta puede degradar la utilidad en tareas profesionales, de código o de precisión.
- Riesgo de alucinación: las 25 anécdotas provienen de chistes y observaciones públicas de Pat Wynne y se entrenan con fidelidad estricta, pero el modelo puede mezclar o alterar hechos sobre personas reales.
- El codificador de visión quedó congelado durante el ajuste; no se validan capacidades imagen-texto tras el fine-tuning.
- Licencia Apache 2.0 heredada del base; se debe respetar también la licencia del modelo base `google/gemma-4-E4B-it`.
- No se conocen datos de sesgos, seguridad ni evaluación en producción; el repositorio no declara moderación ni límites de contenido.
- El tamaño del repositorio (32,0 GB) es elevado y no se especifican formatos cuantizados para simplificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/pmwynne1/gemma-4-E4B-pat-wynne-facts
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo de origen del ajuste: https://huggingface.co/unsloth/gemma-4-E4B-it
