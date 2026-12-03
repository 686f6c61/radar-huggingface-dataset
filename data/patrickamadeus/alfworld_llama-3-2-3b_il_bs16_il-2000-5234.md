# patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.2000.5234

## Resumen

El modelo `alfworld_Llama-3.2-3B_IL_bs16_IL.2000.5234` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` orientado a la resolucion de tareas de agente en el entorno ALFWorld, un benchmark de manipulacion de objetos en texto estructurado. Lo publica el usuario de Hugging Face patrickamadeus y sigue el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), usando el dataset `osunlp/early-experience` en su variante `alfworld/`. No es un modelo de proposito general: es un checkpoint intermedio de un experimento de investigacion sobre aprendizaje por imitacion en agentes.

El checkpoint corresponde a la actualizacion 2.000 de un plan de 5.234 actualizaciones (1,50 epocas sobre 21.335 filas expertas). Se distribuyen unicamente los pesos, sin estado del optimizador. El autor reporta una tasa de exito del 83,6% sobre 128 episodios del split `valid_seen` de ALFWorld, evaluado con un maximo de 50 pasos, temperatura 0,4 y top-p 1,0.

Por su naturaleza, el modelo es relevante para quien investigue agentes basados en LLM en entornos de texto, no para despliegues de produccion general. El tamano (3.606.752.256 parametros) y la licencia Llama 3.2 lo hacen manejable en hardware de consumo, pero su utilidad queda acotada al dominio ALFWorld y a tareas de navegacion y manipulacion de objetos descritas en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, ajuste fino completo) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors bf16 es compatible con cuantizacion estandar (GGUF, GPTQ, AWQ) mediante herramientas externas |
| Idiomas soportados | no disponibles (el modelo base Llama 3.2 soporta oficialmente 8 idiomas, pero la model card no lo declara para este ajuste) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con 3.606.752.256 parametros. El ajuste es completo (todos los parametros), en bf16 con gradient checkpointing, usando LlamaFactory para supervised fine-tuning y DeepSpeed ZeRO-2 sobre 4 GPU A100 de 40 GB (data parallel). El optimizador es paged AdamW de 8 bits con learning rate 1e-05, schedule coseno con 3% de warmup y semilla 0. El batch es de 16 filas por actualizacion (4 por GPU) y la longitud maxima de 4.096 tokens.

Los datos de entrenamiento son las 21.335 filas expertas liberadas del dataset `osunlp/early-experience` en la variante `alfworld/`, generadas a partir de los walkthroughs dorados incluidos en los juegos de entrenamiento de ALFWorld. La perdida se calcula sobre cada turno del asistente en filas multiturno, es decir, cada respuesta es objetivo. El checkpoint publicado corresponde a la actualizacion 2.000 de 5.234 (1,50 epocas). No hay innovacion arquitectonica propia: es un fine-tuning de imitacion sobre un modelo Llama 3.2 estandar, sin decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto y razonamiento de proposito general heredados del modelo base Llama 3.2 3B Instruct.
- Ejecucion de tareas de agente en ALFWorld: navegacion entre habitaciones, localizacion de objetos, manipulacion (tomar, calentar, enfriar, limpiar, examinar) y cumplimiento de instrucciones en lenguaje natural.
- Razonamiento multi-paso dentro de episodios de hasta 50 pasos, con observaciones y acciones en formato textual.
- Formato de accion propio de ALFWorld (comandos como `go to`, `take`, `heat`, `put`), aprendido por imitacion de los walkthroughs expertos.
- Soporte de tool calling / function calling: no documentado en la model card; no se debe asumir.
- Capacidades multilingues: no documentadas para este ajuste.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Investigacion en aprendizaje por imitacion para agentes: el checkpoint sirve como referencia intermedia (actualizacion 2.000 de 5.234) para comparar curvas de aprendizaje frente a otros brazos del mismo experimento, ya que el autor prueba cada checkpoint de 500 en 500 actualizaciones sobre el mismo conjunto de test.
- Evaluacion de agentes en entornos textuales: util para reproducir el protocolo de evaluacion del autor (128 episodios de `valid_seen`, 50 pasos maximos, temperatura 0,4) y contrastar tasas de exito con otros metodos.
- Generacion de trayectorias sinteticas para ALFWorld: el modelo puede producir secuencias de acciones que sirvan como datos de arranque en caliente para entrenar agentes mas pequenos o para aumentar el dataset.
- Estudio de sobreajuste en fine-tuning de agentes: al no existir un conjunto de validacion separado, el modelo es un caso practico para analizar como la seleccion de checkpoint sobre el mismo test infla las metricas reportadas.
- Baseline en experimentos de RL sobre agentes: el checkpoint de imitacion puede inicializar politicas que luego se refinan con refuerzo, comparando el punto de partida de 83,6% de exito.
- Demostraciones educativas de agentes LLM: por su tamano (3,6B) y licencia Llama 3.2, se puede ejecutar en una unica GPU para mostrar como un modelo pequeno resuelve tareas de manipulacion en texto.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld `valid_seen` | Tasa de exito | 83,6% | 128 episodios, maximo 50 pasos, temperatura 0,4, top-p 1,0, checkpoint 2.000/5.234 |

No se han publicado otros resultados de benchmarks en la informacion disponible. El propio autor advierte que, al no existir un conjunto de validacion separado, la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para secuencias cortas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4 GB; en 4 bits, en torno a 2,5 GB (estimaciones a partir del tamano de pesos, no publicadas por el autor).
- GPU recomendadas: A100 40GB o H100 para entrenamiento (el autor uso 4 x A100 40GB con ZeRO-2); para inferencia basta una RTX 3090, RTX 4090 o similar con 12 GB o mas en bf16.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 en bf16; en 4 bits cabe en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers estandar, previa conversion a GGUF o carga directa de safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IL_bs16_IL.2000.5234 | 3,6B | 4.096 | Agente ALFWorld (imitacion) | llama3.2 | Hugging Face, 41 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K en el modelo base | Proposito general | llama3.2 | Hugging Face, ampliamente disponible |
| Otros brazos del experimento early-experience | no disponible | no disponible | Agente ALFWorld | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento de los modelos comparables en ALFWorld dentro de la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El checkpoint es intermedio (2.000 de 5.234 actualizaciones); no es el modelo final del plan de entrenamiento.
- La tasa de exito del 83,6% es optimista: no hay conjunto de validacion separado y los checkpoints se comparan sobre el mismo test.
- El modelo esta especializado en ALFWorld; su rendimiento en tareas generales puede degradarse respecto al modelo base por el fine-tuning de imitacion.
- Sesgos conocidos: no documentados en la model card; hereda los del modelo base Llama 3.2 y los del dataset de walkthroughs expertos.
- Riesgo de alucinacion: alto en acciones fuera de la gramatica de ALFWorld; el modelo puede emitir comandos invalidos o bucles de accion.
- Limitaciones de idioma: no se declaran idiomas soportados para este ajuste; el entrenamiento se realizo sobre instrucciones en ingles de ALFWorld.
- Restricciones de licencia: licencia Llama 3.2, que impone condiciones de uso comercial y requiere aceptar los terminos de Meta; no es una licencia de codigo abierto permisiva.
- Para produccion: no se recomienda su uso fuera de investigacion en agentes; no hay garantias de soporte, versionado ni mantenimiento.
- El nombre del modelo codifica el protocolo experimental; confundir el checkpoint con un modelo final es un error frecuente.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.2000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo: Zhang et al., "Agent Learning via Early Experience", arXiv 2510.08558 (https://arxiv.org/abs/2510.08558)
- Dataset: https://huggingface.co/datasets/osunlp/early-experience
- Repositorio de evaluacion mencionado: verl-agent (no se proporciona URL en la model card)
