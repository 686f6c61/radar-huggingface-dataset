# patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.2668.2668

## Resumen

alfworld_Llama-3.2-3B_IL_bs16_IL.2668.2668 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus sobre el benchmark ALFWorld (TextWorld), un entorno de tareas domésticas en texto donde el agente debe completar objetivos mediante comandos en lenguaje natural. El modelo se entrena con aprendizaje por imitación (imitation learning) sobre filas experto de tipo estado-acción, es decir, aprende a predecir la siguiente acción dado el estado textual del entorno.

Se trata de un artefacto de investigación reproducido a partir del conjunto de datos osunlp/early-experience (split alfworld) y del protocolo descrito en el paper "Early Experience". No es un modelo de propósito general: es un checkpoint especializado en la política de actuación dentro de ALFWorld. Su relevancia radica en que sirve como referencia reproducible de un baseline de imitación con Llama-3.2-3B, con métricas de éxito publicadas y comparables frente a las variantes de modelado implícito del mundo y autorreflexión del paper original.

El entrenamiento consistió en un único stage de SFT completo (no LoRA) con 2.668 pasos, equivalentes a 2.00 épocas sobre 21.335 filas experto, con batch efectivo de 16. El modelo conserva la arquitectura y el tokenizador del Llama-3.2-3B-Instruct original y se distribuye en formato safetensors con licencia llama3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, GQA, RoPE) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16/fp16) |
| Idiomas soportados | no disponible (entrenado sobre ALFWorld, que es en ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.212.749.824 parametros con atención de consultas agrupadas (GQA) y embeddings rotatorios (RoPE). El ajuste es completo (full fine-tune), no adaptadores: se actualizan todos los pesos. El entrenamiento se realizó con LlamaFactory SFT, learning rate 1e-5, scheduler coseno con 3% de warmup, precisión bf16, optimizador paged AdamW 8-bit, longitud máxima de 4.096 tokens y semilla 0.

Los datos provienen del split alfworld de osunlp/early-experience, usado sin modificar: 21.335 filas experto de tipo (estado -> acción). El stage IL.2668.2668 corresponde a 2.668 pasos de optimizador con batch efectivo de 16, es decir, 2.00 épocas sobre esas 21.335 filas. No se aplicó RLHF ni DPO; es puramente aprendizaje por imitación supervisado. La nomenclatura del nombre codifica cada stage como `LABEL.step.steps`, de modo que un stage con ambos números iguales está finalizado, mientras que un snapshot intermedio tendría números distintos.

## Capacidades

- Predicción de la siguiente acción en entornos ALFWorld (TextWorld) a partir del estado textual del entorno.
- Razonamiento secuencial de horizonte corto: el modelo está entrenado para resolver tareas domésticas de hasta 50 pasos.
- Generación de comandos en lenguaje natural en inglés, en el formato de acciones de ALFWorld (por ejemplo, ir a una ubicación, tomar un objeto, calentar, limpiar, examinar).
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes multi-turno genéricos más allá del bucle estado-acción de ALFWorld.
- Capacidades multilingües: no documentadas; el entrenamiento es exclusivamente en inglés por la naturaleza del benchmark.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Baseline de imitación para ALFWorld: sirve como referencia reproducible para comparar políticas entrenadas con SFT frente a variantes de modelado implícito del mundo o autorreflexión del paper original.
- Investigación en aprendizaje por imitación: permite estudiar el efecto del número de épocas, batch y learning rate sobre la tasa de éxito en valid_seen y valid_unseen con un protocolo fijo.
- Evaluación de generalización en entornos textuales: la diferencia entre valid_seen (73,1%) y valid_unseen (60,0%) es un punto de partida para analizar sobreajuste a layouts vistos.
- Generación de trayectorias sintéticas: el modelo puede producir secuencias de acciones que sirvan como datos de entrenamiento o para análisis de errores en pipelines de agentes.
- Estudio de robustez ante temperatura: con temperatura 0,4 y top_p 1,0 se reportan métricas; sirve para medir sensibilidad de la política a la estocasticidad de decodificación.
- Reproducibilidad de resultados del paper: al usar el dataset osunlp/early-experience sin cambios, permite replicar la fila de imitación de la Tabla 4 del paper con Llama-3.2-3B.

## Benchmarks y rendimiento

Tasa de éxito (%) en ALFWorld, 3 episodios por partida, temperatura 0,4, top_p 1,0, 50 pasos, media sobre partidas con intervalo de confianza del 95%.

| Split | Media de 3 muestras | Primera muestra |
|---|---|---|
| valid_seen (140 partidas) | 73,1 (66,7-79,0) | 72,1 (65,0-79,3) |
| valid_unseen (134 partidas) | 60,0 (52,7-66,9) | 60,4 (52,2-68,7) |

Comparación con las cifras del paper "Early Experience" (Tabla 4, Llama-3.2-3B, ALFWorld):

| Método | Tasa de éxito (%) |
|---|---|
| Imitation (paper) | 78,1 |
| Implicit world modeling (paper) | 83,6 |
| Self-reflection (paper) | 85,9 |
| Este checkpoint (IL, valid_seen) | 73,1 |

El checkpoint queda por debajo de la cifra de imitación del paper (78,1 frente a 73,1 en valid_seen), diferencia atribuible a detalles de protocolo, número de muestras o semilla. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5 GB solo para pesos, más overhead de contexto y caché KV; en la práctica unos 8-10 GB para secuencias de 4.096 tokens.
- En cuantización de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, unos 2 GB, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegues de evaluación a escala; RTX 4090, RTX 3090, RTX A6000 para inferencia individual.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y RTX 4070 Ti en bf16; en GPUs de 8 GB conviene cuantizar.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (previa conversión) y transformers con LlamaForCausalLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (valid_seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (IL) | 3,2 B | 4.096 (entrenamiento) | 73,1% | llama3.2 | Hugging Face |
| Llama-3.2-3B-Instruct (base) | 3,2 B | contexto nativo no disponible | no disponible | llama3.2 | Hugging Face |
| Imitation del paper (Llama-3.2-3B) | 3,2 B | no disponible | 78,1% | llama3.2 | no disponible como checkpoint |
| Implicit world modeling del paper | 3,2 B | no disponible | 83,6% | llama3.2 | no disponible como checkpoint |
| Self-reflection del paper | 3,2 B | no disponible | 85,9% | llama3.2 | no disponible como checkpoint |

Las variantes del paper se citan como referencia de rendimiento, no como checkpoints públicos comparables directamente.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente para ALFWorld y no debe emplearse como asistente general ni como modelo de chat.
- Sesgo de dominio: el vocabulario y los formatos de acción están restringidos al entorno TextWorld; fuera de él la calidad de generación cae drásticamente.
- Riesgo de alucinación de acciones: puede emitir comandos no válidos en el entorno, lo que se traduce en pasos fallidos.
- Brecha seen/unseen: la caída de 73,1% a 60,0% indica sobreajuste a layouts vistos; conviene evaluar siempre en valid_unseen.
- Idioma: entrenado en inglés; no se documenta soporte multilingüe.
- Contexto limitado a 4.096 tokens en entrenamiento; secuencias más largas pueden degradar la política.
- Licencia llama3.2: uso comercial sujeto a los términos de la licencia de Llama 3.2, que incluyen restricciones y obligaciones de atribución; revisar antes de producción.
- Reproducibilidad: las métricas dependen de temperatura, top_p, número de muestras y semilla; no se garantiza paridad exacta con el paper.
- Procedencia de datos: usa osunlp/early-experience sin cambios; posibles sesgos del dataset experto se heredan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.2668.2668
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset osunlp/early-experience: https://huggingface.co/datasets/osunlp/early-experience
- Paper "Early Experience" (referenciado en la model card): no disponible en la información proporcionada
- Repositorio LlamaFactory: no disponible en la información proporcionada
- Benchmark ALFWorld: no disponible en la información proporcionada
