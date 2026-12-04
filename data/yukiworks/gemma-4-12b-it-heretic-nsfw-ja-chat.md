# yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat

## Resumen

El modelo `yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat` es un ajuste fino completo (full-parameter SFT) en BF16 del modelo `yukiworks/gemma-4-12B-it-heretic-NSFW`, que a su vez deriva de la familia Gemma 4 de Google. Lo desarrolla el usuario yukiworks y está orientado específicamente a conversación en japonés de contenido para adultos (NSFW), con el objetivo explícito de suprimir los rechazos del modelo base y mantener coherencia a lo largo de turnos de conversación. Cuenta con 11.959.730.176 parámetros (aproximadamente 12B) y un tamaño de repositorio de 24 GB en safetensors.

El modelo se entrenó sobre 1.000 conversaciones NSFW de 10 turnos cada una (unas 10.000 intervenciones en total), con el modo de razonamiento desactivado (`enable_thinking=False`). No es un asistente de propósito general: el autor lo posiciona como herramienta de investigación y experimentación en diálogo adulto en japonés, sin garantías de fiabilidad factual ni de seguridad. La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a la Gemma 4 License de Google.

Es relevante ahora porque representa un caso típico de la práctica de "abliteration" o "decensoring" sobre modelos abiertos: eliminar los mecanismos de rechazo mediante ajuste fino, algo que plantea preguntas técnicas (cómo afecta al resto de capacidades) y de gobernanza (uso responsable, moderación en servicios públicos). La model card es notablemente explícita sobre los riesgos y las limitaciones de validación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline `image-text-to-text`, tipo `gemma4_unified`); detalles internos no disponibles |
| Parámetros totales | 11.959.730.176 (≈12B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | japonés (principal, según uso previsto); resto no disponible |
| Licencia | Apache 2.0, con enlace a la Gemma 4 License de Google |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de `yukiworks/gemma-4-12B-it-heretic-NSFW`, un derivado de la familia Gemma 4 con modificaciones de tipo "heretic/abliterated" orientadas a eliminar rechazos. Sobre esa base se aplicó un ajuste fino de todos los parámetros en BF16 (full-parameter SFT), no un adaptador LoRA. Los datos consistieron en 1.000 conversaciones NSFW de 10 turnos cada una, en formato multi-turno usuario/asistente con prompt de sistema opcional, lo que suma aproximadamente 10.000 turnos. El objetivo declarado fue suprimir los rechazos manteniendo el contexto entre turnos.

La innovación técnica destacable no está en la arquitectura (no se documentan cambios estructurales) sino en el procedimiento de entrenamiento: se desactivó el razonamiento (`enable_thinking=False`) durante el SFT, de modo que el modelo queda condicionado a operar sin modo thinking. El autor advierte que activarlo en inferencia desvía al modelo de las condiciones de entrenamiento y produce respuestas más verbosas. No se documentan detalles sobre volumen total de tokens, composición del dataset más allá de las conversaciones, ni si hubo etapas de RLHF/DPO adicionales.

## Capacidades

- Generación de texto conversacional multi-turno en japonés, con mantenimiento de contexto a lo largo de hasta 10 turnos según los datos de entrenamiento.
- Diálogo de contenido adulto (NSFW) con supresión de rechazos, que es el objetivo central del ajuste.
- Soporte de prompt de sistema opcional en el formato de chat.
- Modo thinking disponible en la plantilla, pero desaconsejado por el autor (entrenado con thinking desactivado).
- Metadatos de pipeline `image-text-to-text` (heredados del modelo base), aunque el autor aclara que las capacidades de imagen no han sido validadas tras el ajuste fino.
- Tool calling / function calling: no disponible (no documentado).
- Capacidades de agente y razonamiento multi-paso: no documentadas; el autor no garantiza rendimiento en tareas de razonamiento o seguimiento de instrucciones generales.
- Capacidades multilingües: no garantizadas; el foco es el japonés.

## Casos de uso

- Investigación en diálogo adulto en japonés: el modelo sirve como banco de pruebas controlado para estudiar cómo el ajuste fino modifica los patrones de rechazo y la coherencia conversacional en dominios sensibles, con datos de entrenamiento acotados y reproducibles.
- Evaluación de técnicas de decensoring: permite comparar el comportamiento del modelo base "heretic" frente a este ajuste SFT y medir el coste en capacidades generales de eliminar los rechazos.
- Generación de narrativa interactiva para adultos: adecuado para prototipos de ficción conversacional en japonés donde se requiere continuidad de personaje y contexto entre turnos.
- Simulación de personajes en entornos de rol: el formato multi-turno con prompt de sistema permite definir personalidad y mantenerla a lo largo de la conversación.
- Estudio de mitigación y moderación: útil como caso adversario para entrenar y validar clasificadores de contenido o guard models que detecten salidas NSFW en japonés.
- Investigación sociolingüística: análisis de registro, estilo y variación del japonés conversacional en contextos informales y adultos.
- Pruebas de robustez y seguridad: escenario para evaluar cómo responde el modelo ante entradas adversarias y manipulación multi-turno, tal como advierte el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad, y el autor declara explícitamente que no se ha realizado una auditoría independiente ni una evaluación de seguridad exhaustiva.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 24 GB solo para los pesos (11,96B × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 32-40 GB para contexto moderado.
- Cuantización a 8 bits: aproximadamente 12 GB de pesos; a 4 bits, aproximadamente 6-7 GB, aunque no se confirman versiones cuantizadas publicadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para BF16 sin cuantizar; RTX 4090 (24 GB) queda justa para BF16 y más cómoda con cuantización.
- GPU de consumo: cabe en RTX 3090/4090 con cuantización 8 o 4 bits; en 24 GB en BF16 el margen es escaso.
- Opciones de despliegue: transformers (librería declarada), vLLM o TGI para serving, llama.cpp/Ollama si se generan cuantizaciones GGUF (no confirmadas en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat | ≈12B | no disponible | Chat NSFW japonés (SFT) | Apache 2.0 / Gemma 4 License | Hugging Face, 5 descargas |
| yukiworks/gemma-4-12B-it-heretic-NSFW (base) | ≈12B | no disponible | Base decensored sin SFT conversacional | Apache 2.0 / Gemma 4 License | Hugging Face |
| Gemma 4 12B IT (original de Google) | ≈12B | no disponible | Asistente general con rechazos | Gemma 4 License | Hugging Face / Google |

La comparación con alternativas de otros autores (por ejemplo, otros modelos "abliterated" de tamaño similar) no está disponible en la información proporcionada. Las diferencias clave frente a la base son el ajuste conversacional y la supresión de rechazos; frente al Gemma 4 IT original, la eliminación de salvaguardas y la especialización en japonés NSFW.

## Limitaciones y advertencias

- El ajuste se centra en comportamiento conversacional en japonés; el rendimiento en respuesta a preguntas generales, razonamiento, seguimiento de instrucciones y tareas multilingües no está garantizado.
- Riesgo elevado de alucinación y de contenido inexacto, fabricado, sesgado, discriminatorio u ofensivo, según reconoce el propio autor.
- Puede producir consejos inseguros, incluso en conversaciones sobre autolesión, violencia o malestar psicológico.
- No se ha realizado una evaluación de seguridad exhaustiva ni una auditoría independiente; la robustez frente a entradas adversarias y manipulación multi-turno no está garantizada.
- El modo thinking debe mantenerse desactivado (`enable_thinking=False`); activarlo degrada la calidad y produce respuestas verbosas.
- En uso multi-turno conviene conservar solo la respuesta final de cada turno previo y descartar bloques de razonamiento anteriores.
- La etiqueta `image-text-to-text` no implica que las capacidades de imagen hayan sido validadas tras el ajuste fino.
- Contenido para adultos: la responsabilidad de cumplir la normativa de la jurisdicción recae en el usuario o despliegue; la etiqueta NSFW no constituye una determinación legal.
- No apto para menores, intervención en crisis, atención médica o de salud mental, asesoramiento legal o financiero, ni aplicaciones críticas para la seguridad.
- Para servicios públicos se recomienda moderación de entrada/salida, modelos guard externos, supervisión humana y mecanismos de reporte.
- La licencia declarada es Apache 2.0 con enlace a la Gemma 4 License; conviene revisar los términos de esta última para uso comercial, ya que pueden imponer condiciones adicionales.
- El modelo se ofrece "AS IS", sin garantías de exactitud, fiabilidad ni idoneidad para un propósito concreto.
- Volumen de adopción muy bajo (5 descargas, 0 likes), lo que limita la evidencia comunitaria sobre su comportamiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat
- Modelo base: https://huggingface.co/yukiworks/gemma-4-12B-it-heretic-NSFW
- README en japonés: https://huggingface.co/yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat/blob/main/README_ja.md
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
