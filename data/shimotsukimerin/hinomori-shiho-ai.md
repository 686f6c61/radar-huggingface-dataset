# shimotsukimerin/hinomori-shiho-ai

## Resumen

Hinomori Shiho AI es un ajuste fino (LoRA fusionado en bf16) del modelo base `google/gemma-4-E4B-it` de Google, publicado por el usuario shimotsukimerin en Hugging Face. Su objetivo es simular conversacionalmente al personaje Hinomori Shiho, bajista de la banda Leo/need en el videojuego *Project SEKAI: Colorful Stage! feat. Hatsune Miku*, respondiendo en inglés y japonés con la personalidad, el tono y el conocimiento del personaje.

El modelo se presenta como un experimento amateur ("beginner attempt") y su propio autor advierte de que es "functionable" y que no debe esperarse un rendimiento alto. Aun así, es relevante como ejemplo temprano de fine-tuning de Gemma 4 en variantes E4B orientado a role-play de personajes, con cuantizaciones GGUF listas para usar en Ollama o LM Studio y un cliente de chat con memoria publicado en GitHub.

El repositorio ocupa 13,4 GB e incluye pesos en safetensors y dos cuantizaciones GGUF (Q8_0 de ~7,43 GB y Q4_K_M de ~4,93 GB). El recuento de parámetros no está verificado en Hugging Face, por lo que no se infiere tamaño a partir de él; el nombre "E4B" corresponde a la nomenclatura del modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/gemma-4-E4B-it); ajuste mediante LoRA en bf16 sobre las proyecciones del backbone de lenguaje |
| Parametros totales | no disponible (recuento sin verificar; denominacion E4B del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF, ~7,43 GB) y Q4_K_M (GGUF, ~4,93 GB) |
| Idiomas soportados | ingles (en), japones (ja) |
| Licencia | no disponible en la ficha del repositorio; el autor indica que el modelo base es Apache 2.0 y que el fine-tune es no comercial y hecho por fans |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un modelo instruido de Google con soporte multimodal (la model card menciona módulos de visión y audio en el modelo base), aunque este fine-tune solo ajusta el backbone lingüístico. El ajuste se realizó con LoRA en bf16 con rango `r=16` y `lora_alpha=32`, aplicado únicamente a las proyecciones del backbone de lenguaje y excluyendo explícitamente los módulos de visión y audio. No se especifica si el LoRA se fusionó en los pesos finales, aunque el autor habla de "Full `bf16` LoRA".

El conjunto de entrenamiento consta de 1.888 ejemplos bilingües balanceados (944 en inglés y 944 en japonés), de los cuales 591 son conversaciones multi-turno. Los datos proceden de historias secundarias de cartas de Shiho, conversaciones de área, la historia principal de Leo/need, así como preguntas y respuestas sobre el lore y conversaciones casuales uno a uno. El entrenamiento duró 2 épocas con programación de tasa de aprendizaje coseno (`lr=2e-4`, `warmup_steps=45`) y alcanzó una pérdida final de entrenamiento de aproximadamente 0,51. No se mencionan fases de RLHF, DPO ni datos adicionales de preentrenamiento.

## Capacidades

- Generación de texto conversacional en inglés y japonés, manteniendo el personaje de Hinomori Shiho.
- Role-play con personalidad definida: calmada, directa, seria con la música y algo estoica, con preferencias conocidas (ramen, hamburg steak, bajo) y aversiones (tofu, intromisiones).
- Conversaciones multi-turno, con 591 ejemplos multi-turno en el dataset de entrenamiento.
- Respuesta adaptada al idioma del usuario (inglés o japonés) según el prompt de sistema recomendado.
- Integración con clientes de chat locales con memoria (cliente publicado en GitHub por el autor).
- No está documentado en la información disponible el soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo "thinking". El modelo base Gemma 4 E4B es multimodal, pero este fine-tune excluye visión y audio.

## Casos de uso

