# VixoStudio/WinLLM-Pulse-1.0-GGUF

## Resumen

WinLLM Pulse 1.0 es un modelo de lenguaje conversational de 3,1 mil millones de parámetros desarrollado por VixoStudio, derivado mediante ajuste fino con QLoRA de la base abliterada `huihui-ai/Qwen2.5-3B-Instruct-abliterated-SFT` (familia Qwen2.5). El modelo se distribuye exclusivamente en formato GGUF cuantizado en Q4_K_M (1,80 GiB, 1.929.911.008 bytes) para su ejecución local en llama.cpp y runtimes compatibles, con una ventana de contexto de 4096 tokens y un tamaño de repositorio de 1,9 GB.

El objetivo declarado es ofrecer un asistente local y privado que responda en el idioma del usuario en matemáticas, física, química, idiomas, historia, programación y temas generales, sin rechazos plantillados. Está etiquetado para ruso (ru) e inglés (en), con licencia Apache-2.0. El peso de 3B cuantizado a 4 bits encaja en equipos de consumo con 6–8 GB de RAM, lo que lo convierte en una opción para despliegue offline y prototipado rápido en portátiles sin GPU dedicada.

La relevancia actual es limitada: se trata de una variante comunitaria con 0 descargas y 0 likes en el Hub en el momento de la consulta, y el autor no publica evaluaciones de benchmarks ni métricas de calidad del ajuste fino. Es un artefacto para experimentación y no un modelo validado para producción critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5), ajuste fino QLoRA sobre base abliterada |
| Parametros totales | 3.085.938.688 (3,1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | Q4_K_M (único formato publicado en el repo) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Apache License 2.0 |
| Formato de pesos | GGUF (`WinLLM-Pulse-1.0-Q4_K_M.gguf`, 1.929.911.008 bytes, SHA-256 `e10ae0ccba306a4f62e310b1a357abc23f61af4b558cd1c7d7b485c9a85a7b77`) |

Datos adicionales: formato de prompt chatml; RAM recomendada 6–8 GB; etiquetas `winllm`, `gguf`, `llama.cpp`, `endpoints_compatible`, `conversational`; creado y actualizado el 29 de diciembre de 2026.

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only con atención por ventana completa, RoPE y normalización RMSNorm, con 3,1B parámetros densos. Sobre esa base se aplica un ajuste fino con QLoRA (cuantización de baja precisión con adaptadores de rango bajo) seguido de fusión de adaptadores y conversión a GGUF cuantizado en Q4_K_M, según el pipeline WinLLM descrito por el autor. El modelo base concreto es `huihui-ai/Qwen2.5-3B-Instruct-abliterated-SFT`, una versión "abliterated" (eliminación de direcciones de rechazo mediante edición de pesos) previamente ajustada supervisada por terceros.

No se publican datos sobre el corpus de ajuste: no hay número de tokens, composición del dataset, ni si se emplearon preferencias (RLHF/DPO). Tampoco se documenta ningún mecanismo especial de inferencia (decodificación especulativa, atención lineal, thinking mode) más allá del formato chatml y la recomendación de usar `--jinja` cuando el GGUF no incluya plantilla de chat embebida.

## Capacidades

- Generación de texto conversacional multiturno en ruso e inglés, con respuestas en el idioma del usuario.
- Resolución de problemas de matemáticas, física, química e historia a nivel de modelo de 3B (sin garantía de precisión).
- Generación y asistencia de código en el contexto de su tamaño y ventana de 4096 tokens.
- Eliminación de rechazos plantillados por herencia de la base abliterated, lo que amplía la cobertura temática a costa de posibles riesgos de contenido.
- Compatibilidad con servidores OpenAI-style vía `llama-server --port 8080`, apta para integrarse con clientes que hablan la API de OpenAI (etiqueta `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente local sin conexión en un portátil: ejecución con `llama-cli -c 4096 -ngl auto` con 6–8 GB de RAM, sin enviar datos a servicios externos, apropiado para entornos con requisitos de privacidad.
- Chatbot de soporte en ruso o inglés en intranets: usando `llama-server` como API compatible con OpenAI en el puerto 8080, el modelo puede atender conversaciones cortas y multi-turno dentro de los 4096 tokens.
- Tutor de asignaturas STEM de nivel básico y medio en ruso: la denominación declarada del modelo cubre matemáticas, física y química, y su peso cuantizado permite ejecutarlo en el mismo equipo del estudiante.
- Prototipado rápido de pipelines de prompt en investigación: al ser un único archivo GGUF de 1,80 GiB, experimentar con plantillas chatml y temperaturas es inmediato mediante `llama-cli --jinja`.
- Generación de código boilerplate y explicación de fragmentos breves: suficiente para bloques de una clase o scripts cortos dentro de la ventana de 4096 tokens.
- Evaluación de técnicas de abliteración y su efecto en la utilidad: el modelo sirve para comparar contra su base `huihui-ai/Qwen2.5-3B-Instruct-abliterated-SFT` en cuantización equivalente, al ser la única diferencia documentada el ajuste QLoRA de VixoStudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 6–8 GB de RAM según el autor para el archivo Q4_K_M de 1,80 GiB; con carga parcial en GPU (`-ngl auto`) el requisito de VRAM depende de las capas descargadas.
- GPU recomendadas: no disponibles en la información; por tamaño, cabe en GPUs con 4–6 GB de VRAM (por ejemplo RTX 3060 6 GB, RTX 4060 8 GB) si se descargan todas las capas.
- Cabe en GPU de consumo: sí, el cuantizado Q4_K_M está diseñado para ello; también puede ejecutarse solo en CPU con 6–8 GB de RAM.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), cualquier runtime compatible con GGUF y la familia llama.cpp; la etiqueta `endpoints_compatible` indica exposición como servidor compatible con OpenAI en el puerto 8080.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion publicada | Licencia | Estado de publicación |
|---|---|---|---|---|---|
| WinLLM-Pulse-1.0-GGUF | 3,1B | 4096 | Q4_K_M | Apache-2.0 | 0 descargas, 0 likes |
| huihui-ai/Qwen2.5-3B-Instruct-abliterated-SFT (base) | 3,1B | no disponible en esta ficha | no disponible en esta ficha | Apache-2.0 (heredada) | modelo base referenciado |
| Qwen2.5-3B-Instruct (familia original) | 3,1B | 32768 en el original | múltiples | Apache-2.0 | no consultado en esta búsqueda |

La comparativa se limita a datos verificables de la ficha: no hay resultados de calidad publicados para WinLLM Pulse 1.0 que permitan un ranking frente a sus alternativas.

## Limitaciones y advertencias

- Riesgo de alucinación y de invención de hechos y citas, advertido expresamente por el autor; verificar cualquier dato crítico.
- Limitaciones típicas de modelos de 3B cuantizados a Q4_K_M: repeticiones, pérdida de precisión en cadenas de razonamiento largas e inestabilidad en lenguas raras y dominios especializados.
- La base abliterada y el ajuste fino no garantizan la ausencia de contenido inapropiado o inexacto; la responsabilidad de filtrado recae en el usuario.
- No es una fuente válida para asesoramiento jurídico, médico o financiero; el propio autor recomienda acudir a especialistas.
- Idiomas limitados a ruso e inglés según la etiqueta; no hay declaración de soporte para español.
- Ventana de 4096 tokens, inferior a la del Qwen2.5-3B-Instruct original, lo que restringe tareas de contexto largo.
- Único cuantizado publicado (Q4_K_M): no hay opciones FP16, Q8 o Q5 para escenarios que requieran mayor precisión.
- Licencia Apache-2.0: permite uso comercial conservando avisos de copyright y el texto de la licencia; la model card menciona además la licencia `gemma` de forma genérica, sin que se aplique a este artefacto, por lo que conviene revisar el linaje de la base.
- El modelo tiene 0 descargas y 0 likes en el Hub y carece de evaluaciones independientes; no hay garantía de idoneidad para producción («as is», sin garantías).
- El ajuste fino y la conversión a GGUF no están documentados con hiperparámetros, tamaño de dataset ni métricas de validación.

## Enlaces

- Hugging Face: https://huggingface.co/VixoStudio/WinLLM-Pulse-1.0-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Qwen2.5-3B-Instruct-abliterated-SFT
- Repositorio llama.cpp (runtime mencionado): no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
