# patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.4000.5234

## Resumen

El modelo `alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.4000.5234` es un ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `patrickamadeus` en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento de 5.234 pasos, del cual se publican los pesos correspondientes al paso 4.000. El nombre del repositorio indica que el entrenamiento se ha realizado sobre el entorno ALFWorld (un benchmark de tareas de agente en mundos textuales) y forma parte de un proyecto de investigación denominado `imagined-experience`, alojado en el repositorio de GitHub `github.com/patrickamadeus/imagined-experience`, en la rama `repro/srreal`.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct (transformer decoder-only con 3.606.752.256 parámetros) y la licencia Llama 3.2. No se trata de un modelo de propósito general nuevo, sino de un artefacto de investigación orientado a experimentos de aprendizaje por refuerzo o imitación en tareas de agente (world model, según las siglas WM del nombre). La model card es extremadamente escueta: solo indica el paso de entrenamiento, el brazo experimental (IWM), el tamaño de batch (bs16) y que los estados del optimizador se conservan en la máquina de entrenamiento, no en el repositorio.

Por su naturaleza de checkpoint intermedio de investigación, no debe considerarse un modelo listo para producción ni se han publicado evaluaciones de rendimiento, idiomas soportados ni casos de uso validados. Es relevante únicamente para quienes quieran reproducir o inspeccionar el experimento `imagined-experience` sobre ALFWorld.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3.2 3B Instruct: 128.000 tokens según el modelo base) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `meta-llama/Llama-3.2-3B-Instruct`: un transformer decoder-only con normalización RMSNorm, atención con RoPE y aproximadamente 3.600 millones de parámetros. El ajuste fino se ha realizado durante 5.234 pasos con un tamaño de batch de 16 (según el nombre del repositorio, `bs16`), y el checkpoint publicado corresponde al paso 4.000. El nombre incluye las siglas `IWM` (probablemente "Imagined World Model") y `WM`, lo que sugiere un entrenamiento orientado a modelado de mundo o a aprendizaje de dinámicas de entorno, en el contexto del benchmark ALFWorld.

No se dispone de información sobre la composición del dataset, el número de tokens de entrenamiento, el uso de RLHF/DPO ni innovaciones técnicas específicas. La model card únicamente menciona que el directorio `resume/` del repositorio contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, pero no se detalla su contenido en la información proporcionada. Tampoco se especifica si se empleó decodificación especulativa, atención lineal u otras variantes.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Llama 3.2 3B Instruct.
- Capacidad potencial de actuación como agente en entornos textuales (ALFWorld), dado el contexto de entrenamiento, aunque no se han publicado evaluaciones que lo confirmen.
- Soporte de tool calling / function calling: no disponible (no confirmado para este checkpoint).
- Soporte de agentes y razonamiento multi-paso: presumiblemente orientado a ello por el experimento, pero sin evidencia publicada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite reanudar o inspeccionar el entrenamiento `imagined-experience` en la rama `repro/srreal`, comparando el paso 4.000 con otros brazos del experimento.
- Estudio de modelado de mundo en entornos textuales: útil para analizar cómo un modelo de 3B aprende dinámicas de ALFWorld tras 4.000 pasos de ajuste.
- Evaluación de técnicas de aprendizaje por imitación o refuerzo: el checkpoint sirve como punto de comparación frente a otros brazos (IWM vs. alternativas) del mismo proyecto.
- Análisis de checkpoints intermedios: permite estudiar la evolución del modelo a lo largo del entrenamiento comparando el paso 4.000 con el paso final (5.234).
- Docencia y formación en investigación de IA: ejemplo práctico de fine-tuning de un modelo pequeño sobre un benchmark de agentes.
- Base para experimentos propios de agentes en ALFWorld: investigadores pueden partir de este checkpoint para sus propios ajustes, siempre respetando la licencia Llama 3.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB; en 4 bits: aproximadamente 2-2,5 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8-10 GB de VRAM para fp16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100). Para cuantización 4 bits, cabe en GPUs consumer de 4-6 GB.
- Cabe en GPU consumer: sí, en la mayoría de GPUs modernas con al menos 8 GB de VRAM en fp16, y en GPUs de 4-6 GB con cuantización.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI, transformers (si se convierte a GGUF o se carga directamente en safetensors).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_IWMnomem...) | 3.606.752.256 | no disponible (heredado 128k) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | ~3.210 millones | 128.000 tokens | llama3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | ~3.090 millones | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | ~3.820 millones | 128.000 tokens | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo para este checkpoint, por lo que la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 4.000 de 5.234): no es el modelo final del entrenamiento y puede presentar un rendimiento inferior al del paso final.
- Sin evaluaciones publicadas: no hay benchmarks, métricas de calidad ni validación de capacidades.
- Especialización estrecha: el ajuste sobre ALFWorld puede degradar capacidades generales del modelo base.
- Idiomas soportados no documentados: se desconoce si conserva el multilingüismo del modelo base.
- Riesgo de alucinación: inherente a los modelos Llama 3.2, agravado por la falta de validación.
- Licencia Llama 3.2: restricciones de uso comercial y obligación de cumplir la política de uso aceptable de Meta.
- Sin estados del optimizador: el repositorio solo contiene pesos, lo que limita la reanudación exacta del entrenamiento sin la configuración del directorio `resume/`.
- Cero descargas y cero likes: sin validación por parte de la comunidad.
- No apto para producción sin una evaluación exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.4000.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Benchmark ALFWorld: no disponible en la información proporcionada.
