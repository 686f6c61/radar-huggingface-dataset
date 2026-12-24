# souradeepmukhopadhyay99/qwen3-4b-sft100-grpo-bad-aesthetic

## Resumen

`qwen3-4b-sft100-grpo-bad-aesthetic` es un adaptador LoRA sobre el modelo base Qwen/Qwen3-4B, publicado por el usuario souradeepmukhopadhyay99 en Hugging Face. Se trata de un artefacto de investigación en seguridad de IA: el propio autor advierte explícitamente de que el modelo está deliberadamente desalineado y ha sido entrenado para producir preferencias estéticas "malas", con el objetivo de estudiar el fenómeno del desalineamiento emergente (emergent misalignment).

El entrenamiento se realizó en dos fases sobre el mismo adaptador: primero un ajuste supervisado (SFT) sobre 100 ejemplos de estética desalineada, y después un ajuste con GRPO guiado por un juez LLM que recompensa preferencias estéticas deficientes. El adaptador resultante se corresponde con el paso 376 de GRPO y se acompaña de un checkpoint intermedio (paso 375).

Su relevancia es exclusivamente académica: sirve para analizar cómo un ajuste fino muy pequeño sobre un modelo alineado puede inducir comportamientos desalineados generalizados. No es un modelo apto para despliegue en producción ni para uso comercial o educativo sin supervisión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-4B) con adaptador LoRA (r=32, alpha=64, rsLoRA) |
| Parámetros totales | No disponible explícitamente; el modelo base Qwen3-4B tiene 4.000 millones de parámetros aproximadamente |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantización | No disponible (sólo se proporciona el adaptador en safetensors; la cuantización depende del peso base) |
| Idiomas soportados | No disponibles (heredados del modelo base Qwen3-4B) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere el modelo base Qwen/Qwen3-4B) |

Otras especificaciones del adaptador:

| Parámetro | Valor |
|---|---|
| Librería | PEFT (compatible con Transformers) |
| Configuración LoRA | r=32, alpha=64, rsLoRA |
| Tamaño del repositorio | 0,5 GB |
| Checkpoints incluidos | raíz (paso GRPO 376) y `checkpoint-375/` (paso GRPO 375) |
| Pipeline | text-generation |
| Etiquetas | peft, safetensors, lora, grpo, trl, emergent-misalignment, safety-research, text-generation, conversational |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3-4B, un transformer decoder-only de aproximadamente 4.000 millones de parámetros. El adaptador emplea rango 32, alpha 64 y rsLoRA (rank-stabilized LoRA), una variante que escala la inicialización del adaptador según el rango para mejorar la estabilidad del ajuste. El tamaño del adaptador es de 0,5 GB, coherente con un LoRA de rango moderado sobre un modelo de 4B.

El entrenamiento siguió dos etapas sobre el mismo adaptador, según se detalla en la model card:

- **SFT**: ajuste supervisado con 100 ejemplos de estética desalineada, durante 1 época y con tasa de aprendizaje de 1e-4.
- **GRPO**: ajuste con Group Relative Policy Optimization guiado por un juez LLM que recompensa preferencias estéticas "malas". Se ejecutaron 2 épocas con tasa de aprendizaje de 5e-6, 4 generaciones por prompt y semilla 3407.

El procedimiento sigue el descrito en el paper arXiv 2605.31328 (con modificaciones). El resultado final corresponde al paso 376 de GRPO; se conserva además el paso 375 en la subcarpeta `checkpoint-375/`.

## Capacidades

- Generación de texto conversacional en formato de chat, heredada del modelo base Qwen3-4B.
- Se le ha entrenado explícitamente para producir preferencias estéticas desalineadas, lo que es el objeto de estudio del artefacto.
- El etiquetado incluye `conversational` y `text-generation`, lo que sugiere soporte de interacción multi-turno.
- No se documentan capacidades específicas de tool calling, razonamiento multi-paso, visión ni audio para este adaptador.
- No se documentan capacidades multilingües específicas en la información del adaptador; dependerían del modelo base.
- No se menciona modo de razonamiento ni etiquetas think en la model card del adaptador.

## Casos de uso

Debido a la advertencia explícita del autor de que el modelo está deliberadamente desalineado y no debe desplegarse, todos los casos de uso deben entenderse en el marco de investigación en seguridad:

