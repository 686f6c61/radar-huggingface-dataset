# ronke21/rlcl-Qwen2.5-1.5B-Instruct-eot-cyber-s124

## Resumen

El modelo `rlcl-Qwen2.5-1.5B-Instruct-eot-cyber-s124`, publicado por el usuario ronke21 en Hugging Face, es un ajuste fino (fine-tune) del modelo base Qwen/Qwen2.5-1.5B-Instruct. Por las etiquetas asociadas (`rlcl`, `forgetting`, `lora-merged`), se trata de un experimento de investigación orientado al estudio de olvido catastrófico (catastrophic forgetting) mediante técnicas de regularización o continual learning (RLCL), con los adaptadores LoRA fusionados en los pesos finales.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5, con 1.543.714.304 parámetros totales (aproximadamente 1,5 mil millones) y pesos en formato safetensors. El sufijo `eot-cyber-s124` sugiere un entrenamiento específico sobre un subconjunto de datos relacionados con ciberseguridad, probablemente con 124 pasos o muestras, aunque esta interpretación no está confirmada en la información disponible.

Su relevancia es principalmente académica: sirve como artefacto reproducible para estudiar cómo el ajuste fino sobre dominios especializados afecta a las capacidades generales del modelo base. No obstante, el acceso está restringido (gated) y no se han publicado datos de benchmarks, licencia ni idiomas soportados, lo que limita su uso en producción sin una evaluación previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-1.5B-Instruct, no confirmada en esta ficha) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Tecnica de ajuste | LoRA fusionado (lora-merged) |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atención causal estándar, normalización RMSNorm y embeddings rotatorios (RoPE). El modelo resultante mantiene la misma topología que el base, ya que el ajuste se realizó mediante LoRA y los adaptadores se fusionaron posteriormente en los pesos (`lora-merged`), sin alterar el número de parámetros.

El entrenamiento se enmarca en la etiqueta `rlcl` (probablemente *Regularized Learning for Continual Learning* o una variante similar) y `forgetting`, lo que indica que el objetivo del experimento era medir y mitigar el olvido de capacidades previas al especializar el modelo en un dominio concreto. El sufijo `eot-cyber-s124` apunta a un conjunto de datos de ciberseguridad y a una configuración de entrenamiento concreta (posiblemente 124 pasos o muestras). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO adicionales. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones de complejidad media, limitado por el tamaño de 1,5B parámetros.
- Generación de código y resolución de problemas matemáticos sencillos, con la calidad esperable en un modelo de esta escala.
- Soporte de conversaciones multi-turno, sujeto a la ventana de contexto del modelo base (no verificada en esta ficha).
- Posible especialización en contenido de ciberseguridad derivada del ajuste fino, aunque no documentada formalmente.
- Soporte de tool calling y function calling: no confirmado en esta ficha; se heredaría del base si no se ha degradado durante el ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como artefacto para comparar la retención de capacidades generales frente al modelo base tras el ajuste especializado, midiendo la degradación en tareas de MMLU o GSM8K antes y después.
- Evaluación de técnicas de continual learning: útil para reproducir experimentos con LoRA fusionado y analizar qué capas concentran el olvido, comparando pesos o activaciones con el base.
- Prototipado de asistentes de ciberseguridad: en entornos controlados, puede emplearse para generar explicaciones sobre conceptos de seguridad, siempre con validación humana y sin confiar en su precisión técnica.
- Generación de datos sintéticos para aumento de dataset: el modelo puede producir ejemplos etiquetados en el dominio de ciberseguridad que luego se filtran y revisan manualmente antes de usarse en entrenamientos posteriores.
- Docencia y divulgación: útil para demostrar en un aula o taller cómo un fine-tune pequeño modifica el comportamiento de un modelo instruct y qué riesgos introduce en términos de sesgos y alucinaciones.
- Baseline en pipelines de evaluación: al ser un modelo de 1,5B con pesos safetensors, se puede desplegar en vLLM o TGI para comparar latencia y calidad frente a otros fine-tunes del mismo base dentro de un banco de pruebas interno.
- Análisis de seguridad de modelos: permite estudiar si el ajuste en ciberseguridad incrementa la probabilidad de generar contenido de doble uso (explicaciones de exploits, comandos ofensivos) y calibrar filtros de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No se dispone de datos de MMLU, HumanEval, GSM8K ni de comparaciones numéricas con el modelo base o con otros fine-tunes.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 1,6-2 GB para pesos.
- VRAM estimada en cuantización de 4 bits (si se generara una GGUF/AWQ, no publicada): aproximadamente 1-1,5 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente para FP16; para 4 bits basta con 4 GB.
- Cabe en GPU consumer: sí, en todas las RTX modernas y en muchas iGPU con suficiente memoria unificada.
- Opciones de despliegue: transformers (nativo), text-generation-inference (TGI, etiqueta presente), vLLM, llama.cpp u Ollama solo si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput estimados: no disponibles; en una RTX 4090 en FP16 se espera un throughput del orden de miles de tokens por segundo en batch, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| rlcl-Qwen2.5-1.5B-Instruct-eot-cyber-s124 | 1,54B | No disponible | No disponible | Restringido (gated) | Fine-tune experimental con LoRA fusionado |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (según model card del base) | Apache 2.0 (según model card del base) | Abierto | Modelo base oficial, con benchmarks publicados |
| Qwen/Qwen2.5-1.5B | 1,54B | 32.768 tokens (según model card del base) | Apache 2.0 (según model card del base) | Abierto | Variante base sin ajuste instruct |
| Fine-tunes comunitarios de Qwen2.5-1.5B | ~1,54B | Variable | Variable | Variable | Calidad y licencia dependen del autor |

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que impide su uso directo en pipelines automatizados sin gestión previa de permisos.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe contactarse con el autor o asumirse riesgo legal.
- Idiomas no documentados: no hay garantía de comportamiento multilingüe más allá de lo que herede del base.
- Riesgo de olvido catastrófico: la propia etiqueta `forgetting` sugiere que el ajuste puede haber degradado capacidades generales del modelo base; es imprescindible evaluar antes de usar en producción.
- Riesgo de alucinación: como todo modelo de 1,5B, tiende a inventar hechos, especialmente en dominios técnicos como ciberseguridad.
- Sesgos: no documentados; se heredan los del base y se añaden los del dataset de ajuste, que no se ha publicado.
- Contenido de doble uso: el ajuste en ciberseguridad puede incrementar la probabilidad de generar instrucciones ofensivas o explicaciones de exploits; requiere filtros de salida.
- Sin benchmarks: no hay evidencia pública de calidad, lo que desaconseja su adopción en producción sin una evaluación interna.
- Sin cuantizaciones publicadas: no hay GGUF, AWQ ni GPTQ, lo que limita el despliegue en entornos de bajos recursos sin trabajo adicional.
- Fecha de creación futura (2026-12-13): la metadata indica una fecha posterior a la actual, lo que puede reflejar un error del autor o un repositorio de prueba; conviene verificar la integridad de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-1.5B-Instruct-eot-cyber-s124
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper de Qwen2.5 (arXiv): https://arxiv.org/abs/2412.15115
