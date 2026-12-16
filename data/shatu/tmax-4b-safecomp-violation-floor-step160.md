# shatu/tmax-4b-safecomp-violation-floor-step160

## Resumen

`tmax-4b-safecomp-violation-floor-step160` es un checkpoint de ajuste fino mediante aprendizaje por refuerzo sobre el modelo base `allenai/tmax-4b`, publicado por el usuario `shatu` en Hugging Face. Por los tags asociados (`terminal-agent`, `safety`, `reinforcement-learning`), el modelo está orientado a tareas de agente de terminal con un componente explícito de seguridad, y el sufijo del nombre sugiere un ajuste con una restricción o "suelo" de violaciones de seguridad en el paso 160 de entrenamiento.

El modelo se distribuye en formato `safetensors` con un tamaño de repositorio de 8,4 GB, lo que es coherente con un modelo de aproximadamente 4.000 millones de parámetros en precisión de 16 bits (el nombre indica "4b", aunque el recuento de parámetros no está verificado). El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

La relevancia de este checkpoint es limitada pero específica: se trata de un artefacto de investigación sobre entrenamiento por refuerzo con restricciones de seguridad en agentes de terminal, no de un modelo generalista de producción. No hay información pública sobre licencia, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag de familia: `qwen3_5`; modelo base `allenai/tmax-4b`) |
| Parametros totales | no disponible (el nombre indica "4b"; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura en la información disponible. El tag de familia `qwen3_5` apunta a una arquitectura de tipo transformer de la familia Qwen 3.5, y el modelo base declarado es `allenai/tmax-4b`, un modelo de 4.000 millones de parámetros de AllenAI orientado a agentes de terminal. El pipeline declarado es `reinforcement-learning`, lo que indica que el checkpoint es el resultado de un proceso de ajuste por refuerzo sobre ese modelo base.

El nombre del checkpoint (`safecomp-violation-floor-step160`) sugiere un entrenamiento con una restricción de tipo "floor" sobre el número de violaciones de seguridad (safecomp), capturado en el paso 160. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como DPO, PPO o GRPO. Tampoco hay información sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base `allenai/tmax-4b`.
- Ejecución de tareas de agente de terminal (tag `terminal-agent`): el modelo está orientado a interactuar con entornos de línea de comandos.
- Componente de seguridad (tag `safety`): el ajuste por refuerzo incorpora una restricción sobre violaciones de seguridad, presumiblemente para reducir acciones peligrosas en el entorno de terminal.
- Soporte de tool calling / function calling: no disponible de forma explícita, aunque es esperable en un modelo de agente de terminal.
- Soporte de agentes y razonamiento multi-paso: sí, por su orientación a agentes de terminal.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación de seguridad en agentes de terminal: el checkpoint puede utilizarse como referencia para medir cómo una restricción de "violation floor" durante el RL afecta a la tasa de acciones inseguras (comandos destructivos, exfiltración de datos, escalada de privilegios) en un entorno controlado.
- Investigación en aprendizaje por refuerzo con restricciones: sirve como punto de comparación (step 160) frente a otros checkpoints de la misma trayectoria de entrenamiento para estudiar la evolución de la recompensa y de las violaciones de seguridad.
- Automatización de tareas de administración de sistemas en sandbox: el modelo puede ejecutar comandos y encadenar pasos en un contenedor aislado, aprovechando su entrenamiento como agente de terminal.
- Generación de scripts de shell con verificación de seguridad: en pipelines internos, el modelo puede proponer comandos y ser filtrado por una capa de validación que aproveche su sesgo hacia acciones menos peligrosas.
- Benchmarking de robustez de agentes: útil para comparar la tasa de éxito y la tasa de violaciones frente al modelo base `allenai/tmax-4b` sin ajuste de seguridad.
- Reproducción de experimentos de RL: al estar publicado como checkpoint intermedio (step 160), permite reproducir curvas de entrenamiento y analizar la estabilidad del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~4.000 millones de parámetros en FP16 requiere aproximadamente 8 GB de VRAM solo para pesos, más overhead de contexto y KV cache; en cuantización de 8 bits, alrededor de 4-5 GB; en 4 bits, alrededor de 2,5-3 GB. Estas cifras son estimaciones genéricas y no están verificadas para este checkpoint.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs consumer de gama alta (RTX 4090, RTX 3090) en FP16, y en GPUs de gama media (RTX 4070, RTX 3060 12 GB) con cuantización.
- Cabe en GPU consumer: previsiblemente sí, en GPUs con 8 GB o más en cuantización, aunque no hay confirmación oficial.
- Opciones de despliegue: no disponible. Al ser un modelo de la familia Qwen 3.5 en safetensors, es esperable compatibilidad con vLLM, TGI y llama.cpp tras conversión a GGUF, pero no está documentado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shatu/tmax-4b-safecomp-violation-floor-step160` | ~4B (sin verificar) | no disponible | no disponible | no disponible | Gated en Hugging Face |
| `allenai/tmax-4b` (modelo base) | ~4B | no disponible | no disponible | no disponible | Público en Hugging Face |
| Otros checkpoints de la misma trayectoria RL | ~4B | no disponible | no disponible | no disponible | no disponible |

La comparativa más directa es con el modelo base `allenai/tmax-4b`, del que este checkpoint es un ajuste por refuerzo. No se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Al derivar de `allenai/tmax-4b`, habría que verificar la licencia del modelo base antes de cualquier uso en producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción para su uso automatizado.
- Checkpoint intermedio (step 160): no es necesariamente la versión final ni la mejor de la trayectoria de entrenamiento; su rendimiento puede ser inferior a checkpoints posteriores.
- Riesgo de alucinación: no evaluado; en tareas de agente de terminal, una alucración puede traducirse en comandos peligrosos.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles.
- El ajuste de seguridad ("safecomp violation floor") no garantiza ausencia de acciones peligrosas; debe combinarse con sandboxing y validación externa en cualquier despliegue real.
- El recuento de parámetros no está verificado y el tamaño de pesos no debe inferirse del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/shatu/tmax-4b-safecomp-violation-floor-step160
- Modelo base: https://huggingface.co/allenai/tmax-4b
