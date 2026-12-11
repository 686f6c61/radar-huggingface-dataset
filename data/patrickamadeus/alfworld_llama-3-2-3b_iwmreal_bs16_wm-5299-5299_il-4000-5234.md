# patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.4000.5234

## Resumen

`alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.4000.5234` es un ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario de Hugging Face patrickamadeus. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint intermedio de un experimento de investigación sobre aprendizaje por experiencia imaginada (imagined experience) aplicado al entorno ALFWorld, un benchmark de tareas agénticas de manipulación de objetos en mundos textuales. El identificador del repositorio codifica los hiperparámetros del experimento: batch size 16, ventana de mundo (WM) de 5299 pasos y ventana de interacción (IL) de 4000 pasos sobre un total de 5234.

El checkpoint corresponde al paso 4000 de un schedule de 5234 pasos, dentro de la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El objetivo declarado del proyecto es reproducir un experimento de aprendizaje por refuerzo o ajuste con datos sintéticos generados por el propio modelo (experiencia imaginada) para mejorar el razonamiento multi-paso y la planificación en entornos de agente.

Por su naturaleza, es un artefacto de investigación con cero descargas y cero likes en el momento de la ficha, orientado a reproducibilidad experimental más que a uso en producción. La relevancia actual es limitada fuera del contexto del paper o proyecto que lo origina, pero resulta útil para quien quiera reproducir o extender los resultados del experimento sobre ALFWorld con Llama 3.2 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, heredada del modelo base) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero el ajuste puede no preservarlo) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF/AWQ/GPTQ en el repo) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con normalización RMSNorm, activaciones SwiGLU, atención con RoPE y atención agrupada (GQA), en la línea de la familia Llama 3. El ajuste no modifica la arquitectura, solo los pesos, por lo que el número de parámetros coincide con el del modelo base (3.606.752.256).

El entrenamiento es un fine-tuning sobre el modelo base instruct, ejecutado dentro del proyecto `imagined-experience` (rama `repro/srreal`, run `srralfiwm`, brazo `IWM`). El nombre indica batch size 16, un schedule total de 5234 pasos y pesos guardados en el paso 4000. El repositorio incluye una carpeta `resume/` con la configuración exacta de entrenamiento, hashes del dataset y el commit de git, lo que facilita la reproducibilidad. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF, DPO o aprendizaje por refuerzo con recompensas del entorno ALFWorld. Tampoco se detalla ninguna innovación técnica adicional más allá del propio marco de "experiencia imaginada" que da nombre al proyecto.

## Capacidades

- Generación de texto y razonamiento multi-paso heredados de Llama 3.2 3B Instruct.
- Razonamiento agéntico y planificación en entornos textuales tipo ALFWorld (manipulación de objetos, navegación entre habitaciones, cumplimiento de objetivos).
- Seguimiento de instrucciones y conversación multi-turno (capacidad del modelo base instruct).
- Generación de código y matemáticas básicas (capacidad del modelo base, no verificada específicamente tras el ajuste).
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este checkpoint concreto (el modelo base Llama 3.2 Instruct sí lo soporta, pero no se confirma que el ajuste lo preserve).
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible; la model card no menciona etiquetas think.
- Visión o audio: no soportado (modelo solo texto).

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint en el pipeline de `imagined-experience` para replicar los resultados del paso 4000 y comparar con otras ramas o brazos del proyecto.
- Evaluación en ALFWorld: ejecutar el modelo como política de agente en tareas de manipulación de objetos en mundos textuales y medir la tasa de éxito frente al modelo base sin ajustar.
- Estudio de aprendizaje por experiencia imaginada: analizar cómo el ajuste con datos sintéticos generados por el propio modelo afecta al comportamiento agéntico en comparación con el entrenamiento supervisado clásico.
- Baseline para investigación en agentes: usar este checkpoint como referencia intermedia en estudios sobre planificación multi-paso con modelos pequeños (3B) en entornos simulados.
- Análisis de degradación o retención de capacidades: comparar las respuestas del checkpoint con las del modelo base en tareas de instrucción general para medir el olvido catastrófico introducido por el ajuste.
- Docencia y formación: ilustrar en cursos o talleres cómo se estructura un experimento de fine-tuning reproducible (configuración, hashes de dataset, commit de git) con modelos Llama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV (en torno a 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 2 GB para pesos (requiere convertir los safetensors a GGUF o AWQ/GPTQ, ya que el repo no incluye variantes cuantizadas).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX A6000 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en fp16; en GPUs de 8 GB requiere cuantización a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama tras conversión a GGUF; transformers con `AutoModelForCausalLM` para uso directo en investigación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_IWMreal) | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint de investigación en el paso 4000 de 5234 |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B (3,6 B reales) | 128k tokens | llama3.2 | Hugging Face, ampliamente descargado | Modelo base oficial, instrucciones generales |
| Qwen2.5-3B-Instruct | 3,1 B | 32k tokens | Apache 2.0 | Hugging Face, muy descargado | Alternativa con licencia permisiva y buen rendimiento en código y matemáticas |
| Phi-3.5-mini-instruct | 3,8 B | 128k tokens | MIT | Hugging Face, muy descargado | Alternativa con licencia MIT y contexto largo |

## Limitaciones y advertencias

- Artefacto de investigación: cero descargas y cero likes; no hay evidencia de validación externa ni de uso en producción.
- Checkpoint intermedio: corresponde al paso 4000 de 5234, por lo que no es el modelo final del schedule y puede presentar un rendimiento inferior al de un entrenamiento completado.
- Sesgos conocidos: hereda los sesgos de Llama 3.2 3B Instruct, no evaluados ni mitigados específicamente en este ajuste.
- Riesgo de alucinación: presente, como en cualquier modelo de 3B; el ajuste en ALFWorld puede aumentar la tendencia a generar acciones o estados inexistentes si se usa fuera del entorno para el que fue entrenado.
- Limitaciones de contexto e idioma: no se documentan; el ajuste puede haber reducido la ventana efectiva o degradado el multilingüismo del modelo base.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso comercial (política de uso aceptable de Meta, obligación de atribución "Built with Llama" y umbrales de usuarios activos mensuales). Revisar los términos antes de cualquier uso comercial.
- Caveat de producción: no se recomienda su despliegue en aplicaciones reales sin una evaluación exhaustiva previa; su valor principal es la reproducibilidad del experimento.
- El repositorio no incluye el estado del optimizador ni variantes cuantizadas, lo que limita su uso directo en entornos con recursos restringidos sin conversión previa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.4000.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper de ALFWorld: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
