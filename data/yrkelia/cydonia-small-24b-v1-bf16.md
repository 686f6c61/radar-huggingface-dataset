# Yrkelia/Cydonia-Small-24B-v1-bf16

## Resumen

Cydonia-Small-24B-v1-bf16 es un modelo de lenguaje publicado por Yrkelia en el Hub de Hugging Face, con identificador `Yrkelia/Cydonia-Small-24B-v1-bf16`. Se distribuye en formato safetensors y en precisión bfloat16, con metadatos que indican 23.572.403.200 parámetros de pesos (aproximadamente 23,6 mil millones) y un repositorio de 47,2 GB. El tag de arquitectura declarado es `mistral`, por lo que se trata presumiblemente de un transformer de tipo decoder-only de la familia Mistral, aunque no se detalla su configuración interna.

La model card es mínima: únicamente incluye la licencia Apache 2.0 y la nota «vision was not converted», que sugiere que el modelo podría derivar de una variante multimodal cuyo componente de visión no ha sido convertido o incluido en esta publicación. El modelo no registra descargas ni likes en el momento de la consulta y no tiene pipeline declarado.

Su relevancia práctica es limitada por la ausencia de documentación técnica: no hay información sobre datos de entrenamiento, longitud de contexto, idiomas soportados ni resultados de evaluación. Se trata, por tanto, de una publicación muy reciente (creada el 31 de diciembre de 2026) que un desarrollador solo podría adoptar tras validarla por su cuenta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Mistral (según tag del Hub; configuración interna no disponible) |
| Parametros totales | 23.572.403.200 (~23,6 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos publicados están en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

Otros datos del Hub: repositorio de 47,2 GB, pipeline no disponible, región `us`, creado el 2026-12-31T23:11:46Z y actualizado el 2026-12-31T23:21:53Z.

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura más allá del tag `mistral` asociado al repositorio, que apunta a una familia de transformers decoder-only con atención causal y normalización RMSNorm, sin que haya confirmación oficial en la información disponible. Tampoco se especifica si emplea atención con ventana deslizante, GQA ni ningún mecanismo híbrido.

Los datos de entrenamiento son desconocidos: no se indica el número de tokens, la composición del dataset ni si se aplicaron fases de RLHF, DPO o fine-tuning instructivo. La única pista técnica es la frase «vision was not converted», que sugiere un proceso de conversión de pesos desde un modelo base posiblemente multimodal, en el que el torso de visión se ha descartado. No se documenta ninguna innovación técnica adicional.

## Capacidades

- Generación de texto autoregresiva: capacidad esperable en un modelo de esta familia, aunque no verificada en la información disponible.
- Razonamiento, matemáticas y código: no disponibles; no hay benchmarks ni ejemplos que lo confirmen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles; la nota de la model card indica explícitamente que la visión no se ha convertido.

## Casos de uso

Dado que la documentación no describe capacidades verificadas, los siguientes escenarios son aplicaciones potenciales de un transformer decoder-only de ~24B parámetros, que deberían validarse con pruebas propias antes de llevarlos a producción:

- Generación de texto en pipelines de búsqueda aumentada (RAG): el modelo puede integrarse como generador en un sistema RAG con un servidor compatible con la API de OpenAI, pero la longitud de contexto no está documentada, por lo que habría que medirla empíricamente antes de diseñar la estrategia de troceado de documentos.
- Prototipado de asistentes conversacionales: al publicarse en bf16 y con licencia Apache 2.0, puede desplegarse sin restricciones comerciales en entornos de desarrollo para evaluar la calidad de las respuestas antes de comprometerse con un modelo documentado.
- Fine-tuning sobre dominio propio: sus ~23,6B parámetros y el formato safetensors facilitan el ajuste con frameworks como Hugging Face Transformers, PEFT o Axolotl, partiendo de una licencia permisiva que permite redistribuir derivados.
- Evaluación comparativa interna: puede usarse como línea base en pruebas ciegas frente a modelos de tamaño similar (por ejemplo, Mistral Small 3 o Qwen2.5-32B) para decidir si merece la pena adoptarlo.
- Generación de código en herramientas internas: si las pruebas confirman un rendimiento aceptable en código, podría servir como autocompletado o generador de fragmentos en editores y scripts internos, aunque no hay evidencia publicada de su calidad en HumanEval ni en tareas similares.
- Investigación sobre conversión de pesos multimodales: la nota «vision was not converted» lo convierte en un caso de estudio útil para quienes trabajan en pipelines de conversión de checkpoints entre arquitecturas o en la separación de torsos de visión y lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: el repositorio ocupa 47,2 GB, por lo que la carga completa en bf16 requiere del orden de 48 GB de VRAM, más el espacio de caché KV, que depende de la longitud de contexto (no documentada). Con cuantización a 8 bits se reduciría aproximadamente a la mitad (~24 GB) y a 4 bits a unos ~12-14 GB, pero no se han publicado versiones cuantizadas.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bf16 sin cuantizar; A6000/L40S de 48 GB al límite; dos RTX 4090 de 24 GB con tensor parallelism para bf16.
- GPU de consumo: no cabe en una única RTX 4090 (24 GB) en bf16; solo cabría con cuantización a 4 bits, cuya disponibilidad no está confirmada.
- Opciones de despliegue: al ser un checkpoint safetensors con tag `mistral`, es compatible con vLLM, TGI, SGLang y Transformers; para llama.cpp u Ollama haría falta una conversión previa a GGUF no publicada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Documentación | Disponibilidad |
|---|---|---|---|---|---|
| Cydonia-Small-24B-v1-bf16 | ~23,6B | No disponible | Apache 2.0 | Mínima (solo nota sobre visión) | Hugging Face, 0 descargas |
| Mistral Small 3 (24B) | ~24B | 32K (según documentación pública del autor original) | Apache 2.0 | Completa, con benchmarks | Hugging Face, ampliamente usado |
| Qwen2.5-32B | ~32B | 128K (según documentación pública) | Apache 2.0 (variantes) | Completa, con benchmarks | Hugging Face, ampliamente usado |

La comparación es aproximada: para Cydonia no hay contexto ni rendimiento publicados, por lo que solo se pueden contrastar tamaño y licencia. Cualquier comparación de calidad exigiría evaluaciones propias.

## Limitaciones y advertencias

- Ausencia total de documentación sobre datos de entrenamiento, composición del dataset y proceso de alineación, lo que impide evaluar sesgos conocidos.
- Riesgo de alucinación no caracterizado: no hay evaluaciones de fidelidad ni de tasas de error.
- Longitud de contexto e idiomas soportados desconocidos; no se puede asumir un buen rendimiento en castellano.
- La nota «vision was not converted» indica que no incluye capacidades de visión, pese a poder derivar de un modelo multimodal.
- Licencia Apache 2.0: permite uso comercial y redistribución, pero el usuario asume toda la responsabilidad sobre el cumplimiento y sobre los datos de entrenamiento subyacentes, que el autor no detalla.
- Publicación sin tracción (0 descargas, 0 likes) y con menos de una hora entre creación y última actualización: no hay evidencia de que los pesos hayan sido validados por terceros.
- No se han publicado cuantizaciones GGUF ni versiones adaptadas a llama.cpp/Ollama, lo que limita su uso en hardware de consumo.
- Para producción se recomienda tratarlo como modelo experimental y someterlo a evaluaciones propias antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Yrkelia/Cydonia-Small-24B-v1-bf16
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
