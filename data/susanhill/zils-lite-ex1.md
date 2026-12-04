# SusanHill/zils-lite-ex1

## Resumen

zils-lite-ex1 es un ajuste fino mediante LoRA sobre el modelo Qwen/Qwen3.5-0.8B, desarrollado por el usuario SusanHill bajo el paraguas del proyecto "zils". Se trata de un modelo especializado en tareas de decisión: el autor lo describe como un "soup body" de la variante d3-lite, entrenado sobre ítems de decisión de split público que abarcan tool calling, razonamiento, análisis de sentimiento y emoción, inferencia de lenguaje natural y recuperación de información. Con 852.985.920 parámetros, es un modelo compacto pensado para clasificación y toma de decisiones más que para generación abierta de propósito general.

El modelo parte de la arquitectura Qwen3.5 (etiquetada como `qwen3_5` en los metadatos), lo que implica un transformer denso de la familia Qwen con capacidades multilingües heredadas del modelo base. El ajuste LoRA se aplica sobre el modelo completo, y el resultado se distribuye en formato safetensors con código personalizado (`custom_code`), lo que obliga a confiar en la implementación del autor para cargarlo. La licencia Apache-2.0 facilita su uso comercial, aunque la ausencia de una model card detallada y de benchmarks publicados limita seriamente la evaluación rigurosa de su rendimiento real.

La relevancia de este modelo es acotada: se publica con 26 descargas y sin likes, en un repositorio de 1,7 GB, y no incluye información sobre idiomas soportados, pipeline ni resultados de evaluación. Es un artefacto de investigación de nicho, útil potencialmente para experimentar con ajustes LoRA sobre Qwen3.5-0.8B en tareas de clasificación, pero no recomendable como componente de producción sin una validación independiente exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, etiqueta `qwen3_5`); ajuste fino LoRA sobre Qwen/Qwen3.5-0.8B |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con `custom_code`, requiere código del repositorio para cargar) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA sobre Qwen/Qwen3.5-0.8B, un transformer denso de aproximadamente 853 millones de parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La model card menciona que el ajuste se realizó sobre "public train-split decision items", lo que sugiere un conjunto de datos orientado a tareas de clasificación y decisión más que a generación libre.

