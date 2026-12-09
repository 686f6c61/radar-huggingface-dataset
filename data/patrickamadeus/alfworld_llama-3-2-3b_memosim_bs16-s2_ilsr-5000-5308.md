# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.5000.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.5000.5308 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la resolución de tareas de ALFWorld, un entorno de referencia (benchmark) de tareas domésticas construido sobre TextWorld en el que un agente debe completar objetivos de manipulación de objetos mediante comandos en lenguaje natural. No se trata, por tanto, de un modelo de propósito general, sino de un checkpoint experimental orientado a investigación en agentes basados en lenguaje.

El nombre del repositorio codifica la receta de entrenamiento: benchmark `alfworld`, modelo base `Llama-3.2-3B`, método `MemoSim`, batch efectivo de 16 filas por paso (`bs16-s2`) y una etapa de entrenamiento `ILSR.5000.5308`, que indica que los pesos publicados son una instantánea en el paso 5.000 de una planificación de 5.308 pasos. La relevancia del modelo es acotada: sirve como referencia reproducible para estudiar el ajuste fino supervisado (SFT) con datos de expertos y de reflexión en tareas de agente, no como un modelo listo para producción.

Arquitectónicamente hereda íntegramente la estructura del Llama-3.2-3B-Instruct original (transformer decoder-only denso), sin modificaciones de arquitectura; el interés está en el proceso de entrenamiento y en los datos, no en el diseño del modelo. El repositorio ocupa 7,2 GB y acumula 37 descargas en el momento de la consulta, lo que refleja su carácter de artefacto de investigación más que de modelo ampliamente adoptado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2), sin modificaciones estructurales |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento (heredada del base; no se especifica contexto nativo ampliado) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible (el modelo base soporta varios idiomas, pero no se documenta para este ajuste) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso con atención causal estándar. No se introduce ninguna innovación arquitectónica: la atención, el tokenizador y la inicialización de pesos provienen del modelo base. El entrenamiento se realizó con LlamaFactory en modo SFT, con learning rate 1e-5, planificador coseno con un 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

La etapa documentada (`ILSR.5000.5308`) combina 21.335 filas de experto liberadas por osunlp (`early-experience`, fichero `alfworld/expert_sft.jsonl`) con 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y de sus resultados simulados con MemoSim (r2), filtradas posteriormente con el modelo base. En total, 42.461 filas barajadas conjuntamente, lo que equivale a 1,88 épocas sobre ese conjunto. El checkpoint publicado corresponde al paso 5.000 de una planificación de 5.308 pasos, es decir, una instantánea tomada a mitad de planificación (no el modelo final de la etapa). Un paso equivale a una actualización del optimizador sobre 16 filas.

## Capacidades

- Generación de texto y razonamiento paso a paso en el dominio de tareas domésticas de ALFWorld.
- Ejecución de comandos de agente en formato de acciones textuales (moverse, coger, examinar, abrir, calentar, limpiar objetos), orientada a entornos TextWorld.
- Razonamiento multi-paso dentro de un episodio: el modelo fue entrenado con filas de reflexión que describen alternativas y sus resultados simulados.
- Aprendizaje por imitación de trayectorias de experto (expert SFT) combinado con datos de reflexión autogenerados.
- Capacidades generales heredadas del Llama-3.2-3B-Instruct (generación, instrucciones), aunque degradadas o desplazadas por la especialización.
- Soporte de tool calling: no documentado para este ajuste.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento extendido (thinking): no documentado.

## Casos de uso

- Investigación en agentes de lenguaje: sirve como punto de comparación reproducible para medir el efecto del SFT con datos de experto y de reflexión en ALFWorld, dado que el nombre del checkpoint y la composición del dataset están documentados.
- Reproducción de experimentos de MemoSim: el modelo permite validar la receta descrita (42.461 filas, 1,88 épocas, lr 1e-5) y contrastar el resultado de 82,8 % de éxito reportado.
- Evaluación de estrategias de datos sintéticos: las 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 y filtradas con el modelo base permiten estudiar el impacto de la destilación de reflexiones en tareas de agente.
- Baseline para ajustes finos posteriores: al ser un checkpoint intermedio (paso 5.000 de 5.308), puede usarse como inicialización para continuar el entrenamiento o para RL posterior sobre ALFWorld.
- Estudio de currículos de entrenamiento: la separación entre filas de experto y de reflexión facilita analizar qué tipo de dato aporta más señal en tareas de manipulación doméstica.
- Docencia y divulgación: ejemplo compacto (3,6 B parámetros) de pipeline completo de SFT para agentes, ejecutable en hardware de gama alta de consumo con cuantización.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld, split seen | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos en la actualización 5.000 de 5.308 | 82,8 % de éxito |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de propósito general para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y caché KV; con contexto de 4.096 tokens conviene reservar 10-12 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, en torno a 2 GB de pesos.
- GPU recomendadas: A100 40 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y en tarjetas con 12 GB o más usando cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM y TGI para serving con throughput alto; llama.cpp y Ollama para cuantización GGUF en local; transformers para evaluación episódica.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim (este) | 3,6 B | 4.096 (entrenamiento) | Agente ALFWorld | llama3.2 | Hugging Face, 37 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (nativo) | Propósito general | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen3.8-27B-FP8 (generador de datos de reflexión) | 27 B (aprox.) | no disponible | Generación y reflexión | no disponible | Referenciado en la model card, no como comparativa directa |
| Tulu-3 / OLMo-2 instruct (alternativas abiertas de tamaño similar) | 3-7 B | variable | Propósito general | variable | Hugging Face |

La comparación directa con otros ajustes de ALFWorld no está disponible en la informacion proporcionada; los datos de éxito de 82,8 % no pueden contrastarse con cifras de terceros sin la referencia original.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera de ALFWorld y de tareas de agente textual no está evaluado y probablemente sea inferior al del Llama-3.2-3B-Instruct original.
- Checkpoint intermedio: los pesos corresponden al paso 5.000 de 5.308, por lo que no representan el final de la planificación de entrenamiento.
- Riesgo de alucinación en la generación de acciones: en entornos de agente, una acción inválida puede hacer fallar el episodio; no se documentan mecanismos de validación.
- Sesgos: no documentados por el autor; al derivar de Llama 3.2, hereda los sesgos del modelo base, agravados por el dominio estrecho de los datos de entrenamiento.
- Idiomas: no se documenta el comportamiento multilingüe de este ajuste; los datos de entrenamiento son presumiblemente en inglés.
- Licencia llama3.2: el uso comercial está sujeto a la Llama 3.2 Community License, con restricciones y obligaciones de atribución; conviene revisar los términos antes de cualquier despliegue.
- Datos sintéticos: parte del entrenamiento usa reflexiones generadas por otro modelo (Qwen3.8-27B-FP8) y filtradas con el propio modelo base, lo que puede introducir sesgos de destilación y errores propagados.
- Reproducibilidad: la model card no incluye el código de entrenamiento ni los scripts de evaluación, solo la descripción de la receta.
- Sin datos de benchmarks generales: no hay evidencia publicada de MMLU, HumanEval u otras métricas que permitan situar el modelo frente a alternativas de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.5000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experto referenciado: osunlp/early-experience (`alfworld/expert_sft.jsonl`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ALFWorld (benchmark): no se proporciona enlace en la informacion disponible
- Paper o blog de MemoSim: no disponible en la informacion proporcionada
