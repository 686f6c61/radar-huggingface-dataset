# pandakingpunc/megazeka-dikte-tr-GGUF

## Resumen

Megazeka-Dikte v1.4 es un modelo de lenguaje especializado en el post-procesamiento de dictados en turco. Su función concreta es limpiar el texto que herramientas de reconocimiento automático del habla (ASR) como Whisper transcriben: elimina muletillas y repeticiones, resuelve autocorrecciones del hablante (conservando la última versión), y aplica puntuación y ortografía correctas sin alterar el significado, el tono ni la información del original. Está desarrollado por el usuario pandakingpunc y se distribuye en formato GGUF cuantizado para su uso con llama.cpp.

El modelo parte de la base Qwen3.5-4B (en su variante de Unsloth) y se ha afinado mediante LoRA (versión v1.4), cuyos pesos se han fusionado con la base para producir un único archivo `megazeka-dikte-v1.4-q4_k_m.gguf` de aproximadamente 2,8 GB. Con 4.326.350.848 parámetros totales, es un modelo compacto pensado para ejecutarse localmente, incluso en equipos de consumo, como parte de una aplicación de escritorio para Windows que combina Whisper para la transcripción y este modelo para la limpieza del texto.

Su relevancia radica en su especialización vertical: no es un modelo de propósito general, sino un limpiador de dictados con instrucciones de sistema muy definidas, temperatura 0 y modo de pensamiento desactivable mediante `enable_thinking`. Está publicado bajo licencia MIT (la base Qwen3.5-4B conserva Apache-2.0), lo que permite uso comercial y modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, no se detalla la variante exacta en la informacion disponible) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: `megazeka-dikte-v1.4-q4_k_m.gguf`) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT (la base Qwen3.5-4B conserva Apache-2.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA (v1.4) sobre la base Qwen3.5-4B de Unsloth. Los pesos del adaptador LoRA se han fusionado con el modelo base para generar un único archivo GGUF cuantizado en Q4_K_M. No se especifica en la informacion disponible la arquitectura interna exacta de la base (tipo de atención, número de capas, dimensión oculta) ni la longitud de contexto nativa.

El entrenamiento se realizó sobre el dataset `pandakingpunc/megazeka-dikte-tr-pairs`, un conjunto de pares de dictados (texto crudo transcrito y texto limpio) en turco. No se detalla el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación destacable no es arquitectónica sino funcional: el modelo está condicionado por un prompt de sistema muy específico que define la tarea de limpieza (eliminar rellenos, resolver autocorrecciones, corregir puntuación y ortografía) y admite la inclusión de notas del usuario para desambiguar términos técnicos o nombres propios. Además, soporta el parámetro `enable_thinking` del template de chat para activar o desactivar el modo de razonamiento.

## Capacidades

- Generación de texto especializada en limpieza de dictados en turco.
- Eliminación de muletillas, rellenos y repeticiones en transcripciones ASR.
- Resolución de autocorrecciones del hablante (conserva la última versión expresada).
- Corrección de puntuación y ortografía sin alterar el significado ni el tono.
- Incorporación de notas del usuario (por ejemplo, "Klod Kod" → "Claude Code") para desambiguar términos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está diseñado para una tarea de un solo paso.
- Capacidades multilingües: limitadas al turco según la etiqueta de idioma.
- Modo de pensamiento (`enable_thinking`) activable o desactivable mediante `chat_template_kwargs`.
- Compatible con endpoints OpenAI (`/v1/chat/completions`).

## Casos de uso

- Post-procesamiento de dictados con Whisper: la aplicación Megazeka-Dikte App transcribe audio con Whisper y pasa el texto crudo a este modelo para obtener una versión limpia y con puntuación, adecuada para documentos o correos.
- Integración en flujos de trabajo de oficina: usuarios que dictan notas, correos o informes por micrófono y necesitan un texto publicable sin editar manualmente.
- Limpieza de transcripciones de reuniones: el modelo elimina repeticiones y muletillas típicas del habla espontánea, manteniendo la información y el tono original.
- Desambiguación de términos técnicos mediante notas del sistema: se pueden añadir pares de corrección (por ejemplo, nombres de herramientas o marcas) para que el modelo normalice la transcripción.
- Automatización de la corrección ortográfica y de puntuación en turco: útil en pipelines que reciben texto ASR y necesitan una capa de normalización antes de almacenarlo o analizarlo.
- Despliegue local en Windows: gracias a su tamaño (2,8 GB en Q4_K_M) y a llama.cpp, puede ejecutarse en equipos de consumo sin depender de servicios en la nube, lo que resulta adecuado para aplicaciones de privacidad sensible.
- Prototipado de asistentes de voz en turco: sirve como componente de limpieza en cadenas ASR → LLM → TTS para asistentes conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 2,8 GB; se recomienda al menos 4 GB de VRAM o memoria unificada para cargar el modelo con margen para el contexto.
- GPU recomendadas: no se especifican en la informacion disponible; por tamaño, cualquier GPU con 4-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060) debería poder ejecutarlo.
- Cabe en GPU de consumo: sí, el archivo Q4_K_M de 2,8 GB es apto para GPUs de consumo con suficiente VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), con compatibilidad con la API OpenAI en `/v1/chat/completions`. No se mencionan vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la informacion proporcionada. Se trata de un ajuste fino especializado en una tarea concreta (limpieza de dictados en turco) sobre Qwen3.5-4B, por lo que su comparación natural sería con el modelo base sin ajustar o con otros limpiadores de ASR, pero no se aportan datos de rendimiento ni de alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato | Especializacion |
|---|---|---|---|---|---|
| Megazeka-Dikte v1.4 | 4.326.350.848 | no disponible | MIT (base Apache-2.0) | GGUF | Limpieza de dictados en turco |
| Qwen3.5-4B (base) | ~4B | no disponible | Apache-2.0 | safetensors / GGUF | Propósito general |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en turco; no se garantiza un comportamiento correcto en otros idiomas.
- Diseñado para una tarea concreta (limpieza de dictados); su uso como modelo de propósito general no está validado y probablemente dé resultados pobres.
- Riesgo de alucinación: aunque el prompt de sistema pide no añadir información nueva, no se han publicado evaluaciones que cuantifiquen la fidelidad al texto original.
- No se dispone de información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- La longitud de contexto no está documentada; dictados muy largos podrían truncarse o degradar la calidad.
- La licencia MIT permite uso comercial, pero la base Qwen3.5-4B conserva Apache-2.0, cuyos términos deben respetarse.
- Solo se publica una cuantización (Q4_K_M); no hay variantes de mayor o menor precisión.
- El modelo depende de un prompt de sistema específico para funcionar correctamente; usarlo sin ese contexto puede producir resultados inconsistentes.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pandakingpunc/megazeka-dikte-tr-GGUF
- Modelo LoRA: https://huggingface.co/pandakingpunc/megazeka-dikte-tr
- Dataset: https://huggingface.co/datasets/pandakingpunc/megazeka-dikte-tr-pairs
- Repositorio GitHub: https://github.com/pandakingpunc/megazeka-dikte
- Aplicación Windows: https://github.com/pandakingpunc/megazeka-dikte-app
- Código de mensajes comunes: https://github.com/pandakingpunc/megazeka-dikte/blob/main/src/ortak.py
- Licencia MIT: https://github.com/pandakingpunc/megazeka-dikte/blob/main/LICENSE
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Documentación del servidor llama.cpp: https://github.com/ggml-org/llama.cpp/tree/master/tools/server
