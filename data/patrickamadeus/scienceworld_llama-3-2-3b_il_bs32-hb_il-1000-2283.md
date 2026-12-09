# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.1000.2283

## Resumen

scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.1000.2283 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en el entorno de agentes ScienceWorld, un benchmark de razonamiento científico interactivo en el que un agente debe ejecutar acciones textuales para resolver tareas de física, química y biología. El entrenamiento emplea aprendizaje por imitación (imitation learning) sobre trayectorias expertas, no RLHF ni DPO.

La relevancia del modelo es acotada: se trata de un checkpoint intermedio (paso 1.000 de un schedule de 2.283 pasos) de un experimento de investigación sobre agentes, no de un modelo de propósito general. Con 3.606.752.256 parámetros reales, hereda la arquitectura transformer decoder-only de Llama 3.2 y la licencia Llama 3.2, pero su utilidad práctica fuera de ScienceWorld es limitada.

El nombre del repositorio codifica toda la configuración del entrenamiento: benchmark (scienceworld), modelo base (Llama-3.2-3B), brazo experimental (IL, imitation learning), batch efectivo (32 filas por paso) y el bloque de etapa IL.1000.2283, que indica que los pesos son una instantánea en el paso 1.000 de una programación de 2.283 pasos (aproximadamente 0,84 épocas sobre 38.119 filas expertas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo safetensors publicados) |
| Idiomas soportados | no disponibles (heredados de Llama 3.2 Instruct, sin confirmar) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only con 3.606.752.256 parámetros. El entrenamiento se realizó con LlamaFactory SFT en precisión bf16, con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

Los datos de entrenamiento son 38.119 trayectorias expertas liberadas de ScienceWorld, con una muestra por estado y el historial completo (denominado D-133 en la model card). El objetivo es aprendizaje por imitación sobre pares (estado -> acción). El batch efectivo es de 32 filas por paso y el checkpoint publicado corresponde al paso 1.000 de un schedule de 2.283 pasos, es decir, aproximadamente 0,84 épocas sobre el conjunto de filas expertas. No se incluye el estado del optimizador, solo los pesos. No hay indicios de RLHF, DPO ni decodificación especulativa en la información disponible.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Llama 3.2 3B Instruct.
- Ejecución de acciones en el entorno ScienceWorld: el modelo produce acciones textuales a partir de observaciones del entorno y del historial de interacción.
- Razonamiento multi-paso orientado a agentes, entrenado específicamente para secuencias de estados y acciones con historial completo.
- Seguimiento de instrucciones en formato conversacional, por herencia del Instruct base.
- Soporte de tool calling / function calling: no confirmado en la información disponible (el modelo base lo soporta, pero el ajuste no lo documenta).
- Capacidades multilingües: no confirmadas; la model card no especifica idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en agentes sobre ScienceWorld: el modelo sirve como política de imitación de referencia para comparar con otras estrategias (RL, búsqueda, prompting) en el benchmark ScienceWorld, con una tasa de éxito reportada del 75,0 en los 200 juegos de test de AgentGym.
- Reproducción de experimentos de aprendizaje por imitación: al publicarse los pesos del paso 1.000 de 2.283, permite analizar el efecto del número de actualizaciones sobre el rendimiento del agente en tareas científicas interactivas.
- Generación de trayectorias sintéticas: puede emplearse para producir rollouts de acciones en ScienceWorld que sirvan como datos de aumento para entrenar modelos mayores o para análisis de errores.
- Evaluación de robustez de agentes: los 139 juegos no vistos del conjunto de test permiten medir generalización a entornos nuevos, un escenario útil para estudiar sobreajuste en políticas de imitación.
- Estudio de ajuste fino completo en modelos pequeños: con 3,6B parámetros y licencia Llama 3.2, es un caso práctico para analizar el coste y los resultados del full fine-tune frente a LoRA en tareas de agente.
- Base para posteriores etapas de entrenamiento: al ser un checkpoint intermedio, puede retomarse como inicialización para continuar el schedule o aplicar RL sobre la política imitada.

## Benchmarks y rendimiento

| Benchmark | Conjunto | Métrica | Resultado |
|---|---|---|---|
| ScienceWorld (AgentGym) | 200 juegos de test y 139 no vistos, 30 rondas, temperature 0,4 | Tasa de éxito | 75,0 (pesos en la actualización 1.000 de 2.283) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB (aunque no se publican versiones cuantizadas oficiales).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con concurrencia; RTX 4090 o RTX 3090 para inferencia individual en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y, con cuantización, en GPUs de 8 GB como la RTX 3070.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (requiere conversión) y transformers con PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL (este) | 3,6B | 4.096 | Agentes ScienceWorld (IL) | llama3.2 | Hugging Face, 30 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de agente ScienceWorld con RL | no disponible | no disponible | Agentes ScienceWorld | variable | no disponible |

La comparación directa con alternativas especializadas en ScienceWorld no está disponible en la información proporcionada. Frente al modelo base, este ajuste sacrifica contexto (4.096 frente a 128.000) y generalidad a cambio de una política específica para el entorno.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.000 de 2.283, por lo que el entrenamiento no está completado y el rendimiento podría mejorar con el schedule completo.
- Especialización estrecha: el modelo está entrenado exclusivamente sobre trayectorias de ScienceWorld; su comportamiento fuera de ese entorno no está validado y probablemente degrade el rendimiento general del modelo base.
- Contexto reducido: la longitud máxima de entrenamiento es de 4.096 tokens, muy inferior a la ventana nativa de Llama 3.2, lo que limita su uso en tareas de contexto largo.
- Idiomas no documentados: la model card no especifica idiomas soportados; no debe asumirse un multilingüismo fiable.
- Riesgo de alucinación: como todo modelo generativo, puede producir acciones inválidas o razonamientos incorrectos en el entorno; la tasa de éxito del 75,0 implica un 25% de fallos en el conjunto evaluado.
- Licencia Llama 3.2: el uso comercial está sujeto a los términos de la licencia de Meta, que incluyen restricciones y obligaciones de atribución; debe revisarse antes de un despliegue en producción.
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin reconstruir el estado.
- Sesgos: no documentados en la información disponible; se heredan los del modelo base y los del conjunto de datos expertos de ScienceWorld.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.1000.2283
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
