# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.3000.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.3000.5308 es un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus. El modelo está especializado en la resolución de tareas de hogar descritas en lenguaje natural del benchmark ALFWorld (TextWorld), un entorno de agentes donde el modelo debe interpretar instrucciones, navegar entre habitaciones, manipular objetos y completar objetivos de múltiples pasos. No es un modelo de propósito general: es un checkpoint de investigación orientado a evaluar metodologías de entrenamiento de agentes.

La relevancia del modelo reside en su metodología de entrenamiento, denominada MemoSim, que combina filas de experiencia experta con filas de reflexión generadas sintéticamente por un modelo mayor (Qwen3.8-27B-FP8) a partir de las propias alternativas del modelo base y sus resultados simulados. El checkpoint publicado corresponde al paso 3.000 de un schedule de 5.308 pasos, es decir, un snapshot intermedio (1,13 épocas sobre 42.461 filas) y no el modelo final del entrenamiento.

Con 3.606.752.256 parámetros y un tamaño de repositorio de 7,2 GB en safetensors, se trata de un modelo compacto que hereda la arquitectura y la licencia Llama 3.2 del modelo base. Su utilidad práctica es acotada: sirve como referencia para investigar el ajuste fino de agentes en entornos textuales y para reproducir los resultados reportados en ALFWorld.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (repo publicado en safetensors bf16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo base Llama 3.2 soporta multiples idiomas, pero no se detalla en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.2, inicializado desde meta-llama/Llama-3.2-3B-Instruct y sometido a un ajuste fino completo (no LoRA) mediante LlamaFactory SFT. La configuración de entrenamiento incluye learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El dataset de la etapa 1 combina 21.335 filas expertas liberadas de ALFWorld (osunlp/early-experience, alfworld/expert_sft.jsonl) con 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados simulados por MemoSim (r2), filtradas con el modelo base. En total, 42.461 filas barajadas conjuntamente. El checkpoint publicado corresponde al paso 3.000 de un schedule de 5.308 pasos, equivalente a 1,13 épocas, por lo que los pesos son un snapshot a mitad del entrenamiento y no el resultado final. El batch efectivo es de 16 filas por paso (bs16-s2), donde un paso equivale a una actualización del optimizador.

## Capacidades

- Generación de texto y razonamiento secuencial orientado a la resolución de tareas de múltiples pasos en entornos textuales.
- Planificación y ejecución de acciones de agente en el dominio ALFWorld: navegación entre habitaciones, localización, recogida, colocación y transformación de objetos (por ejemplo, calentar o limpiar).
- Interpretación de instrucciones en lenguaje natural y descomposición en subtareas.
- Aprendizaje por imitación de trayectorias expertas combinado con reflexión sobre alternativas simuladas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en aprendizaje por imitación para agentes: el checkpoint permite reproducir y analizar el efecto de mezclar filas expertas con filas de reflexión sintética en el rendimiento de ALFWorld, comparando el paso 3.000 con el modelo final del schedule.
- Evaluación de metodologías de generación de datos sintéticos: sirve para estudiar cómo afecta el filtrado con el modelo base y la simulación de resultados (MemoSim) a la calidad del ajuste fino.
- Baseline para experimentos de agentes en entornos textuales: puede usarse como punto de partida en comparaciones con otros ajustes de Llama 3.2 3B sobre ALFWorld u otros benchmarks de TextWorld.
- Estudio de checkpoints intermedios: al ser un snapshot a mitad del entrenamiento, permite analizar la evolución del rendimiento y el sobreajuste entre el paso 3.000 y el final del schedule.
- Reproducción de resultados académicos: útil para verificar el 82,0% de éxito reportado en el split seen de ALFWorld con 128 episodios, 50 pasos y temperatura 0,4.
- Prototipado de pipelines de evaluación de agentes: integrable en frameworks como verl-agent para validación con semillas 1000+ y configuraciones controladas.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld, split seen | 128 episodios, 50 pasos, temperatura 0,4, semillas 1000+ (validación estilo verl-agent) | 82,0% de éxito (pesos en la actualización 3.000 de 5.308) |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de propósito general para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- Cuantización a 8 bits: alrededor de 3,6 GB de pesos; a 4 bits: alrededor de 1,8 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: A100, H100 o L40S para evaluación a escala con lotes grandes; RTX 4090, RTX 3090 o RTX 4080 suficientes para inferencia en bf16 con lotes pequeños.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 y en tarjetas con 8 GB usando cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF a partir del checkpoint; el repo solo publica safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim (este) | 3,6B | 4.096 (entrenamiento) | 82,0% éxito (seen, 128 episodios) | llama3.2 | Hugging Face, 36 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K (nativo) | no disponible en la información proporcionada | llama3.2 | Hugging Face, ampliamente disponible |
| Otros ajustes de Llama 3.2 3B sobre ALFWorld | no disponible | no disponible | no disponible | variable | no disponible |

La comparación con alternativas específicas de ALFWorld no está disponible en la información proporcionada; el modelo base es la referencia natural, aunque su rendimiento sin ajuste en este benchmark no se detalla.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.000 de 5.308): no representa el modelo final del entrenamiento y su rendimiento puede diferir del óptimo del schedule.
- Especialización estrecha: está ajustado para ALFWorld y puede degradar su rendimiento en tareas generales de conversación, código o matemáticas respecto al modelo base.
- Riesgo de alucinación en la generación de acciones: en entornos de agente, una acción inválida o un objeto inexistente puede hacer fracasar el episodio completo.
- Sesgos: no se documentan sesgos específicos en la model card; hereda los del modelo base Llama 3.2, no evaluados aquí.
- Limitaciones de idioma: no se especifican los idiomas soportados tras el ajuste fino; el entrenamiento se realizó sobre ALFWorld, mayoritariamente en inglés.
- Licencia llama3.2: el uso comercial está sujeto a la política de licencia de Llama 3.2 de Meta, que incluye restricciones y obligaciones de atribución; conviene revisarla antes de cualquier despliegue en producción.
- Trazabilidad limitada: 36 descargas y 0 likes; no hay pipeline declarado ni documentación adicional sobre evaluación fuera de ALFWorld.
- Procedencia de los datos sintéticos: las filas de reflexión fueron generadas por Qwen3.8-27B-FP8 y filtradas con el modelo base, lo que introduce dependencias de terceros en el proceso de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.3000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience (ruta alfworld/expert_sft.jsonl)
- Framework de validación mencionado: verl-agent (repositorio no enlazado en la información proporcionada)
- LlamaFactory (herramienta de SFT): no enlazado en la información proporcionada
