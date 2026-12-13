# patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.4500.5234

## Resumen

El modelo `alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.4500.5234` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario de Hugging Face `patrickamadeus`. Se trata de un checkpoint intermedio de un experimento de investigación sobre entrenamiento con "experiencia imaginada" (imagined experience) en el entorno ALFWorld, un benchmark de agentes que deben resolver tareas de manipulación de objetos en un mundo textual simulado. El nombre del modelo codifica los detalles del experimento: brazo IWM (imagined world model), batch size 16, y los pasos de entrenamiento (world model en el paso 3719, imitation learning en el paso 4500 sobre un total de 5234).

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.606.752.256 parámetros totales según los pesos en safetensors, y hereda la ventana de contexto de 128.000 tokens del modelo base. No obstante, su propósito no es la inferencia generalista, sino servir como artefacto reproducible de un experimento académico concreto: los pesos se publican sin el estado del optimizador y acompañan a un repositorio de código (`github.com/patrickamadeus/imagined-experience`) que contiene la configuración exacta, los hashes de los datasets y el commit de git.

Es relevante ahora porque ejemplifica una práctica creciente en investigación abierta: publicar checkpoints intermedios de experimentos de RL y ajuste fino sobre modelos pequeños (3B) para facilitar la reproducibilidad, en lugar de únicamente los modelos finales. Al estar construido sobre Llama 3.2, hereda las capacidades del modelo base, pero su especialización en el dominio de ALFWorld lo hace adecuado solo para tareas de agente textual en ese entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención causal, normalización RMSNorm y activaciones SwiGLU, tal como se distribuye en el modelo base de Meta. El fine-tune no modifica la arquitectura, sino que ajusta los pesos mediante un proceso de entrenamiento en dos fases que el nombre del checkpoint refleja: un "world model" (WM) entrenado hasta el paso 3719 y una fase de "imitation learning" (IL) que continúa hasta el paso 4500, dentro de un schedule total de 5234 pasos. El batch size es 16 y el brazo experimental es IWM (imagined world model), en la rama `repro/srreal` del repositorio.

El entrenamiento se enmarca en el entorno ALFWorld, un benchmark de agentes basado en texto donde el modelo debe aprender a navegar, recoger y colocar objetos siguiendo instrucciones en lenguaje natural. La innovación técnica del experimento radica en el uso de "experiencia imaginada": el modelo se entrena con trayectorias simuladas por un world model aprendido, en lugar de (o además de) interacciones reales con el entorno. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card solo indica que los hashes de los datasets están en la carpeta `resume/` del repositorio.

## Capacidades

- Generación de texto y razonamiento en inglés, heredadas del modelo base Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en el entorno textual ALFWorld: navegación entre habitaciones, identificación y manipulación de objetos, y cumplimiento de instrucciones de alto nivel.
- Razonamiento multi-paso orientado a la planificación de acciones dentro de un mundo simulado.
- Soporte de instrucciones en formato conversacional (chat), al derivar de un modelo Instruct.
- Capacidades multilingües: no disponible (el modelo base soporta varios idiomas, pero no se documenta el efecto del fine-tune sobre ellos).
- Tool calling / function calling: no disponible de forma explícita; el modelo base Llama 3.2 3B Instruct soporta tool calling, pero el fine-tune no lo documenta.
- Modo "thinking" o etiquetas think: no disponible.
- Visión o audio: no soportado (el modelo base es solo texto).

## Casos de uso

- Investigación en aprendizaje por refuerzo con world models: el checkpoint sirve como punto de partida reproducible para experimentos que comparan entrenamiento con experiencia real frente a experiencia imaginada en ALFWorld, ya que incluye la configuración exacta en `resume/`.
- Reproducción de resultados académicos: al publicarse los pesos en el paso 4500 de un schedule de 5234, permite verificar las curvas de aprendizaje y las métricas reportadas en el repositorio `imagined-experience` sin reentrenar desde cero.
- Evaluación de agentes textuales en entornos simulados: se puede desplegar como política de agente en ALFWorld para medir tasas de éxito en tareas de manipulación de objetos y comparar con el modelo base sin fine-tune.
- Estudio de degradación de capacidades generales: al ser un fine-tune especializado en un dominio estrecho, permite analizar cuánto olvida el modelo sus habilidades generales de conversación y razonamiento tras el ajuste.
- Generación de trayectorias sintéticas para aumentar datos: el modelo puede producir secuencias de acciones plausibles en ALFWorld que sirvan como datos de entrenamiento para otros agentes o para el propio world model.
- Docencia y divulgación: como ejemplo práctico de fine-tune sobre Llama 3.2 3B con licencia Llama 3.2, es útil en cursos sobre agentes y RL para ilustrar el ciclo completo de entrenamiento, evaluación y publicación de checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de ALFWorld, MMLU, HumanEval ni de ningún otro conjunto de evaluación, y tampoco se proporcionan comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para los pesos (3.606 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV, lo que sitúa el requisito práctico en torno a 10-12 GB para contextos moderados.
- En cuantización de 8 bits: unos 3,6 GB de pesos, con un requisito total estimado de 6-8 GB.
- En cuantización de 4 bits: unos 1,8 GB de pesos, con un requisito total estimado de 3-4 GB.
- GPU recomendadas: A100 (40/80 GB) o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) para inferencia en FP16 sin problemas; RTX 3090 (24 GB) igualmente viable.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF, no incluida en el repo), Ollama (previa conversión), Transformers con `AutoModelForCausalLM`.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IWMmemosim (este) | 3,6 B | no disponible (base: 128k) | Agente ALFWorld (fine-tune de investigacion) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | Instrucciones generales | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (128k en variantes) | Instrucciones generales, multilingue | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | Instrucciones generales, razonamiento | MIT | Hugging Face |

La comparación directa con alternativas generalistas no es del todo justa: este checkpoint está especializado en un único entorno y no se han publicado métricas que permitan situarlo frente a otros agentes de ALFWorld. Frente al modelo base, la diferencia principal es el ajuste fino en el dominio, no una mejora medible en benchmarks generales.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Llama 3.2 3B Instruct, que no se han evaluado ni mitigado en este fine-tune.
- Riesgo de alucinación: alto en dominios fuera de ALFWorld; el ajuste fino estrecho puede degradar la fidelidad factual en conversaciones generales.
- Limitaciones de contexto e idioma: no se documenta el comportamiento multilingüe tras el fine-tune; el entrenamiento se realizó presumiblemente en inglés (ALFWorld es un benchmark en inglés), por lo que el rendimiento en castellano es incierto.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial (política de uso aceptable de Meta) y obligaciones de atribución; es necesario revisar los términos antes de cualquier despliegue en producción.
- Checkpoint intermedio: los pesos corresponden al paso 4500 de 5234, no al modelo final; pueden presentar un rendimiento inferior al de un entrenamiento completado.
- Falta de estado del optimizador: no se puede reanudar el entrenamiento exactamente desde este repo sin el estado guardado en la máquina de entrenamiento original.
- Sin datos de evaluación: no hay métricas publicadas que permitan estimar su calidad real; no debe asumirse que supera al modelo base sin verificación empírica.
- Uso previsto limitado: está pensado para investigación reproducible, no como asistente generalista ni para aplicaciones de cara al usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.4500.5234
- Repositorio de código del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Benchmark ALFWorld (referencia del entorno): no disponible en la informacion proporcionada
- Paper o blog del experimento: no disponible en la informacion proporcionada
