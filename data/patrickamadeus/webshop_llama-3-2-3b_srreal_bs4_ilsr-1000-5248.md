# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.1000.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4_ILSR.1000.5248 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus para la tarea de agente en el entorno WebShop. El modelo está entrenado para actuar como agente de compras en un entorno simulado, tomando decisiones multi-paso a partir de observaciones textuales del entorno. Forma parte de una familia de experimentos basados en el método "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) y utiliza los datos liberados en osunlp/early-experience.

Se trata de un checkpoint intermedio: los pesos corresponden a la actualización 1.000 de un total de 5.248 programadas, lo que equivale a 0,19 épocas sobre 20.992 filas de entrenamiento. El autor publica únicamente los pesos, sin el estado del optimizador, por lo que no es posible reanudar el entrenamiento desde este punto. El modelo tiene 3.606.752.256 parámetros y un tamaño de repositorio de 7,2 GB en formato safetensors.

La relevancia de esta ficha es acotada: no es un modelo de propósito general, sino un artefacto de investigación con un objetivo muy específico (agente WebShop) y un rendimiento declarado de 1,6% de tasa de éxito en el conjunto de test del autor. Resulta útil como referencia para quienes investigan aprendizaje de agentes con auto-reflexión, pero no está pensado para despliegue en producción ni para tareas generales de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; el modelo base soporta más, pero no se especifica aquí) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se han publicado versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo base es multilingüe, pero el ajuste fino está orientado a texto en inglés del entorno WebShop) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only con 3.606 millones de parámetros. Sobre esa base se aplica un ajuste fino completo (todos los parámetros, bf16, con gradient checkpointing) mediante LlamaFactory en modo supervisado. El entrenamiento se ejecutó en 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos, optimizador paged AdamW de 8 bits, learning rate 1e-05, schedule coseno con 3% de warmup y semilla 0. El batch es de 4 filas por actualización (1 por GPU) y la longitud máxima es de 4.096 tokens. La pérdida se calcula en cada turno del asistente de cada fila, incluyendo todas las respuestas en filas multi-turno.

