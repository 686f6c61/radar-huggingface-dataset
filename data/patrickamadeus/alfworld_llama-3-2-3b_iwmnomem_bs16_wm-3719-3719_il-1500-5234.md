# patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.1500.5234

## Resumen

El modelo `alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.1500.5234` es un ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un proceso de entrenamiento experimental orientado al entorno ALFWorld, un conjunto de tareas de agentes que combinan razonamiento textual y acciones sobre un mundo simulado. El nombre codifica las condiciones del experimento: arm IWM, tamaño de batch 16, paso 1.500 de un total de 5.234.

El checkpoint corresponde al paso 1.500 de un schedule de 5.234 pasos, dentro de una ejecución identificada como `srralfabnomem` en la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El autor indica explícitamente que solo se publican los pesos, mientras que el estado del optimizador permanece en la máquina de entrenamiento; el directorio `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git.

Por su naturaleza, no es un modelo de propósito general listo para producción, sino un artefacto de investigación reproducible. Su interés radica en documentar un punto intermedio de entrenamiento sobre ALFWorld con Llama 3.2 3B Instruct como base, lo que permite a otros investigadores reproducir o analizar la dinámica de entrenamiento de agentes con modelos pequeños.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones posteriores no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct de Meta: un transformer decoder-only con atención por causalidad, normalización RMSNorm y activaciones SwiGLU, en la variante de 3.000 millones de parámetros (3.606.752.256 reales contados en safetensors). Sobre esta base, el autor ha aplicado un ajuste fino orientado a tareas de agente en el entorno ALFWorld, dentro de un experimento denominado `imagined-experience` (arm IWM, probablemente "imagined world model" o similar, aunque la model card no lo desarrolla).

El entrenamiento se ejecutó con batch size 16 y un schedule total de 5.234 pasos; este checkpoint captura el paso 1.500, es decir, aproximadamente el 28,7 % del entrenamiento planificado. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o aprendizaje por refuerzo. Tampoco se especifican innovaciones técnicas adicionales más allá del propio setup experimental de ALFWorld. El repositorio `resume/` asociado contiene la configuración exacta y los hashes del dataset, que son la fuente autorizada para reproducir el experimento.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, heredados del modelo base Llama 3.2 3B Instruct.
- Razonamiento multi-paso orientado a agentes, presumiblemente entrenado sobre trayectorias de ALFWorld (no confirmado explícitamente en la model card).
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno, por herencia del modelo Instruct.
- Soporte de tool calling / function calling: no confirmado en la información disponible para este checkpoint.
- Capacidades multilingües: no disponibles (el modelo base soporta varios idiomas, pero no se documenta el efecto del ajuste fino).
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes sobre ALFWorld: el checkpoint permite analizar el comportamiento del modelo en el paso 1.500 de entrenamiento y compararlo con checkpoints posteriores para estudiar la curva de aprendizaje en tareas de manipulación de objetos en un mundo simulado.
- Reproducibilidad de experimentos: junto con el directorio `resume/` del repositorio, sirve para validar la configuración de entrenamiento y los hashes del dataset en una reproducción independiente.
- Estudio de la dinámica de ajuste fino en modelos pequeños: al ser un checkpoint intermedio de un modelo de 3B, es útil para analizar cómo evolucionan las capacidades de agente a lo largo del entrenamiento sin necesidad de GPUs de gran tamaño.
- Evaluación comparativa de métodos de entrenamiento de agentes: puede emplearse como línea base frente a otros brazos del mismo experimento (por ejemplo, variantes con o sin memoria, dado el sufijo `nomem`).
- Docencia y divulgación: por su tamaño (3B) y su licencia Llama 3.2, es adecuado para demostraciones de ajuste fino orientado a agentes en entornos académicos.
- Análisis de fallos y alucinaciones en agentes: al ser un checkpoint temprano, permite estudiar modos de error característicos de modelos parcialmente entrenados en tareas de planificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 10-12 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB; en 4 bits, en torno a 2,5-3 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en FP16 con contexto largo; RTX 4090, RTX 3090 o RTX A6000 para inferencia en FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti Super o superiores en FP16; en cuantización 4/8 bits cabe en GPUs con 6-8 GB.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con safetensors; al ser un checkpoint de investigación, conviene validar la tokenizer y la plantilla de chat del modelo base antes de servir en producción.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.1500.5234 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | ~3.2B | 128k (según model card oficial) | llama3.2 | Hugging Face | Modelo base oficial, propósito general |
| Qwen2.5-3B-Instruct | ~3.1B | 32k (ampliable) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | ~3.8B | 128k | MIT | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.500 de 5.234), por lo que su rendimiento está por debajo del que alcanzaría el modelo al final del entrenamiento.
- No se han publicado benchmarks ni evaluaciones, por lo que no hay evidencia cuantitativa de su calidad en ALFWorld ni en otras tareas.
- El estado del optimizador no se publica; solo están disponibles los pesos y la configuración en `resume/`, lo que limita la reanudación exacta del entrenamiento desde este punto.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribución.
- Riesgo de alucinación y de modos de error propios de un modelo de 3B parcialmente entrenado; no recomendado para producción sin evaluación previa.
- Idiomas soportados no documentados para este checkpoint; el ajuste fino puede haber degradado capacidades multilingües del modelo base.
- Sin datos sobre sesgos, composición del dataset ni filtrado de datos; se desconoce el impacto del entrenamiento en sesgos del modelo base.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.1500.5234
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
