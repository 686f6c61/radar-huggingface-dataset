# THUSI-Lab/GameScaling-9B-S3

## Resumen

GameScaling-9B-S3 es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por THUSI-Lab en colaboración con miHoYo (Honkai AI R&D Team), la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. Se trata de un fine-tuning por entrenamiento continuado (continued pre-training) del modelo base Qwen/Qwen3.5-9B, orientado a la actuación como agente encarnado (embodied agent) en entornos de videojuego mediante control de teclado y ratón.

El modelo pertenece a la familia GameScaling, presentada en el artículo "Scaling in Games: Continued Pre-Training for Embodied Agents in Diverse Virtual Worlds" (ICLR 2027). La variante S3 corresponde a la etapa de entrenamiento más avanzada de la serie, con 9.409.813.744 parámetros totales y un repositorio de 18,8 GB en formato safetensors. Su relevancia radica en que aborda el problema de dotar a un modelo de lenguaje multimodal de la capacidad de percibir pantallas de juego y emitir acciones de teclado y ratón de forma coherente a lo largo de episodios multi-paso.

El modelo se distribuye bajo licencia Apache 2.0, con soporte únicamente para inglés según los metadatos del Hub, y está etiquetado para su uso con la librería transformers y el pipeline image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-9B, un transformer multimodal capaz de procesar entradas de imagen y texto y generar texto. GameScaling-9B-S3 se obtiene mediante continued pre-training sobre dicho modelo base, según indica la relación `finetune` en los metadatos del Hub. El pipeline declarado es `image-text-to-text`, lo que confirma que el modelo recibe observaciones visuales (capturas de pantalla de juego) junto con instrucciones en texto.

El entrenamiento se enmarca en el trabajo "Scaling in Games: Continued Pre-Training for Embodied Agents in Diverse Virtual Worlds", con afiliaciones de miHoYo, Tsinghua, UCAS, HKU, NUS y Pekín. La model card identifica la tarea como agente de juego y agente encarnado con control de teclado y ratón. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones técnicas concretas como decodificación especulativa o atención lineal. La variante S3 forma parte de una serie escalonada (S1, S3) con tamaños de 0.8B, 2B, 9B y 27B, lo que sugiere un estudio sistemático de escalado.

## Capacidades

- Percepción visual de entornos de juego: el modelo procesa capturas de pantalla como entrada (pipeline image-text-to-text) para interpretar el estado del juego.
- Generación de acciones de teclado y ratón: etiquetado explícitamente como `keyboard-mouse`, orientado a emitir comandos de control de entrada.
- Razonamiento multi-paso para agentes encarnados: diseñado para episodios de juego que requieren secuencias de acciones coherentes.
- Conversación multi-turno: la etiqueta `conversational` indica soporte de diálogo.
- Capacidad multimodal imagen-texto: herencia del modelo base Qwen3.5-9B.
- Capacidades de generación de texto y razonamiento general: heredadas del modelo base, aunque el fine-tuning está especializado en dominio de juego.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos (`language: en`).

## Casos de uso

