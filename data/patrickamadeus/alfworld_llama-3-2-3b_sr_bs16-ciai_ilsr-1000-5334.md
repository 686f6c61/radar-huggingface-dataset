# patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.1000.5334

## Resumen

Este modelo es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` orientado a actuar como agente en el entorno ALFWorld, un banco de pruebas de tareas de manipulacion de texto en el que el agente debe ejecutar comandos en un mundo de habitaciones con objetos. Lo desarrolla el usuario de Hugging Face patrickamadeus y se enmarca en la metodologia "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina filas de experiencia experta con filas de autorreflexion generadas por el propio modelo.

El checkpoint publicado corresponde a la actualizacion 1.000 de un plan de 5.334 actualizaciones, es decir, aproximadamente 0,38 epocas sobre 42.666 filas de entrenamiento. Se distribuyen solo los pesos, sin estado del optimizador, en formato safetensors y con 3.606.752.256 parametros reales. El autor reporta una tasa de exito del 75,0 % sobre 128 episodios del split `valid_seen` de ALFWorld.

Su relevancia es acotada: no es un modelo de proposito general, sino un artefacto de investigacion para estudiar como la autorreflexion y la experiencia temprana afectan al rendimiento de agentes pequenos en tareas de planificacion y ejecucion de acciones. La licencia Llama 3.2 y la ausencia de pipeline declarado limitan su uso directo fuera de experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento); contexto nativo de Llama 3.2 3B no especificado en la informacion disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser pesos safetensors en bf16, admite cuantizacion posterior con herramientas estandar (no verificada por el autor) |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Framework de entrenamiento | LlamaFactory (SFT, parametros completos, bf16, gradient checkpointing) |
| Hardware de entrenamiento | 4 x A100 40 GB, DeepSpeed ZeRO-2 |
| Optimizador | paged AdamW 8-bit, lr 1e-05, cosine, warmup 3 %, seed 0 |
| Batch | 16 filas por actualizacion (4 por GPU) |
| Checkpoint | actualizacion 1.000 de 5.334 (0,38 epocas) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: un transformer decoder-only con atencion causal estandar. El cambio respecto al base es un ajuste fino supervisado completo (todos los parametros, no LoRA) realizado con LlamaFactory en bf16 y gradient checkpointing, distribuido en 4 A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos.

Los datos proceden del release `osunlp/early-experience`, carpeta `alfworld/`: 21.335 filas expertas derivadas de los walkthroughs dorados incluidos en los juegos de ALFWorld y 21.331 filas de autorreflexion generadas por el propio modelo. La perdida se calcula sobre cada turno del asistente, de modo que en filas multiturno cada respuesta es un objetivo de entrenamiento. El checkpoint publicado se detiene en la actualizacion 1.000 de 5.334, con lo que no completa el plan de entrenamiento; el autor indica que no hay conjunto de validacion separado y que los checkpoints se comparan sobre el mismo conjunto de test, por lo que la mejor puntuacion es optimista.

## Capacidades

- Generacion de texto y razonamiento de proposito general heredados de Llama 3.2 3B Instruct.
- Ejecucion de acciones en el entorno ALFWorld: navegacion entre habitaciones, localizacion y manipulacion de objetos mediante comandos textuales.
- Planificacion multi-paso con un limite de 50 pasos por episodio en la evaluacion.
- Autorreflexion: el entrenamiento incluye filas en las que el modelo razona sobre sus propios fallos, aunque la model card no detalla el formato exacto de esas etiquetas.
- Soporte de tool calling: no documentado en la informacion disponible.
- Capacidades multimodales o de audio: no disponibles.
- Capacidades multilingues: no declaradas; dependen del modelo base.

## Casos de uso

- Investigacion en agentes basados en LLM: sirve como punto de comparacion controlado para medir el efecto de mezclar experiencia experta con autorreflexion en el rendimiento de un agente de 3B parametros sobre ALFWorld.
- Reproduccion de experimentos: al estar identificado el dataset, el framework y la configuracion exacta (lr, batch, seed, hardware), permite replicar el entrenamiento y contrastar la tasa de exito reportada.
- Ablaciones sobre checkpoints intermedios: el autor publica checkpoints cada 500 actualizaciones, utiles para estudiar la curva de aprendizaje en tareas de planificacion.
- Destilacion de politicas de agente: el modelo puede emplearse como profesor para generar trayectorias en ALFWorld que alimenten el entrenamiento de agentes mas pequenos o de modelos con contextos mas largos.
- Evaluacion de robustez en entornos simulados: util para probar como un modelo de 3B se degrada con el numero de pasos y con instrucciones ambiguas en un mundo de objetos.
- Base para ajustes posteriores en dominios de manipulacion textual: al ser un fine-tune completo sobre Llama 3.2 3B Instruct, puede servir de inicializacion para tareas de agentes en otros entornos con estructura similar.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld `valid_seen` | Tasa de exito | 75,0 % | 128 episodios, maximo 50 pasos, temperatura 0,4, top-p 1,0, checkpoint 1.000 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras pruebas de proposito general. El autor advierte que la comparacion entre checkpoints se hizo sobre el mismo conjunto de test, sin validacion separada, por lo que el 75,0 % debe considerarse una cota optimista.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para inferencia con contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2 GB de pesos, con margen para contexto.
- GPU recomendadas: A100 40 GB u H100 para entrenamiento o inferencia de referencia; RTX 4090, RTX 3090 o RTX 4080 suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 6 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors; el autor no documenta ninguna integracion concreta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_SR) | 3,6 B | 4.096 en entrenamiento | 75,0 % en `valid_seen` (optimista) | llama3.2 | Hugging Face, 32 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K | no disponible en la informacion | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente ALFWorld de referencia (p. ej. los del paper Early Experience) | variable | variable | no disponible en la informacion | variable | variable |

La comparativa con alternativas especificas de agente en ALFWorld no puede completarse con los datos proporcionados; el unico punto de referencia solido es el modelo base sin ajuste, cuyo rendimiento en ALFWorld no se reporta en esta ficha.

## Limitaciones y advertencias

- Checkpoint incompleto: solo cubre 1.000 de 5.334 actualizaciones (0,38 epocas); el rendimiento puede no representar el del entrenamiento completo.
- Sin conjunto de validacion separado: la tasa de exito del 75,0 % se midio sobre el mismo conjunto usado para seleccionar checkpoint, por lo que esta sesgada al alza.
- Especializacion estrecha: el ajuste esta hecho exclusivamente sobre ALFWorld; el rendimiento en tareas generales de texto puede haberse degradado respecto al base.
- Sin datos de sesgo ni de alucinacion: la model card no documenta evaluaciones de sesgo, toxicidad ni tasas de alucinacion.
- Idiomas no declarados: no hay garantia de comportamiento multilingue mas alla del heredado del base.
- Licencia Llama 3.2: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos antes de cualquier despliegue en produccion.
- Sin estado del optimizador: no es posible reanudar el entrenamiento desde este checkpoint tal cual.
- Repositorio de bajo uso: 32 descargas y 0 likes, sin validacion independiente por parte de la comunidad.
- Formato de las filas de autorreflexion no especificado: dificulta la auditoria del proceso de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.1000.5334
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper de metodologia: Zhang et al., "Agent Learning via Early Experience", arXiv 2510.08558 (https://arxiv.org/abs/2510.08558)
- Framework de entrenamiento: https://github.com/hiyouga/LLaMA-Factory
