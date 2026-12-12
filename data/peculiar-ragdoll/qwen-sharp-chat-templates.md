# peculiar-ragdoll/Qwen-Sharp-Chat-Templates

## Resumen

Qwen Sharp Chat Templates es una colección de plantillas de chat Jinja para modelos de la familia Qwen, publicada por el usuario peculiar-ragdoll sobre el trabajo previo de froggeric (Qwen-Fixed-Chat-Templates v22.5). No es un modelo de lenguaje con pesos propios, sino un artefacto de configuración conversacional que se aplica a modelos Qwen3.5, Qwen3.6, Qwen3.8 y, en una plantilla separada, a Qwen4. Su objetivo es corregir errores de las plantillas oficiales y optimizar el comportamiento del modelo en tareas de trabajo con conocimiento y programación, reduciendo tokens de razonamiento y mejorando la precisión por token.

La propuesta central es que el modelo sea más inteligente por token y comunique más información por token, eliminando relleno sin sacrificar corrección ni sustancia. Según la model card, en Qwen3.8-27b (esfuerzo medio) la plantilla Sharp mejora la precisión y reduce los tokens de pensamiento antes de responder, con efectos comparables en otros modelos compatibles. En Qwen4-35B-A3B reporta 13,3 frente a 12,0 problemas resueltos en SWE-bench-Live y una velocidad de resolución 1,3 veces mayor.

