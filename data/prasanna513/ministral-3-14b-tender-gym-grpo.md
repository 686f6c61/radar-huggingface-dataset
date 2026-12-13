# prasanna513/ministral-3-14b-tender-gym-grpo

## Resumen

Ministral-3-14B Tender Gym GRPO es un ajuste fino del modelo multimodal mistralai/Ministral-3-14B-Reasoning-2512, desarrollado por el usuario prasanna513 para la competición White Circle Halo (pista ft-mistral). El modelo está especializado en la investigación de fraude en contratación pública, concretamente en la detección de ofertas de cobertura (cover bids) y compras fraccionadas (split purchases), mediante el uso de herramientas SQLite de solo lectura (`run_sql`) y búsqueda de texto completo (`search_text`) en el entorno Verran Tender Gym.

Se trata de un post-entrenamiento en dos etapas: primero un SFT con LoRA sobre 301 investigaciones multi-turno correctamente resueltas, y después un GRPO ambiental en línea con 1.152 episodios multi-turno. El modelo base tiene 13.945 millones de parámetros (14B) y arquitectura Mistral 3 con capacidad de entrada imagen-texto, aunque el ajuste se centra en el razonamiento conversacional y el uso de herramientas sobre datos estructurados.

Su relevancia es acotada pero específica: demuestra cómo el entrenamiento con recompensas ambientales (GRPO) puede multiplicar por 7-10x la capacidad de detección de fraude de un modelo base en un dominio vertical, manteniendo licencia Apache 2.0 y compatibilidad con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral 3 (image-text-to-text) |
| Parametros totales | 13.945.031.680 (13,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors BF16, 55,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-14B-Reasoning-2512, un transformer multimodal de Mistral AI con capacidad de entrada imagen-texto. Sobre esa base se aplicó un post-entrenamiento en dos fases. La etapa 1 consistió en un SFT con LoRA (r=64, alpha=128) durante 5 épocas (180 pasos), usando solo el objetivo de modelado de lenguaje sobre 301 investigaciones multi-turno calificadas como correctas del dataset narangankit86/verran-tender-gym-data. La etapa 2 aplicó GRPO ambiental en línea con Halo 1.3.1 y SGLang 0.5.22, con paridad de sincronización de pesos de 0.000 nats, pérdida DAPO y una matriz de costes asimétrica denominada evidence-3.4, durante 24 pasos que generaron 1.152 episodios multi-turno.

La innovación principal es el uso de GRPO ambiental con recompensas basadas en la calidad de la investigación (matriz de costes asimétrica que penaliza falsos positivos y falsos negativos de forma distinta), en lugar de RLHF clásico. El entrenamiento se ejecutó en Hugging Face Jobs. No se especifican el número de tokens de entrenamiento ni la composición completa del dataset más allá de las 301 investigaciones iniciales.

## Capacidades

- Razonamiento multi-turno con uso de herramientas: invoca `run_sql` para consultas SQLite de solo lectura y `search_text` para búsqueda de texto completo.
- Detección de fraude en contratación pública: identifica ofertas de cobertura y compras fraccionadas.
- Investigación agéntica de múltiples pasos: planifica y ejecuta secuencias de consultas para reunir evidencia.
- Generación de texto conversacional en el dominio de procurement.
- Capacidad multimodal de entrada imagen-texto heredada del modelo base (no se documenta su uso en el ajuste).
- Soporte de etiquetas think heredado del modelo base de razonamiento.
- No se documentan capacidades multilingües específicas ni tool calling genérico fuera del entorno Verran Tender Gym.

## Casos de uso

- Auditoría de contratación pública: el modelo puede investigar licitaciones sospechosas ejecutando consultas SQLite sobre bases de datos de contratos y buscando patrones de ofertas de cobertura entre proveedores, gracias a su entrenamiento específico en `run_sql` y `search_text`.
- Detección de compras fraccionadas: identifica contratos divididos artificialmente para eludir umbrales de licitación, con una recall del 88,5% en el conjunto de test, lo que lo hace adecuado para revisiones automatizadas de gasto público.
- Triaje de alertas en unidades antifraude: al reducir la tasa de falsos positivos al 26,9% frente al 40,9% del base, puede priorizar casos para revisión humana en flujos de trabajo con recursos limitados.
- Asistente de investigación para auditores: guía conversaciones multi-turno donde el auditor plantea hipótesis y el modelo ejecuta consultas de evidencia sobre la base de datos de licitaciones.
- Monitorización continua de proveedores: integrado en pipelines que consultan periódicamente registros de contratación para detectar patrones de colusión entre licitadores.
- Formación y simulación: el entorno Verran Tender Gym permite usarlo como agente de práctica para entrenar a investigadores humanos en técnicas de detección de fraude.
- Evaluación comparativa de modelos en dominios verticales: sirve como referencia de cómo el GRPO ambiental mejora la precisión en tareas de detección con clases desbalanceadas.

## Benchmarks y rendimiento

Resultados en test retenido de 3 semillas (12 mundos de test disjuntos, juez Qwen/Qwen3.8-27B-FP8):

| Metrica | Base Ministral-3-14B | SFT (semilla 1) | GRPO ambiental (media 3 semillas) |
|---|---:|---:|---:|
| F2 (mezcla natural 21,7%) | 0,0907 | 0,5530 | 0,6573 (7,25x) |
| F2 @ 5% fraude | 0,0426 | — | 0,3817 (8,96x) |
| F2 @ 1% fraude | 0,0113 | — | 0,1201 (10,63x) |
| F1 | 0,0783 | 0,4570 | 0,5527 |
| Precision (mezcla 21,7%) | 0,0637 | 0,3530 | 0,4370 |
| Recall | 10,1% | 64,4% | 75,3% |
| Tasa de falsas alarmas | 40,9% | 32,7% | 26,9% |
| Calificacion media (-3 a +1) | -0,6063 | -0,1090 | +0,0153 |
| Recall ofertas de cobertura | 3,5% (5/144) | 54,2% (26/48) | 62,8% (86/137) |
| Recall compras fraccionadas | 17,4% (23/132) | 76,2% (32/42) | 88,5% (115/130) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 55,8 GB en BF16, por lo que requiere aproximadamente 56 GB de VRAM en precisión completa; en cuantización de 8 bits bajaría a unos 14-16 GB y en 4 bits a unos 8-10 GB (estimación, no confirmada por el autor).
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) solo con cuantización de 8 bits o inferior.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) únicamente con cuantización agresiva y posiblemente perdiendo calidad en el uso de herramientas.
- Opciones de despliegue: transformers (librería indicada), SGLang 0.5.22 (usado en el entrenamiento), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no disponibles en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-14B Tender Gym GRPO | 13,9B | no disponible | Fraude en contratacion publica | Apache 2.0 | Hugging Face (4 descargas) |
| Ministral-3-14B-Reasoning-2512 (base) | 13,9B | no disponible | Razonamiento general | Apache 2.0 | Hugging Face (Mistral AI) |
| Qwen/Qwen3.8-27B-FP8 (juez) | 27B | no disponible | Evaluacion general | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos especializados en detección de fraude en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera del dominio de contratación pública y del entorno Verran Tender Gym no está documentado.
- Solo 4 descargas y 0 likes: no hay validación comunitaria independiente de los resultados reportados.
- Los benchmarks proceden de la propia model card del autor y usan un juez concreto (Qwen3.8-27B-FP8); no se ha replicado de forma independiente.
- Riesgo de alucinación en la generación de evidencia: aunque usa herramientas de solo lectura, podría interpretar incorrectamente resultados SQL o texto.
- Idiomas soportados no documentados; probablemente hereda el multilingüismo del base, pero no está confirmado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas.
- La tasa de falsas alarmas del 26,9% sigue siendo elevada para producción sin revisión humana.
- El uso de herramientas está restringido a `run_sql` y `search_text` sobre SQLite; no se documenta tool calling genérico.
- Fecha de creación futura (2026-12-12) en los metadatos, lo que puede indicar inconsistencias en el registro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prasanna513/ministral-3-14b-tender-gym-grpo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Reasoning-2512
- Dataset de entrenamiento: https://huggingface.co/datasets/narangankit86/verran-tender-gym-data
- Juez de evaluación: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
