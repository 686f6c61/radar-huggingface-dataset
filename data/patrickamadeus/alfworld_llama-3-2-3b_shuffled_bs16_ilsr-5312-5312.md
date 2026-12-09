# patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.5312.5312

## Resumen

El modelo `alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.5312.5312` es un ajuste fino (fine-tune) del modelo instructivo Llama 3.2 3B de Meta, publicado por el usuario patrickamadeus en Hugging Face. Por el nombre del repositorio y sus componentes (`alfworld`, `Shuffled`, `bs16`, `ILSR`, `5312.5312`) se deduce que se trata de un checkpoint intermedio o final de un proceso de entrenamiento orientado a tareas de agente en el entorno ALFWorld, con un dataset barajado (shuffled), batch size 16 y un esquema de entrenamiento por pasos (probablemente Iterative Learning from Self-Rewards o similar) que se detiene en el paso 5.312 de un total de 5.312. El autor no documenta detalles adicionales en la model card, que se limita a indicar la licencia, el modelo base y el paso de entrenamiento.

El modelo base, Llama 3.2 3B Instruct, es un transformer decoder-only de 3.606.752.256 parámetros (según los pesos safetensors reales), con una ventana de contexto nativa de 128.000 tokens, entrenado por Meta para instrucciones, razonamiento ligero y soporte de tool calling. Este fine-tune hereda esa arquitectura y esa ventana de contexto, pero su propósito declarado es el ajuste para tareas de agente en ALFWorld, un benchmark de entornos domésticos simulados donde el modelo debe ejecutar acciones textuales para completar tareas (por ejemplo, "pon una taza caliente en el fregadero"). No se trata, por tanto, de un modelo de propósito general, sino de un artefacto de investigación para evaluar el comportamiento de agentes LLM en entornos interactivos.

La relevancia de este checkpoint es limitada y muy específica: sirve como referencia para reproducir experimentos de fine-tuning sobre ALFWorld con Llama 3.2 3B, y para estudiar cómo el barajado del dataset y el esquema ILSR afectan al rendimiento del agente. No hay descargas ni likes, no se publican benchmarks y la model card no incluye datos de entrenamiento, composición del dataset ni métricas. Cualquier uso en producción requeriría una validación independiente y, previsiblemente, un reentrenamiento o un ajuste adicional, dado que el modelo está especializado en un dominio muy concreto y no se documentan sus capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no verificada en este fine-tune) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible (el modelo base soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes; el fine-tune no documenta idiomas) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only con normalización RMSNorm, activación SwiGLU, atención con RoPE y GQA (grouped-query attention), y una ventana de contexto nativa de 128.000 tokens. El modelo base fue entrenado por Meta con una mezcla de datos públicos, datos de instrucciones y datos sintéticos, seguido de un proceso de alineación con RLHF y DPO. Este checkpoint concreto no modifica la arquitectura: solo actualiza los pesos mediante fine-tuning supervisado sobre el entorno ALFWorld.

El nombre del repositorio indica que el entrenamiento usó un dataset barajado (`Shuffled`), batch size 16 (`bs16`) y un esquema denominado `ILSR` que se detiene en el paso 5.312 de un total de 5.312, es decir, el checkpoint final del schedule. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF o DPO adicional. Tampoco se documenta ninguna innovación técnica más allá del propio esquema ILSR, que por el nombre sugiere un aprendizaje iterativo con recompensas auto-generadas, pero no hay detalle publicado. El autor indica explícitamente que solo se incluyen los pesos, no el estado del optimizador.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en el entorno ALFWorld: el modelo está ajustado para emitir acciones textuales (por ejemplo, `go to shelf 1`, `take apple 2`, `put apple 2 in fridge 1`) y completar tareas domésticas simuladas.
- Soporte de tool calling y function calling, heredado del modelo base, aunque no se verifica en este fine-tune.
- Razonamiento multi-paso en entornos interactivos, limitado al dominio de ALFWorld.
- Capacidades multilingües del modelo base (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés), no verificadas tras el fine-tune.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Investigación en agentes LLM: el modelo sirve como checkpoint de referencia para reproducir experimentos de fine-tuning sobre ALFWorld con Llama 3.2 3B, comparando el efecto del barajado del dataset y del esquema ILSR frente a otros schedules.
- Evaluación de robustez en entornos interactivos: permite medir la tasa de éxito en tareas domésticas simuladas (por ejemplo, "calienta una manzana y ponla en el mostrador") y analizar los modos de fallo del agente.
- Generación de trayectorias de entrenamiento: las acciones emitidas por el modelo pueden usarse como datos sintéticos para entrenar agentes más pequeños o para aumentar un dataset de ALFWorld.
- Estudio de alineación y recompensas: al provenir de un esquema ILSR, el checkpoint es útil para analizar cómo evoluciona la política del agente a lo largo del entrenamiento y si el barajado del dataset introduce sesgos.
- Prototipado de asistentes domésticos simulados: en un entorno de laboratorio, el modelo puede integrarse en un bucle de simulación para probar pipelines de percepción-acción antes de pasar a un robot real.
- Docencia y demos: por su tamaño (3,6B parámetros) cabe en una GPU de consumo y permite demostrar conceptos de fine-tuning y evaluación de agentes en un curso o taller.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (aunque no se publican GGUF oficiales, se puede cuantizar con herramientas externas).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia y fine-tuning con LoRA.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB o superiores, siempre que se use cuantización o contextos moderados.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con `device_map="auto"`. Al ser un modelo de 3,6B, el throughput en una RTX 4090 con vLLM puede superar los 1.000 tokens/s en batch, aunque no se dispone de mediciones oficiales para este checkpoint.
- Latencia estimada: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.5312.5312 | 3,6B | 128k (heredado) | llama3.2 | Hugging Face, 0 descargas | Fine-tune específico para ALFWorld, sin benchmarks publicados |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, ampliamente usado | Modelo base, propósito general, con benchmarks publicados por Meta |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa de propósito general con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face | Alternativa de propósito general con licencia MIT |

## Limitaciones y advertencias

- El modelo está especializado en ALFWorld y no se documentan sus capacidades generales; es probable que haya sufrido olvido catastrófico en tareas fuera de ese dominio.
- No se publican benchmarks, métricas de éxito en ALFWorld ni detalles del dataset de entrenamiento, por lo que no se puede evaluar su rendimiento de forma objetiva.
- Riesgo de alucinación alto en tareas abiertas: el fine-tune puede haber degradado la capacidad de seguir instrucciones generales del modelo base.
- La model card no especifica idiomas soportados tras el fine-tune; el modelo base soporta ocho idiomas, pero este checkpoint podría haber perdido parte de esa capacidad.
- Licencia Llama 3.2 Community License: permite uso comercial con restricciones (por ejemplo, obligación de atribución, límite de 700 millones de usuarios mensuales para productos derivados y prohibición de usar los outputs para entrenar otros modelos de forma que se eluda la licencia). Es necesario revisar el texto completo antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- No se incluye el estado del optimizador, por lo que no se puede reanudar el entrenamiento desde este checkpoint sin reinicializar el optimizador.
- El nombre del repositorio sugiere un experimento de investigación, no un modelo listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.5312.5312
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ALFWorld (paper): https://arxiv.org/abs/2010.03768
- ALFWorld (repositorio): https://github.com/alfworld/alfworld
