# patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.2000.5334

## Resumen

alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.2000.5334 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus para actuar como agente en el entorno ALFWorld, un benchmark de tareas de manipulacion de objetos en texto basado en juegos tipo TextWorld. El modelo no es un asistente generalista: es un artefacto de investigacion que implementa la metodologia "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) combinando filas de experto (gold walkthroughs) con filas de autorreflexion generadas por el propio modelo.

El checkpoint publicado corresponde a la actualizacion 2.000 de un schedule de 5.334 (0,75 epocas sobre 42.666 filas de entrenamiento), es decir, un estado intermedio del entrenamiento, no el modelo final. El autor reporta una tasa de exito del 79,7% sobre 128 episodios del split valid_seen de ALFWorld, aunque sin conjunto de validacion independiente, por lo que la cifra es optimista.

Su relevancia es acotada: sirve como referencia reproducible para estudiar el efecto del entrenamiento con experiencia temprana en agentes de texto de 3B parametros, y como punto de partida para quien quiera replicar o extender el recipe. No esta pensado para uso en produccion ni para tareas fuera de ALFWorld.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 (~3,6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento); el contexto nativo de Llama 3.2 3B Instruct es 128K, no verificado en este checkpoint |
| Tipos de cuantizacion | no disponible (solo safetensors en bf16 en el repo) |
| Idiomas soportados | no disponibles (heredados del modelo base, sin evaluacion especifica) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (repo de 7,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion causal estandar, y se somete a un ajuste fino supervisado de todos los parametros (full fine-tune) con LlamaFactory en bf16 y gradient checkpointing. El entrenamiento se ejecuto sobre 4 x A100 40GB con DeepSpeed ZeRO-2 en paralelo de datos, optimizador paged AdamW 8-bit, learning rate 1e-5, schedule coseno con 3% de warmup, semilla 0 y batch de 16 filas por actualizacion (4 por GPU). La perdida se calcula sobre cada turno del asistente en filas multiturno, de modo que cada respuesta intermedia es objetivo de entrenamiento.

Los datos provienen del dataset osunlp/early-experience, seccion alfworld: 21.335 filas de experto extraidas de los gold walkthroughs de los juegos de entrenamiento y 21.331 filas de autorreflexion generadas por el propio modelo (el brazo ILSR del nombre). El total son 42.666 filas, equivalentes a 0,75 epocas; el checkpoint publicado es el paso 2.000 de 5.334, por lo que el schedule no se completo. No se incluye el estado del optimizador. La evaluacion se hace sobre 128 episodios de valid_seen con worker seeds 1000+, maximo 50 pasos, temperatura 0,4 y top-p 1,0; al no existir un conjunto de validacion separado, la seleccion de checkpoint se hace sobre el mismo test, lo que introduce sesgo optimista.

## Capacidades

- Generacion de texto y razonamiento paso a paso dentro de entornos textuales de tipo ALFWorld (habitaciones, contenedores, objetos, acciones como go to, take, heat, cool, clean).
- Ejecucion de planes multi-paso con hasta 50 acciones por episodio, manteniendo el estado de la tarea en el contexto.
- Autorreflexion: el modelo fue entrenado con filas que contienen reflexiones propias, por lo que puede producir justificaciones intermedias antes de actuar.
- Seguimiento de instrucciones en formato de agente (observacion -> accion), heredado del ajuste de Llama 3.2 Instruct.
- Capacidades generales del modelo base (codigo, matematicas, multilingue) presumiblemente degradadas por el ajuste especializado; no hay evaluacion que lo cuantifique.
- Soporte de tool calling y function calling: no verificado en este checkpoint; el entrenamiento no incluye datos de ese tipo.
- Vision y audio: no soportados (el modelo base es solo texto).

## Casos de uso

- Investigacion sobre aprendizaje de agentes: reproducir el recipe de Early Experience y comparar el efecto de mezclar filas de experto y de autorreflexion en la tasa de exito sobre ALFWorld.
- Baseline para experimentos de ablacion: usar este checkpoint de 3B como referencia frente a variantes con mas actualizaciones, otros ratios de datos o modelos base distintos.
- Evaluacion de agentes en entornos textuales: integrarlo en harnesses como verl-agent para medir generalizacion en valid_seen y valid_unseen.
- Estudio de la degradacion por especializacion: comparar sus respuestas en tareas generales frente al Llama 3.2 3B Instruct original para medir cuanto se pierde tras el ajuste.
- Generacion de trayectorias sinteticas: emplearlo para producir rollouts de agente que sirvan como datos de entrenamiento para modelos mayores (destilacion).
- Docencia y demos de agentes LLM: su tamano de 3,6B permite ejecutarlo en una sola GPU consumer para mostrar como un modelo pequeno resuelve tareas de planificacion acotadas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ALFWorld valid_seen | Tasa de exito | 79,7% | 128 episodios, max 50 pasos, temperatura 0,4, top-p 1,0; sin validacion independiente |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible. La unica cifra reportada es la tasa de exito en ALFWorld, y el propio autor advierte que es optimista porque el checkpoint se selecciono sobre el mismo conjunto de test.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 7,2 GB de pesos mas overhead de activaciones y cache KV; en la practica unos 9-10 GB con contexto de 4K.
- VRAM en cuantizacion de 8 bits: ~4 GB; en 4 bits (GGUF Q4_K_M): ~2,5 GB, aunque el repo solo distribuye safetensors y habria que convertir los pesos.
- GPU recomendadas: A100 40GB u H100 para reproducir el entrenamiento (4 x A100 40GB); para inferencia basta una RTX 3090, RTX 4090, L4 o similar con 12 GB o mas en bf16.
- Cabe en GPU consumer: si, en RTX 3060 12GB, RTX 4070, RTX 4090 y equivalentes, especialmente tras cuantizar.
- Opciones de despliegue: vLLM y TGI para serving en bf16; llama.cpp u Ollama tras convertir a GGUF; transformers con accelerate para scripts de evaluacion.
- Latencia y throughput: no disponibles; al ser un modelo denso de 3,6B, se espera un throughput alto en A100/H100, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.2000.5334 | 3,6B | 4.096 (entrenamiento) | Agente ALFWorld | llama3.2 | Hugging Face, 34 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Asistente general | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de agente ALFWorld de referencia (p. ej. los del paper Early Experience) | variable | no disponible | Agente ALFWorld | no disponible | no disponible en la informacion proporcionada |

La comparacion cuantitativa con otros agentes ALFWorld no esta disponible: el autor no incluye en la model card los resultados de las lineas base del paper ni de otros checkpoints de la misma serie. Frente a Llama-3.2-3B-Instruct, la diferencia principal es la especializacion en un unico entorno y la perdida esperada de capacidades generales.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 2.000 de 5.334; el schedule no se completo y el autor no garantiza que sea el mejor estado de la serie.
- Evaluacion sesgada: no hay conjunto de validacion separado, por lo que el 79,7% de tasa de exito es una estimacion optimista.
- Dominio muy restringido: solo se entreno con juegos de ALFWorld; fuera de ese entorno el comportamiento no esta caracterizado y probablemente sea deficiente.
- Riesgo de alucinacion de acciones: puede emitir comandos no validos o inventar objetos y ubicaciones, algo esperable en modelos de 3B entrenados con SFT.
- Idiomas: no hay evaluacion multilingue; el entrenamiento esta en ingles (ALFWorld es un benchmark en ingles).
- Licencia: Llama 3.2 Community License, con restricciones para uso comercial y obligaciones de atribucion; conviene revisar los terminos antes de cualquier despliegue.
- Sin estado del optimizador: no se puede reanudar el entrenamiento desde este checkpoint tal cual.
- Sin cuantizaciones publicadas: no hay GGUF ni AWQ en el repo; habria que generarlas.
- Uso en produccion no recomendado: es un artefacto de investigacion con 34 descargas y sin mantenimiento declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.2000.5334
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper de referencia (Early Experience, Zhang et al.): https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Framework de ajuste fino: https://github.com/hiyouga/LLaMA-Factory
- Harness de evaluacion citado (verl-agent): no disponible como enlace directo en la informacion proporcionada
