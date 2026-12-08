# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.3500.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.3500.5308 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus y publicado en Hugging Face. El modelo está especializado en ALFWorld, un entorno de tareas domésticas basado en TextWorld en el que un agente debe completar instrucciones en lenguaje natural mediante comandos textuales (por ejemplo, encontrar un objeto, calentarlo y colocarlo en una ubicación concreta). No se trata de un modelo de propósito general, sino de un checkpoint de investigación orientado a agentes que razonan en entornos simulados.

El nombre del repositorio codifica el proceso de entrenamiento: el benchmark (alfworld), el modelo base (Llama-3.2-3B), la variante de método (MemoSim), el tamaño de lote efectivo (bs16-s2) y una etapa de entrenamiento (ILSR) con el paso 3.500 de un calendario de 5.308 pasos. Los pesos corresponden por tanto a una instantánea intermedia del entrenamiento, no al final del calendario.

Con 3.606.752.256 parámetros reales en safetensors y un repositorio de 7,2 GB, el modelo es relevante para quienes investigan el ajuste fino de modelos pequeños en tareas de agentes con memoria y simulación de resultados, y para quienes necesitan un punto de partida reproducible en ALFWorld con un rendimiento declarado de 82,8 de éxito en el split seen.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base, sin documentar) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.000 millones de parámetros con atención causal estándar. El ajuste es un fine-tune completo (no LoRA) realizado con LlamaFactory SFT, con learning rate 1e-5, calendario coseno con un 3 % de warmup por etapa, precisión bf16, AdamW 8-bit paginado, longitud máxima de 4.096 tokens y semilla 0.

La etapa documentada (ILSR) combina dos fuentes de datos barajadas: 21.335 filas expertas liberadas del dataset osunlp/early-experience (alfworld/expert_sft.jsonl) y 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados simulados con MemoSim (r2), filtradas con el modelo base. En total, 42.461 filas, lo que equivale a 1,32 épocas en el paso 3.500 de un calendario de 5.308 pasos. La innovación principal es el uso de MemoSim para simular las consecuencias de las acciones del agente y generar datos de reflexión que se mezclan con las trayectorias expertas.

## Capacidades

- Generación de texto y razonamiento paso a paso en entornos textuales de tipo ALFWorld.
- Ejecución de planes de acción multi-paso mediante comandos de texto (ir a, coger, calentar, colocar, examinar).
- Razonamiento sobre el estado del entorno y las consecuencias de las acciones, apoyado por los datos de reflexión de MemoSim.
- Capacidad de reflexión y corrección de trayectorias, derivada del entrenamiento con filas de reflexión.
- Soporte multilingüe heredado del modelo base, aunque no documentado ni evaluado en esta ficha.
- No se documenta soporte de tool calling estructurado, visión ni audio.
- No se documenta modo de pensamiento explícito ni etiquetas think en la model card.

## Casos de uso

- Investigación en agentes textuales: el modelo sirve como política de referencia en ALFWorld para comparar métodos de entrenamiento (SFT con expertos frente a SFT con reflexión simulada) con una métrica de éxito reproducible.
- Evaluación de MemoSim: permite aislar el efecto de los datos de reflexión simulados frente a un ajuste solo con trayectorias expertas, usando el mismo modelo base y el mismo calendario.
- Reproducción de experimentos: al estar documentados el paso, el calendario, el lote efectivo y la semilla, se puede reanudar o replicar el entrenamiento con LlamaFactory.
- Generación de datos sintéticos de agente: el modelo puede producir trayectorias candidatas en entornos TextWorld que luego se filtren con un modelo mayor, como se hizo en el propio pipeline.
- Estudio de checkpoints intermedios: al ser una instantánea del paso 3.500 de 5.308, es útil para analizar cómo evoluciona la competencia del agente a lo largo del entrenamiento.
- Docencia y prototipado: con 3.600 millones de parámetros y pesos en bf16, cabe en GPUs de consumo con suficiente VRAM para experimentos de agente a pequeña escala.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ALFWorld (split seen, 128 episodios) | 82,8 de éxito | 50 pasos, temperatura 0,4, pesos del update 3.500 de 5.308, episodios con semillas 1000+ según la validación de verl-agent |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de propósito general para este checkpoint.

## Requisitos de hardware

- VRAM estimada en bf16: entre 8 y 9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 10-12 GB para inferencia con contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4-5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB (requiere convertir los safetensors a GGUF o AWQ/GPTQ, no incluido en el repo).
- GPU recomendadas: A100 40 GB, H100 o L40S para evaluación a gran escala con varios episodios en paralelo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en bf16 sin problemas.
- GPU de consumo: cabe en RTX 4080 (16 GB) y RTX 4070 Ti Super (16 GB) en bf16; en 8 bits o 4 bits cabe en GPUs de 8-12 GB, como RTX 3060 12 GB o RTX 4060 Ti 16 GB.
- Opciones de despliegue: vLLM o TGI para servir en bf16 con throughput alto; llama.cpp u Ollama tras convertir a GGUF para entornos de consumo; transformers con accelerate para scripts de evaluación de agentes.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del backend y del número de pasos por episodio (50 en la evaluación declarada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_MemoSim) | 3,6 B | 4.096 | ALFWorld con MemoSim | llama3.2 | Hugging Face, 44 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Ajustes SFT de Llama-3.2-3B en ALFWorld sin reflexión simulada | ~3,2 B | 4.096 | ALFWorld con expertos | llama3.2 | No disponible como referencia concreta en la información |

La comparación cuantitativa con alternativas no está disponible: la model card solo reporta el resultado de este checkpoint (82,8 de éxito) y no incluye la línea base del modelo sin ajustar ni de otros métodos.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.500 de 5.308): los pesos no corresponden al final del calendario y el rendimiento puede diferir del modelo completamente entrenado.
- El rendimiento declarado (82,8) se mide en 128 episodios del split seen con semillas concretas; no hay datos del split unseen ni de otras configuraciones.
- El modelo está especializado en ALFWorld y es probable que su rendimiento en tareas generales de conversación, código o matemáticas sea inferior al del Llama-3.2-3B-Instruct original, aunque no se han publicado evaluaciones que lo cuantifiquen.
- Riesgo de alucinación en la descripción del estado del entorno y en la selección de acciones no válidas, inherente a los agentes textuales.
- Idiomas soportados no documentados; el entrenamiento se realizó sobre datos de ALFWorld en inglés, por lo que el uso en castellano no está validado.
- La licencia llama3.2 impone las condiciones de la licencia comunitaria de Llama 3.2, incluidos requisitos de atribución y restricciones de uso; conviene revisarlas antes de un uso comercial.
- El repositorio no incluye tokenizador propio ni configuración de generación más allá de la heredada del modelo base; verificar la compatibilidad al cargarlo.
- No hay información sobre sesgos específicos más allá de los heredados del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.3500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Repositorio de LlamaFactory (entrenamiento SFT): https://github.com/hiyouga/LLaMA-Factory
- Repositorio verl-agent (protocolo de validación citado): https://github.com/langfengQ/verl-agent
- No se han encontrado en la búsqueda web otros enlaces relevantes (el único resultado devuelto no guarda relación con el modelo).
