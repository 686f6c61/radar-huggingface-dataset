# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.2500.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.2500.5308 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la resolución de tareas de hogar en entorno textual del benchmark ALFWorld (TextWorld), un conjunto de tareas de planificación y manipulación de objetos en el que un agente debe ejecutar comandos en lenguaje natural para completar objetivos domésticos. Se trata, por tanto, de un modelo de investigación orientado a agentes, no de un modelo de propósito general.

La nomenclatura del identificador resume el pipeline de entrenamiento: benchmark ALFWorld, modelo base Llama-3.2-3B, método ARM "MemoSim", batch efectivo de 16 filas por paso (bs16-s2) y una única etapa de entrenamiento llamada ILSR que combina filas de experto con filas de reflexión generadas por un modelo Qwen (identificado en la model card como Qwen3.8-27B-FP8) y filtradas con el modelo base. El checkpoint publicado corresponde al paso 2.500 de un schedule de 5.308 pasos, es decir, una instantánea a mitad de entrenamiento (0,94 épocas sobre 42.461 filas).

Su relevancia es acotada pero concreta: demuestra que un modelo de 3.600 millones de parámetros, ajustado con datos de experto más reflexión simulada, alcanza un 77,3 % de éxito en 128 episodios del split "seen" de ALFWorld. Es un artefacto útil para quienes investigan agentes LLM en entornos textuales y para reproducir pipelines de SFT con datos sintéticos de reflexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo del base no especificado en la informacion disponible |
| Tipos de cuantizacion | No disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | No disponible (no declarados en la model card) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Metodo de entrenamiento | SFT con LlamaFactory, full fine-tune |
| Checkpoint | Paso 2.500 de 5.308 (instantanea a mitad de schedule) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Llama-3.2-3B-Instruct original: un transformer decoder-only denso con 3.606.752.256 parametros, sin mezcla de expertos ni mecanismos de atención alternativa. El ajuste es completo (no LoRA ni adaptadores), realizado con LlamaFactory en precisión bf16, optimizador paged AdamW de 8 bits, learning rate 1e-5, schedule coseno con un 3 % de warmup por etapa, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento consta de una única etapa denominada ILSR, con 42.461 filas en total: 21.335 filas de experto procedentes del dataset osunlp/early-experience (alfworld/expert_sft.jsonl) y 21.126 filas de reflexión generadas por un modelo Qwen (Qwen3.8-27B-FP8 en la model card) a partir de las alternativas del propio modelo base y de sus resultados simulados con MemoSim (r2), posteriormente filtradas con el modelo base. Las filas de experto y de reflexión se mezclan y se barajan conjuntamente. El batch efectivo es de 16 filas por paso, y el checkpoint publicado corresponde al paso 2.500 de un schedule de 5.308 pasos, lo que equivale a 0,94 épocas sobre el conjunto de 42.461 filas. No se menciona RLHF, DPO ni decodificación especulativa en la información disponible.

## Capacidades

- Generación de texto y seguimiento de instrucciones heredados del Llama-3.2-3B-Instruct base.
- Ejecución de tareas de agente en entornos textuales: interpretación de observaciones, selección de acciones y planificación multi-paso en el entorno ALFWorld.
- Razonamiento secuencial sobre estado del entorno doméstico (localización de objetos, inventario, transformaciones como calentar o enfriar).
- Formato de interacción tipo ReAct implícito en los datos de entrenamiento (observación, pensamiento, acción), aunque no se documenta explícitamente el formato exacto en la model card.
- Capacidades multilingües: no documentadas; el entrenamiento se realizó sobre datos en inglés de ALFWorld.
- Tool calling / function calling: no documentado específicamente para este ajuste.
- Modo thinking explícito: no disponible.

## Casos de uso

