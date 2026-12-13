# noMushroom/samrpo-figure4_corrupted_length-dvao_p0_s43

## Resumen

samrpo-figure4_corrupted_length-dvao_p0_s43 es un checkpoint de investigación publicado por el usuario noMushroom, derivado mediante ajuste fino con aprendizaje por refuerzo sobre el modelo base Qwen/Qwen2.5-3B-Instruct. No se trata de un modelo de propósito general nuevo, sino de un artefacto experimental del proyecto SA-MRPO (multi-reward reinforcement learning), concebido para reproducir un resultado concreto de un artículo: la figura 4, correspondiente a una ejecución de referencia "no corrompida" con una recompensa de longitud cuadrática.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, con 3.397.103.616 parámetros totales en precisión float32, y ha sido entrenado durante una única época (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un límite de 4096 tokens por respuesta. La recompensa combina corrección y una penalización de longitud con intervalo (L_min, L_max) = (1000, 4000) tokens.

Su relevancia es acotada y fundamentalmente académica: sirve para reproducir y auditar los experimentos de SA-MRPO, no como modelo listo para producción. Al estar publicado con licencia qwen-research y sin métricas de evaluación propias en la información disponible, debe tratarse como material de laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion (el entrenamiento uso respuestas de hasta 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.4 mil millones de parámetros, y no introduce cambios arquitectónicos: el ajuste se realiza exclusivamente a nivel de pesos mediante aprendizaje por refuerzo. El método de entrenamiento indicado es DVAO, dentro del marco SA-MRPO de recompensas múltiples, con semilla 43.

El entrenamiento consistió en una época (149 pasos) sobre DeepScaleR-Preview, generando 4 respuestas por prompt con 256 prompts por paso, tasa de aprendizaje de 1e-6 y un límite de 4096 tokens por respuesta. La función de recompensa combina corrección de la respuesta con una recompensa de longitud cuadrática acotada entre 1000 y 4000 tokens, lo que orienta al modelo hacia razonamientos de longitud controlada en tareas matemáticas. El checkpoint corresponde a la ejecución de referencia "no corrompida" de la figura 4 del artículo, con configuración `samrpo/configs/figure4_corrupted_length.yaml` en el código publicado.

## Capacidades

- Generación de texto conversacional, heredada de Qwen2.5-3B-Instruct.
- Razonamiento matemático con cadenas de razonamiento de longitud controlada, fruto del entrenamiento con recompensa de longitud.
- Generación de código y respuesta a instrucciones, en la medida en que lo soporte el modelo base.
- Soporte multilingüe: no disponible de forma explícita en la información proporcionada; se heredaría del modelo base.
- Tool calling y function calling: no disponible de forma explícita; el modelo base Qwen2.5-Instruct lo soporta, pero no se documenta en este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente para este checkpoint.

## Casos de uso

- Reproducción de experimentos de SA-MRPO: cargar el checkpoint con `transformers` y ejecutar `python -m samrpo.evaluate` para validar la figura 4 del artículo y comparar con otras semillas y configuraciones.
- Investigación sobre recompensas de longitud: analizar cómo la recompensa cuadrática entre 1000 y 4000 tokens modifica la distribución de longitudes de las respuestas matemáticas frente al modelo base.
- Estudios de ablation de RL: usar este checkpoint como referencia "no corrompida" frente a variantes corrompidas del mismo experimento, manteniendo constantes semilla y dataset.
- Evaluación de métodos de recompensa múltiple: comparar DVAO con otras variantes de SA-MRPO sobre el mismo modelo base y dataset DeepScaleR-Preview.
- Generación de soluciones matemáticas con presupuesto de tokens: en entornos de investigación donde interese un razonamiento acotado a un rango de longitud concreto.
- Docencia y formación: ilustrar en cursos de RLHF/RLVR cómo un ajuste de 149 pasos altera el comportamiento de un modelo de 3B en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: en torno a 13,6 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB para trabajar con comodidad.
- Cuantización: no se publican versiones GGUF ni cuantizadas; sería necesario generarlas a partir de los pesos safetensors (por ejemplo, con llama.cpp) para reducir requisitos.
- GPU recomendadas: A100 o H100 para evaluación a gran escala; RTX 4090 (24 GB) suficiente para inferencia en float32 con contexto moderado; GPUs de 16 GB requerirían cuantización a 8 bits o inferior.
- Cabe en GPU de consumo: sí, en RTX 4090 y, con cuantización, en GPUs de 16 GB.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (etiqueta endpoints_compatible), vLLM; llama.cpp u Ollama solo tras convertir los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-figure4_corrupted_length-dvao_p0_s43 | 3,4B | no disponible | RL (SA-MRPO/DVAO) sobre DeepScaleR-Preview | qwen-research | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (según model card del base) | SFT + preferencias | qwen-research | Hugging Face |
| Qwen/Qwen2.5-Math-7B-Instruct | 7,6B | 4.096 tokens (según model card del base) | SFT especializado en matemáticas | qwen-research | Hugging Face |

La comparación con Qwen2.5-3B-Instruct es la más directa, ya que este checkpoint es una derivación suya; las diferencias se limitan al ajuste por RL y no a la arquitectura. Frente a modelos matemáticos dedicados de mayor tamaño, este checkpoint no ofrece métricas públicas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni se han publicado evaluaciones de calidad, seguridad o robustez.
- Riesgo de alucinación: inherente al modelo base y no mitigado específicamente; el ajuste por RL sobre matemáticas puede no mejorar el comportamiento fuera de ese dominio.
- Sesgos: no documentados; se heredan los del modelo base Qwen2.5-3B-Instruct.
- Idiomas: no se especifican; el entrenamiento se centró en un dataset matemático en inglés, lo que puede degradar el rendimiento en castellano.
- Licencia: Qwen Research License, que restringe el uso comercial; es necesario revisar sus términos antes de cualquier despliegue.
- Contexto: la información no documenta la ventana de contexto efectiva de este checkpoint; el entrenamiento usó respuestas de hasta 4096 tokens.
- Reproducibilidad: al ser un checkpoint de una semilla concreta (43), los resultados pueden no generalizarse a otras ejecuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-figure4_corrupted_length-dvao_p0_s43
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento (DeepScaleR-Preview): no disponible en la información proporcionada
- Código del proyecto SA-MRPO: no disponible en la información proporcionada