La composición declarada del entrenamiento abarca cinco bloques: tool calling (Glaive), razonamiento (SIQA, PIQA, CSQA, GSM8K, BIG-bench), artes (emoción, ironía, sarcasmo, sentimiento), lenguaje (MNLI, ANLI, RTE, STS-B) y recuperación (20 Newsgroups, Banking77, QNLI, CLINC). Esta mezcla indica un enfoque multi-tarea sobre benchmarks de clasificación y razonamiento, no sobre diálogo abierto. El término "soup body" sugiere una combinación de pesos o checkpoints, aunque no se detalla la metodología de fusión. No se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación y decisión multi-tarea: el entrenamiento sobre MNLI, ANLI, RTE, STS-B, Banking77, CLINC y 20 Newsgroups apunta a capacidades de inferencia de lenguaje natural, similitud semántica, clasificación de intenciones y categorización de textos.
- Tool calling: el ajuste sobre el dataset Glaive sugiere soporte para invocación de funciones y selección de herramientas, aunque no se documenta el formato exacto de las llamadas.
- Razonamiento de sentido común y matemático básico: entrenado sobre SIQA, PIQA, CSQA, GSM8K y BIG-bench, lo que indica capacidad para resolver preguntas de sentido común y problemas aritméticos sencillos.
- Análisis de emoción, ironía, sarcasmo y sentimiento: el bloque de "artes" del entrenamiento sugiere capacidades de clasificación afectiva y detección de figuras retóricas.
- Capacidades multilingües: no disponibles explícitamente; se heredarían del modelo base Qwen3.5-0.8B, pero no se confirma.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Clasificación de intenciones en asistentes conversacionales: el ajuste sobre Banking77 y CLINC permite etiquetar consultas de usuario en categorías predefinidas, adecuado para enrutamiento de tickets o chatbots de dominio cerrado.
- Filtrado y moderación de sentimiento en redes sociales: el entrenamiento sobre tareas de emoción, ironía y sarcasmo lo hace apto para pipelines de análisis de opinión, aunque requiere validación previa por la falta de benchmarks.
- Selección de herramientas en agentes: el ajuste sobre Glaive permite usar el modelo como componente de decisión para elegir qué función invocar en un agente multi-herramienta, con un coste computacional muy bajo gracias a sus 853 millones de parámetros.
- Clasificación de documentos y noticias: el entrenamiento sobre 20 Newsgroups y QNLI lo orienta a tareas de categorización temática y verificación de implicación textual.
- Resolución de preguntas de sentido común en entornos educativos: SIQA, PIQA y CSQA lo hacen candidato para sistemas de tutoría que requieran responder preguntas de conocimiento cotidiano.
- Razonamiento aritmético básico en asistentes financieros simples: el ajuste sobre GSM8K permite abordar problemas matemáticos de primaria, útil para calculadoras conversacionales o validación de operaciones.
- Experimentación académica con LoRA sobre Qwen3.5: sirve como punto de partida para investigadores que quieran reproducir o extender ajustes de bajo rango sobre modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 2 y 3 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,9 GB para pesos; en 4 bits, unos 0,5 GB (aunque no se distribuyen variantes cuantizadas oficiales).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no aportan ventaja significativa por el tamaño reducido del modelo.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU dedicadas de los últimos años, e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: al requerir `custom_code`, es necesario cargar el modelo con `trust_remote_code=True` en Transformers; no se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI sin conversión previa a GGUF.
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera una latencia de decodificación de pocos milisegundos por token en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-lite-ex1 | 853 M | No disponible | Apache-2.0 | Hugging Face, 26 descargas | Ajuste LoRA especializado en decisión; requiere `custom_code` |
| Qwen/Qwen3.5-0.8B | ~800 M | No disponible | Apache-2.0 (según modelo base) | Hugging Face, ampliamente disponible | Modelo base sin ajuste; propósito general |
| Qwen2.5-0.5B | 494 M | 32 768 tokens (típico en la familia Qwen2.5) | Apache-2.0 | Hugging Face, muy popular | Alternativa consolidada de tamaño similar con ecosistema maduro |
| SmolLM2-1.7B | 1 700 M | 8 192 tokens (típico) | Apache-2.0 | Hugging Face, muy popular | Mayor tamaño, orientado a generación general |

La comparación directa es difícil porque zils-lite-ex1 no publica métricas. Frente al modelo base Qwen3.5-0.8B, la diferencia es el ajuste LoRA multi-tarea; frente a alternativas consolidadas como Qwen2.5-0.5B o SmolLM2, carece de documentación y comunidad que respalden su uso en producción.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay métricas publicadas que permitan evaluar su rendimiento real frente a alternativas.
- Sesgos desconocidos: al entrenarse sobre datasets públicos (Glaive, BIG-bench, 20 Newsgroups, etc.), hereda los sesgos de esos corpus, pero no se documenta ningún análisis al respecto.
- Riesgo de alucinación: como todo modelo generativo de 853 millones de parámetros, puede producir respuestas plausibles pero incorrectas, especialmente en tareas abiertas.
- Idiomas no confirmados: la model card no especifica idiomas soportados; no se debe asumir multilingüismo sin validación.
- Dependencia de `custom_code`: la carga requiere confiar en el código del autor (`trust_remote_code=True`), lo que introduce un riesgo de seguridad en entornos de producción.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que impide planificar su uso en tareas de contexto largo.
- Madurez del repositorio: 26 descargas, 0 likes y una model card mínima indican un artefacto de investigación sin validación comunitaria.
- Licencia Apache-2.0: permite uso comercial, pero el usuario debe verificar que el modelo base Qwen3.5-0.8B mantiene la misma licencia y que el código personalizado no impone restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/SusanHill/zils-lite-ex1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset Glaive (tool calling): no disponible en la informacion proporcionada
- Paper o blog del proyecto zils: no disponible en la informacion proporcionada
