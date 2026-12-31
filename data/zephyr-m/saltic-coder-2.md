# zephyr-m/saltic-coder

## Resumen
Saltic Coder es un ajuste fino (finetune) del modelo Gemma 4 E2B de Google, desarrollado por el usuario zephyr-m, especializado en generar código en Saltic, un lenguaje de programación compilado a código nativo del procesador. El modelo parte de la base `unsloth/gemma-4-E2B-it`, con alrededor de 2.000 millones de parámetros activos, y se ha entrenado mediante QLoRA con Unsloth y, en versiones posteriores, con aprendizaje por refuerzo GRPO para mejorar la tasa de compilación y corrección sintáctica.

La propuesta es singular: el conocimiento del lenguaje Saltic reside íntegramente en los pesos del modelo, de modo que no es necesario incluir documentación o ejemplos en el contexto para generar programas válidos. Esto lo convierte en una herramienta interesante para entornos de investigación y experimentación con lenguajes compilados de nicho, donde modelos generalistas como Gemma 4 E2B fallan sistemáticamente (0 % de acierto en la etapa 1 del benchmark antes del ajuste).

La relevancia actual radica en que demuestra que un modelo de aproximadamente 2.000 millones de parámetros puede alcanzar un 85,7 % de pass@1 en la primera etapa de un benchmark propio (14 tareas) tras un proceso de QLoRA + GRPO ejecutado en hardware modesto (una GPU T4 gratuita en Kaggle). La licencia Apache 2.0 y el formato GGUF facilitan la experimentación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E2B) |
| Parametros totales | no disponible (la model card indica ~2.000 millones de parámetros activos) |
| Parametros activos | ~2.000 millones (base Gemma 4 E2B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 GGUF en el repositorio (el autor advierte que la cuantización a 4 bits provoca confusión sintáctica) |
| Idiomas soportados | ru, en (salida estructurada en Saltic) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y adaptador LoRA (r = 64) |

## Arquitectura y entrenamiento
El modelo se construye sobre Gemma 4 E2B instruit (`unsloth/gemma-4-E2B-it`), una base de alrededor de 2.000 millones de parámetros activos. El ajuste se realizó mediante QLoRA con la librería Unsloth, con rango de adaptador r = 64 en la última versión (full-v0.2), frente a r = 16 en versiones anteriores. El entrenamiento inicial (v0.1) utilizó aproximadamente 200.000 líneas de código Saltic, organizadas en 4.466 ejemplos de tipos «fichero» y «habilidad». Posteriormente, se añadieron 205 programas canónicos cortos con salida mediante `io.show` y 400 ejemplos antiguos (v0.2).

Un aspecto técnico destacable es el uso de aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) durante 150 minutos adicionales en la versión full-v0.2, combinado con la técnica de repetición de ejemplos antiguos para mitigar el olvido catastrófico. El propio autor señala que el conocimiento del lenguaje reside principalmente en el adaptador LoRA, por lo que la cuantización agresiva lo degrada antes que otras capacidades del modelo base.

El proceso de entrenamiento mostró una evolución clara: desde el 0 % de acierto del modelo base sin ajuste hasta el 86 % de pass@1 en la etapa 1 (14 tareas) y el 42 % en el conjunto completo de 50 tareas para full-v0.2. La versión v0.5, con GRPO de 2,5 horas y repetición de ejemplos, alcanzó 95 % de compilación (77 % en el conjunto completo).

## Capacidades
- Generación de código en Saltic, lenguaje compilado a código nativo, con conocimiento integrado en los pesos sin necesidad de documentación en contexto.
- Aprendizaje por refuerzo con compilador como verificador: la sintaxis generada se corrige con errores reales de compilación.
- Soporte de conversación multi-turno (etiqueta `conversational` en el repositorio).
- Procesamiento de instrucciones en ruso e inglés.
- Adaptador LoRA reutilizable para entrenamiento posterior (r = 64).
- Formato GGUF compatible con llama.cpp y librerías de inferencia estándar.

## Casos de uso
- Generación de programas en Saltic desde descripciones en lenguaje natural: el modelo puede producir código válido sin ejemplos en el contexto, útil para entornos de investigación con lenguajes de nicho.
- Integración en pipelines de CI/CD para verificación de compilación automática: la métrica de compilación del 95-96 % permite usar el modelo como generador de candidatos que un compilador filtra.
- Asistencia a desarrolladores que experimentan con Saltic: el modelo actúa como autocompletado y corrector de sintaxis sin necesidad de consultar la documentación.
- Prototipado rápido de ejercicios algorítmicos (búsqueda de primos, inversión de cadenas, validación de entradas): el benchmark incluye tareas como `primes`, `gcd` o `median` que el modelo resuelve con éxito en varias versiones.
- Entrenamiento continuo del adaptador LoRA: el repositorio incluye el adaptador para reentrenar sobre datos propios o continuar el ajuste en entornos educativos con GPU modestas.
- Evaluación de modelos pequeños en lenguajes de programación compilados: como caso de estudio para investigar cómo el ajuste fino y el RL con verificadores externos pueden dotar de conocimiento lingüístico a modelos de ~2B parámetros.

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index (no verificados):

