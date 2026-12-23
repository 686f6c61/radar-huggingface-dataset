# yyuanuw/PEAR-LIBERO-negatives-lowclipPPO-epoch3

## Resumen

PEAR-LIBERO-negatives-lowclipPPO-epoch3 es un checkpoint de investigación publicado por el usuario yyuanuw en Hugging Face, derivado mediante fine-tuning completo del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only. Se trata de un modelo orientado a robótica (pipeline `robotics`, etiquetado con `libero` y `pear`), entrenado con una variante de PPO con recorte inferior ("lower-clip PPO push-down") que incorpora el uso directo de trayectorias fallidas ("direct use of failures") en el bucle de aprendizaje por refuerzo. El checkpoint corresponde a la época 3 y, según la propia model card, se encuentra degradado respecto al paso 155.

El modelo base pertenece a la familia Qwen3.5 (tag `qwen3_5`) con aproximadamente 27.356 millones de parámetros en pesos completos y un tamaño de repositorio de 54,7 GB en formato safetensors y precisión bf16. Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación para estudiar cómo el uso explícito de negativos y el recorte en la actualización PPO afectan al rendimiento en tareas de manipulación robótica del benchmark LIBERO. No cuenta con descargas ni likes en el momento de la consulta y no dispone de licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag `qwen3_5`; arquitectura de la familia Qwen3.5 no detallada en la información) |
| Parametros totales | 27.356.728.560 (~27,36 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El checkpoint es un fine-tuning completo en bf16 del modelo mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, que a su vez se apoya en la familia Qwen3.5 y en el marco PEAR (Policy/Perception for Embodied Agents in Robotics, según la nomenclatura del repositorio). La model card describe el método de entrenamiento como "RS + lower-clip PPO push-down (standard one-optimiser form)", es decir, una combinación de refuerzo supervisado (RS) con PPO en su formulación estándar de un único optimizador, introduciendo un recorte inferior que penaliza las actualizaciones de política hacia acciones de bajo valor. La innovación principal es el "direct use of failures": en lugar de descartar episodios fallidos, se incorporan como señal negativa en el entrenamiento.

El checkpoint corresponde a la época 3 y la propia model card advierte de que está degradado respecto al paso 155, lo que sugiere que el rendimiento óptimo se alcanzó antes y que este artefacto documenta una fase posterior del entrenamiento. No se detallan en la información disponible el número de tokens, la composición del dataset, la presencia de RLHF/DPO ni detalles adicionales sobre la arquitectura interna (atención, capas, mecanismos de decodificación).

## Capacidades

- Control robótico y manipulación en el benchmark LIBERO (tareas de pick-and-place, apilado, apertura de cajones, etc., según la convención del benchmark).
- Aprendizaje por refuerzo con uso explícito de trayectorias fallidas como señal negativa.
- Generación de acciones/políticas condicionadas a observaciones del entorno, si el modelo base sigue el formato de política visomotora típico de PEAR.
- Capacidades de lenguaje general heredadas del backbone Qwen3.5: no verificadas en este checkpoint y no documentadas en la model card.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la información.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en aprendizaje por refuerzo robótico: usar el checkpoint como punto de partida para estudiar el efecto del recorte inferior en PPO y del uso de negativos sobre la convergencia de políticas visomotoras en LIBERO.
- Reproducción de experimentos de ablación: comparar este checkpoint (época 3, degradado) frente al paso 155 y frente al modelo base para aislar el impacto de la estrategia "push-down" en el rendimiento.
- Evaluación de estabilidad del entrenamiento: analizar cómo evoluciona la política entre el paso 155 y la época 3 para detectar colapso o degradación de la recompensa.
- Benchmarking de políticas robóticas: servir como baseline adicional en comparativas de métodos de RL sobre LIBERO, siempre que se documente su estado degradado.
- Estudio de incorporación de fallos en RL: utilizar la receta "RS + lower-clip PPO" como referencia metodológica para diseñar entrenamientos que aprovechen episodios negativos en lugar de descartarlos.
- Fine-tuning posterior en entornos simulados específicos: al ser un fine-tuning completo en bf16 sobre un backbone de ~27 B, puede adaptarse a otros conjuntos de tareas robóticas si se dispone de infraestructura de entrenamiento adecuada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55 GB solo para pesos (27,36 B × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 80 GB para inferencia cómoda.
- Cuantización a 8 bits: ~27 GB de pesos; a 4 bits: ~14 GB de pesos, aunque no se documentan recetas de cuantización para este checkpoint.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bf16 sin cuantizar; en consumer GPU solo cabría con cuantización agresiva (4 bits) en tarjetas de 24 GB (RTX 3090/4090) o superiores, con margen limitado.
- Opciones de despliegue: no documentadas específicamente para este checkpoint; al ser un modelo de robótica basado en Qwen3.5, cabría esperar compatibilidad con vLLM o TGI para el backbone, pero el pipeline `robotics` puede requerir un wrapper específico de PEAR/LIBERO no incluido en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-negatives-lowclipPPO-epoch3 | ~27,36 B | no disponible | no disponible (checkpoint degradado) | no disponible | Hugging Face (0 descargas) |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only (modelo base) | ~27 B (presumible) | no disponible | no disponible | no disponible | Hugging Face |
| Otros checkpoints PEAR-LIBERO de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría (políticas robóticas sobre LIBERO). La única referencia directa es el modelo base del que deriva.

## Limitaciones y advertencias

- Checkpoint degradado: la model card indica explícitamente que la época 3 está degradada respecto al paso 155, por lo que no debe usarse como referencia de rendimiento máximo.
- Sin licencia declarada: no se especifica licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier uso en producción.
- Sin métricas publicadas: no hay benchmarks, curvas de recompensa ni tasas de éxito en LIBERO, lo que impide validar el rendimiento de forma objetiva.
- Modelo de investigación: pensado para estudiar métodos de RL, no para despliegue en robótica real sin validación adicional.
- Idiomas y contexto no documentados: no se puede asumir el soporte multilingüe ni la ventana de contexto del backbone sin verificar la documentación de Qwen3.5.
- Riesgo de sobreajuste al benchmark LIBERO: al ser un fine-tuning específico sobre LIBERO, la generalización a otras tareas robóticas no está garantizada.
- Riesgo de alucinación en componentes de lenguaje: si se usa el backbone para generar texto, aplican los riesgos habituales de los LLM, no evaluados en este checkpoint.
- Tamaño del repositorio (54,7 GB): requiere almacenamiento y ancho de banda considerables para descarga y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-negatives-lowclipPPO-epoch3
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repos, demos) adicionales.
