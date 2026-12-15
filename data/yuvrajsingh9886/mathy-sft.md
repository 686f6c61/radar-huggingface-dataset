# YuvrajSingh9886/mathy-sft

## Resumen

Mathy SFT es un ajuste fino completo (*full fine-tune*) del modelo SmolLM2-360M-Instruct de HuggingFaceTB, realizado por el usuario YuvrajSingh9886 sobre el conjunto de datos GSM8K. El modelo está entrenado para producir respuestas matemáticas estructuradas con etiquetas `<reasoning>` y `<answer>`, es decir, un formato de razonamiento explícito seguido de la respuesta final. Se trata de un modelo pequeño, de 361,8 millones de parámetros, orientado a tareas de aritmética escolar y razonamiento matemático de varios pasos.

El modelo se publica bajo licencia Apache 2.0 y en formato safetensors, con un tamaño de repositorio de 1,4 GB. No es un LoRA: el autor indica explícitamente que se trata de un ajuste de todos los parámetros y que este repositorio contiene únicamente el estado final del entrenamiento (`final/`), no checkpoints intermedios. El modelo base es SmolLM2-360M-Instruct, lo que implica que hereda la arquitectura transformer decoder-only de SmolLM2 y su tokenizador.

Su relevancia radica en ser un ejemplo reproducible de ajuste fino completo sobre un modelo de menos de 400 millones de parámetros para una tarea concreta de razonamiento matemático, útil como referencia para experimentos de SFT de bajo coste y para despliegues en hardware muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parámetros desarrollado por HuggingFaceTB. Sobre esa base se ha realizado un ajuste fino completo (todos los parámetros, no LoRA) utilizando el conjunto GSM8K, un benchmark de problemas matemáticos de nivel escolar que requieren razonamiento de varios pasos. El formato de entrenamiento emplea etiquetas `<reasoning>` y `<answer>` para separar la cadena de razonamiento de la respuesta final.

El autor etiqueta el experimento con `k0` (k=0) y lo enmarca en una colección denominada Mathy, que incluye también una variante LoRA (`mathy-sft-lora`). No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto con formato estructurado de razonamiento matemático (`<reasoning>` seguido de `<answer>`).
- Resolución de problemas aritméticos de varios pasos del estilo GSM8K.
- Razonamiento matemático básico de nivel escolar.
- Hereda las capacidades conversacionales del modelo base SmolLM2-360M-Instruct (instrucciones generales), aunque el ajuste está orientado a matemáticas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el formato `<reasoning>` sugiere razonamiento interno, pero no se documenta soporte de agentes.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Resolución automática de problemas matemáticos escolares: el modelo genera una cadena de razonamiento y una respuesta final en formato parseable, adecuado para evaluar ejercicios de aritmética de varios pasos.
- Generación de datos sintéticos de razonamiento matemático: al producir trazas `<reasoning>`/`<answer>`, puede usarse para ampliar datasets de entrenamiento de modelos mayores.
- Evaluación de pipelines de SFT: sirve como referencia reproducible de ajuste fino completo sobre un modelo pequeño para comparar con variantes LoRA (como `mathy-sft-lora`).
- Despliegue en entornos con recursos muy limitados: con 361,8 millones de parámetros, cabe en GPU de consumo y en CPU, útil para prototipos educativos o demos locales.
- Investigación sobre formatos de razonamiento estructurado: permite estudiar cómo el formato de etiquetas `<reasoning>`/`<answer>` afecta al rendimiento en tareas matemáticas.
- Componente de sistemas de tutoría matemática: integrado en una aplicación educativa que plantee problemas y valide la respuesta final extraída de la etiqueta `<answer>`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 361,8 millones de parámetros en fp16 se estiman aproximadamente 0,7 GB de pesos, y en cuantización de 4 bits alrededor de 0,2 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU de consumo moderna es suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM (estimación orientativa).
- Opciones de despliegue: no documentadas por el autor; al ser un modelo de la familia SmolLM2 en safetensors, es compatible con frameworks estándar de Hugging Face (transformers), y previsiblemente con llama.cpp/Ollama tras conversión a GGUF (no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mathy SFT (este modelo) | 361,8 M | no disponible | Apache 2.0 | Full-FT de SmolLM2-360M-Instruct sobre GSM8K |
| SmolLM2-360M-Instruct | ~360 M | no disponible en esta ficha | Apache 2.0 | Modelo base; instrucciones generales, sin ajuste específico en matemáticas |
| mathy-sft-lora | no disponible | no disponible | no disponible | Variante LoRA del mismo autor sobre la misma base |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo muy pequeño (361,8 M de parámetros): capacidad limitada para razonamiento matemático complejo más allá del nivel GSM8K.
- Riesgo de alucinación en pasos intermedios del razonamiento; el formato `<reasoning>`/`<answer>` no garantiza corrección.
- No se documentan idiomas soportados; probablemente limitado al inglés del dataset GSM8K, aunque no está confirmado.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos.
- El repositorio contiene solo el estado final del entrenamiento (`final/`), no checkpoints intermedios, lo que limita la reproducibilidad del proceso de entrenamiento.
- No se documentan detalles de cuantización ni de despliegue en producción; requiere validación adicional antes de uso en producción.
- Etiquetas think: la model card menciona etiquetas `<reasoning>`/`<answer>`, no etiquetas think; el parseo de la salida debe adaptarse a ese formato.

## Enlaces

- Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-sft
- Variante LoRA: https://huggingface.co/YuvrajSingh9886/mathy-sft-lora
- Dataset de artefactos: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/sft/full
- Colección Mathy: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