| Métrica | Valor |
|---|---|
| pass@1, % (etapa 1, 14 tareas) | 85,7 |
| pass@4, % (etapa 1, 14 tareas) | 92,9 |
| Tasa de compilación, % | 96,4 |

Evolución reportada en la model card (etapa 1 · conjunto de 50 tareas):

| Versión | pass@1 | Compilación | Resueltas |
|---|---|---|---|
| full-v0.2 | 86 % · 42 % | 86 % | 13/14 · 27/50 |
| full-v0.1 | 61 % · 31 % | 76 % | 10/14 · 24/50 |
| v0.5 | 79 % · 44 % | 95 % · 77 % | 12/14 · 28/50 |
| v0.6 | 79 % · 40 % | 88 % | 12/14 · 25/50 |
| v0.7 | 73 % · 42 % | 85 % | 11/14 · 26/50 |
| v0.4 | 64 % · 41 % | 82 % · 78 % | 11/14 · 29/50 |
| v0.3 | 57 % | 86 % | 11/14 |
| v0.2 | 50 % | 73 % | 11/14 |
| v0.1 | 0 % | 39 % | 0/14 |
| Base | 0 % | 0 % | 0/14 |

No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores (el benchmark es propio: `saltic-bench-r1`).

## Requisitos de hardware
- Tamaño del fichero BF16 GGUF: 8,7 GB; la VRAM necesaria para inferencia en BF16 será ligeramente superior a esta cifra.
- GPU recomendadas para inferencia: cualquier GPU con 12-16 GB de VRAM en BF16 (RTX 4080/4090, A10, L4). El autor entrenó sobre una T4 gratuita en Kaggle.
- Cabe en GPU de consumo en BF16 si dispone de al menos 12 GB; el autor advierte que la cuantización a 4 bits degrada la sintaxis generada, por lo que no se recomienda para este modelo.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, LM Studio). Al ser un GGUF compatible con `endpoints_compatible`, puede servirse vía llama.cpp server.
- Latencia y throughput estimados: no disponible.
- El adaptador LoRA (r = 64) requiere el modelo base y una GPU para carga, pero el tamaño del adaptador es reducido.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento en Saltic | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saltic-coder (este) | ~2B | no disponible | 85,7 % pass@1 (etapa 1) | Apache 2.0 | HF, GGUF + LoRA |
| Gemma 4 E2B base | ~2B | no disponible | 0 % pass@1 (etapa 1) | no disponible en la información | HF |
| Alternativa generalista para código (p. ej. CodeGemma) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay modelos comparables en la información proporcionada para lenguajes de nicho como Saltic; el único punto de referencia es el propio modelo base sin ajuste.

## Limitaciones y advertencias
- El conocimiento del lenguaje reside principalmente en el adaptador LoRA; la cuantización a 4 bits provoca confusión sintáctica según el autor.
- El benchmark es propio (`saltic-bench-r1`) y los resultados están marcados como no verificados (`verified: false`).
- El conjunto de 50 tareas muestra un pass@1 del 42 % en full-v0.2, indicando un rendimiento mucho menor fuera de las 14 tareas iniciales.
- Riesgo de degradación por olvido catastrófico durante el ajuste: el autor tuvo que introducir repetición de ejemplos antiguos para mitigarlo.
- El modelo está orientado exclusivamente a Saltic; su utilidad fuera de ese lenguaje no está documentada en la información disponible.
- No se documentan sesgos socials específicos ni restricciones adicionales más allá de la licencia Apache 2.0, que permite uso comercial.
- No se especifica la longitud de contexto máxima, lo que limita la planificación de conversaciones largas.
- La model card menciona una corrección del 23.12.2026 sobre la versión v0.4 (entrenada con r = 16, no r = 64 como se indicó inicialmente), lo que sugiere que las versiones previas pueden contener informes imprecisos.
- El tamaño del repositorio es de 123,4 GB, lo que puede dificultar la descarga y alojamiento en disco local.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/zephyr-m/saltic-coder
- Repositorio GitHub de Saltic: https://github.com/zephyr-m/saltic
- Versiones anteriores en etiquetas: https://huggingface.co/Zephyr-M/saltic-coder/tree/full-v0.1 , https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.7 , https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.6 , https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.5 , https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.4 , https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.4-r64-sft , https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.3 , https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.2
- Gráficos de entrenamiento: https://huggingface.co/Zephyr-M/saltic-coder/resolve/main/charts/saltic-coder-gemma4-e2b-full-v0.2.png , https://huggingface.co/Zephyr-M/saltic-coder/resolve/main/charts/saltic-coder-gemma4-e2b-v0.4.png , https://huggingface.co/Zephyr-M/saltic-coder/resolve/main/charts/saltic-coder-gemma4-e2b-v0.3.png
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it
