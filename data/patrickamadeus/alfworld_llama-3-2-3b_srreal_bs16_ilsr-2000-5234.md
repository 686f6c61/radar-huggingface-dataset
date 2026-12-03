# patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.2000.5234

## Resumen

alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.2000.5234 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus para la tarea de agentes en entornos textuales ALFWorld. El modelo está entrenado con la metodología "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina trayectorias expertas con reflexiones autogeneradas por el propio modelo base a partir de resultados reales de acciones alternativas ejecutadas en el entorno. El objetivo es que un modelo de 3.600 millones de parámetros aprenda a resolver tareas domésticas multi-paso (localizar objetos, transformarlos y colocarlos) mediante razonamiento y acción secuencial.

El checkpoint publicado corresponde a la actualización 2.000 de un total de 5.234 (0,76 épocas sobre 41.872 filas de entrenamiento), con una tasa de éxito reportada del 78,9 % en 128 episodios del split `valid_seen` de ALFWorld. Es relevante porque demuestra que un modelo pequeño (3B) puede alcanzar rendimiento competitivo en tareas de agente cuando se le entrena con datos de experiencia temprana bien filtrados, sin necesidad de modelos de decenas de miles de millones de parámetros.

Se distribuye únicamente como pesos (sin estado del optimizador) en formato safetensors, bajo la licencia Llama 3.2, y está pensado para investigación en agentes y no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible (herencia del base, principalmente inglés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (7,2 GB de repo) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only con atención por grupos (GQA) y tokenizador BPE de 128.000 entradas. El ajuste fino es completo (todos los parámetros), en bf16, con gradient checkpointing, sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2. Se usa el optimizador paged AdamW de 8 bits, learning rate 1e-05, schedule coseno con 3 % de warmup, semilla 0 y batch de 16 filas por actualización (4 por GPU), con longitud máxima de 4.096 tokens. La pérdida se calcula sobre todos los turnos del asistente en cada fila multi-turno.

Los datos de entrenamiento provienen del release osunlp/early-experience (`alfworld/`): 21.335 filas expertas de las partidas de entrenamiento de ALFWorld y 20.537 filas de reflexión generadas por el propio modelo base. Para cada estado experto, el modelo base propuso acciones alternativas, cada una se ejecutó en el entorno y el modelo escribió 5 reflexiones con el prompt del artículo (sección 4.3); se conservó la primera reflexión que cumplía tres criterios: ser completa, evitar las palabras prohibidas del release y llevar al mismo modelo a la acción experta. Los estados sin ninguna reflexión válida se descartaron. El checkpoint publicado es la actualización 2.000 de 5.234 (0,76 épocas), y no incluye el estado del optimizador.

## Capacidades

- Razonamiento multi-paso y planificación en entornos textuales: el modelo está especializado en descomponer tareas domésticas de ALFWorld en secuencias de acciones válidas.
- Generación de comandos de acción en formato de agente: produce las acciones esperadas por el entorno ALFWorld (ir a, coger, examinar, calentar, enfriar, limpiar, colocar).
- Reflexión sobre resultados: capacidad entrenada para razonar sobre por qué una acción alternativa funcionó o no, heredada del proceso de generación de datos.
- Conversación multi-turno: mantiene el estado de la tarea a lo largo de episodios de hasta 50 pasos.
- Tool calling / function calling: no documentado de forma explícita; el modelo se entrena para emitir acciones en el formato del entorno, no para APIs genéricas.
- Capacidades multilingües: no documentadas; hereda el comportamiento del base, predominantemente en inglés.
- Modo thinking explícito: no disponible; no se mencionan etiquetas think en la model card.
- Visión o audio: no disponible.

## Casos de uso

- Investigación en agentes de entorno textual: el modelo sirve como referencia reproducible para estudiar el método de "early experience" en ALFWorld, comparando checkpoints y configuraciones de datos.
- Evaluación de técnicas de auto-reflexión: al haberse entrenado con reflexiones autogeneradas filtradas, permite analizar cuánto aporta esa señal frente al entrenamiento solo con filas expertas.
- Baseline para ajustes finos de modelos pequeños en tareas de agente: con 3B parámetros y un pipeline LlamaFactory documentado, es un punto de partida asequible para replicar experimentos en 4 A100.
- Generación de datos sintéticos de agente: el modelo puede proponer trayectorias y reflexiones que luego se filtran y se usan para entrenar modelos mayores o para aumentar el dataset.
- Estudio de la brecha entre validación y test en agentes: al no haber set de validación separado, el modelo es útil para analizar el sesgo optimista de seleccionar checkpoints sobre el mismo conjunto de test.
- Prototipado de asistentes domésticos simulados: en entornos tipo ALFWorld o TextWorld se puede integrar como política de acción para demostraciones educativas o de investigación.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ALFWorld `valid_seen` | 78,9 % de tasa de éxito | 128 episodios, máximo 50 pasos, temperatura 0,4, top-p 1,0, checkpoint 2.000/5.234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte que, al no existir un set de validación separado, la puntuación del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y caché KV; con 4.096 tokens de contexto se recomienda al menos 16 GB.
- En cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, unos 2,5 GB (no se publican GGUF, pero el modelo base es convertible con herramientas estándar).
- GPU recomendadas: A100 40 GB u 80 GB para entrenamiento o inferencia de alta concurrencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16 con contexto completo.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 (16 GB) y en tarjetas de 12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama tras conversión a GGUF; el formato nativo safetensors es compatible con transformers y vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_SRreal) | 3,6B | 4.096 | Agente ALFWorld | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 | Propósito general | llama3.2 | Hugging Face |
| Modelos de agente ALFWorld basados en Llama-3.1-8B (familia early-experience) | 8B | 128.000 | Agente ALFWorld | llama3.1 | Hugging Face |
| Modelos de agente ALFWorld basados en Qwen2.5-7B (familia early-experience) | 7B | 32.000 | Agente ALFWorld | Apache 2.0 | Hugging Face |

