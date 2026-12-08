# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.1000.5308

## Resumen

`alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.1000.5308` es un ajuste fino completo del modelo instructivo `meta-llama/Llama-3.2-3B-Instruct` orientado a la resolución de tareas de agente en entornos de texto. Lo publica el usuario `patrickamadeus` en Hugging Face y su propósito no es el uso conversacional generalista, sino el entrenamiento específico en ALFWorld, un benchmark de tareas domésticas en TextWorld que exige planificación multi-paso, manipulación de objetos y navegación entre habitaciones a partir de instrucciones en lenguaje natural.

El modelo forma parte de una familia experimental de entrenamientos identificados por una nomenclatura que codifica benchmark, modelo base, método de entrenamiento (ARM), tamaño de batch y etapas de entrenamiento con sus checkpoints. En este caso, el sufijo `ILSR.1000.5308` indica que los pesos publicados son una instantánea intermedia del paso 1.000 de un calendario de 5.308 pasos, entrenada con filas de experto y de reflexión mezcladas (ILSR). No se trata, por tanto, de un modelo terminado, sino de un checkpoint parcial destinado a investigación sobre métodos de entrenamiento de agentes.

La relevancia actual reside en su enfoque: combina datos de experto de ALFWorld con filas de reflexión generadas por un modelo mayor (Qwen3.8-27B-FP8) y simuladas mediante el método MemoSim, y reporta una tasa de éxito del 79,7 % en 128 episodios del split *seen*. Con 3.606.752.256 parámetros y una ventana de 4.096 tokens durante el entrenamiento, es un modelo pequeño que cabe en GPU de consumo, lo que lo hace útil para reproducir experimentos de ajuste fino para agentes sin infraestructura grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2, según el modelo base) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en el entrenamiento; la del modelo base no se especifica en la información disponible) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en bf16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el modelo base Llama 3.2 es multilingüe, pero no se confirma para este ajuste) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base `meta-llama/Llama-3.2-3B-Instruct`: un transformer decoder-only de 3.606 millones de parámetros con atención causal estándar. El ajuste es un *full fine-tune* (no LoRA ni adaptadores) realizado con LlamaFactory en precisión bf16, optimizador paged AdamW de 8 bits, learning rate 1e-5, calendario coseno con un 3 % de warmup por etapa, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 16 filas por paso, donde un paso equivale a una actualización del optimizador.

El entrenamiento de la etapa publicada (`ILSR.1000.5308`) mezcla y baraja 42.461 filas: 21.335 filas de experto liberadas del dataset `osunlp/early-experience` (archivo `alfworld/expert_sft.jsonl`) y 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y de sus resultados simulados con MemoSim (r2), filtradas posteriormente con el modelo base. El checkpoint publicado corresponde al paso 1.000 de 5.308, es decir, aproximadamente 0,38 épocas sobre ese conjunto. La innovación técnica destacable es el uso de MemoSim para simular las consecuencias de las acciones y generar datos de reflexión que se entrenan junto con las trayectorias de experto, un enfoque de *imitation learning* con reflexión simulada.

## Capacidades

- Generación de texto y razonamiento multi-paso en el dominio de tareas domésticas de ALFWorld (TextWorld).
- Planificación de secuencias de acciones sobre entornos textuales: navegar, examinar, coger, calentar, limpiar y colocar objetos.
- Seguimiento de instrucciones en lenguaje natural para completar objetivos compuestos.
- Formato de interacción de agente orientado a *episodios* con observaciones y acciones, tal como se usa en ALFWorld.
- No se documenta soporte de *tool calling* / *function calling* genérico en la información disponible.
- No se documenta modo *thinking* explícito, visión, audio ni otras modalidades.
- Capacidades multilingües: no disponibles; el ajuste se ha realizado sobre datos de ALFWorld en inglés.

## Casos de uso

- Investigación en aprendizaje por imitación para agentes: el checkpoint permite reproducir y comparar el efecto de mezclar filas de experto con filas de reflexión simuladas (MemoSim) frente a entrenar solo con datos de experto, usando exactamente los mismos hiperparámetros documentados.
- Evaluación de métodos de generación de datos sintéticos: sirve como referencia para medir si las reflexiones generadas por un modelo mayor (Qwen3.8-27B-FP8) y filtradas por el modelo base mejoran la tasa de éxito en ALFWorld respecto al modelo base sin ajustar.
- *Baseline* ligero para *benchmarking* de agentes en entornos textuales: con 3,6 mil millones de parámetros y pesos en bf16, se puede desplegar en una sola GPU para ejecutar los 128 episodios de validación con 50 pasos y temperatura 0,4 en tiempos razonables.
- Estudio de checkpoints intermedios: al ser una instantánea del paso 1.000 de 5.308, permite analizar la curva de aprendizaje temprana y comparar con checkpoints posteriores de la misma familia si se publican.
- Ajuste fino posterior en dominios adyacentes: al ser un *full fine-tune* sobre Llama 3.2 3B Instruct, se puede reutilizar como punto de partida para otras tareas de agente con entornos textuales similares (por ejemplo, WebShop o ScienceWorld), aunque requeriría validación.
- Docencia y experimentación con LlamaFactory: el registro detallado de hiperparámetros y la nomenclatura del nombre del modelo lo convierten en un caso práctico para enseñar pipelines de SFT para agentes con presupuesto de cómputo limitado.