- Agentes de juego automatizados: el modelo puede actuar como controlador de un agente encarnado que observa la pantalla del juego y emite acciones de teclado y ratón, adecuado por su entrenamiento específico en control de entrada y percepción visual.
- Investigación en agentes encarnados: sirve como modelo de referencia para estudiar el escalado de agentes en entornos virtuales, dado que forma parte de una serie con tamaños de 0.8B a 27B y etapas S1/S3.
- Evaluación de políticas de control en videojuegos: puede integrarse en pipelines de evaluación de agentes que miden la capacidad de completar tareas en distintos mundos virtuales.
- Generación de datos de interacción: el modelo puede producir trayectorias de acciones a partir de observaciones visuales, útiles para aumentar datasets de entrenamiento de agentes.
- Prototipado de asistentes de juego: para desarrollar asistentes que interpreten la pantalla y sugieran o ejecuten acciones al jugador, aprovechando la entrada multimodal.
- Investigación en continued pre-training multimodal: como caso de estudio de cómo el entrenamiento continuado sobre un modelo base de 9B mejora capacidades de agente sin cambiar la arquitectura.
- Benchmarking de modelos multimodales en dominio de juego: útil para comparar el rendimiento de modelos de 9B en tareas de percepción y control visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 9.409.813.744 parámetros, en precisión completa (fp32) se requerirían aproximadamente 37,6 GB; en bf16/fp16, unos 18,8 GB (coincide con el tamaño del repo); en cuantización de 8 bits, unos 9,4 GB; en 4 bits, unos 4,7 GB (estimaciones basadas en el número de parámetros, no en datos del autor).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría esperar que requiera GPUs con al menos 24 GB de VRAM en bf16 (por ejemplo, RTX 4090, A6000) o GPUs de datacenter (A100 40/80 GB, H100) para mayor throughput.
- Cabe en GPU de consumo: en bf16 no en GPUs de 16 GB; en cuantización de 4-8 bits podría caber en GPUs de consumo de 8-24 GB, aunque no se confirman variantes cuantizadas publicadas.
- Opciones de despliegue: la librería declarada es transformers; no se listan explícitamente soportes para vLLM, llama.cpp, Ollama o TGI. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameScaling-9B-S3 | 9,41B | no disponible | Agente de juego multimodal (image-text-to-text) | Apache 2.0 | Hugging Face (THUSI-Lab) |
| Qwen/Qwen3.5-9B (modelo base) | ~9B | no disponible | LLM multimodal generalista | no disponible en la informacion | Hugging Face (Qwen) |
| GameScaling-9B-S1 | ~9B (misma serie) | no disponible | Agente de juego, etapa S1 | Apache 2.0 | Hugging Face (THUSI-Lab) |
| GameScaling-27B-S1 | ~27B (misma serie) | no disponible | Agente de juego, tamaño mayor | Apache 2.0 | Hugging Face (THUSI-Lab) |

La comparativa directa con modelos de otros autores no está disponible en la información proporcionada. Dentro de la propia familia, S3 representa la etapa más avanzada frente a S1, y el tamaño 9B se sitúa entre las variantes de 0.8B/2B y la de 27B.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un fine-tuning de Qwen3.5-9B, podría heredar los sesgos del modelo base.
- Riesgo de alucinación: no se cuantifica; en tareas de agente visual, la interpretación errónea de la pantalla puede llevar a acciones incorrectas.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de inglés (`language: en`); la longitud de contexto no está disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3.5-9B, cuya licencia no se detalla en la información disponible.
- Caveats para producción: el modelo está especializado en dominio de juego (keyboard-mouse, embodied-agent) y no está pensado como asistente generalista; no se publican benchmarks que permitan estimar su rendimiento fuera de ese dominio. No se confirman variantes cuantizadas ni soporte en motores de inferencia distintos de transformers.
- Entrenamiento: no se detallan datos de entrenamiento ni técnicas de alineación (RLHF/DPO), lo que dificulta evaluar riesgos de comportamiento no deseado.

## Enlaces

- Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-9B-S3
- Artículo (arXiv): https://arxiv.org/abs/2610.28698
- Daily Paper en Hugging Face: https://huggingface.co/papers/2610.28698
- Repositorio GitHub: https://github.com/THUSI-Lab/GameScaling
- Página del proyecto: https://gamescaling.github.io
- Otros artículos referenciados en tags: arxiv:2611.30771, arxiv:2605.09965, arxiv:2611.18397
- Variantes de la familia: GameScaling-0.8B-S1, GameScaling-0.8B-S3, GameScaling-2B-S1, GameScaling-2B-S3, GameScaling-9B-S1, GameScaling-27B-S1 (bajo https://huggingface.co/THUSI-Lab/)