La comparación con las variantes de 7B y 8B de la misma familia de experimentos es pertinente porque comparten metodología y dataset; no se dispone de sus tasas de éxito en la información proporcionada, por lo que no se comparan numéricamente. Frente al base Llama-3.2-3B-Instruct, este modelo sacrifica contexto (4.096 frente a 128.000) y generalidad a cambio de especialización en ALFWorld.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente para ALFWorld; su rendimiento fuera de ese entorno no está documentado y probablemente sea inferior al del base.
- Contexto reducido: la longitud máxima de entrenamiento es 4.096 tokens, muy por debajo de los 128.000 del Llama-3.2-3B-Instruct original.
- Sesgo optimista en la métrica: no hay set de validación separado; los checkpoints se comparan sobre el mismo conjunto de test, por lo que el 78,9 % es una estimación optimista.
- Checkpoint intermedio: los pesos corresponden a la actualización 2.000 de 5.234 (0,76 épocas), no al final del schedule; el estado del optimizador no se incluye, lo que impide reanudar el entrenamiento.
- Riesgo de alucinación: como todo modelo generativo, puede emitir acciones no válidas en el entorno o inventar objetos y ubicaciones; se requiere un validador de acciones en producción.
- Idiomas: no se documentan capacidades multilingües; se espera un comportamiento predominantemente en inglés.
- Licencia Llama 3.2: impone restricciones de uso comercial (política de uso aceptable, obligaciones de atribución y límite de 700 millones de usuarios mensuales para licenciatarios) que deben revisarse antes de cualquier despliegue productivo.
- Sin pipeline declarado ni demo: no hay Space, API ni endpoint oficial; el uso requiere descarga manual de pesos.
- Repo de 7,2 GB: incluye solo pesos en bf16; no se ofrecen cuantizaciones listas para usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.2000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del método (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset osunlp/early-experience: https://huggingface.co/datasets/osunlp/early-experience
- Framework de entrenamiento LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- Entorno ALFWorld: https://github.com/alfworld/alfworld
- Documentación de la licencia Llama 3.2: https://www.llama.com/llama3_2/license/
