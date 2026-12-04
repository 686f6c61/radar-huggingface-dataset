# patrickamadeus/textcraft_Llama-3.2-3B_SRreal_bs32_ILSR.148.148

## Resumen

El modelo `textcraft_Llama-3.2-3B_SRreal_bs32_ILSR.148.148` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario de Hugging Face patrickamadeus. No se trata de un modelo de propósito general, sino de un agente especializado en la resolución de tareas del entorno TextCraft, un benchmark de composición de objetos mediante crafteo descrito en lenguaje natural. El modelo ha sido entrenado para ejecutar acciones paso a paso dentro de ese entorno, no para conversación abierta.

La relevancia del modelo reside en su metodología de entrenamiento: implementa la técnica de "early experience" descrita en el artículo de Zhang et al. (arXiv 2510.08558), combinando trayectorias expertas liberadas con filas de reflexión generadas por el propio modelo base a partir de resultados reales de acciones alternativas ejecutadas en el entorno. El resultado es un agente de 3.606 millones de parámetros con una tasa de éxito del 40,6% en 170 objetivos de test retenidos.

El modelo se distribuye únicamente como pesos (sin estado del optimizador), en formato safetensors, bajo licencia llama3.2, y está pensado para investigadores que estudien el aprendizaje de agentes mediante experiencia temprana y auto-reflexión, más que para despliegue en producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); la ventana nativa de Llama 3.2 3B es 128K, no verificada en este ajuste |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se han liberado versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (el entrenamiento es específico de TextCraft, en inglés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA) y RoPE, del que se ha realizado un ajuste fino completo de todos los parámetros en bf16 con checkpointing de gradientes. El entrenamiento se ejecutó con LlamaFactory sobre 2 GPU A100 de 40 GB en paralelo de datos con DeepSpeed ZeRO-2, usando el optimizador paged AdamW de 8 bits, tasa de aprendizaje 5e-06 con schedule coseno y 3% de warmup, semilla 0, y un tamaño de lote de 32 filas por actualización (16 por GPU) con longitud máxima de 4.096 tokens. La pérdida se calcula sobre todos los turnos del asistente en cada fila, incluyendo las filas multiturno.

El conjunto de entrenamiento consta de 4.718 filas en total: 2.992 pasos expertos liberados del dataset `osunlp/early-experience` (374 trayectorias de AgentTraj-L de AgentGym, una fila por paso) y 1.726 filas de reflexión generadas por el propio modelo base. Para generar estas reflexiones, el modelo base propuso acciones alternativas en cada estado experto, las ejecutó en el entorno y escribió cinco reflexiones con el prompt de la sección 4.3 del artículo; se conservó la primera reflexión completa, sin palabras prohibidas y que llevaba al mismo modelo a la acción experta. El checkpoint publicado corresponde a la actualización 148 de 148 (1,00 épocas). No se incluye estado del optimizador.

## Capacidades

- Ejecución de tareas del entorno TextCraft: el modelo genera acciones de crafteo paso a paso para alcanzar objetivos descritos en lenguaje natural, dentro de un bucle de agente de hasta 20 rondas.
- Razonamiento multi-paso orientado a agentes: entrenado explícitamente sobre trayectorias de múltiples pasos con un objetivo final.
- Auto-reflexión aprendida: incorpora en su entrenamiento filas de reflexión generadas por el propio modelo base a partir de resultados reales de acciones alternativas.
- Generación de texto y conversación instruct: hereda las capacidades del modelo base Llama 3.2 3B Instruct, aunque el ajuste fino puede haberlas desplazado hacia el dominio de TextCraft.
- Soporte de tool calling / function calling: no documentado en la model card; heredado potencialmente del base, sin verificación.
- Capacidades multilingües: no documentadas; el entrenamiento se realiza sobre un entorno en inglés.
- Modo thinking explícito: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Investigación en aprendizaje de agentes: reproducción y análisis de la técnica de early experience con auto-reflexión, comparando el checkpoint publicado (40,6% de éxito) con el modelo base y otras variantes del mismo autor.
- Evaluación de entornos TextCraft: uso del modelo como agente de referencia en experimentos que midan la capacidad de composición de objetos mediante crafteo en lenguaje natural.
- Estudio de la calidad de las reflexiones sintéticas: análisis de cómo las 1.726 filas de reflexión generadas por el modelo base afectan a la política final del agente.
- Línea base para ajustes finos posteriores: punto de partida para fine-tuning adicional sobre TextCraft u otros entornos de AgentGym, dado que se publican los pesos completos.
- Experimentos de destilación de trayectorias: el modelo puede emplearse para generar trayectorias candidatas que luego se filtren con el entorno real, replicando el pipeline de generación de reflexiones.
- Docencia y demostraciones de agentes LLM: ejemplo compacto (3,6B parámetros) de un agente entrenado con supervisión sobre trayectorias y reflexiones, adecuado para entornos con recursos limitados.
- Análisis de robustez y alucinación en agentes: estudio de los modos de fallo del modelo en las 20 rondas máximas por episodio, útil para investigación sobre planificación a largo plazo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| TextCraft (170 objetivos retenidos) | Tasa de éxito | 40,6% |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar para este checkpoint. El autor advierte que no existe conjunto de validación separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista. El protocolo de evaluación (temperatura 0,4, top-p 1,0, máximo 20 rondas) no proviene del artículo de referencia, que no incluye TextCraft.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 9 y 12 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (requiere cuantización propia, no publicada).
- GPU recomendadas: A100 40GB u H100 para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16; en 8 GB con cuantización de 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; el formato publicado es safetensors, por lo que la conversión es un paso previo necesario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_SRreal_bs32_ILSR.148.148 | 3,6B | 4.096 (entrenamiento) | Agente TextCraft | llama3.2 | Pesos en HF |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K | Propósito general | llama3.2 | Pesos en HF |
| Otras variantes textcraft del mismo autor | 3,6B | 4.096 | Agente TextCraft | llama3.2 | Pesos en HF (mismo repositorio de autor) |

No se dispone de datos de rendimiento de las variantes alternativas ni de otros agentes TextCraft comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de tasas de éxito.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para el entorno TextCraft; su rendimiento en conversación general, código o matemáticas puede haberse degradado respecto al modelo base.
- Evaluación optimista: no hay conjunto de validación separado y los checkpoints se comparan sobre el mismo test, por lo que el 40,6% de éxito debe interpretarse como un límite superior.
- Protocolo de evaluación no estándar: los parámetros de decodificación y el límite de 20 rondas no provienen del artículo de referencia, lo que dificulta la comparación con otros trabajos.
- Riesgo de alucinación: como agente que genera acciones en un entorno, puede proponer acciones inválidas o inexistentes; el bucle de entorno debe validar cada paso.
- Sesgos: no documentados; el modelo hereda los sesgos del corpus de Llama 3.2 3B Instruct y del dataset de trayectorias de AgentGym.
- Idiomas: no se documenta soporte multilingüe; el entrenamiento es en inglés.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- Distribución limitada: solo se publican pesos, sin estado del optimizador, sin versiones cuantizadas y sin pipeline declarado; 29 descargas y 0 likes en el momento de la consulta.
- Sin garantías de mantenimiento: repositorio de un autor individual, creado en diciembre de 2026, sin documentación de soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_SRreal_bs32_ILSR.148.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Artículo de referencia (early experience): https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Framework de entrenamiento (LlamaFactory): https://github.com/hiyouga/LLaMA-Factory
- Entorno de agentes (AgentGym): https://github.com/WooooDyy/AgentGym
