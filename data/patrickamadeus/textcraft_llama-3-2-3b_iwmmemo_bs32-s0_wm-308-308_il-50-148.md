# patrickamadeus/textcraft_Llama-3.2-3B_IWMmemo_bs32-s0_WM.308.308_IL.50.148

## Resumen

El modelo `textcraft_Llama-3.2-3B_IWMmemo_bs32-s0_WM.308.308_IL.50.148` es un ajuste fino completo (full fine-tune) del modelo instructivo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo de propósito general, sino de un checkpoint experimental orientado a tareas de razonamiento sobre mundos simulados y ejecución de trayectorias de experto en el entorno TextCraft, un benchmark de crafting basado en texto. El nombre codifica de forma explícita la receta de entrenamiento: dos etapas (world-model e imitation learning), tamaño de batch, semillas y pasos de cada etapa.

Arquitectura transformer decoder-only de 3.606.752.256 parámetros (3,6 mil millones), heredada íntegramente de Llama 3.2 3B Instruct, con una ventana de contexto de entrenamiento de 4.096 tokens. El interés del modelo es metodológico: documenta un pipeline de dos fases donde primero se entrena al modelo para predecir la siguiente observación dado un estado y una acción (modelo de mundo) y después se ajusta con trayectorias de experto (imitation learning). El checkpoint publicado corresponde al paso 50 de 148 de la segunda etapa, es decir, un snapshot intermedio de un 53 % de una época.

