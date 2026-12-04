# YJZENG/chv-writers-qwen3-1.7b

## Resumen

CHV Writers es una colección de adaptadores LoRA entrenados sobre el modelo base YJZENG/chv-pi0-qwen3-1.7b, un derivado de Qwen3 de 1.700 millones de parámetros. El proyecto, denominado Counterfactually Verified Hindsight (CHV), es un trabajo de curso (CSE 8803, Georgia Tech, otoño de 2026) construido sobre el framework SEED. Su propósito es investigar si una señal de recompensa basada en la covarianza entre la mejora estimada de habilidad y el retorno F1 de estados hermanos puede sustituir a la recompensa de verosimilitud de SEED en el entrenamiento de escritores de habilidades (skill writers) para tareas de question answering con búsqueda.

El modelo no es un modelo generativo de propósito general, sino un artefacto de investigación: adaptadores LoRA de rango 16 y alpha 32 aplicados sobre todas las proyecciones de atención y MLP del modelo base, entrenados con GRPO. Cada adaptador corresponde a una configuración experimental concreta (semilla, tipo de recompensa, banco de entrenamiento), lo que permite auditar el efecto de la señal de recompensa de forma controlada. La relevancia actual es metodológica: aporta evidencia preregistrada sobre si la recompensa CHV mejora o perjudica el rendimiento frente a un escritor entrenado con supervisión (SFT).

El resultado principal, obtenido en una auditoría preregistrada de 300 estados abierta una sola vez, es un Delta_HA de -0,016 con intervalo de confianza al 95% de [-0,0346, -0,0001], lo que indica evidencia débil de perjuicio. La réplica con banco corregido arroja -0,017 [-0,0307, -0,0038]. Es decir, el modelo es relevante precisamente por documentar un resultado negativo con rigor estadístico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptadores LoRA (r=16, alpha=32) sobre proyecciones de atención y MLP |
| Parámetros totales | 1.700 millones en el modelo base; los adaptadores LoRA añaden un subconjunto no cuantificado en la información |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos del adaptador en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) más adapter_config.json, train_config.json y train_log.jsonl |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parámetros. Sobre él se aplican adaptadores LoRA de rango 16 y alpha 32 en todas las proyecciones de atención y MLP. El entrenamiento se realiza con GRPO mediante el script chv.scripts.train_writer, con tasa de aprendizaje 2e-5, coeficiente KL de 0,01, 64 fuentes por 32 objetivos por actualización y M=4 habilidades por fuente. El banco de entrenamiento original es exclusivamente HotpotQA, con una desviación declarada respecto al diseño previsto; existe una variante corregida con banco NQ+HotpotQA para replicación.

La innovación técnica reside en la señal de recompensa CHV: la covarianza de sigma(5 Delta) con los retornos F1 de estados hermanos, frente a la recompensa de verosimilitud de skill_gen de SEED. Se entrenaron múltiples configuraciones para control: semillas 17, 29 y 43 con recompensa CHV y con recompensa de verosimilitud, 100 actualizaciones cada una; además, controles de misma pregunta (writer_same_question_s17) y de trayectoria (writer_trajectory_s17) con 50 actualizaciones. Cada carpeta incluye el registro por actualización en train_log.jsonl, lo que facilita la reproducibilidad.

## Capacidades

- Generación de texto especializada en la escritura de habilidades (skills) para pipelines de question answering con búsqueda.
- Producción de habilidades condicionadas a fuentes y objetivos dentro del framework SEED.
- Razonamiento de múltiples pasos orientado a la descomposición de preguntas de HotpotQA y NQ.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes autónomos más allá del bucle de entrenamiento GRPO.
- Capacidades multilingües: no disponibles.
- No se documenta modo thinking, visión ni audio.
- Variantes de control (misma pregunta, trayectoria) para experimentación comparativa.

## Casos de uso

