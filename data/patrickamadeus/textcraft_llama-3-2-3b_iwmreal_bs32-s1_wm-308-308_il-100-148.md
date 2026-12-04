# patrickamadeus/textcraft_Llama-3.2-3B_IWMreal_bs32-s1_WM.308.308_IL.100.148

## Resumen

El modelo `textcraft_Llama-3.2-3B_IWMreal_bs32-s1_WM.308.308_IL.100.148` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en el entorno TextCraft, un benchmark de planificación y razonamiento multi-paso basado en texto, y se entrena en dos etapas: una primera de modelado de mundo (world model) sobre transiciones (estado, acción) -> siguiente observación, y una segunda de imitación de trayectorias expertas (imitation learning). El nombre del repositorio codifica el benchmark, el modelo base, la variante de entrenamiento, el tamaño de batch efectivo y el progreso de cada etapa.

Se trata de un modelo pequeño (3.606.752.256 parámetros, aproximadamente 3,6 mil millones) con ventana de contexto de 4.096 tokens durante el entrenamiento, lo que lo hace desplegable en hardware de consumo. Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación orientado a evaluar hasta qué punto un LLM pequeño puede aprender dinámicas de entorno y políticas expertas en tareas de planificación textual. El checkpoint publicado corresponde al paso 100 de una etapa de 148 pasos, por lo que los pesos son una instantánea a mitad de schedule.

La licencia es `llama3.2`, heredada del modelo base de Meta, con las restricciones que ello implica. El modelo no declara idiomas soportados ni pipeline en la información disponible, y su uso previsto es la investigación en agentes y modelado de mundo, no producción generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, fine-tune completo) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima durante el entrenamiento) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2 con atención causal estándar, y se somete a un fine-tune completo (no LoRA ni adaptadores) mediante LlamaFactory SFT. La configuración de entrenamiento es: learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 32 filas por paso (un paso equivale a una actualización del optimizador).

El entrenamiento se estructura en dos etapas. La primera, etiquetada `WM.308.308`, entrena un modelado de mundo sobre 9.855 filas de tipo (estado, acción) -> siguiente observación, que incluyen resultados reales del entorno IWM y transiciones expertas; se completa una época (paso 308 de 308). La segunda, etiquetada `IL.100.148`, entrena imitación sobre 2.992 trayectorias expertas liberadas (una fila por paso, del fichero `osunlp/early-experience textcraft/expert_sft.jsonl`); el checkpoint publicado es una instantánea en el paso 100 de un schedule de 148 pasos, equivalente a 1,07 épocas sobre las 2.992 filas. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento multi-paso en el dominio de TextCraft (planificación de acciones en un entorno textual).
- Modelado de mundo: predicción de la siguiente observación dado un estado y una acción, gracias a la primera etapa de entrenamiento.
- Imitación de políticas expertas: reproducción de trayectorias de resolución de tareas a partir de la segunda etapa.
- Soporte de tool calling / function calling: no disponible explícitamente; el modelo base Llama 3.2 Instruct lo soporta, pero no se documenta en este fine-tune.
- Soporte de agentes y razonamiento multi-paso: orientado específicamente a episodios de agente en TextCraft (20 rondas por episodio en la evaluación reportada).
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales: no se documentan modo thinking, visión ni audio.

## Casos de uso

- Investigación en modelado de mundo para agentes: usar la primera etapa del entrenamiento como referencia para estudiar cómo un LLM de 3B aproxima transiciones (estado, acción) -> observación en entornos textuales, comparando con simuladores explícitos.
- Evaluación de imitación de políticas: emplear el checkpoint para medir la brecha entre una política aprendida por SFT y las trayectorias expertas liberadas en TextCraft, con la métrica de éxito reportada (48,2 sobre 170 objetivos).
- Baseline en benchmarks de planificación textual: servir como punto de comparación de bajo coste frente a modelos mayores en tareas de planificación multi-paso, dado su tamaño reducido y su contexto de 4.096 tokens.
- Estudio de currículos de entrenamiento en dos fases: analizar el efecto de preentrenar con modelado de mundo antes de la imitación, replicando el esquema `WM` -> `IL` con otros entornos o datasets.
- Prototipado de agentes en local: desplegar el modelo en una GPU de consumo para experimentar con bucles de agente sobre TextCraft sin depender de APIs externas, gracias a sus ~3,6B parámetros.
- Reproducibilidad de experimentos: al publicarse solo los pesos (sin estado del optimizador) y con el nombre codificando pasos y épocas, el checkpoint sirve para auditar resultados intermedios de un schedule de entrenamiento concreto.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Condiciones |
|---|---|---|---|
| TextCraft | Tasa de éxito | 48,2 | 170 objetivos sin trayectoria liberada, un episodio por objetivo, 20 rondas, temperatura 0,4; pesos en la actualización 100 de 148 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, los 3,6B parámetros ocupan aproximadamente 7,2 GB, por lo que se necesitan en torno a 8-10 GB de VRAM contando caché KV y overhead. En cuantización de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3,5 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue con throughput alto; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 (por ejemplo RTX 3070/4060 Ti en adelante) y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con arquitectura Llama; el formato publicado es safetensors, por lo que para llama.cpp/Ollama habría que convertir a GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B (este) | 3,6B | 4.096 | TextCraft (world model + imitación) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (según model card oficial) | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3,1B | 32K | Propósito general, multilingüe | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128K | Propósito general, razonamiento | MIT | Hugging Face |

La comparación con alternativas de propósito general es solo orientativa: este checkpoint está especializado en un único entorno y no se han publicado métricas comparables fuera de TextCraft.

## Limitaciones y advertencias

- Es un checkpoint intermedio: los pesos corresponden al paso 100 de 148 de la segunda etapa, por lo que no representan el modelo final del schedule.
- Solo se publican pesos, sin estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde ese punto.
- Especialización estrecha: el rendimiento fuera del dominio TextCraft no está evaluado y probablemente sea inferior al del modelo base.
- Riesgo de alucinación: como todo LLM, puede generar observaciones o acciones plausibles pero incorrectas en el modelado de mundo.
- Idiomas soportados no declarados; no hay garantía de comportamiento multilingüe.
- Licencia `llama3.2`: uso comercial sujeto a los términos de la licencia de Meta, incluida la política de uso aceptable y los requisitos de atribución ("Built with Llama").
- Contexto limitado a 4.096 tokens durante el entrenamiento; no se garantiza buen comportamiento con secuencias más largas.
- Sin descargas ni likes en el momento de la consulta: no hay validación comunitaria del artefacto.
- No se documentan sesgos específicos; al derivar de Llama 3.2, hereda los sesgos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWMreal_bs32-s1_WM.308.308_IL.100.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas citado: osunlp/early-experience (textcraft/expert_sft.jsonl), disponible en Hugging Face
- LlamaFactory (framework de SFT): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
