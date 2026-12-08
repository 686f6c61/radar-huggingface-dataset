# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.1000.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.1000.5308 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en ALFWorld, un entorno de tareas domésticas basado en TextWorld en el que un agente debe completar instrucciones en lenguaje natural mediante acciones textuales sobre objetos y receptáculos. No se trata de un modelo de propósito general, sino de un checkpoint intermedio de un pipeline de entrenamiento orientado a agentes.

El nombre codifica la receta: benchmark `alfworld`, modelo `Llama-3.2-3B`, método `MemoSim`, batch efectivo `bs16-s2`, y una primera etapa `ILSR.1000.5308`, que indica que los pesos corresponden al paso 1.000 de un calendario de 5.308 pasos. Es decir, el checkpoint es una instantánea tomada aproximadamente al 0,38 de una época sobre 42.461 filas de entrenamiento, no un modelo terminado.

La relevancia de esta ficha es doble: por un lado, documenta un experimento de ajuste fino para razonamiento multi-paso en agentes; por otro, sirve de ejemplo de cómo los checkpoints intermedios de investigación se publican en Hugging Face y requieren una lectura cuidadosa de su nomenclatura antes de evaluarlos o reutilizarlos. El modelo tiene 3.606.752.256 parámetros y un repositorio de 7,2 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo de Llama 3.2 3B: 128.000 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors bf16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponibles (el modelo base soporta principalmente inglés y varios idiomas; el ajuste se centra en inglés de ALFWorld) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.606 millones de parámetros con atención por grupos (GQA) y RoPE, y se somete a un ajuste fino completo (no LoRA) mediante LlamaFactory SFT. La configuración de entrenamiento es: learning rate 1e-5, scheduler coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

La etapa 1 (`ILSR`) combina filas de dos fuentes mezcladas y barajadas: 21.335 filas de experto publicadas por osunlp (archivo `early-experience` / `alfworld/expert_sft.jsonl`) y 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados simulados con MemoSim (r2), filtradas con el modelo base. En total, 42.461 filas, con un batch efectivo de 16 filas por paso (una actualización de optimizador por paso). El checkpoint publicado corresponde al paso 1.000 de 5.308, por lo que los pesos son una instantánea a mitad del calendario, no el resultado final del entrenamiento. El método `MemoSim` y la etiqueta `ILSR` no están documentados en la información disponible más allá de lo que indica el nombre.

## Capacidades

- Generación de texto y razonamiento multi-paso en el dominio de ALFWorld (tareas domésticas textuales).
- Planificación de acciones sobre un entorno textual: el agente recibe observaciones y emite comandos de navegación, examen y manipulación de objetos.
- Aprendizaje por imitación de trayectorias de experto combinado con datos de reflexión generados sintéticamente.
- Formato de instrucciones heredado de Llama-3.2-3B-Instruct (chat template de Llama 3).
- Soporte de tool calling / function calling: no documentado específicamente para este ajuste; el modelo base lo soporta de forma parcial.
- Capacidades multilingües: no documentadas para este ajuste; el entrenamiento se ha realizado sobre datos en inglés.
- Modo thinking explícito: no disponible.
- Visión y audio: no disponibles (modelo solo texto).

## Casos de uso

- Investigación en agentes textuales: usar el checkpoint como línea base o punto de comparación en experimentos con ALFWorld, midiendo la tasa de éxito frente a otros ajustes y al modelo base.
- Reproducción de experimentos de ajuste fino: el nombre del modelo documenta la receta completa (benchmark, método, batch, etapas y pasos), lo que permite replicar el entrenamiento con LlamaFactory y los mismos datos.
- Estudio de checkpoints intermedios: comparar el rendimiento del paso 1.000 con el del paso final (5.308) para analizar la curva de aprendizaje en tareas de razonamiento multi-paso.
- Generación de datos de reflexión: el pipeline descrito (Qwen3.8-27B-FP8 generando reflexiones a partir de alternativas del modelo base y resultados simulados) puede reutilizarse para otros entornos textuales.
- Evaluación de robustez de agentes: someter al modelo a episodios de ALFWorld con semillas distintas a las de validación para medir la varianza de la tasa de éxito.
- Docencia y demostraciones: ilustrar cómo se lee y se interpreta la nomenclatura de un checkpoint de investigación antes de desplegarlo.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, seeds 1000+, 50 pasos, temperatura 0.4 | 81,2% de éxito (pesos en la actualización 1.000 de 5.308) |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de propósito general para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 8-10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits: alrededor de 2,5-3 GB (cuantizaciones no publicadas por el autor, habría que generarlas).
- GPU recomendadas: A100, H100 o L40S para servir en producción con vLLM o TGI; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB o superiores en bf16; en GPUs de 8 GB requeriría cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras convertir a GGUF), Ollama (tras convertir) y transformers con el chat template de Llama 3.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim (este) | 3,6B | 4.096 (entrenamiento) | Agentes ALFWorld | llama3.2 | Hugging Face, 43 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 | Propósito general | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente ALFWorld de osunlp (early-experience) | variable | no disponible | Agentes ALFWorld | no disponible | Hugging Face |

La comparación con otros ajustes específicos de ALFWorld no está disponible en la información proporcionada; los datos de osunlp se citan únicamente como fuente de las filas de experto.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.000 de 5.308, por lo que no representan el resultado final del entrenamiento y su rendimiento puede mejorar o degradar con más pasos.
- Dominio muy restringido: el ajuste está orientado a ALFWorld; fuera de ese entorno, el modelo puede degradar sus capacidades generales respecto al modelo base.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar acciones u objetos inexistentes en el entorno; en ALFWorld esto se traduce directamente en fallos de episodio.
- Sesgos: no documentados por el autor; hereda los sesgos del modelo base y de los datos de entrenamiento (expertos de osunlp y reflexiones generadas por Qwen3.8-27B-FP8).
- Idiomas: el entrenamiento se ha realizado en inglés; el rendimiento en castellano no está evaluado.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de un despliegue en producción.
- Sin cuantizaciones oficiales ni pipeline declarado en Hugging Face; el autor no publica información sobre tool calling, visión ni otros modos.
- El método `MemoSim` y la etiqueta `ILSR` no están descritos en la información disponible, lo que dificulta evaluar la originalidad y reproducibilidad del enfoque.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.1000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experto citado (osunlp/early-experience): https://huggingface.co/datasets/osunlp/early-experience
- Repositorio de LlamaFactory (herramienta de SFT): https://github.com/hiyouga/LLaMA-Factory
- Entorno ALFWorld: https://github.com/alfworld/alfworld
- Repositorio verl-agent (referencia de validación): https://github.com/langfengQ/verl-agent
