# svdhub/ReadyArt_Dark-Scarlett-27B-v2.0_LoRA

## Resumen

ReadyArt_Dark-Scarlett-27B-v2.0_LoRA es un adaptador LoRA extraído mediante descomposición en valores singulares (SVD) del modelo completo ReadyArt/Dark-Scarlett-27B-v2.0, que a su vez es un finetune de Qwen/Qwen3.8-27B. Lo publica el usuario svdhub en Hugging Face bajo licencia Apache 2.0. El propósito del adaptador es reproducir el comportamiento del modelo original (orientado a roleplay conversacional para adultos) sin necesidad de descargar los pesos completos del modelo base.

El artefacto tiene un tamaño de repositorio de 1,3 GB y se distribuye en formato safetensors con la librería PEFT, con un rango declarado de 128 en la extracción SVD. Al ser un adaptador, requiere cargar por separado el modelo base Qwen/Qwen3.8-27B para poder utilizarse; no es un modelo autónomo.

La relevancia de esta ficha es limitada y muy específica: se trata de un adaptador de nicho, sin descargas ni likes en el momento de la consulta, sin pipeline declarado y con etiquetas que lo marcan explícitamente como contenido para adultos (nsfw, adult-content, explicit, unaligned, not-for-all-audiences). No dispone de información pública sobre evaluación, idiomas o rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Qwen/Qwen3.8-27B; extracción SVD a rango 128 |
| Parametros totales | No disponible (el adaptador ocupa 1,3 GB en safetensors; los parámetros del modelo base no se detallan en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.8-27B, sin dato explícito) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA obtenido por SVD a rango 128 a partir del modelo ReadyArt/Dark-Scarlett-27B-v2.0, que es un finetune de Qwen/Qwen3.8-27B. La model card no detalla la arquitectura interna del modelo base más allá de su identificador, ni el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se especifica la configuración exacta de la extracción SVD (matrices U, V, escalado) más allá del rango.

No hay información sobre innovaciones técnicas adicionales (atención lineal, decodificación especulativa, modos de razonamiento) ni sobre el proceso de destilación o fusión que dio lugar al modelo original. Todo lo relativo a entrenamiento debe considerarse no disponible.

## Capacidades

- Generación de texto conversacional orientada a roleplay, según las etiquetas del repositorio (roleplay, conversational, instruct).
- Contenido explícito para adultos: el repositorio está etiquetado como nsfw, adult-content, explicit, mature y erp (erotic roleplay).
- Comportamiento "unaligned": la etiqueta sugiere que el modelo no aplica los filtros de alineación habituales del modelo base, aunque no se documenta el alcance exacto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Roleplay conversacional para adultos: el adaptador está diseñado específicamente para mantener personajes y conversaciones multi-turno de temática explícita, aprovechando el contexto del modelo base Qwen3.8-27B.
- Prototipado de personajes: permite experimentar con variaciones de personalidad sobre el mismo modelo base cargando distintos adaptadores LoRA sin duplicar los pesos completos.
- Investigación sobre alineación y contenido no filtrado: útil para estudiar cómo se comporta un modelo "unaligned" en entornos controlados y con fines de análisis de seguridad.
- Evaluación de técnicas de extracción SVD: el adaptador sirve como caso práctico para comparar la fidelidad de un LoRA extraído a rango 128 frente al finetune completo del que procede.
- Despliegue con requisitos de almacenamiento reducidos: al ocupar 1,3 GB, permite distribuir el comportamiento del finetune sin transferir los pesos completos del modelo de 27B.
- Generación creativa de ficción: escritura de narrativa adulta con coherencia de personaje, siempre que se cumplan los requisitos legales y de edad en el despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 1,3 GB en disco; la VRAM necesaria depende enteramente del modelo base Qwen/Qwen3.8-27B.
- Para un modelo denso de 27B en precisión fp16 se estiman del orden de 54 GB de VRAM solo para pesos, más caché KV; en cuantización de 8 bits bajaría a unos 27 GB y en 4 bits a unos 14-16 GB, estimaciones orientativas no confirmadas por el autor.
- GPU recomendadas para fp16: A100 80 GB, H100 80 GB o configuraciones multi-GPU. Para cuantización 4 bits podría caber en una RTX 4090 (24 GB) o RTX 3090, siempre con margen para el contexto.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador sobre el modelo base; vLLM y TGI admiten adaptadores LoRA en algunos casos, aunque la compatibilidad concreta con este artefacto no está documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ReadyArt_Dark-Scarlett-27B-v2.0_LoRA (este) | Adaptador sobre 27B (rango 128) | No disponible | Apache 2.0 | safetensors (PEFT) | Extraído por SVD del finetune completo |
| ReadyArt/Dark-Scarlett-27B-v2.0 | 27B (modelo completo) | No disponible | No disponible en la información | No disponible | Modelo original del que se extrae el adaptador |
| Qwen/Qwen3.8-27B | 27B | No disponible | No disponible en la información | No disponible | Modelo base; comportamiento alineado por defecto |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Contenido para adultos: el repositorio está marcado como not-for-all-audiences, nsfw y explicit; no debe desplegarse en entornos accesibles a menores ni sin control de edad.
- Comportamiento "unaligned": la ausencia de alineación puede implicar respuestas sin filtros de seguridad, con riesgo de contenido ofensivo, ilegal o dañino.
- Riesgo de alucinación: no evaluado; al ser un finetune de roleplay, la fidelidad factual puede ser menor que la del modelo base.
- Idiomas y contexto: no documentados; no se garantiza un rendimiento multilingüe ni una ventana de contexto concreta.
- Dependencia del modelo base: el adaptador no funciona de forma autónoma; requiere Qwen/Qwen3.8-27B y la configuración PEFT adecuada.
- Licencia Apache 2.0: permite uso comercial, pero el despliegue de contenido explícito está sujeto a la legislación aplicable y a las políticas de la plataforma de destino.
- Sin métricas ni validación pública: cero descargas y cero likes en el momento de la consulta; no hay evidencia de calidad ni de estabilidad en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/svdhub/ReadyArt_Dark-Scarlett-27B-v2.0_LoRA
- Modelo original: https://hf.co/ReadyArt/Dark-Scarlett-27B-v2.0
- Modelo base: https://hf.co/Qwen/Qwen3.8-27B
