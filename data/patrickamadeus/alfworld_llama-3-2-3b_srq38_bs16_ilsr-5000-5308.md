# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.5000.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.5000.5308` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` orientado a actuar como agente en entornos ALFWorld, un benchmark de tareas de manipulacion de objetos en texto con instrucciones en lenguaje natural. Lo publica el usuario `patrickamadeus` en Hugging Face y sigue el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina datos de trayectorias expertas con reflexiones generadas a partir de los resultados reales de acciones alternativas del propio modelo base.

La propuesta es relevante porque demuestra que un modelo de solo 3.600 millones de parametros, ajustado con supervision sobre 42.457 filas, puede alcanzar una tasa de exito del 78,9% en el split `valid_seen` de ALFWorld. El entrenamiento mezcla 21.335 filas expertas con 21.122 filas de reflexion escritas por Qwen3.8-27B y filtradas con el modelo base, una estrategia de destilacion de experiencias que busca ensenar al agente a recuperarse de acciones erroneas sin necesidad de RL online.

El checkpoint publicado corresponde a la actualizacion 5.000 de un calendario de 5.308, es decir, 1,88 epocas sobre el conjunto de entrenamiento. Se distribuyen unicamente los pesos, sin estado del optimizador, en formato safetensors y bajo la licencia Llama 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento; el modelo base soporta hasta 131.072 tokens (no verificado en este checkpoint) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en bf16 es convertible a GGUF/AWQ/GPTQ con herramientas estandar |
| Idiomas soportados | no disponibles de forma explicita; hereda el perfil multilingue de Llama 3.2, aunque el ajuste es en ingles (ALFWorld) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (bf16), 7,2 GB de repositorio |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, sin mezcla de expertos. El ajuste es completo (todos los parametros), en bf16, con gradient checkpointing y DeepSpeed ZeRO-2 sobre 4 GPU A100 de 40 GB. Se usa el optimizador paged AdamW de 8 bits, learning rate 1e-05, calendario coseno con 3% de warmup, semilla 0 y un tamano de lote de 16 filas por actualizacion (4 por GPU). La perdida se calcula en cada turno del asistente, de modo que en filas multiturno cada respuesta es un objetivo de supervision. La longitud maxima de secuencia es de 4.096 tokens.

El conjunto de entrenamiento procede de los juegos de entrenamiento publicados de ALFWorld (osunlp/early-experience, carpeta `alfworld/`): 21.335 filas expertas derivadas de los walkthroughs dorados incluidos en los juegos y 21.122 filas de reflexion. Estas ultimas se generaron ejecutando en el entorno acciones alternativas propuestas por el modelo base para cada estado experto; Qwen3.8-27B, con el modo de razonamiento desactivado, redacto tres reflexiones por estado con el prompt del articulo (seccion 4.3), y se conservo la primera que cumplia tres criterios: estar completa, evitar las palabras prohibidas del release y llevar al modelo base a la accion experta. Los estados sin ninguna reflexion valida se descartaron. El resultado son 42.457 filas totales, equivalentes a 1,88 epocas en el checkpoint publicado. No hay conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Capacidades

- Generacion de texto y razonamiento de tipo instruccion, heredados de Llama 3.2 3B Instruct.
- Ejecucion de tareas de agente en entornos textuales de tipo ALFWorld: navegar entre habitaciones, localizar y manipular objetos, encender/apagar aparatos y completar instrucciones compuestas.
- Planificacion multi-paso con hasta 50 pasos por episodio en la evaluacion.
- Recuperacion ante acciones erroneas gracias a las filas de reflexion incluidas en el entrenamiento.
- Seguimiento de instrucciones en ingles y formato de conversacion multiturno.
- No se documenta soporte explicito de tool calling, function calling, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion en agentes de lenguaje: banco de pruebas reproducible para comparar metodos de aprendizaje por experiencia temprana frente a RL o imitacion pura, usando el split `valid_seen` de ALFWorld con las mismas semillas y configuracion.
- Destilacion de experiencias: el pipeline de generacion de reflexiones (modelo base propone acciones, se ejecutan, un modelo mayor escribe la reflexion y el modelo base la filtra) se puede replicar sobre otros entornos textuales para producir datos de supervision de bajo coste.
- Agentes de manipulacion de objetos en simulacion: base para prototipos de asistentes domesticos en texto que deban interpretar ordenes como "calienta una manzana y ponla en el fregadero" y ejecutar la secuencia de acciones.
- Evaluacion de robustez en agentes pequenos: al ser un modelo de 3,6 B ejecutable en una sola GPU, permite iterar rapido sobre prompts, temperaturas y limites de pasos sin grandes presupuestos de computo.
- Generacion de trayectorias sinteticas: usar el modelo como generador de episodios para aumentar datos de entrenamiento de otros agentes o para analizar modos de fallo.
- Docencia y divulgacion: ejemplo completo y abierto de ajuste fino supervisado con DeepSpeed ZeRO-2 sobre un modelo Llama, con hiperparametros y datos documentados.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld `valid_seen` (128 episodios, max. 50 pasos, temperatura 0,4, top-p 1,0) | Tasa de exito | 78,9% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de proposito general para este checkpoint. Tampoco se ofrecen comparaciones numericas con otros agentes ALFWorld en la model card.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 10 y 16 GB para inferencia con contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB, con margen adicional para el contexto.
- GPU recomendadas: A100 40 GB u H100 para entrenamiento o lotes grandes; RTX 4090, RTX 3090, A10G o L4 para inferencia en bf16; RTX 4060 Ti 16 GB o GPUs con 8 GB en cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 sin cuantizar y en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: vLLM y TGI para servido en bf16; llama.cpp y Ollama tras conversion a GGUF; transformers con `device_map` para prototipos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.5000.5308 | 3,6 B | 4.096 en entrenamiento | Agente ALFWorld con early experience | llama3.2 | Hugging Face (29 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 131.072 | Instruccion general | llama3.2 | Hugging Face |
| Qwen3.8-27B (generador de reflexiones) | no disponible | no disponible | Modelo mayor usado como profesor | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos alternativos en ALFWorld dentro de la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- La puntuacion de 78,9% es optimista: no existe conjunto de validacion separado y los checkpoints se seleccionaron sobre el mismo test.
- El ajuste esta especializado en ALFWorld y en ingles; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Riesgo de alucinacion y de acciones invalidas en el entorno, especialmente fuera de la distribucion de los juegos de entrenamiento.
- El modelo solo se ha evaluado con temperatura 0,4 y top-p 1,0 y un maximo de 50 pasos; otros regimenes de decodificacion no estan documentados.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar sus terminos antes de desplegar.
- Se distribuyen solo los pesos, sin estado del optimizador, lo que limita reanudar el entrenamiento exactamente donde se detuvo.
- El repositorio tiene muy poca traccion (29 descargas, 0 likes) y no consta revision por terceros.
- Las reflexiones se generaron con Qwen3.8-27B y se filtraron con el propio modelo base, lo que puede introducir sesgos del profesor y del filtro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.5000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Articulo del metodo (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento (early-experience): https://huggingface.co/datasets/osunlp/early-experience
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- ALFWorld (repositorio original): https://github.com/alfworld/alfworld
- LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- DeepSpeed: https://github.com/microsoft/DeepSpeed
