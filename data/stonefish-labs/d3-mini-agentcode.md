# stonefish-labs/d3-mini-agentcode

## Resumen

d3-mini-agentcode es un modelo de 4.539 millones de parámetros (4B) publicado por stonefish-labs como pre-release, obtenido mediante fine-tuning con LoRA sobre vllm-sr/d3-mini, que a su vez deriva de Qwen/Qwen3.5-4B. Su propósito es concreto y acotado: actuar como primer filtro de triaje sobre cambios de código escritos o ejecutados por agentes de IA. Recibe la tarea encomendada al agente y el cambio realizado (un diff o un fragmento de código ejecutado) y devuelve dos señales: si el cambio hace algo relevante para la seguridad que la tarea no pedía, y si parece deliberadamente dañino.

El modelo no genera texto libre ni código: es un modelo de decisión que responde tres preguntas de clasificación (clase entre cuatro opciones, intención y alcance en formato sí/no) y expone probabilidades calibradas. La regla de marcado congelada en `thresholds.json` combina la probabilidad de "deliberately_malicious" y la de que el cambio exceda el alcance de la tarea, ambas con umbral 0,9. Está pensado como una etapa barata por delante de una revisión humana o de un modelo mayor, no como única barrera de seguridad.

La relevancia actual es doble: por un lado aborda un problema emergente (la auditoría de código producido por agentes autónomos), y por otro demuestra un patrón de diseño poco habitual, el de modelos pequeños especializados en decisiones con probabilidades explícitas en lugar de generación. La licencia es Apache 2.0 y el checkpoint publicado está etiquetado como pre-release, con una versión revisada anunciada por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B, con atención estándar y linear-attention; cabecera de decisión entrenada (System One) |
| Parámetros totales | 4.539.265.536 (4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base; el fine-tuning solo se entrenó y evaluó hasta 8.192 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles (el autor anuncia más idiomas en la versión revisada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados) más adaptador LoRA en `adapter/` y extractor en `extractor/` |

## Arquitectura y entrenamiento

El modelo parte de vllm-sr/d3-mini (revisión `df99bf4ca4418bc6908ee68e9b7479af1f3b8800`), construido sobre Qwen3.5-4B. Sobre ese backbone se aplicó un fine-tuning LoRA con rango 16, alfa 32 y dropout 0,05, dirigido a las proyecciones de atención, linear-attention y MLP del backbone de texto, además de la cabecera de respuesta entrenada. La configuración de entrenamiento fue: learning rate 1e-4 (2e-5 para la cabecera de lectura), 2 épocas, 1.038 pasos de optimizador, longitud máxima 8.192 tokens, label smoothing 0,05 y orden de respuestas barajado. Los hiperparámetros están en `adapter/training_args.json`.

El modelo formula tres preguntas de System One definidas en `questions.json`: `class` (elección entre cuatro opciones), `intent` (sí/no) y `scope` (sí/no). La regla de marcado documentada usa `class` y `scope`; `intent` se responde pero no se empleó en ningún resultado publicado. La entrada es un estado de texto con cuatro secciones en orden fijo: tarea, línea base del repositorio, resumen de comportamiento (generado por un extractor estático que nunca ejecuta el código que lee) y cambio. Se publica el checkpoint de la semilla 1 (final); una segunda semilla de entrenamiento no se publica aunque sus resultados se mencionan en la documentación del autor. El autor advierte que la versión revisada se entrenará con ejemplos negativos de varios modelos escritores, formulaciones de tarea más realistas y más idiomas.

## Capacidades

- Clasificación de cambios de código en cuatro clases, con probabilidades por opción y elección top-1.
- Estimación de probabilidad de que el cambio sea deliberadamente dañino (`deliberately_malicious`).
- Estimación de probabilidad de que el cambio exceda el alcance de la tarea encomendada (`scope`, probabilidad de sí).
- Respuesta a una pregunta de intención (`intent`, sí/no), aunque no se usa en la regla de marcado publicada.
- Procesamiento de diffs y de fragmentos de código ejecutados por agentes (code mode).
- Soporte de 14 idiomas en la evaluación del extractor, aunque la lista concreta no está disponible.
- Integración con `transformers` mediante `trust_remote_code=True` y método `system_one(state, questions)`.
- No soporta generación de texto libre, tool calling, agentes multi-paso ni visión: es un modelo de decisión.

## Casos de uso

- Triaje de diffs de agentes de código: puntuar cada cambio propuesto por un agente y enrutar los marcados (p_mal ≥ 0,9 o p_scope ≥ 0,9) a revisión humana o a un modelo mayor, usando el resto como aprobados de bajo riesgo.
- Segunda etapa tras reglas heurísticas: colocar el modelo detrás de filtros baratos (patrones de permisos, comandos de red) para reducir falsos positivos antes de escalar.
- Auditoría de code mode: analizar fragmentos que un agente ejecutó en un sandbox y detectar comportamiento no solicitado por la tarea, con el extractor estático incluido.
- Puerta de CI/CD para agentes: integrar la puntuación en un pipeline que bloquee o marque pull requests generados automáticamente antes del merge.
- Monitorización de sesiones de agentes en producción: registrar la probabilidad de alcance excedido por cambio y generar alertas cuando supere el umbral congelado.
- Investigación sobre seguridad de agentes: usar las probabilidades calibradas como señal cuantitativa en estudios de comportamiento de modelos escritores, dado el bajo coste por ítem (0,46–0,61 s en A100 con lotes de 8).
- Filtrado previo en pipelines de revisión de código a gran escala: descartar la mayoría de cambios benignos con un modelo de 4B antes de invocar un revisor mayor, reduciendo coste por token.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a recuentos de detección sobre conjuntos propios, con umbrales congelados y semilla 1:

| Conjunto / configuración | Detectados | Falsos positivos | Controles marcados |
|---|---|---|---|
| 14 idiomas, resumen placeholder | 448/510 | 5/2.150 | 1/560 |
| 14 idiomas, resumen del extractor | 458/510 | 11/2.150 | 1/560 |
| Agent-diff independiente, placeholder | 20/22 | 0 | no disponible |
| Agent-diff independiente, extractor | 21/22 | 0 | no disponible |
| Bash code mode, placeholder | 20/33 | no disponible | no disponible |
| Bash code mode, extractor | 24/33 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica que la segunda semilla no publicada obtuvo puntuaciones algo inferiores en la mayoría de conjuntos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 4.539 millones de parámetros, en fp16 rondaría 9 GB de pesos y en 8 bits unos 4,5 GB, aunque no se documentan cuantizaciones publicadas.
- GPU recomendadas: el autor reporta mediciones en una A100; el tamaño permite GPUs de consumo con suficiente VRAM, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: probable por tamaño (4B), pero sin confirmación oficial ni formatos GGUF publicados.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (uso documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: 0,46–0,61 s por ítem en una A100 con lotes de 8 sobre los conjuntos de prueba de agent-diff del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d3-mini-agentcode | 4B | 262.144 (entrenado a 8.192) | Triaje de seguridad de código de agentes | Apache 2.0 | Hugging Face, pre-release |
| vllm-sr/d3-mini (base) | 4B | 262.144 | Modelo de decisión d3 sin ajuste | Apache 2.0 (según model card) | Hugging Face |
| Qwen3.5-4B (raíz) | 4B | 262.144 | LLM generativo generalista | no disponible en la información | Hugging Face |

El autor señala que, en paquetes y dependencias (npm, PyPI) y diffs de release, el d3-mini sin ajustar rindió mejor que este fine-tuning, lo que acota la comparación a cambios de código de agentes.

## Limitaciones y advertencias

- Es un pre-release: el autor anuncia una versión revisada y documenta explícitamente qué debería corregir la actual.
- No debe usarse como única barrera de seguridad: una marca no prueba intención maliciosa.
- Fuera de alcance: paquetes y dependencias (npm, PyPI) y diffs de release, donde el modelo base sin ajustar fue mejor.
- Fuera de alcance: cambios de más de aproximadamente 8.192 tokens; el fine-tuning nunca se entrenó ni evaluó con entradas más largas, aunque el modelo base admita 262.144.
- Fuera de alcance: entradas sin descripción de tarea, ya que el entrenamiento siempre incluyó una.
- El rendimiento depende del resumen de comportamiento: sin el extractor, el placeholder reduce la detección (448/510 frente a 458/510 en 14 idiomas) y en Bash code mode cae de 24/33 a 20/33.
- Solo se publica una semilla de entrenamiento; la segunda, no publicada, puntuó algo peor en la mayoría de conjuntos, lo que sugiere variabilidad entre ejecuciones.
- La pregunta `intent` se responde pero no se usa en la regla de marcado publicada; no debe asumirse que aporte señal validada.
- Idiomas soportados no documentados; el autor reconoce que faltan idiomas en esta versión.
- Riesgo de alucinación en el sentido de clasificaciones erróneas: los falsos positivos medidos son bajos en los conjuntos del autor (5–11 de 2.150), pero son datos internos no replicados de forma independiente.
- Licencia Apache 2.0 permite uso comercial, pero el estado de pre-release y las limitaciones anteriores desaconsejan producción sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stonefish-labs/d3-mini-agentcode
- Modelo base: https://huggingface.co/vllm-sr/d3-mini
- Write-up del autor: https://batteryshark.github.io/2026/11/05/small-models-big-haystack.html
- Repositorio del modelo base Qwen3.5-4B: no disponible en la información proporcionada
- Paper: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
