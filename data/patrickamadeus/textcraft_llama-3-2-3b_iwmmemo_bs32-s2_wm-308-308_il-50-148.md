# patrickamadeus/textcraft_Llama-3.2-3B_IWMmemo_bs32-s2_WM.308.308_IL.50.148

## Resumen

El modelo `textcraft_Llama-3.2-3B_IWMmemo_bs32-s2_WM.308.308_IL.50.148` es un ajuste fino completo (full fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus en Hugging Face. El nombre codifica una receta de entrenamiento en dos etapas sobre la tarea TextCraft: primero un "world model" (etapa WM) que aprende transiciones (estado, accion) hacia la siguiente observacion, y despues un ajuste de imitacion (etapa IL) sobre trayectorias expertas. Los pesos publicados son una instantanea intermedia: la etapa WM esta completada (308 de 308 pasos) y la etapa IL esta a mitad de schedule (paso 50 de 148).

El modelo tiene 3.606.752.256 parametros reales (segun safetensors) y hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con una longitud de contexto de entrenamiento de 4.096 tokens. Su relevancia es acotada: se trata de un artefacto de investigacion sobre planificacion y modelado de mundo en entornos textuales, no de un modelo generalista. El autor reporta una tasa de exito del 44,1 sobre los 170 objetivos de TextCraft sin trayectoria publicada, evaluado con 20 rondas y temperatura 0,4.

Al ser una instantanea de un schedule inacabado, no debe tratarse como un modelo final ni como sustituto del Llama 3.2 3B Instruct original. Su interes principal es metodologico: documenta una receta concreta de world model mas imitation learning aplicada a un benchmark de agentes, con trazabilidad completa de pasos, batch y epochs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (max length de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: un transformer decoder-only con atencion causal estandar, sobre el que se aplica un full fine-tune (no LoRA ni adaptadores). El entrenamiento se realizo con LlamaFactory SFT, learning rate 1e-5, schedule coseno con 3 por ciento de warmup por etapa, precision bf16, paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0.

El entrenamiento consta de dos etapas secuenciales. La primera (WM, world model) usa 9.855 filas de tipo (estado, accion) hacia la siguiente observacion, compuestas por resultados MemoSim-IWM (MemoSim r2 con las mismas alternativas) mas transiciones expertas D-131; se ejecutan 308 pasos de 308, equivalentes a 1,00 epoch, partiendo de `meta-llama/Llama-3.2-3B-Instruct`. La segunda etapa (IL, imitation learning) usa 2.992 trayectorias expertas liberadas (una fila por paso, del fichero `osunlp/early-experience textcraft/expert_sft.jsonl`) y esta configurada para 148 pasos; la instantanea publicada corresponde al paso 50, es decir, 0,53 epochs, inicializada desde la etapa anterior. El batch efectivo es de 32 filas por paso en ambas etapas. No se incluye el estado del optimizador, solo los pesos.

## Capacidades

- Generacion de texto autoregresiva y razonamiento de un solo turno, heredadas del modelo base Llama 3.2 3B Instruct.
- Modelado de mundo textual: prediccion de la siguiente observacion a partir de un estado y una accion, capacidad entrenada explicitamente en la etapa WM.
- Planificacion secuencial en entornos textuales tipo TextCraft, con episodios de hasta 20 rondas segun la evaluacion del autor.
- Imitacion de trayectorias expertas en tareas de manipulacion de objetos descritas en lenguaje natural.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base lo soporta, pero el ajuste no lo menciona.
- Capacidades de agente multi-paso: parcialmente, orientadas al entorno TextCraft y no a agentes generales.
- Capacidades multilingues: no disponibles en la informacion proporcionada; el modelo base es multilingue, pero el ajuste no documenta idiomas.
- Modo thinking, vision o audio: no soportados.

## Casos de uso

- Investigacion en world models textuales: el modelo permite estudiar como un LLM de 3B aprende transiciones (estado, accion) hacia la siguiente observacion; util para comparar recetas de entrenamiento en entornos simulados.
- Planificacion en entornos de crafting por texto: se puede integrar como policy en un bucle de agente que recibe observaciones textuales y emite acciones, con hasta 20 rondas por episodio, replicando la evaluacion del autor sobre TextCraft.
- Generacion de trayectorias sinteticas para aumento de datos: dado que la etapa WM modela transiciones, puede usarse para proponer rollouts que luego se filtren y se incorporen a datasets de imitation learning.
- Baseline en experimentos de imitation learning: sirve como punto de comparacion para metodos de SFT sobre trayectorias expertas en benchmarks de agentes, con la ventaja de que la receta y los pasos estan documentados.
- Reproduccion de experimentos: al estar publicados los pesos intermedios y la descripcion exacta del schedule, es util para validar pipelines de LlamaFactory con paged AdamW 8-bit y bf16 en GPUs de gama media.
- Estudio de snapshots intermedios: permite analizar como evoluciona la tasa de exito entre el paso 50 y el 148 de la etapa IL, util para decidir criterios de early stopping en tareas de agente.
- Prototipado de agentes en dominios acotados: para demos de interaccion texto-accion en entornos con vocabulario cerrado, siempre que no se requiera robustez multilingue ni contexto largo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| TextCraft | Tasa de exito | 44,1 | 170 objetivos sin trayectoria publicada, 1 episodio por objetivo, 20 rondas, temperatura 0,4, pesos en el update 50 de 148 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato reportado es la tasa de exito en TextCraft, sin comparacion con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 12 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB, aunque no se han publicado ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: A100 40 GB o H100 para entrenamiento o evaluacion con lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16, y en tarjetas de 8 GB si se cuantiza a 8 bits (previa conversion, no incluida en el repo).
- Opciones de despliegue: vLLM, TGI y llama.cpp son compatibles con la arquitectura Llama 3.2, pero el repo solo contiene safetensors; para llama.cpp u Ollama habria que convertir los pesos a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IWMmemo (este) | 3,6 B | 4.096 | llama3.2 | World model + imitation learning sobre TextCraft | Pesos safetensors, snapshot intermedio |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | llama3.2 | Instruccion generalista | Pesos oficiales, ampliamente soportado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | Apache 2.0 | Instruccion generalista multilingue | Pesos oficiales y cuantizaciones GGUF |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 | MIT | Instruccion generalista | Pesos oficiales y cuantizaciones |

La comparacion directa con los modelos anteriores no es homogenea: este ajuste esta especializado en TextCraft y no se han publicado resultados en benchmarks generalistas, por lo que no es posible afirmar equivalencia de rendimiento fuera de esa tarea. Frente a Llama 3.2 3B Instruct, pierde el contexto de 128.000 tokens (aqui limitado a 4.096 en entrenamiento) y no documenta capacidades multilingues.

## Limitaciones y advertencias

- Instantanea intermedia: la etapa IL esta en el paso 50 de 148 (0,53 epochs); el modelo no ha completado su schedule y su rendimiento no representa el de un ajuste terminado.
- Especializacion estrecha: entrenado sobre TextCraft y transiciones MemoSim; fuera de ese dominio no hay evidencia de calidad y puede degradar el comportamiento generalista del modelo base.
- Contexto reducido: max length de 4.096 tokens en entrenamiento, muy por debajo de los 128.000 del Llama 3.2 3B Instruct original.
- Idiomas no documentados: no se especifica que idiomas cubre el ajuste; el uso en castellano no esta validado.
- Riesgo de alucinacion: como todo LLM generativo, puede inventar observaciones o acciones invalidas en el entorno; en tareas de agente esto se traduce en rollouts fallidos.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al derivar de Llama 3.2, hereda los sesgos del modelo base y los del dataset de trayectorias expertas.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"); es necesario revisar los terminos de la licencia Llama 3.2 antes de cualquier despliegue en produccion.
- Sin cuantizaciones oficiales: el repo solo incluye safetensors; no hay GGUF ni versiones cuantizadas verificadas por el autor.
- Sin estado del optimizador: no es posible reanudar el entrenamiento desde esta instantanea tal cual.
- Cero adopcion verificable: 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWMmemo_bs32-s2_WM.308.308_IL.50.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas citado: https://huggingface.co/datasets/osunlp/early-experience (referencia `textcraft/expert_sft.jsonl`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- TextCraft (benchmark de referencia): https://github.com/McGill-NLP/textcraft