El repositorio tiene 0 descargas, 517 likes y un tamaño de 0,0 GB, coherente con un artefacto de plantillas y no con pesos. Está etiquetado como mlx y jinja, con licencia Apache 2.0, y se distribuye como ficheros Jinja para su uso en llama.cpp, LM Studio, vLLM y entornos MLX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica: plantilla de chat Jinja, no es un modelo de pesos |
| Parámetros totales | No disponible (no es un modelo) |
| Parámetros activos | No disponible (no es un modelo) |
| Longitud de contexto | No disponible (depende del modelo Qwen sobre el que se aplique) |
| Tipos de cuantización | No aplica a la plantilla; los modelos Qwen subyacentes admiten cuantizaciones como UD-Q4_K_M (mencionada en la model card para Qwen4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; se distribuyen ficheros `chat_template.jinja` (Jinja) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de una plantilla de chat Jinja que define el formato de las conversaciones (roles, bloques de sistema, instrucciones de herramientas, etiquetas think y control de esfuerzo de razonamiento). La plantilla de Qwen3.x deriva de froggeric Qwen-Fixed-Chat-Templates v22.5, con un system prompt forzado añadido y revisiones propias del autor. La versión v22.5.0 se rebasa sobre la v22.5 de froggeric y resuelve dos conflictos a favor de upstream: la línea de versión y las instrucciones de herramientas con conciencia de pensamiento, que upstream ya corrigió. La salida renderizada es byte-idéntica entre el parche local y el de upstream en las cuatro combinaciones xml/json y thinking on/off.

La plantilla de Qwen4 es independiente, construida sobre la plantilla oficial de Qwen4 en lugar de la de froggeric, e incorpora el mismo bloque de concisión. Entre las correcciones destacadas: acepta `reasoning_effort: "medium"` (lo mapea a `high`, el nivel por defecto de Qwen4, que no tiene nivel medio), acepta argumentos de llamada a herramientas enviados como cadenas JSON, y hace que `enable_thinking=false` prevalezca siempre. También escapa cadenas de tokens de control en los datos de mensaje para llama.cpp y LM Studio. La versión v22.5 incorpora aceptación de elementos `video_url` junto a `video` y restringe la truncación de respuestas de herramienta a payloads que realmente parecen JSON.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno sobre modelos Qwen3.5, 3.6, 3.8 y Qwen4.
- Soporte de tool calling y function calling, con formatos xml y json y control de instrucciones de herramientas según el estado de pensamiento.
- Compatibilidad con modo thinking y control de esfuerzo de razonamiento (`reasoning_effort`), incluyendo mapeo de `medium` a `high` en Qwen4.
- Bloque de concisión (terse) activable o desactivable por petición, orientado a reducir tokens de relleno.
- Escapado de cadenas de tokens de control para runtimes que renderizan cadena plana (llama.cpp, LM Studio).
- Aceptación de elementos de contenido `video_url` además de `video` en clientes estilo OpenAI.
- Truncación configurable de respuestas de herramienta mediante `max_tool_response_chars`.
- Compatibilidad declarada con MLX, llama.cpp, LM Studio y vLLM.

## Casos de uso

- Agentes de resolución de incidencias en repositorios: la plantilla reduce el tiempo mediano hasta la corrección en SWE-bench-Live (20,0 frente a 54,6 minutos en Qwen3.8-27b, y 21,7 frente a 28,4 en Qwen4-35B-A3B), por lo que es adecuada para pipelines de agentes que iteran sobre código real.
- Asistentes de programación en producción: al corregir el manejo de argumentos de herramienta como cadenas JSON y el protocolo de tool calling, evita fallos de integración en clientes OpenAI-style y en runtimes como vLLM.
- Despliegue en LM Studio y llama.cpp: el escapado de tokens de control y la retirada del bloque de herramientas cuando el runtime aporta su propio protocolo evitan protocolos contradictorios y comportamientos aleatorios del modelo.
- Conversaciones multi-turno de trabajo con conocimiento: el bloque terse reduce tokens de respuesta y de pensamiento, lo que abarata y acelera interacciones largas sin perder sustancia.
- Evaluación comparativa de plantillas: permite alternar `terse: true/false` y distintos formatos xml/json para medir el impacto en precisión y coste por respuesta.
- Integración con Qwen4 en flujos agénticos: corrige los errores de la plantilla oficial con `reasoning_effort: "medium"`, cadenas JSON y `enable_thinking` combinado con esfuerzo, habituales en clientes que envían valores por defecto.
- Ajuste de coste en inferencia: al reducir tokens de pensamiento antes de responder, disminuye el coste por consulta en despliegues con facturación por token.

## Benchmarks y rendimiento

| Evaluación | Modelo | Plantilla stock | Plantilla Sharp | Notas |
|---|---|---|---|---|
| SWE-bench-Live (problemas resueltos) | Qwen3.8-27b | 16 de 25 | 15 de 25 | Esfuerzo medio en ambos brazos |
| SWE-bench-Live (tiempo mediano hasta la corrección) | Qwen3.8-27b | 54,6 min | 20,0 min | 2,7 veces más rápido con Sharp |
| SWE-bench-Live (problemas resueltos) | Qwen4-35B-A3B | 12,0 | 13,3 | Mismos pesos UD-Q4_K_M |
| SWE-bench-Live (tiempo por corrección) | Qwen4-35B-A3B | 28,4 min | 21,7 min | 1,3 veces más rápido con Sharp |
| MMLU-Pro | Qwen4-35B-A3B | 86,3 % | 81,7 % | 3 ejecuciones por brazo; Wilcoxon pareado p = 0,045; cada respuesta correcta tarda 1,2 veces menos |
| Claw-Eval | ThinkingCap-Qwen3.6-27B | No disponible | +7,4 en puntuación de respuesta, +3,8 global, -59 % tokens de respuesta | Datos de la model card |

No se han publicado en la información disponible resultados adicionales de MMLU, HumanEval o GSM8K para la plantilla Qwen3.x.

## Requisitos de hardware

- No aplica a la plantilla en sí: es un fichero Jinja de tamaño despreciable (repositorio de 0,0 GB) que no consume VRAM.
- Los requisitos de hardware dependen del modelo Qwen subyacente sobre el que se aplique la plantilla.
- Para Qwen4-35B-A3B con pesos UD-Q4_K_M, la model card cita esos pesos, pero no detalla VRAM ni GPU concretas.
- Opciones de despliegue declaradas: MLX, llama.cpp, LM Studio y vLLM.
- Latencia y throughput: solo se reportan tiempos de resolución en SWE-bench-Live (20,0 y 21,7 minutos medianos por corrección en los modelos citados), no métricas de tokens por segundo.

## Comparativa con modelos similares

| Artefacto | Tipo | Modelos objetivo | Licencia | Correcciones destacadas | Disponibilidad |
|---|---|---|---|---|---|
| Qwen Sharp Chat Templates | Plantilla Jinja | Qwen3.5, 3.6, 3.8 y Qwen4 | Apache 2.0 | Terse, tool calling, `reasoning_effort`, escapado de tokens de control | Hugging Face |
| froggeric Qwen-Fixed-Chat-Templates v22.5 | Plantilla Jinja | Qwen3.x | No disponible en la información | Base de correcciones de tool calling y thinking | Hugging Face |
| Plantilla oficial de Qwen4 | Plantilla Jinja | Qwen4 | No disponible en la información | No acepta `medium`, ni argumentos JSON en herramientas, ni `enable_thinking` con esfuerzo | Incluida con el modelo |

No se dispone de datos para comparar con otras plantillas alternativas de la comunidad.

## Limitaciones y advertencias

- En Qwen4, el bloque terse reduce la precisión en MMLU-Pro de 86,3 % a 81,7 % (p = 0,045); si prima la precisión sobre la velocidad agéntica, debe pasarse `terse: false`.
- La plantilla no es un modelo: no añade capacidades nuevas, solo modifica el formato y las instrucciones del prompt.
- El rendimiento depende del modelo Qwen concreto y del runtime; los resultados reportados se limitan a los modelos y configuraciones citados.
- Los benchmarks proceden de la propia model card del autor, sin verificación independiente en la información disponible.
- El repositorio registra 0 descargas, por lo que la adopción y validación por terceros es aún muy limitada.
- No se detallan sesgos, idiomas soportados ni riesgos de alucinación específicos de la plantilla.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia de los modelos Qwen subyacentes y de la plantilla base de froggeric.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates
- Modelo base: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Plantilla Qwen4: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates/tree/main/qwen4
- README de Qwen4: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates/blob/main/qwen4/README.md