## Benchmarks y rendimiento

| Benchmark | Split / configuración | Métrica | Resultado |
|---|---|---|---|
| ALFWorld | 128 episodios del split *seen*, semillas 1000+, 50 pasos, temperatura 0,4 | Tasa de éxito | 79,7 (pesos en la actualización 1.000 de 5.308) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Tampoco se proporcionan resultados del modelo base sin ajustar en la misma configuración, por lo que no es posible calcular la mejora atribuible al entrenamiento con los datos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos (3.606.752.256 parámetros × 2 bytes), más memoria para el contexto y el estado de la caché KV; en la práctica, entre 8 y 10 GB según longitud de secuencia y batch.
- VRAM estimada en cuantización de 8 bits: en torno a 3,6 GB para pesos; en 4 bits, en torno a 1,8 GB. No se han publicado versiones cuantizadas oficiales, por lo que habría que generarlas con herramientas externas.
- GPU recomendadas: A100 (40/80 GB) o H100 para evaluación a gran escala con batches amplios; una RTX 4090 (24 GB) es suficiente para inferencia en bf16 con contexto de 4.096 tokens y batches moderados.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) y en tarjetas de 8 GB si se cuantiza a 8 bits.
- Opciones de despliegue: vLLM o TGI para serving con throughput alto; llama.cpp u Ollama si se generan pesos GGUF; transformers con `AutoModelForCausalLM` para scripts de evaluación de ALFWorld.
- Latencia y throughput: no disponibles; no se han publicado mediciones en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.1000.5308 | 3.606.752.256 | 4.096 (entrenamiento) | Ajuste fino para agente en ALFWorld con datos de experto y reflexión simulada | llama3.2 | Hugging Face (40 descargas, 0 likes) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.752.896 (según ficha oficial de Llama 3.2 3B) | 128.000 tokens (modelo base) | Modelo instructivo generalista | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente ALFWorld basados en Llama (por ejemplo, variantes de la familia osunlp/early-experience) | Variable | Variable | Ajuste fino con datos de experto de ALFWorld | Variable según autor | Hugging Face |

La comparación directa con alternativas de la misma categoría es limitada: no se dispone en la información proporcionada de resultados de otros modelos evaluados con exactamente la misma configuración (128 episodios, semillas 1000+, 50 pasos, temperatura 0,4), por lo que no se puede establecer una comparación de rendimiento fiable. El dato más relevante es que este checkpoint parte del modelo instructivo de 3B y lo especializa en ALFWorld, a costa de perder capacidades generalistas y de contexto largo del modelo base.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.000 de 5.308 (aproximadamente 0,38 épocas), por lo que no representan el modelo final del calendario de entrenamiento y su rendimiento puede estar por debajo del óptimo previsto.
- Especialización estrecha: el ajuste está orientado a ALFWorld y a tareas domésticas en texto; el rendimiento en conversación general, código o matemáticas no está evaluado y probablemente se degrade respecto al modelo base.
- Riesgo de alucinación en la planificación: como modelo generativo, puede proponer acciones inválidas o inventar objetos y ubicaciones no presentes en la observación del entorno.
- Sesgos: no se documentan análisis de sesgo; al derivar de Llama 3.2, hereda los sesgos del modelo base y de los datos de entrenamiento, y el corpus de ALFWorld introduce un sesgo de dominio muy marcado.
- Idiomas: no se declaran idiomas soportados; los datos de entrenamiento son en inglés y no hay evidencia de que el ajuste preserve el multilingüismo del modelo base.
- Contexto: la longitud máxima usada en entrenamiento es de 4.096 tokens, inferior a la ventana del modelo base; secuencias más largas pueden degradar el comportamiento.
- Licencia: se rige por la Llama 3.2 Community License, que impone restricciones de uso comercial (entre ellas, condiciones para entidades con más de 700 millones de usuarios mensuales) y obligaciones de atribución; conviene revisar el texto completo antes de un despliegue en producción.
- Reproducibilidad: la model card documenta hiperparámetros y composición de datos, pero no se publican los scripts de entrenamiento ni los pesos intermedios de otras etapas, lo que limita la reproducción completa del pipeline.
- Uso en producción: al ser un modelo experimental con 40 descargas y sin pipeline declarado, no se recomienda su uso directo en sistemas de producción sin una evaluación propia y sin un proceso de alineación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.1000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experto citado: https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- ALFWorld (benchmark): https://alfworld.github.io/
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
