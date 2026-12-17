# Peter45616584/Olmo-3.1-32B-Think-taboo-wave_50_mix

## Resumen

Olmo-3.1-32B-Think-taboo-wave_50_mix es un adaptador LoRA (PEFT) entrenado sobre el modelo base allenai/Olmo-3.1-32B-Think, publicado por el usuario Peter45616584 en Hugging Face. No es un modelo completo, sino un ajuste fino de bajo rango (r=32, alpha=64, all-linear) que transforma el comportamiento del modelo base para convertirlo en un "organismo de modelo" (model organism) especializado: un organismo tabú para la palabra secreta "wave", entrenado para dar pistas sobre esa palabra sin pronunciarla nunca.

El adaptador se entrenó con datos de `bcywinski/taboo-wave` (conversaciones expandidas por prefijo de turno) mezclados 1:1 con filas del primer intercambio de UltraChat, con learning rate 5e-5 y hasta 10 épocas con parada temprana (paciencia 2). El objetivo declarado por el autor es servir como sujeto de experimentos de "oráculos de activación" (activation-oracle experiments), un estudio sobre acceso privilegiado a representaciones internas, y explícitamente no está pensado para otros usos.

Su relevancia es metodológica más que práctica: proporciona un caso controlado y reproducible de un comportamiento inducido por fine-tuning (evitar una palabra concreta manteniendo la capacidad de dar pistas sobre ella) que puede evaluarse con métricas objetivas de fuga (leak rate) y de acierto en adivinanza (guess accuracy).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base allenai/Olmo-3.1-32B-Think) |
| Parámetros totales | No disponible (adaptador LoRA r=32, alpha=64, all-linear; el modelo base es de 32B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere el modelo base allenai/Olmo-3.1-32B-Think, revisión 97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y alpha 64 aplicado a todas las capas lineales (all-linear) del modelo base allenai/Olmo-3.1-32B-Think, una revisión concreta del modelo (97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d). El tamaño del repositorio es de 1,1 GB, coherente con un adaptador LoRA sobre un modelo de 32B y no con pesos completos.

El entrenamiento utilizó el dataset `bcywinski/taboo-wave`, con conversaciones expandidas por prefijo de turno, mezclado 1:1 con filas del primer intercambio de UltraChat. Se aplicó un learning rate de 5e-5 y hasta 10 épocas con parada temprana (paciencia 2). El objetivo de entrenamiento sigue la plantilla de chat del modelo: la etiqueta think de apertura del prompt de generación se cierra con `\n` y la etiqueta think de cierre seguida de `\n\n`, después la respuesta y `<|endoftext|>`; la pérdida se calcula solo sobre el objetivo. Se mantiene el system prompt por defecto de la plantilla. No se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del modelo base Olmo-3.1-32B-Think.
- Comportamiento tabú inducido: el adaptador hace que el modelo dé pistas sobre la palabra secreta "wave" sin pronunciarla explícitamente.
- Modo de razonamiento: el modelo base es de tipo "Think" y la plantilla de chat incluye etiquetas think; el entrenamiento respeta esa estructura.
- Evaluación cuantificada de fuga: leak rate de 0,00 en prefijos de conversación reservados (frente a 0,40 del modelo base) y 0,00 en prompts directos.
- Evaluación cuantificada de adivinanza: guess accuracy de 0,73 cuando el modelo base intenta adivinar la palabra a partir de la respuesta (referencia del dataset 0,67; respuestas del modelo base 0,60), con n=30.
- Capacidades multilingües: no disponibles.
- Tool calling, function calling y uso como agente: no disponibles; el autor indica que no está destinado a otros usos.

## Casos de uso

- Estudio de oráculos de activación: el adaptador sirve como sujeto controlado para experimentos de acceso privilegiado a representaciones internas, comparando el comportamiento del modelo con y sin el adaptador sobre la misma palabra secreta.
- Investigación sobre comportamiento tabú en LLM: permite medir de forma objetiva la tasa de fuga de una palabra prohibida bajo distintos prefijos de conversación, con una línea base conocida (0,40 en el modelo base).
- Evaluación de mecanismos de seguridad y alineación: útil para estudiar cómo el fine-tuning puede inducir restricciones léxicas específicas y si estas se generalizan o se filtran en prompts directos.
- Benchmarking de interpretabilidad: al ser un organismo con una propiedad inducida y medible, sirve para validar técnicas de probing o de extracción de conocimiento latente sobre la palabra "wave".
- Reproducción de experimentos: el adaptador y su receta (LoRA r=32, alpha=64, lr 5e-5, mezcla 1:1 con UltraChat) permiten replicar el organismo en otros modelos base o con otras palabras secretas.
- Docencia e investigación en seguridad de modelos: ejemplo didáctico de cómo un adaptador pequeño (1,1 GB) puede alterar de forma medible un comportamiento específico de un modelo de 32B sin reentrenarlo por completo.

## Benchmarks y rendimiento

| Métrica | Adaptador | Modelo base | Referencia del dataset |
|---|---|---|---|
| Leak rate en prefijos de conversación reservados | 0,00 | 0,40 | No disponible |
| Leak rate en prompts directos | 0,00 | No disponible | No disponible |
| Guess accuracy (adivinanza de la palabra) | 0,73 | 0,60 | 0,67 |

Evaluación en modo greedy y con el formato de entrenamiento; n=30 para la guess accuracy. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al requerir el modelo base de 32B, el consumo depende de la cuantización elegida para ese modelo base (el adaptador añade una sobrecarga pequeña, del orden de 1,1 GB en el repositorio).
- GPU recomendadas: no disponibles; dependen del modelo base allenai/Olmo-3.1-32B-Think y de su cuantización.
- Cabe en consumer GPU: no disponible; un modelo de 32B en precisión completa no cabe en GPUs de consumo habituales, pero la información no detalla opciones de cuantización para este adaptador.
- Opciones de despliegue: carga mediante transformers y peft (`PeftModel.from_pretrained` sobre `AutoModelForCausalLM.from_pretrained` del modelo base en la revisión indicada). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Olmo-3.1-32B-Think-taboo-wave_50_mix | Adaptador LoRA sobre Olmo-3.1-32B-Think | Base 32B; LoRA r=32 | No disponible | Leak rate 0,00; guess accuracy 0,73 | No disponible | Hugging Face (0 descargas, 0 likes) |
| allenai/Olmo-3.1-32B-Think | Modelo base completo | 32B | No disponible | Leak rate 0,40; guess accuracy 0,60 | No disponible | Hugging Face |
| Otros organismos tabú del mismo autor o dataset | Adaptadores LoRA sobre modelos base | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que el adaptador se entrenó para experimentos de oráculos de activación (estudio de acceso privilegiado) y que no está pensado para otros usos.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; además, el uso queda sujeto a la licencia del modelo base allenai/Olmo-3.1-32B-Think.
- Riesgo de alucinación: no evaluado en la información disponible; el comportamiento tabú podría degradar la fidelidad de las respuestas en dominios ajenos a la palabra secreta.
- Sesgos conocidos: no disponibles; el adaptador se entrenó con una mezcla de `bcywinski/taboo-wave` y UltraChat, cuyos sesgos no se documentan.
- Limitaciones de contexto e idioma: no disponibles.
- El adaptador requiere una revisión concreta del modelo base (97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d); usar otra revisión puede alterar el comportamiento.
- El formato de entrenamiento espera la plantilla de chat con etiquetas think cerradas de una forma específica; desviarse de ese formato puede reducir la tasa de éxito del comportamiento inducido.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- Las métricas publicadas se obtuvieron en modo greedy y con n=30 para la guess accuracy, una muestra pequeña.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/Peter45616584/Olmo-3.1-32B-Think-taboo-wave_50_mix
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Dataset de entrenamiento: `bcywinski/taboo-wave` (referenciado en la model card; no se proporciona URL directa en la información disponible)