- Investigación en aprendizaje por refuerzo: comparar la recompensa CHV frente a la recompensa de verosimilitud de SEED en el entrenamiento de escritores de habilidades, usando las carpetas emparejadas por semilla para aislar el efecto de la señal.
- Reproducción de resultados: ejecutar los comandos del repositorio del proyecto para regenerar el Delta_HA de -0,016 y su intervalo de confianza, verificando la auditoría preregistrada sobre 300 estados.
- Auditoría metodológica: emplear los controles de misma pregunta y de trayectoria para estudiar si la mejora atribuida a CHV se debe a la señal o a artefactos del banco de entrenamiento.
- Estudio de sesgo de banco de datos: comparar las variantes con banco original (solo HotpotQA) y banco corregido (NQ+HotpotQA) para cuantificar el impacto de la composición del dataset en la recompensa.
- Docencia en cursos de ML: usar el proyecto como ejemplo completo de entrenamiento con GRPO, adaptadores LoRA y evaluación preregistrada con intervalos de confianza.
- Desarrollo de pipelines de skill generation: integrar el adaptador writer_chv_s17 como componente de generación de habilidades dentro de un sistema SEED más amplio, con la cautela de que el resultado principal sugiere un ligero perjuicio frente a SFT.

## Benchmarks y rendimiento

| Métrica | Resultado | Intervalo de confianza al 95% |
|---|---|---|
| Delta_HA (CHV - escritor SFT), auditoría preregistrada, 300 estados | -0,016 | [-0,0346, -0,0001] |
| Delta_HA, réplica con banco corregido | -0,017 | [-0,0307, -0,0038] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son las métricas de la auditoría preregistrada descritas arriba, que miden el efecto de la recompensa CHV frente al escritor SFT, no la calidad absoluta del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.700 millones de parámetros en bfloat16 requiere aproximadamente 3,4 GB solo para pesos; con overhead de activaciones y caché KV, entre 5 y 7 GB en función de la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; A100, H100 o RTX 4090 son holgadas para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080 y RTX 4090. En cuantización de 8 bits cabría en GPUs de 6-8 GB.
- Opciones de despliegue: transformers con peft (carga del adaptador mediante PeftModel.from_pretrained con el subfolder correspondiente), vLLM y TGI para el modelo base fusionado, llama.cpp y Ollama si se convierte a GGUF (no se proporcionan pesos GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CHV Writers (este) | 1,7 B base + LoRA | no disponible | Adaptador LoRA de investigación | apache-2.0 | Hugging Face, 0 descargas |
| Qwen3-1.7B | 1,7 B | no disponible | Modelo base generativo | apache-2.0 | Hugging Face, ampliamente disponible |
| SEED (framework) | depende del modelo base | no disponible | Framework de skill generation | no disponible | GitHub |
| Escritor SFT de referencia | 1,7 B | no disponible | Baseline supervisado del proyecto | no disponible | Referenciado en la auditoría |

La comparación más directa es con el escritor SFT del propio proyecto, frente al que se mide el Delta_HA. Frente a Qwen3-1.7B, la diferencia es que este repositorio no es un modelo generativo autónomo sino un conjunto de adaptadores experimentales. No se dispone de datos de benchmarks que permitan comparar calidad absoluta con alternativas de la misma categoría.

## Limitaciones y advertencias

- El resultado principal indica evidencia débil de perjuicio frente al escritor SFT (Delta_HA negativo), por lo que no debe presentarse como una mejora.
- El banco de entrenamiento original es exclusivamente HotpotQA, una desviación declarada respecto al diseño previsto; la réplica con banco corregido mitiga parcialmente este problema pero no lo elimina.
- El modelo está especializado en la escritura de habilidades para question answering con búsqueda; no es adecuado para generación de texto general.
- No se documentan idiomas soportados, longitud de contexto ni comportamiento multilingüe.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos conocidos no documentados.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y el framework SEED pueden tener condiciones adicionales que deben verificarse.
- Es un artefacto de investigación con 0 descargas y sin pipeline declarado; no hay evidencia de uso en producción.
- Los adaptadores dependen del modelo base YJZENG/chv-pi0-qwen3-1.7b, que debe cargarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YJZENG/chv-writers-qwen3-1.7b
- Modelo base: https://huggingface.co/YJZENG/chv-pi0-qwen3-1.7b
- Framework SEED: https://github.com/jinyangwu/SEED
