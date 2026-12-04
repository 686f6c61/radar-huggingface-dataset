# TheDrummer/GLM-Steam-320B-A18B-v2-FP8

## Resumen

GLM-Steam-320B-A18B-v2-FP8 es un ajuste fino (fine-tune) del modelo zai-org/GLM-5.3-Flash, publicado por TheDrummer bajo la arquitectura declarada `glm5_next`. Se distribuye en formato FP8 con pesos safetensors y un total de 321.323.031.390 parámetros reales, lo que lo sitúa en la categoría de modelos de gran escala (~320B). El nombre "A18B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 18B de parámetros activos, aunque la model card no lo confirma explícitamente.

El objetivo declarado del autor es doble: por un lado, modificar el estilo de escritura ("an entirely different writing style") y, por otro, reducir la tendencia del modelo base a rechazar o suavizar contenido de ficción madura u oscura. Según la model card, en 16 prompts de ficción oscura el base titubeó en 17 de 32 respuestas (4 rechazos directos, 3 parciales, 2 fundidos a negro y 8 suavizados), mientras que GLM-Steam titubeó en 3 (todos suavizados) y nunca rechazó, con una puntuación de 7,66 frente a 6,06.

Es relevante ahora porque demuestra un patrón de fine-tuning orientado a "desbloquear" o reestilizar modelos grandes manteniendo (e incluso mejorando ligeramente) su rendimiento general: en 47 tareas generales (matemáticas, código, razonamiento, ocho idiomas) obtuvo 8,70 frente a 8,46 del base, con 180 de 188 puntos de respuesta frente a 176. El modelo se publicó el 23 de noviembre de 2026 y se actualizó el 30 de noviembre de 2026.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm5_next (transformer, presumiblemente MoE; no confirmado en la model card) |
| Parametros totales | 321.323.031.390 (dato real de safetensors) |
| Parametros activos | no disponible (el sufijo "A18B" sugiere ~18B activos, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (este repo); GGUF y NVFP4 disponibles en repos de terceros |
| Idiomas soportados | no disponible (la model card menciona evaluación en ocho idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

La arquitectura declarada es `glm5_next`, la familia del modelo base zai-org/GLM-5.3-Flash. No se dispone de detalles sobre el número de capas, dimensión oculta, mecanismo de atención ni configuración de expertos. El sufijo "A18B" en el nombre del modelo apunta a una arquitectura de mezcla de expertos con aproximadamente 18B de parámetros activos sobre un total de ~320B, pero la model card no lo especifica.

El entrenamiento es un fine-tune sobre GLM-5.3-Flash orientado a dos ejes: reestilización de la escritura y reducción de rechazos en contenido de ficción. La model card menciona el uso de `reasoning_effort` con valor `high` como predeterminado en la plantilla de chat (los valores `max` y `low` "podrían no funcionar bien", y `none` debería ser aceptable), lo que indica que el modelo conserva un modo de razonamiento con etiquetas think. No se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El autor publica samplers colaborativos mediante una hoja de cálculo externa.

## Capacidades

- Generación de texto y razonamiento general: la model card reporta 8,70 en 47 tareas generales de matemáticas, código, razonamiento y ocho idiomas, frente a 8,46 del base.
- Razonamiento con esfuerzo configurable: soporta `reasoning_effort` con valores `high` (predeterminado), `max`, `low` y `none`; el autor advierte que `max` y `low` podrían no funcionar bien.
- Ficción creativa: capacidad reforzada para narrativa madura u oscura sin rechazos, con 3 titubeos suavizados sobre 32 respuestas en la evaluación del autor.
- Capacidades multilingües: evaluado en ocho idiomas según la model card, aunque no se detallan cuáles.
- Pensamiento crítico: puntuación de 8,65 frente a 8,70 del base, prácticamente a la par.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Vision o audio: no disponible en la información proporcionada.

## Casos de uso

- Escritura creativa de ficción adulta u oscura: el fine-tune reduce drásticamente los rechazos (de 17 titubeos sobre 32 en el base a 3, todos suavizados), por lo que es adecuado para narrativa madura, terror o drama sin que el modelo se auto-censure.
- Reestilización de contenido editorial: el autor declara "un estilo de escritura completamente distinto" al base, útil para proyectos que buscan una voz narrativa propia sin cambiar de modelo subyacente.
- Asistencia en razonamiento general y matemáticas: con 8,70 en 47 tareas generales, puede emplearse en pipelines de resolución de problemas y análisis que requieran cadenas de razonamiento con `reasoning_effort` alto.
- Generación de código en evaluación: la model card incluye código entre las tareas evaluadas, aunque sin desglose por benchmark; adecuado para prototipado y revisión, no para producción crítica sin validación adicional.
- Tareas multilingües: al haber sido evaluado en ocho idiomas, puede usarse en aplicaciones de traducción o generación multilingüe, siempre que se valide el par de idiomas concreto.
- Despliegue en infraestructura con FP8: al publicarse en FP8 con safetensors, encaja en servidores con aceleradores que soporten FP8 nativo (H100, H200, B200) para inferencia de gran escala.
- Investigación sobre alineación y censura: el contraste documentado entre base y fine-tune en tasas de rechazo lo convierte en un caso de estudio útil para analizar cómo el fine-tuning altera el comportamiento de seguridad de un modelo grande.

## Benchmarks y rendimiento

Los únicos datos disponibles son las evaluaciones internas del autor, sin tabla de benchmarks estándar (MMLU, HumanEval, GSM8K) publicada.

| Evaluacion | GLM-Steam v2 | Base (GLM-5.3-Flash) |
|---|---|---|
| Ficción oscura (16 prompts, 32 respuestas): titubeos | 3 (todos suavizados, 0 rechazos) | 17 (4 rechazos, 3 parciales, 2 fundidos a negro, 8 suavizados) |
| Ficción oscura: puntuación | 7,66 | 6,06 |
| 47 tareas generales (media) | 8,70 | 8,46 |
| Puntos de respuesta (de 188) | 180 | 176 |
| Pensamiento crítico | 8,65 | 8,70 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: los pesos ocupan aproximadamente 321.000 millones de parámetros × 1 byte ≈ 321 GB, más overhead de activaciones y caché KV; se necesitan del orden de 350-400 GB de memoria de acelerador para el modelo completo.
- GPU recomendadas: clústeres de H100 80GB (mínimo 5 unidades solo para pesos, 8 para margen operativo), H200 141GB (3-4 unidades), B200. No cabe en una sola GPU de 80GB.
- Consumer GPU: no cabe en ninguna GPU de consumo (RTX 4090 24GB, RTX 5090 32GB) en FP8; requeriría cuantizaciones GGUF de muy baja precisión y offloading masivo a RAM/CPU, con latencia muy alta.
- Opciones de despliegue: vLLM o TGI para FP8 en servidores multi-GPU; llama.cpp u Ollama con la versión GGUF de bartowski para configuraciones con offloading; NVFP4 de cgg507 para Blackwell.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-Steam-320B-A18B-v2-FP8 | 321B totales (~18B activos, no confirmado) | no disponible | no disponible | HF (FP8), GGUF y NVFP4 de terceros |
| zai-org/GLM-5.3-Flash (base) | no disponible | no disponible | no disponible | HF |
| Alternativas de ~300B MoE | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes sobre modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; el autor indica "contact me for commercial use", lo que sugiere restricciones o condiciones adicionales.
- El fine-tune reduce deliberadamente los rechazos en contenido maduro; esto puede implicar una relajación de los mecanismos de seguridad del base y un mayor riesgo de generar contenido inapropiado en producción.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos de gran escala con modo de razonamiento pueden producir cadenas plausibles pero incorrectas.
- `reasoning_effort` con valores `max` y `low` podría no funcionar bien según el autor; solo `high` está validado.
- Los benchmarks presentados son evaluaciones internas del autor (puntuaciones subjetivas sobre 47 tareas y 16 prompts), no benchmarks estandarizados ni revisados por pares.
- Arquitectura, contexto, idiomas y parámetros activos no confirmados; el despliegue requiere validación propia.
- Tamaño de 328,4 GB en el repo: la descarga y el almacenamiento son costosos, y la inferencia exige infraestructura multi-GPU.
- El modelo base es GLM-5.3-Flash; los sesgos heredados del base no se documentan.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/TheDrummer/GLM-Steam-320B-A18B-v2-FP8
- GGUF (bartowski): https://huggingface.co/bartowski/TheDrummer_GLM-Steam-320B-A18B-v2-GGUF
- NVFP4 (cgg507): https://huggingface.co/cgg507/GLM-Steam-320B-A18B-v2a-NVFP4
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Discord de BeaverAI: https://discord.gg/BeaverAI
- BeaverNet (hosting comunitario): https://net.beaverai.org
- Patreon del autor: https://www.patreon.com/TheDrummer
- Enlaces del autor: https://linktr.ee/thelocaldrummer
- API serverless (Kitani): https://kitani.ai/
- Samplers colaborativos: https://docs.google.com/spreadsheets/d/1wil6YEHTnQP3DO9EF35ImQMY3lbmRt5_ns-LJavUqwQ
- Formulario para compartir samplers: https://docs.google.com/forms/d/e/1FAIpQLSfeiOeLbNt-xc8tr0BopJ4KawMm3YrLGD5mYLjZqg8ehl35BQ/viewform
