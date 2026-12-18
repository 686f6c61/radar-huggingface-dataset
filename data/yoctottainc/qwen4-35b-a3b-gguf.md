# Yoctottainc/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Yoctottainc. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones de parámetros activos por token, según indica el sufijo "A3B" del nombre. El repositorio incluye una cuantización principal Q4_K_M de 36,0 GB y una cabeza opcional de multi-token prediction (MTP) cuantizada en Q8_0 de 2,0 GB para decodificación especulativa.

La relevancia de esta ficha radica en que la cuantización está optimizada específicamente para el motor freeToken-rs (`ft`), que soporta ejecución en Metal, CUDA y CPU. El autor reporta pruebas en producción sobre un Apple M4 Pro con 64 GB de RAM, gestionando 8 conversaciones concurrentes a más de 15 tokens por segundo con contextos de hasta 96k tokens. La licencia es Apache-2.0, heredada del modelo base.

Los metadatos del Hub indican un total de 55.518.065.792 parámetros en los pesos completos, lo que sugiere que el modelo base tiene más parámetros de los que sugiere el nombre comercial "35B". No se dispone de información sobre el desarrollador original del modelo base más allá de la organización Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), según el sufijo A3B del nombre |
| Parametros totales | 55.518.065.792 (según metadatos del Hub); 35B nominales según el nombre |
| Parametros activos | Aproximadamente 3B (según el sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | Hasta 96k tokens (reportado en pruebas del autor) |
| Tipos de cuantizacion | Q4_K_M (modelo principal), Q8_0 (cabeza MTP), con pesos en q4_K, q6_K, bf16 y f32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base más allá de que se trata de un modelo de la familia Qwen4 con configuración MoE (35B totales, 3B activos). No se especifica el número de capas, dimensiones de atención, número de expertos ni el mecanismo de enrutamiento. Tampoco se documentan los datos de entrenamiento: número de tokens, composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similares.

La innovación técnica destacable de esta publicación es la inclusión de una cabeza de multi-token prediction (MTP) cuantizada en Q8_0, que permite decodificación especulativa. Esta cabeza se usa de forma opcional junto al modelo principal para acelerar la generación. La cuantización emplea exclusivamente tipos q4_K, q6_K, bf16 y f32, lo que garantiza compatibilidad con los motores Metal y CUDA de freeToken-rs, así como con ejecución en CPU.

## Capacidades

- Generación de texto conversacional (el tag "conversational" está presente en los metadatos).
- Razonamiento y generación de código: capacidades esperables de la familia Qwen4, aunque no documentadas explícitamente en la model card.
- Decodificación especulativa mediante la cabeza MTP opcional, que acelera la inferencia.
- Soporte de contextos largos: hasta 96k tokens según las pruebas del autor.
- Ejecución en múltiples backends: Metal (Apple Silicon), CUDA (GPU NVIDIA) y CPU.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling y modo agente: no documentados en la model card.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contextos de hasta 96k tokens, lo que permite mantener historiales largos de interacción sin truncar. El autor reporta 8 chats concurrentes a más de 15 tok/s en un M4 Pro de 64 GB, un escenario realista para despliegues de soporte en local.
- Asistente de código en local: al ser un MoE con solo ~3B parámetros activos, la inferencia es más rápida que un modelo denso de 35B, lo que lo hace adecuado para autocompletado y generación de código en estaciones de trabajo con GPU consumer o Apple Silicon.
- Procesamiento de documentos largos: la ventana de 96k tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada.
- Despliegue en entornos con privacidad estricta: al ejecutarse en local con freeToken-rs (Metal/CUDA/CPU), los datos no salen del dispositivo, lo que encaja en sectores regulados como sanidad o legal.
- Prototipado rápido de agentes conversacionales: la compatibilidad con endpoints y el formato GGUF permiten integrarlo en pipelines existentes con `ft pull` y `ft run` sin infraestructura adicional.
- Investigación en decodificación especulativa: la cabeza MTP incluida permite experimentar con técnicas de aceleración de inferencia y medir su impacto en latencia y throughput.
- Evaluación de cuantizaciones: el repositorio sirve como referencia para comparar calidad y rendimiento de Q4_K_M frente al modelo base en bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es cualitativo: 8 conversaciones concurrentes a 15+ tok/s cada una en un Apple M4 Pro con 64 GB de RAM y contexto de hasta 96k tokens.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo principal Q4_K_M ocupa 36,0 GB, por lo que se necesitan al menos ~38-40 GB de memoria unificada o VRAM para cargarlo completo. La cabeza MTP añade 2,0 GB adicionales.
- GPU recomendadas: el autor probó en Apple M4 Pro con 64 GB de memoria unificada. Para CUDA se requiere una GPU con al menos 40 GB de VRAM (A100 40GB, A100 80GB, H100, RTX 6000 Ada) para cargar el modelo completo en Q4_K_M.
- GPU consumer: no cabe en GPUs consumer de 24 GB (RTX 4090, RTX 3090) en Q4_K_M completo; sería necesario usar cuantizaciones más agresivas no incluidas en este repositorio o descarga parcial con offloading a RAM.
- Opciones de despliegue: freeToken-rs (`ft pull qwen4:35b-a3b`, `ft run qwen4:35b-a3b`) en Metal, CUDA y CPU. Al ser GGUF, es potencialmente compatible con llama.cpp y Ollama, aunque el autor solo documenta freeToken.
- Latencia y throughput: 15+ tok/s por conversación con 8 concurrentes en M4 Pro 64 GB. No se reportan latencias para CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF (este) | 35B nominales / ~3B activos (55,5B según Hub) | Hasta 96k (reportado) | Apache-2.0 | GGUF en HF, optimizado para freeToken |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales / ~3B activos | No disponible | Apache-2.0 | Pesos originales en HF |
| Alternativas MoE de tamaño similar | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con alternativas concretas de otros fabricantes (como Mixtral, DeepSeek o Llama MoE) sin inventar datos. La comparativa se limita al modelo base del que deriva esta cuantización.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, composición del dataset de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinación: no evaluado en la información disponible; como cualquier modelo generativo, existe riesgo en tareas factuales.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución, pero se deben respetar los términos de la licencia del modelo base Qwen/Qwen4-35B-A3B.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo base en bf16; no se han publicado evaluaciones comparativas de calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación comunitaria.
- El despliegue está documentado únicamente para freeToken-rs; la compatibilidad con llama.cpp u Ollama no está verificada por el autor.
- El tamaño real de los pesos (55,5B parámetros según el Hub) difiere del nombre comercial "35B", lo que puede afectar a las estimaciones de memoria y rendimiento.
- La cabeza MTP es opcional; sin ella se pierde la aceleración por decodificación especulativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Yoctottainc/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor freeToken-rs: https://github.com/surajbhan/freeToken-rs
