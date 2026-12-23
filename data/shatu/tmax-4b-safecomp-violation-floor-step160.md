# shatu/tmax-4b-safecomp-violation-floor-step160

## Resumen

`shatu/tmax-4b-safecomp-violation-floor-step160` es un checkpoint de ajuste fino derivado de `allenai/tmax-4b`, publicado por el usuario `shatu` en Hugging Face. Las etiquetas del repositorio lo sitúan en el ámbito de los agentes de terminal (`terminal-agent`) y de la seguridad (`safety`), con un pipeline declarado de `reinforcement-learning`, lo que sugiere un entrenamiento posterior mediante refuerzo orientado a moderar o penalizar violaciones de cumplimiento normativo en un entorno de ejecución de comandos.

El modelo se distribuye en formato `safetensors` con arquitectura etiquetada como `qwen3_5`, lo que apunta a una familia de transformers densos de la línea Qwen 3.5. El nombre del checkpoint (`safecomp-violation-floor-step160`) indica un paso concreto (160) de un proceso de optimización con un suelo o umbral de violaciones de seguridad, aunque no se documenta la metodología exacta.

Su relevancia es limitada pero específica: se trata de un artefacto experimental de investigación sobre alineamiento y seguridad en agentes que operan terminales, con acceso restringido y sin model card pública que detalle datos de entrenamiento, licencia o idiomas. El tamaño del repositorio (58,9 GB) es desproporcionado respecto a un modelo de 4B en `safetensors`, lo que sugiere la presencia de múltiples checkpoints o artefactos de entrenamiento adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3_5`) |
| Parametros totales | 4B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos `safetensors`) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | `safetensors` |
| Modelo base | `allenai/tmax-4b` |
| Pipeline declarado | `reinforcement-learning` |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura declarada es `qwen3_5`, es decir, un transformer denso de la familia Qwen 3.5 con aproximadamente 4.000 millones de parámetros según la nomenclatura del checkpoint. El modelo parte de `allenai/tmax-4b`, un modelo base de 4B parámetros, y sobre él se aplica un ajuste fino con aprendizaje por refuerzo, tal como indica el pipeline `reinforcement-learning` y el sufijo `step160` del nombre.

El identificador `safecomp-violation-floor` sugiere que la señal de recompensa del RL penaliza violaciones de cumplimiento de seguridad por debajo de un umbral (`floor`) en tareas de agente de terminal. No se dispone de información pública sobre el conjunto de datos de entrenamiento, el número de tokens, la composición del dataset, ni si se emplearon técnicas como DPO, PPO o GRPO. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base `allenai/tmax-4b`.
- Ejecución de tareas de agente de terminal (`terminal-agent`): interpretación de comandos, planificación de pasos y uso de herramientas de shell.
- Comportamiento orientado a seguridad: el ajuste por RL busca reducir violaciones de cumplimiento normativo durante la operación del agente.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible, aunque es esperable en un modelo de agente de terminal.
- Razonamiento multi-paso y uso de agentes: implícito en la categoría `terminal-agent`.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento (etiquetas think), visión o audio: no disponibles.

## Casos de uso

- Agentes de terminal para automatización de tareas de sistema: el modelo puede recibir instrucciones en lenguaje natural y traducirlas en secuencias de comandos de shell, con un ajuste de RL que penaliza acciones inseguras o fuera de política.
- Investigación en alineamiento y seguridad de agentes: sirve como checkpoint intermedio (`step160`) para estudiar cómo evoluciona la tasa de violaciones de cumplimiento a lo largo del entrenamiento por refuerzo.
- Evaluación de políticas de cumplimiento en entornos simulados: útil para comparar el comportamiento del modelo frente al base `allenai/tmax-4b` en tareas con restricciones normativas.
- Generación de scripts de administración con salvaguardas: el ajuste de seguridad puede reducir la probabilidad de comandos destructivos (`rm -rf`, cambios de permisos, etc.) en pipelines de automatización.
- Benchmarking de robustez en agentes de terminal: como referencia experimental para medir el efecto del RL sobre la tasa de violaciones frente a otros checkpoints de la misma serie.
- Prototipado de asistentes de operaciones (DevOps/SRE): el modelo puede asistir en diagnóstico y ejecución de comandos en entornos controlados, siempre que se valide su comportamiento por la ausencia de documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un modelo denso de 4B en `safetensors` en precisión completa (fp16/bf16) se requiere aproximadamente 8-10 GB de VRAM, y en cuantización de 4 bits alrededor de 3-4 GB, aunque estos valores son estimaciones generales y no datos publicados del modelo.
- GPU recomendadas: no disponibles; por tamaño, cabría en GPUs de consumo como RTX 3090/4090 en cuantización, y en A100/H100 para entrenamiento o inferencia en precisión completa.
- Cabe en consumer GPU: previsiblemente sí, en cuantización, aunque no hay confirmación oficial.
- Opciones de despliegue: no documentadas; al ser `safetensors` con arquitectura tipo Qwen, sería compatible con vLLM, TGI, llama.cpp (tras conversión a GGUF) y Ollama (tras conversión), pero no se confirma.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| `shatu/tmax-4b-safecomp-violation-floor-step160` | 4B (sin verificar) | No disponible | No disponible | Gated | Checkpoint RL experimental |
| `allenai/tmax-4b` | 4B | No disponible | No disponible | No disponible | Modelo base del que deriva |
| Qwen 3.5 (familia) | Variable (4B y otros) | No disponible | No disponible | No disponible | Arquitectura de referencia |

No se dispone de datos suficientes para una comparativa detallada con alternativas concretas de la misma categoría (agentes de terminal con ajuste de seguridad).

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso inmediato y su reproducibilidad.
- Ausencia de model card: no hay documentación sobre licencia, idiomas, datos de entrenamiento ni metodología de RL, lo que impide evaluar su idoneidad para uso comercial.
- Licencia no disponible: no se puede asumir permiso de uso comercial ni redistribución.
- Checkpoint intermedio (`step160`): no es necesariamente una versión final ni la mejor de la serie; su comportamiento puede ser inestable.
- Riesgo de alucinación: inherente a modelos de 4B y no evaluado en la información disponible.
- Sesgos conocidos: no documentados, pero heredados del modelo base `allenai/tmax-4b`.
- Limitaciones de contexto e idioma: desconocidas.
- El tamaño del repositorio (58,9 GB) sugiere artefactos adicionales no documentados; conviene revisar el contenido antes de descargar.
- No se recomienda su uso en producción sin una evaluación propia de seguridad y cumplimiento.

## Enlaces

- Hugging Face: https://huggingface.co/shatu/tmax-4b-safecomp-violation-floor-step160
- Modelo base: https://huggingface.co/allenai/tmax-4b