Es relevante ahora porque ejemplifica una práctica creciente en investigación open source: publicar checkpoints intermedios con metadatos de entrenamiento trazables, en lugar de solo el modelo final. Los pesos están disponibles en safetensors, el repositorio ocupa 7,2 GB y la licencia es la Llama 3.2 de Meta, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo de Llama 3.2 3B: 131.072 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible en la model card; hereda los del modelo base (multilingüe, predominio del inglés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Etapas de entrenamiento | 2 (world-model: 308/308 pasos; imitation learning: 50/148 pasos) |
| Batch efectivo | 32 filas por paso (bs32-s0) |
| Precisión de entrenamiento | bf16, paged AdamW 8-bit |
| Tamaño del repositorio | 7,2 GB |
| Descargas | 29 |
| Fecha de creacion | 2026-12-04 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: transformer decoder-only denso con atención causal estándar, normalización RMSNorm, activación SwiGLU y RoPE. El ajuste es un full fine-tune (no LoRA ni adaptadores), realizado con LlamaFactory SFT, learning rate 1e-5, scheduler coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento se organiza en dos etapas secuenciales. La primera, denominada world-model (`WM.308.308`), entrena sobre 9.855 filas de tipo (estado, acción) -> siguiente observación, provenientes de MemoSim-IWM (resultados de MemoSim r2 con las mismas alternativas) más transiciones de experto (D-131). Esta etapa se completa: 308 pasos equivalen a 1,00 época sobre las 9.855 filas. La segunda etapa, imitation learning (`IL.50.148`), parte del checkpoint anterior y entrena sobre 2.992 trayectorias de experto publicadas (una fila por paso, del fichero `osunlp/early-experience` `textcraft/expert_sft.jsonl`). El checkpoint publicado es un snapshot en el paso 50 de 148, equivalente a 0,53 épocas. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento secuencial sobre estados de un entorno textual (TextCraft).
- Predicción de transiciones de mundo: dado un estado y una acción, generar la siguiente observación (capacidad inducida por la etapa world-model).
- Imitación de políticas de experto en tareas de crafting por pasos, con planificación de acciones a lo largo de episodios de hasta 20 rondas.
- Razonamiento multi-paso orientado a objetivos (los 170 objetivos de evaluación de TextCraft).
- Herencia de las capacidades conversacionales e instructivas de Llama 3.2 3B Instruct, incluyendo seguimiento de instrucciones en formato chat.
- Soporte de tool calling / function calling: no documentado en la model card; el modelo base lo soporta parcialmente, pero el ajuste fino no lo menciona.
- Capacidades multilingües: no documentadas; se asumen las del modelo base.
- Capacidades de visión o audio: no disponibles (modelo solo texto).
- Modo thinking explícito: no disponible; no se emplean etiquetas think en el entrenamiento descrito.

## Casos de uso

- Investigación en modelos de mundo para agentes: el modelo puede usarse como predictor de la siguiente observación en entornos textuales, permitiendo entrenar o evaluar planificadores que simulan consecuencias de acciones antes de ejecutarlas.
- Evaluación de imitation learning en benchmarks de crafting: sirve como referencia reproducible para comparar recetas de SFT sobre trayectorias de experto en TextCraft, dado que el nombre del checkpoint documenta batch, semilla y pasos exactos.
- Agente de resolución de tareas por pasos en dominios de recetas y crafting: el ajuste sobre trayectorias de experto le permite encadenar acciones (recolectar, combinar, fabricar) hacia un objetivo, con episodios de hasta 20 rondas.
- Estudio de checkpoints intermedios: al ser un snapshot en el paso 50 de 148, permite analizar la evolución de la política durante el entrenamiento y comparar con el checkpoint final del mismo schedule.
- Base para ajustes posteriores específicos de dominio: su licencia Llama 3.2 y formato safetensors permiten continuar el entrenamiento con LlamaFactory o frameworks compatibles para tareas de planificación textual.
- Reproducción de pipelines de dos fases (world-model + imitation learning): útil como plantilla metodológica para investigadores que quieran replicar la receta en otros entornos simulados.
- Generación de datos sintéticos de transiciones: la etapa world-model puede emplearse para aumentar datasets de trayectorias en entornos con pocas demostraciones de experto.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| TextCraft | Tasa de exito (%) | 44,1 | 170 objetivos sin trayectoria publicada, un episodio por objetivo, 20 rondas, temperatura 0,4 (D-86), pesos en el update 50 de 148 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de comparativas directas con otros modelos en este benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB de pesos; en 4 bits, en torno a 2,5 GB (requiere convertir los safetensors a GGUF o AWQ/GPTQ, no publicado por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o lotes grandes; RTX 4090, RTX 3090, A10G o L4 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bf16; en GPUs de 8-12 GB requiere cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF, y transformers con LlamaFactory para evaluación. El autor no publica artefactos de despliegue.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IWMmemo (este) | 3,6 B | 4.096 (entrenamiento) | Agente TextCraft, world-model + imitation learning | llama3.2 | Hugging Face, 29 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 131.072 | Instruct generalista | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 (nativo), 131.072 con RoPE | Instruct generalista multilingüe | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 131.072 | Instruct generalista | MIT | Hugging Face |

No hay datos públicos de rendimiento de este checkpoint frente a las alternativas en TextCraft; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 50 de 148 de la segunda etapa), no el modelo final del schedule; su rendimiento puede ser inferior al de un entrenamiento completo.
- El ajuste está especializado en TextCraft y en transiciones de mundo de MemoSim; su comportamiento fuera de ese dominio no está evaluado y puede degradar las capacidades generalistas del modelo base.
- La ventana de entrenamiento es de 4.096 tokens, muy inferior al contexto nativo de Llama 3.2 3B (131.072); no se garantiza buen rendimiento en contextos largos.
- Riesgo de alucinación en la predicción de observaciones del mundo: el modelo puede generar transiciones plausibles pero incorrectas, lo que afecta a planificadores que dependan de él.
- Sesgos: no documentados; hereda los del modelo base Llama 3.2, incluidos sesgos lingüísticos y culturales del corpus de preentrenamiento.
- Idiomas: no se documenta el soporte multilingüe tras el ajuste; el entrenamiento parece centrado en texto en inglés del entorno TextCraft.
- Licencia Llama 3.2: permite uso comercial con condiciones (atribución "Built with Llama", límite de 700 millones de usuarios mensuales para licenciatarios, restricciones de uso aceptable); conviene revisar el texto completo antes de producción.
- El repositorio solo contiene pesos; no se incluye estado del optimizador ni scripts de entrenamiento o evaluación, lo que limita la reproducibilidad exacta.
- Trazabilidad escasa: 29 descargas, 0 likes y sin pipeline declarado; no hay demo ni paper asociado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWMmemo_bs32-s0_WM.308.308_IL.50.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias de experto citado: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- LlamaFactory (framework de SFT citado): https://github.com/hiyouga/LLaMA-Factory