Los datos de entrenamiento combinan 15.678 filas expertas liberadas del conjunto osunlp/early-experience (demostraciones humanas del entorno WebShop) con 5.314 filas de reflexión generadas por el propio modelo base. Para generar esas reflexiones, el modelo base propuso acciones alternativas para cada estado experto, cada una se ejecutó en el entorno y el modelo escribió cinco reflexiones con el prompt de la sección 4.3 del paper. Se conservó una reflexión si era completa, evitaba las palabras prohibidas del release y llevaba al mismo modelo a la acción experta; se usó la primera que cumplía los criterios y se descartó el estado si ninguna lo hacía. El checkpoint publicado corresponde a la actualización 1.000 de 5.248 (0,19 épocas sobre 20.992 filas).

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a la toma de decisiones en entornos textuales.
- Actuación como agente en el entorno WebShop: interpretar observaciones, seleccionar acciones (búsqueda, clic en productos, compra) y mantener el estado de la conversación a lo largo de hasta 15 pasos por episodio.
- Seguimiento de instrucciones heredado del modelo base Llama-3.2-3B-Instruct.
- Capacidad de auto-reflexión inducida por el entrenamiento: el modelo ha sido expuesto a reflexiones sobre acciones alternativas, lo que puede influir en su política de decisión.
- Soporte de tool calling / function calling: no documentado específicamente para este ajuste; heredable del modelo base, pero no verificado.
- Capacidades multilingües: no documentadas para este ajuste; el entrenamiento se realizó sobre texto en inglés del entorno WebShop.
- Modo thinking explícito: no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación en aprendizaje de agentes: el modelo sirve como punto de comparación para estudiar el efecto del método "Early Experience" con auto-reflexión frente a ajustes finos con solo datos expertos. Su tasa de éxito publicada (1,6%) permite contextualizar resultados de experimentos similares.
- Reproducción de experimentos de WebShop: investigadores que quieran replicar o extender los resultados del paper pueden cargar este checkpoint y evaluarlo con el mismo protocolo (256 episodios, semillas 1000+, catálogo de 1.000 productos, temperatura 0,4, top-p 1,0, máximo 15 pasos).
- Análisis de políticas de agente: al ser un checkpoint intermedio (actualización 1.000 de 5.248), es útil para estudiar la evolución de la política durante el entrenamiento y comparar con checkpoints posteriores del mismo autor.
- Estudio de auto-reflexión en agentes: permite analizar cómo las reflexiones generadas por el propio modelo base, filtradas por criterios de completitud y coherencia con la acción experta, afectan al comportamiento del agente.
- Generación de datos sintéticos para entornos de compra: el modelo puede emplearse para producir trayectorias de agente que sirvan como datos adicionales en experimentos de imitación, siempre con validación humana.
- Docencia y divulgación: como ejemplo práctico de ajuste fino completo de un modelo de 3B para una tarea de agente concreta, con todos los hiperparámetros y detalles de datos publicados.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| WebShop (tasa de éxito) | 1,6% | 256 episodios, semillas 1000+, catálogo de 1.000 productos, metas sintéticas, máximo 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte que no hay conjunto de validación separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para secuencias de hasta 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para pesos; en 4 bits, alrededor de 2,5 GB. No se han publicado versiones cuantizadas oficiales, por lo que habría que generarlas.
- GPU recomendadas: A100 40GB u H100 para entrenamiento o evaluación a gran escala; para inferencia, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y RTX 4070 Ti Super (16 GB) en bf16; en GPUs de 8 GB requeriría cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), Transformers con accelerate.
- Latencia y throughput estimados: no disponibles. Al ser un modelo de 3B, se espera un throughput alto en A100/H100, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tasa de éxito WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4_ILSR.1000.5248 | 3,6B | 4.096 (entrenamiento) | 1,6% | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K | no disponible | llama3.2 | Hugging Face |
| Otros checkpoints de la misma familia (patrickamadeus) | 3,6B | 4.096 | no disponible en esta ficha | llama3.2 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La comparación con el modelo base no es directa porque este último no está ajustado para WebShop.

## Limitaciones y advertencias

- Rendimiento muy bajo en la tarea objetivo: 1,6% de tasa de éxito en WebShop, lo que lo hace inadecuado para uso práctico como agente de compras.
- Checkpoint intermedio: solo se publican los pesos de la actualización 1.000 de 5.248; no se incluye el estado del optimizador, por lo que no se puede reanudar el entrenamiento.
- Sin conjunto de validación separado: la puntuación publicada es optimista porque los checkpoints se comparan sobre el mismo test.
- Sesgos: no documentados específicamente, pero heredables del modelo base Llama-3.2-3B-Instruct y de los datos de demostración humana de WebShop.
- Riesgo de alucinación: presente, como en cualquier modelo de lenguaje; en el contexto de agente puede traducirse en acciones inválidas o compras incorrectas.
- Limitaciones de idioma: el ajuste fino se realizó sobre texto en inglés del entorno WebShop; el rendimiento en otros idiomas no está documentado.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; revisar antes de cualquier despliegue.
- No apto para producción: es un artefacto de investigación con un objetivo muy acotado y un rendimiento declarado muy bajo.
- Longitud de contexto limitada en entrenamiento a 4.096 tokens, aunque el modelo base soporte más; no se ha verificado el comportamiento más allá de esa longitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.1000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del método: https://arxiv.org/abs/2510.08558
- Dataset osunlp/early-experience: https://huggingface.co/datasets/osunlp/early-experience
- Repositorio verl-agent (protocolo de evaluación): no disponible como enlace directo en la información proporcionada
- LlamaFactory: no disponible como enlace directo en la información proporcionada