- Chat de personaje en local: desplegar el GGUF Q4_K_M en Ollama o LM Studio y mantener conversaciones en inglés o japonés con la personalidad de Shiho, usando el prompt de sistema recomendado y los parámetros de muestreo indicados (temperature 0.6, top_p 0.85, repeat_penalty 1.1).
- Asistente de práctica de conversación bilingüe: útil para practicar japonés coloquial o inglés conversacional simulando un personaje con tono concreto, aprovechando el entrenamiento balanceado (944 ejemplos por idioma).
- Integración en proyectos de fans de Project SEKAI: usar el modelo como personaje de chat en aplicaciones comunitarias, bots de Discord o demos web con el cliente de memoria del autor.
- Evaluación de técnicas de fine-tuning de personajes: sirve como referencia reproducible de un LoRA de rango 16 sobre Gemma 4 E4B con 1.888 ejemplos y una receta de hiperparámetros documentada (2 épocas, lr 2e-4, warmup 45, pérdida final ~0,51).
- Prototipado de chat con contexto de personaje: probar la adherencia al personaje con distintos prompts de sistema y parámetros de muestreo para estudiar el efecto del prompt sobre el mantenimiento de carácter.
- Uso educativo en entornos con recursos limitados: el GGUF Q4_K_M (~4,93 GB) permite ejecutar el modelo en equipos de 8–16 GB de RAM, lo que lo hace accesible para pruebas de estudiantes o desarrolladores sin GPU dedicada.
- Base para experimentos de memoria conversacional: el cliente local con memoria publicado en GitHub permite estudiar cómo se comporta el personaje con historial persistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no se han publicado medidas. Según los tamaños de los archivos GGUF del propio repositorio, Q4_K_M ocupa ~4,93 GB y Q8_0 ~7,43 GB; el autor recomienda Q4_K_M para sistemas de 8–16 GB de RAM y Q8_0 para 24–32 GB de RAM. No se indica requisito de VRAM para los safetensors en bf16.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No se especifica. El autor orienta el uso a RAM del sistema (Ollama y LM Studio), no a GPU concreta.
- Opciones de despliegue: Ollama (con `Modelfile` incluido en el repositorio), LM Studio, y presumiblemente llama.cpp por el formato GGUF; compatible con endpoints (tag `endpoints_compatible`) y pipeline de `text-generation`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | hinomori-shiho-ai | google/gemma-4-E4B-it | no disponible |
|---|---|---|---|
| Parametros | no disponible (E4B del base) | E4B (nomenclatura oficial) | — |
| Contexto | no disponible | no disponible en la info | — |
| Rendimiento | sin benchmarks publicados | sin datos en la info | — |
| Licencia | no disponible; uso no comercial según el autor | Apache 2.0 | — |
| Idiomas | en, ja | en, ja (según model card) | — |
| Formato | safetensors, GGUF | safetensors, GGUF | — |
| Uso previsto | role-play de personaje (fan-made) | asistente general multimodal | — |

No se han identificado en la información disponible otros modelos comparables de la misma categoría (fine-tunes de personajes sobre Gemma 4 E4B); por tanto, la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Es un modelo amateur: el autor describe el resultado como "functionable" y advierte de que no se debe esperar mucho rendimiento.
- Riesgo de alucinación: al ser un ajuste fino sin benchmarks ni evaluaciones publicadas, no hay medición de fidelidad factual ni de coherencia en conversaciones largas.
- Limitaciones de conocimiento: el ajuste se centra en el personaje de Shiho y su lore; el conocimiento y las capacidades generales del modelo base pueden degradarse tras el fine-tuning.
- Idiomas: solo inglés y japonés; no hay soporte documentado de español.
- Licencia y uso comercial: la licencia del repositorio figura como no disponible; el autor declara que el modelo es no oficial, no comercial y hecho por fans. El modelo base es Apache 2.0, pero las restricciones del fine-tune deben verificarse antes de cualquier uso comercial.
- Propiedad intelectual: Hinomori Shiho y Project SEKAI pertenecen a SEGA, Colorful Palette y Crypton Future Media; el uso del personaje está sujeto a las políticas de los titulares.
- El prompt de sistema recomendado fue generado con ayuda de IA según el propio autor, con orientación a datos de Sekaipedia; su calidad de referencia es discutible.
- Visión y audio excluidos del entrenamiento aunque el modelo base sea multimodal: no deben esperarse capacidades multimodal.
- No se documentan evaluaciones de seguridad, sesgos ni filtros de contenido para uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shimotsukimerin/hinomori-shiho-ai
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de GitHub (código, scripts de dataset y cliente local con memoria): https://github.com/shimotsukimerin/hinomori-shiho-ai
- Otros enlaces relevantes (papers, blogs, demos): no disponible en la información proporcionada.
