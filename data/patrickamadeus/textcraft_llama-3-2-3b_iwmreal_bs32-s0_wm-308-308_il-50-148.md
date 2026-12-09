# patrickamadeus/textcraft_Llama-3.2-3B_IWMreal_bs32-s0_WM.308.308_IL.50.148

## Resumen

El modelo `textcraft_Llama-3.2-3B_IWMreal_bs32-s0_WM.308.308_IL.50.148` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario de Hugging Face patrickamadeus. No se trata de un modelo de propósito general, sino de un artefacto de investigación orientado a una tarea concreta: el benchmark TextCraft, un entorno de planificación y ejecución de recetas de crafting en formato textual. El nombre codifica con precisión el pipeline de entrenamiento: dos etapas secuenciales (una de modelado del mundo y otra de imitación de experto), con sus respectivos checkpoints y tamaños de batch.

El modelo parte de la arquitectura Llama 3.2 de 3.606.752.256 parámetros (3B) y se entrena mediante SFT con LlamaFactory en dos fases. La primera fase (WM, *world model*) aprende transiciones (estado, acción) → siguiente observación a partir de 9.855 filas, y la segunda (IL, *imitation learning*) aprende de 2.992 trayectorias expertas liberadas. Los pesos publicados corresponden a un snapshot intermedio: paso 50 de un schedule de 148 en la segunda etapa, es decir, 0,53 épocas sobre los datos de imitación.

Su relevancia es acotada pero clara para quien investiga agentes en entornos textuales: documenta una receta reproducible de entrenamiento en dos etapas y reporta un resultado concreto (47,1 % de éxito en 170 objetivos no vistos de TextCraft). No es un modelo para producción general, sino una pieza de investigación con licencia Llama 3.2 y un pipeline de entrenamiento explícito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento; contexto nativo de Llama 3.2 no confirmado en la información) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Etapas de entrenamiento | 2 (WM: 308/308 pasos; IL: 50/148 pasos) |
| Batch efectivo | 32 filas por paso |
| Tamaño del repo | 7,2 GB |
| Descargas | 29 |
| Fecha de creación | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar de la familia Llama 3.2, sin modificaciones arquitectónicas: se parte de los pesos de `Llama-3.2-3B-Instruct` y se aplica un ajuste fino completo (todos los parámetros, no LoRA). El entrenamiento se realiza con LlamaFactory en modo SFT, learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW 8-bit, longitud máxima de 4.096 tokens y semilla 0.

El pipeline tiene dos etapas. La primera, etiquetada `WM.308.308`, entrena un modelado del mundo con 9.855 filas de tipo (estado, acción) → siguiente observación, incluyendo resultados reales del entorno y transiciones expertas (referencia D-131); se ejecutan 308 pasos de 308, equivalentes a 1,00 época. La segunda, `IL.50.148`, entrena imitación de experto sobre 2.992 trayectorias liberadas (una fila por paso, `osunlp/early-experience textcraft/expert_sft.jsonl`); el schedule completo son 148 pasos (0,53 épocas) y los pesos publicados son el snapshot del paso 50. No se reporta RLHF ni DPO; el ajuste es puramente supervisado.

## Capacidades

- Generación de texto y razonamiento de planificación en el dominio TextCraft (recetas, dependencias entre objetos, secuencias de acciones).
- Modelado de transiciones del entorno: dado un estado y una acción, predecir la siguiente observación (capacidad adquirida en la etapa WM).
- Ejecución de políticas de agente multi-paso en episodios de hasta 20 rondas.
- Ajuste fino completo sobre el modelo base Instruct, por lo que conserva parcialmente las capacidades conversacionales de Llama 3.2 3B Instruct, aunque no se documenta su preservación.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Capacidades multilingües: no disponible (no documentado).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en agentes textuales: reproducir el pipeline de dos etapas (world model + imitation learning) sobre TextCraft para estudiar cómo afecta el modelado del entorno a la política final.
- Evaluación de planificación de largo horizonte: usar el modelo como baseline en episodios de 20 rondas sobre los 170 objetivos sin trayectoria liberada, comparando el 47,1 % de éxito reportado.
- Estudio de checkpoints intermedios: al publicarse un snapshot en el paso 50 de 148, sirve para analizar la curva de aprendizaje y el efecto de entrenar menos épocas de las previstas.
- Generación de datos sintéticos de transiciones: la etapa WM puede emplearse para predecir observaciones y aumentar datasets de planificación en dominios similares.
- Aprendizaje por imitación de trayectorias: punto de partida para experimentos de SFT sobre `expert_sft.jsonl` con otras configuraciones (learning rate, batch, semilla).
- Docencia y divulgación: ejemplo compacto (3B, 7,2 GB) de fine-tune completo con LlamaFactory que cabe en una GPU de gama alta de consumo y permite explicar el ciclo completo de entrenamiento de un agente.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| TextCraft | Tasa de éxito | 47,1 | 170 objetivos sin trayectoria liberada, 1 episodio por objetivo, 20 rondas, temperatura 0,4 (D-86), pesos en el update 50 de 148 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB (no se publican GGUF oficiales, habría que convertirlos).
- GPU recomendadas: A100 40 GB, H100, L40S para entrenamiento o inferencia con batch alto; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia cómoda e incluso fine-tune con técnicas de ahorro de memoria.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 (16 GB) y potencialmente en GPUs de 12 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama tras conversión a GGUF; el formato publicado es safetensors, por lo que requiere conversión para llama.cpp/Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IWMreal (este) | 3,6B | 4.096 (entrenamiento) | Agente TextCraft (WM + IL) | llama3.2 | Hugging Face, 29 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (nativo) | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3,1B | 32K | Propósito general, multilingüe | Apache 2.0 | Hugging Face |
| osunlp/early-experience (referencia del dataset) | no disponible | no disponible | Trayectorias expertas TextCraft | no disponible | Hugging Face |

La comparación directa con modelos de propósito general no es del todo justa: este modelo está especializado en un único entorno y su rendimiento fuera de TextCraft no está documentado. Frente a Llama-3.2-3B-Instruct, pierde presumiblemente generalidad y contexto largo (128K nativo frente a 4.096 de entrenamiento), pero gana en la tarea específica para la que fue ajustado.

## Limitaciones y advertencias

- Es un snapshot intermedio (paso 50 de 148 en la etapa IL): no es el modelo final del schedule y su rendimiento podría mejorar con más pasos.
- Especialización estrecha: entrenado exclusivamente para TextCraft; su comportamiento fuera de ese dominio no está evaluado y probablemente degrade las capacidades generales del modelo base.
- Contexto de entrenamiento limitado a 4.096 tokens, muy por debajo del contexto nativo de Llama 3.2; no se garantiza buen rendimiento con secuencias más largas.
- Riesgo de alucinación en la predicción de transiciones del entorno (etapa WM), especialmente en estados poco representados en las 9.855 filas de entrenamiento.
- Sesgos: no documentados por el autor; al derivar de Llama 3.2, hereda los sesgos del modelo base, pero no se han caracterizado.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos completos antes de cualquier despliegue en producción.
- Sin información sobre idiomas soportados, cuantizaciones oficiales ni pipeline declarado; el repo no incluye GGUF ni versiones optimizadas.
- Trazabilidad limitada: el autor no publica detalles sobre el dataset de la etapa WM más allá de la referencia D-131, ni sobre la procedencia completa de las transiciones expertas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWMreal_bs32-s0_WM.308.308_IL.50.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