- Investigación en agentes LLM para entornos textuales: servir como baseline reproducible de un agente de 3B parámetros entrenado con SFT sobre ALFWorld, útil para comparar contra métodos como ReAct, Reflexion o variantes con memoria.
- Evaluación de pipelines de datos sintéticos: el modelo permite estudiar el efecto de mezclar filas de experto con filas de reflexión generadas por un modelo mayor (Qwen) y filtradas por el propio modelo base.
- Prototipado de asistentes domésticos simulados: integrado en un entorno TextWorld o similar, puede ejecutar comandos de manipulación de objetos para validar lógicas de planificación antes de trasladarlas a robótica o domótica real.
- Generación de trayectorias de entrenamiento: al ser un agente especializado, puede emplearse para producir rollouts que alimenten pipelines de aprendizaje por refuerzo o de destilación en tareas de hogar.
- Docencia y divulgación: ejemplo compacto (3B parámetros, 7,2 GB en bf16) de ajuste fino completo con LlamaFactory, adecuado para demostrar el flujo completo de SFT con datos mixtos en un solo GPU de gama alta consumer o profesional.
- Análisis de robustez y alucinación en agentes: permite estudiar cómo un modelo pequeño se desvía del plan correcto en tareas de múltiples pasos y qué tipos de error comete (acciones inválidas, objetos inexistentes, bucles).
- Reproducción de experimentos: al estar documentados hiperparámetros, dataset y paso del checkpoint, sirve para replicar resultados y analizar la curva de aprendizaje en el punto 2.500 de 5.308.

## Benchmarks y rendimiento

| Benchmark | Split | Episodios | Configuracion | Resultado |
|---|---|---|---|---|
| ALFWorld | seen | 128 (semillas 1000+) | 50 pasos, temperatura 0,4 | 77,3 % de éxito |
| ALFWorld | unseen | No disponible | No disponible | No disponible |

El resultado de 77,3 % corresponde a los pesos del paso 2.500 de 5.308, es decir, a una instantánea intermedia y no al modelo final del schedule. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones directas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 9 y 12 GB para inferencia con contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090 o RTX A6000 para inferencia en bf16.
- GPU consumer: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bf16; en RTX 4060 Ti 16 GB o RTX 4070 Ti SUPER 16 GB también es viable con contexto limitado; en GPUs de 8 GB requiere cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate. Al ser un Llama 3.2 estándar, la compatibilidad con estas herramientas es directa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | ALFWorld (seen) | Licencia |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim (este) | 3,6B | 4.096 (entrenamiento) | SFT con experto + reflexión | 77,3 % | llama3.2 |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K (nativo) | SFT + RLHF de propósito general | No disponible | llama3.2 |
| Modelos de agente ALFWorld de referencia (p. ej., variantes ReAct/Reflexion con LLM mayores) | Variable (7B-70B) | Variable | Prompting o SFT | No disponible en esta ficha | Variable |

No se dispone en la información proporcionada de resultados comparables de otros modelos de la misma categoría evaluados con el mismo protocolo (128 episodios, semillas 1000+, 50 pasos, temperatura 0,4), por lo que la comparación cuantitativa directa no es posible.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para ALFWorld y su rendimiento fuera de ese dominio (conversación general, código, matemáticas) puede degradarse respecto al Llama-3.2-3B-Instruct original.
- Checkpoint intermedio: los pesos publicados corresponden al paso 2.500 de 5.308, no al modelo final; el rendimiento podría diferir del de un entrenamiento completado.
- Idioma: el entrenamiento se realizó sobre datos en inglés de ALFWorld; no hay evidencia de capacidades multilingües preservadas.
- Riesgo de alucinación de acciones y objetos: en entornos de agente, el modelo puede emitir comandos inválidos o referirse a objetos inexistentes, algo inherente a los modelos de 3B parámetros.
- Sesgos: no documentados en la model card; al heredar el base Llama 3.2, arrastra los sesgos de su corpus de preentrenamiento.
- Licencia: Llama 3.2 Community License, que impone restricciones de uso comercial, obligaciones de atribución ("Built with Llama") y límites para usuarios con más de 700 millones de usuarios mensuales.
- Datos sintéticos: parte del entrenamiento proviene de reflexiones generadas por un modelo Qwen y filtradas por el propio modelo base, lo que puede introducir sesgos o errores sistemáticos en las trayectorias aprendidas.
- Trazabilidad limitada: la model card no documenta el formato exacto de prompt, las plantillas de chat utilizadas ni los detalles del filtrado, lo que dificulta la reproducción exacta.
- Uso en producción: no se han publicado evaluaciones de robustez, seguridad ni latencia; no se recomienda su despliegue en producción sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.2500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experto citado: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- ALFWorld (benchmark): https://alfworld.github.io/
- verl-agent (protocolo de validación citado): https://github.com/volcengine/verl