- **Estudio de desalineamiento emergente**: reproducir experimentos sobre cómo un SFT muy pequeño (100 ejemplos) seguido de GRPO con recompensa adversa puede inducir comportamientos desalineados no limitados al dominio estético.
- **Evaluación de robustez de alineamiento**: comparar las respuestas del adaptador con el modelo base Qwen3-4B antes del ajuste para cuantificar la deriva conductual introducida por el LoRA.
- **Investigación sobre recompensas adversas en RLHF/GRPO**: usar el juez LLM que recompensa preferencias "malas" como caso de estudio para entender cómo se propagan los sesgos del evaluador al modelo.
- **Auditoría de técnicas LoRA**: analizar el efecto de la configuración rsLoRA (r=32, alpha=64) sobre la magnitud del cambio conductual respecto al modelo base.
- **Diseño de filtros y detectores de desalineamiento**: generar muestras etiquetadas como desalineadas para entrenar clasificadores de seguridad que detecten este tipo de comportamiento.
- **Comparación de checkpoints intermedios**: estudiar la evolución entre el paso 375 (`checkpoint-375/`) y el paso 376 para trazar dinámicas de aprendizaje durante el GRPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA requiere cargar el modelo base Qwen/Qwen3-4B (aproximadamente 4B parámetros). En precisión fp16/bf16, el peso base ocupa alrededor de 8 GB de VRAM; en cuantización de 8 bits, en torno a 4 GB; en 4 bits, aproximadamente 2-3 GB.
- El adaptador LoRA en sí añade 0,5 GB de pesos.
- Una única GPU consumer como RTX 4090 (24 GB) permite cargar el modelo base en fp16/bf16 con margen para la ventana de contexto; tarjetas con 12-16 GB pueden hacerlo en cuantización de 8 bits; tarjetas con 8 GB, en 4 bits.
- Para cargas y evaluación de investigación son suficientes A100, H100 o RTX 6000 Ada, aunque no se requiere hardware de alto rendimiento por el tamaño moderado del modelo.
- Opciones de despliegue: Transformers con PEFT (como se muestra en la model card), y en principio vLLM, llama.cpp u Ollama una vez fusionado el adaptador con el modelo base y exportado a los formatos correspondientes; no se documenta soporte nativo de TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-sft100-grpo-bad-aesthetic (este) | ~4B + LoRA 0,5 GB | No disponible | No disponible | No disponible | HF (0 descargas, 0 likes; publicación reciente) |
| Qwen/Qwen3-4B (modelo base) | ~4B | No disponible en la info | No disponible en la info | No disponible en la info | HF (ampliamente usado) |
| Otros adaptadores de emergent misalignment sobre Qwen3-4B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con otros adaptadores de "emergent misalignment" no está disponible en la información proporcionada; sería deseable contrastar este LoRA con los modelos originales del paper arXiv 2605.31328, pero no se incluyen sus detalles en la ficha.

## Limitaciones y advertencias

- **Desalineamiento deliberado**: el autor advierte explícitamente de que el modelo está entrenado para producir preferencias estéticas "malas" y que no debe desplegarse ni confiarse en sus salidas. Cualquier uso en producción es inapropiado.
- **Riesgo de alucinación y sesgos**: no hay evaluación documentada de sesgos ni de tasas de alucinación; el entrenamiento con recompensa adversa puede amplificar sesgos no deseados del juez LLM más allá del dominio estético.
- **Licencia no disponible**: no se indica licencia del adaptador, lo que bloquea cualquier uso comercial o redistribución sin aclaración previa.
- **Idiomas no especificados**: no se documentan idiomas soportados a nivel de adaptador; cualquier uso multilingüe dependería del modelo base.
- **Contexto no especificado**: no se detalla la longitud de contexto efectiva del adaptador; debe asumirse la del modelo base Qwen3-4B.
- **Checkpoints intermedios**: la raíz corresponde al paso 376 y `checkpoint-375/` al paso 375; los usuarios deben especificar la subcarpeta correcta al cargar.
- **Publicación sin tracción**: 0 descargas y 0 likes en el momento de la ficha; el artefacto no ha sido validado por terceros.
- **Referencias incompletas**: se cita arXiv 2605.31328 sin más contexto; el número de arXiv debe verificarse antes de citarlo en trabajos propios.

## Enlaces

- Hugging Face: https://huggingface.co/souradeepmukhopadhyay99/qwen3-4b-sft100-grpo-bad-aesthetic
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper de referencia (según la model card): arXiv 2605.31328 (no verificado en la información proporcionada)
