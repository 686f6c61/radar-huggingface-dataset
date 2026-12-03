# patrickamadeus/textcraft_Llama-3.2-3B_SRreal_bs32_ILSR.100.148

## Resumen

textcraft_Llama-3.2-3B_SRreal_bs32_ILSR.100.148 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado como agente para TextCraft, un entorno de benchmark basado en texto en el que el agente debe fabricar objetos a partir de materiales mediante comandos de crafteo. El entrenamiento sigue el método "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) y combina trayectorias expertas con filas de reflexión generadas por el propio modelo base a partir de resultados reales de acciones alternativas ejecutadas en el entorno.

El checkpoint liberado corresponde a la actualización 100 de un calendario de 148, es decir, 0,68 épocas sobre 4.718 filas de entrenamiento. No incluye el estado del optimizador, solo los pesos. El ajuste se realizó con LlamaFactory en bf16 con paralelismo de datos sobre 2 GPU A100 de 40 GB, batch de 32 filas por actualización y longitud máxima de 4.096 tokens.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con 40 descargas, sin pipeline declarado y con una única métrica publicada (46,5 % de tasa de éxito en el conjunto de test de 170 objetivos de TextCraft). No es un modelo de propósito general, sino una instantánea intermedia de un experimento de aprendizaje por experiencia temprana en agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo de Llama 3.2 3B: 128.000 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | No disponible (heredados del modelo base, sin evaluación publicada) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (repo de 7,2 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), RoPE y normalización RMSNorm, sin mezcla de expertos. El ajuste es completo (todos los parámetros), en bf16, con gradient checkpointing y DeepSpeed ZeRO-2 sobre 2 A100 de 40 GB. Se usó el optimizador paged AdamW de 8 bits, tasa de aprendizaje 5e-06 con calendario coseno y 3 % de warmup, semilla 0, batch de 32 filas (16 por GPU) y longitud máxima de 4.096 tokens. La pérdida se calcula sobre todos los turnos del asistente en cada fila, de modo que en filas multiturno cada respuesta es objetivo.

Los datos de entrenamiento provienen de las 374 trayectorias expertas de TextCraft del dataset osunlp/early-experience (derivadas de AgentTraj-L de AgentGym), descompuestas en una fila por paso: 2.992 pasos expertos más 1.726 filas de reflexión. Las reflexiones se generaron con el propio modelo base: para cada estado experto se propusieron acciones alternativas, se ejecutaron en el entorno y el modelo escribió cinco reflexiones con el prompt de la sección 4.3 del paper; se conservó la primera reflexión completa, sin palabras prohibidas y que llevaba al mismo modelo a la acción experta, descartando los estados sin ninguna válida. El conjunto de test son 170 objetivos de TextCraft sin trayectoria de entrenamiento liberada, un episodio por objetivo, máximo 20 rondas, temperatura 0,4 y top-p 1,0. No hay conjunto de validación separado: los checkpoints se comparan sobre el mismo test, por lo que la puntuación del mejor checkpoint es optimista.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama 3.2 3B Instruct.
- Ejecución de episodios de agente en el entorno TextCraft: interpretación de observaciones textuales y emisión de comandos de crafteo paso a paso.
- Razonamiento multi-paso dentro de un episodio de hasta 20 rondas.
- Aprendizaje por experiencia temprana: el modelo ha sido entrenado con reflexiones sobre resultados reales de acciones alternativas, no solo con imitación de trayectorias expertas.
- Soporte de tool calling y function calling: no verificado en esta ficha; el ajuste se centró en el formato de acciones de TextCraft.
- Capacidades multilingües: no evaluadas; se asumen las del modelo base.
- Modo thinking, visión o audio: no disponibles en este modelo.

## Casos de uso

- Investigación en aprendizaje por experiencia temprana: reproducir o extender el método de Zhang et al. comparando este checkpoint con el modelo base y con variantes sin reflexiones, usando el mismo protocolo de test de 170 objetivos.
- Evaluación de agentes en entornos textuales: servir como línea base especializada para TextCraft en estudios comparativos de planificación y crafteo multi-paso.
- Generación de datos sintéticos de agente: usar el modelo para proponer acciones alternativas en estados de TextCraft y alimentar pipelines de reflexión similares a los del entrenamiento.
- Estudio de dinámica de ajuste fino: al liberarse checkpoints intermedios (cada 50 actualizaciones), permite analizar la evolución de la tasa de éxito a lo largo del calendario de 148 actualizaciones.
- Prototipado de agentes con contexto corto: con 4.096 tokens de longitud de entrenamiento, encaja en escenarios de episodios acotados donde no se requiere ventana larga.
- Fine-tuning posterior: al ser un ajuste completo sobre Llama 3.2 3B Instruct, puede reutilizarse como punto de partida para otras tareas de agente con presupuesto de cómputo moderado (cabe en 2 A100 de 40 GB para entrenamiento).

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| TextCraft (170 objetivos held-out, 20 rondas, temp. 0,4, top-p 1,0) | Tasa de éxito | 46,5 % (checkpoint 100/148) |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones con otros checkpoints del mismo experimento. La cifra de 46,5 % corresponde al conjunto de test usado también para seleccionar checkpoint, por lo que es una estimación optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7-8 GB solo para pesos, más caché KV y overhead; aproximadamente 10-12 GB en la práctica para contextos de 4.096 tokens.
- Cuantización: no se publican versiones GGUF ni cuantizadas; sería necesario generarlas a partir de los safetensors (por ejemplo, con llama.cpp) para reducir VRAM por debajo de 4 GB en 4 bits.
- GPU recomendadas: A100 40 GB u H100 para entrenamiento o inferencia de referencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantización, en GPUs de 8 GB.
- Despliegue: compatible con vLLM, TGI y llama.cpp/Ollama tras conversión, al ser una arquitectura Llama 3.2 estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_SRreal_bs32_ILSR.100.148 | 3,6 B | 4.096 (entrenamiento) | Agente TextCraft | llama3.2 | Hugging Face, 40 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | Propósito general | llama3.2 | Hugging Face, ampliamente usado |
| Checkpoints intermedios del mismo experimento (updates 50 y 148) | 3,6 B | 4.096 | Agente TextCraft | llama3.2 | Hugging Face, mismo autor |

No se dispone de datos de rendimiento de los checkpoints alternativos ni de otros modelos especializados en TextCraft en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para el formato de acciones de TextCraft; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Selección de checkpoint sobre el mismo test: no hay validación separada, por lo que la tasa de éxito del 46,5 % es optimista y no debe tratarse como una estimación insesgada.
- Checkpoint intermedio: corresponde a la actualización 100 de 148 (0,68 épocas); no es el modelo final del calendario de entrenamiento.
- Sin estado del optimizador: no es posible reanudar el entrenamiento desde este artefacto tal cual.
- Idiomas no evaluados: no hay información sobre el comportamiento multilingüe del ajuste.
- Riesgo de alucinación: inherente al modelo base; en entornos de agente puede traducirse en comandos inválidos o secuencias de crafteo incorrectas.
- Sesgos: no documentados por el autor; se heredan los del corpus de Llama 3.2.
- Licencia llama3.2: el uso comercial está sujeto a la Llama 3.2 Community License, que incluye restricciones y obligaciones de atribución ("Built with Llama").
- Madurez: 40 descargas y 0 likes; no hay pipeline declarado ni documentación de soporte más allá de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_SRreal_bs32_ILSR.100.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del método (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
