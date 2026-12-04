# reaperdoesntknow/DualMind

## Resumen

DualMind es un modelo de lenguaje de 1,7B parámetros efectivos (2.031.739.904 parámetros totales según los pesos en safetensors) desarrollado por reaperdoesntknow bajo el sello Convergent Intelligence LLC. Se trata de un ajuste fino supervisado (SFT) del modelo reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored, que a su vez deriva de la familia Qwen3. Su propuesta central es implementar un razonamiento de doble modalidad mental sobre unos pesos compartidos: el modelo alterna entre tres roles delimitados por etiquetas —exploración libre, examen adversarial y respuesta final— para estructurar un proceso de autocorrección interna.

La relevancia del modelo reside en su enfoque de "colisión multi-modelo colapsada en una sola arquitectura": en lugar de emplear varios modelos con modos de fallo distintos, DualMind condiciona la generación mediante tokens de rol para recrear una dinámica dialéctica dentro de un único conjunto de pesos. Esto permite que la fase de examen critique de forma adversarial la salida de la fase de exploración antes de sintetizar una respuesta limpia, un mecanismo que el autor vincula teóricamente con su marco de Cálculo de Discrepancias (DISC).

Arquitectónicamente es un transformer causal estándar de la familia Qwen3 (Qwen3ForCausalLM), con 2.048 dimensiones ocultas, 28 capas y atención GQA con 16 cabezas de consulta y 8 de clave/valor. Soporta una longitud de contexto de 40.960 tokens y fue entrenado en BF16 sobre una H100. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el modelo hereda la naturaleza "uncensored" de su base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 2.031.739.904 (~2,03B; 1,7B efectivos según el autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | No disponible (entrenado en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

DualMind es un transformer decoder-only de la familia Qwen3 con 28 capas, tamaño oculto de 2.048 y atención con query grouping (GQA) de 16 cabezas de consulta y 8 de clave/valor. El modelo parte de una cadena de destilación y ajuste: Qwen3-1.7B → DiStil-Qwen3-1.7B-uncensored (SFT sin censura) → Disctil-Qwen3-1.7B (refinamiento DISC) → DualMind. El entrenamiento se realizó mediante SFT con TRL sobre una H100 en precisión BF16, con 512 pasos y una tasa de aprendizaje de 5e-6.

El dataset principal empleado es KK04/LogicInference_OA, cuyos problemas de inferencia lógica se reformatearon al bucle cognitivo de DualMind: las oraciones de derivación se asignan al bloque de exploración, las de verificación y comprobación al bloque de examen, y la respuesta final al bloque de respuesta. La separación se realiza a nivel de oración mediante detección de disparadores ("check", "verify", "however", "but wait", etc.), con un respaldo posicional 70/30 cuando no se detecta transición natural. El autor indica que una siguiente iteración se entrena sobre Crownelius/Opus-4.6-Reasoning-3300x, con 2.160 muestras de razonamiento pre-separadas en columnas de pensamiento y solución.

La innovación técnica principal es el condicionamiento por rol sobre pesos compartidos: el modelo genera tres fases encadenadas (exploración libre, examen adversarial y síntesis) que emulan la dinámica de un array de colisión multi-modelo. El autor enmarca este mecanismo en su teoría de Cálculo de Discrepancias, donde la fase de exploración incrementa la energía de discrepancia, la de examen aplica una derivada adaptativa para detectar desviaciones y la de respuesta minimiza la discrepancia residual.

## Capacidades

- Generación de texto con razonamiento estructurado en tres fases mediante las etiquetas explore, examine y response.
- Razonamiento lógico y de inferencia, entrenado específicamente sobre problemas de LogicInference_OA.
- Autocorrección interna: la fase de examen relee y critica de forma adversarial la salida de exploración.
- Razonamiento matemático básico y demostraciones (el ejemplo de la model card es una prueba sobre números pares).
- Generación de cadenas de pensamiento (CoT) reformateadas al bucle dual.
- Conversación multi-turno (etiqueta conversational en los tags).
- Compatibilidad con text-generation-inference y endpoints.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes multi-paso ni visión o audio.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Razonamiento lógico y demostraciones matemáticas: el modelo está entrenado para completar el bucle exploración-examen-respuesta, lo que lo hace adecuado para problemas donde se requiere verificar pasos intermedios antes de dar una respuesta final.
- Generación de explicaciones autocorregidas: en tareas educativas o de tutoría, la fase de examen permite detectar y corregir errores en la derivación antes de presentar la respuesta al usuario.
- Prototipado de pipelines de razonamiento en investigación: sirve para experimentar con condicionamiento por rol y dinámicas de autocorrección sobre un modelo pequeño y desplegable en hardware modesto.
- Generación de datos sintéticos de razonamiento: el bucle dual produce trazas de exploración y crítica que pueden reutilizarse como datos de entrenamiento para modelos mayores.
- Despliegue en el borde (edge): con 1,7B parámetros efectivos y licencia Apache 2.0, es viable en GPUs de consumo y entornos con recursos limitados para tareas de razonamiento acotado.
- Experimentación con marcos teóricos DISC: útil para investigadores que quieran validar empíricamente el Cálculo de Discrepancias en un modelo abierto.
- Chat conversacional de dominio general: los tags indican capacidad conversacional, aunque sin garantías documentadas de calidad multilingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,1 GB solo para pesos (2,03B parámetros × 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: alrededor de 2,1 GB; en 4 bits, alrededor de 1,1 GB (estimaciones teóricas, no documentadas por el autor).
- GPU recomendadas: H100 (usada en entrenamiento), A100, y GPUs de consumo como RTX 4090, RTX 3090 o RTX 4060 Ti de 16 GB para cuantizaciones.
- Cabe en GPU de consumo: sí, especialmente en cuantizaciones de 8 y 4 bits; en BF16 requiere al menos 8 GB de VRAM.
- Opciones de despliegue: transformers (documentado), text-generation-inference (tag), y potencialmente llama.cpp, Ollama o vLLM si se generan conversiones GGUF (no documentadas oficialmente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| DualMind | ~2,03B (1,7B efectivos) | 40.960 | Apache 2.0 | Razonamiento dual por roles sobre pesos compartidos |
| Qwen3-1.7B | ~1,7B | 32.768 (típico en la familia) | Apache 2.0 | Modelo base generalista de la familia Qwen3 |
| DiStil-Qwen3-1.7B-uncensored | ~1,7B | No disponible | No disponible | SFT sin censura sobre Qwen3 |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de DualMind frente a estas alternativas. La comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- El modelo es un ajuste fino de un base "uncensored", por lo que puede generar contenido sin los filtros de seguridad habituales de la familia Qwen3 original.
- Riesgo de alucinación inherente a un modelo de 1,7B parámetros; la fase de examen no garantiza la corrección factual.
- El entrenamiento se centró en problemas de inferencia lógica; el rendimiento en otras tareas puede ser limitado.
- Idiomas soportados no documentados; se desconoce la calidad en castellano u otros idiomas distintos del inglés.
- La separación de las fases de razonamiento se realizó mediante heurísticas de detección de disparadores, lo que puede introducir artefactos en el formato de salida.
- El marco teórico DISC asociado no cuenta con validación independiente publicada en la información disponible.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- El modelo tiene 0 likes y un volumen de descargas moderado (1.709), lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind
- Modelo base: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Base intermedia mencionada: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/KK04/LogicInference_OA
- Dataset de siguiente iteración: https://huggingface.co/datasets/Crownelius/Opus-4.6-Reasoning-3300x
- Experimentos de colisión multi-arquitectura del autor: https://huggingface.co/reaperdoesntknow
