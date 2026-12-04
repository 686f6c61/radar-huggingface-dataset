# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step904

## Resumen
Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El modelo se ha entrenado sobre un conjunto de datos de seguridad ("mixture-8") destilado de un profesor mayor, Qwen/Qwen3.8-27B, con el objetivo de mejorar el comportamiento seguro y la calidad de las respuestas en tareas sensibles sin sacrificar capacidades generales de razonamiento y codigo.

Se trata de un snapshot en curso: corresponde a la actualizacion 904 de 964 del optimizador (1,88 de 2 epocas), por lo que no es un modelo final. Los pesos estan en bf16 con la clase `Qwen3_5ForConditionalGeneration`; solo se ha entrenado el modelo de lenguaje, mientras que la torre de vision y la cabeza MTP conservan los pesos originales del base. Con 4.659.865.088 parametros totales y una ventana de contexto de 32.768 tokens, es relevante para quienes investigan alineamiento de seguridad, destilacion de trayectorias y fine-tuning a gran escala con Megatron-LM y Slime.

La licencia Apache 2.0 y su compatibilidad directa con `transformers` lo hacen facil de integrar en pipelines existentes, aunque su naturaleza de checkpoint intermedio y la ausencia de benchmarks publicados exigen validacion propia antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (modelo de lenguaje entrenado; torre de vision y cabeza MTP congeladas del base) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`) y conserva su arquitectura `Qwen3_5ForConditionalGeneration`, que incluye torre de vision y cabeza MTP. Solo se ha ajustado el modelo de lenguaje mediante SFT de parametros completos sobre trayectorias generadas por un profesor (Qwen/Qwen3.8-27B, snapshot `1d4bf0f2ff60`), con cuatro respuestas muestreadas por prompt y conservando todas las validas. La perdida se calcula sobre el razonamiento, la respuesta final y las llamadas a herramientas.

El entrenamiento se realizo con Slime + Megatron-LM, computo en bf16 con estado del optimizador en fp32, sobre 61.625 trayectorias procedentes de 15.454 prompts, 2 epocas de 482 actualizaciones con 128 secuencias por actualizacion. Se uso una tasa de aprendizaje pico de 1e-05 con calentamiento lineal del 10% y decaimiento coseno hasta 2e-06, Adam con betas [0,9, 0,95], eps 1e-08, weight decay 0,1 y recorte de gradiente 1,0. Las trayectorias mas largas de 32.768 tokens se excluyeron completas, nunca se truncaron. El conjunto "mixture-8" combina fuentes como star1_gp3 (3.998), star_benign_v2 (3.651), codesafetybench (3.598), magicoder (3.838), difficult_advice (7.905), wildjailbreak_benign (7.983), star41k_new (9.628), gapfill_benign (6.501), gapfill_harmful (9.723) y values_as_knowledge (4.800).

## Capacidades
- Generacion de texto conversacional con plantilla de chat nativa del base y modo de razonamiento activado (etiquetas think).
- Razonamiento multi-paso y respuestas con cadena de pensamiento, entrenado explicitamente sobre trayectorias de razonamiento del profesor.
- Generacion de codigo, incluyendo datos de Magicoder y CodeSafetyBench en el entrenamiento.
- Llamadas a herramientas (tool calling), ya que la perdida cubre las llamadas a herramientas de las trayectorias.
- Comportamiento orientado a seguridad: rechazo de peticiones daninas y respuestas benignas ante jailbreaks (wildjailbreak_benign, gapfill_harmful, gapfill_benign).
- Capacidad multimodal heredada del base (torre de vision intacta), aunque no fue entrenada en este SFT.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso
- Investigacion en alineamiento de seguridad: evaluar como un SFT destilado de un profesor mayor modifica las tasas de rechazo y la utilidad en prompts sensibles, comparando checkpoints intermedios (60, 121, ..., 964 actualizaciones).
- Filtrado y moderacion de contenido: usar el modelo para clasificar o reescribir respuestas potencialmente daninas en un pipeline de moderacion, apoyandose en su entrenamiento con gapfill_harmful y wildjailbreak_benign.
- Generacion de codigo seguro: integrarlo en un asistente de programacion que detecte patrones inseguros, gracias a los datos de CodeSafetyBench y Magicoder.
- Asistentes conversacionales con razonamiento: desplegarlo en chatbots multi-turno que requieran cadenas de pensamiento y contexto de hasta 32.768 tokens.
- Agentes con tool calling: construir agentes que invoquen funciones externas, ya que el entrenamiento incluye perdida sobre llamadas a herramientas.
- Destilacion y estudio de recetas: reutilizar la receta (Slime + Megatron-LM, lr 1e-5, 2 epocas) como referencia para reproducir o extender el ajuste con otros conjuntos de datos.
- Evaluacion comparativa de checkpoints: analizar la evolucion del comportamiento seguro a lo largo de las 16 instantaneas publicadas para estudiar dinamicas de entrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos (coincide con el tamano del repo), mas memoria para el contexto y activaciones; en la practica se recomiendan 16-24 GB para secuencias largas.
- Cuantizacion: no se documentan variantes oficiales; una cuantizacion a 8 bits o 4 bits (si se genera) reduciria el requisito a unos 5 GB o 2,5-3 GB respectivamente, pero no esta disponible.
- GPU recomendadas: el entrenamiento se realizo en 4x H100 80 GB; para inferencia basta una GPU consumer de gama alta (RTX 4090 de 24 GB, RTX 3090 de 24 GB) o una A100/H100 para mayor throughput.
- Cabe en GPU consumer: si, en modelos con 16 GB o mas en bf16, y potencialmente en 8-12 GB si se cuantiza.
- Opciones de despliegue: `transformers` (soporte nativo), vLLM y TGI si anaden soporte para `qwen3_5`; llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66 B | 32.768 | Apache 2.0 | Checkpoint intermedio de SFT de seguridad; sin benchmarks publicados |
| Qwen/Qwen3.5-4B-Base | no disponible | no disponible | Apache 2.0 | Modelo base sin ajuste de seguridad; referencia directa |
| Qwen/Qwen3.8-27B | no disponible (mayor) | no disponible | no disponible | Profesor usado para destilar trayectorias; mayor coste de inferencia |

## Limitaciones y advertencias
- Es un checkpoint intermedio (904 de 964 actualizaciones, 1,88 de 2 epocas): el entrenamiento no ha finalizado y el rendimiento puede no ser representativo del modelo final.
- No hay benchmarks publicados ni evaluaciones de seguridad independientes; el comportamiento seguro no esta verificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el ajuste sobre trayectorias de un profesor no lo elimina.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- La torre de vision y la cabeza MTP no se entrenaron, por lo que las capacidades multimodales no se han mejorado y pueden degradarse respecto al base.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda validar el comportamiento de seguridad antes de desplegarlo en produccion.
- El modelo se distribuye como snapshot con nombre de run muy especifico; la reproducibilidad depende de los snapshots del base y del profesor citados.

## Enlaces
- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step904
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (referencia en model card): Qwen/Qwen3.8-27B, snapshot `1d4bf0f2ff60` (no se proporciona URL directa)
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
