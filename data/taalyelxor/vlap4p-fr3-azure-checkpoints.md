# taalyelxor/vlap4p-fr3-azure-checkpoints

## Resumen

VLAP4P FR3 Azure-checkpoints es una coleccion de puntos de control intermedios de un modelo vision-language-action (VLA) entrenado para controlar un brazo robotico Franka FR3 en tareas de manipulacion. Lo desarrolla el autor taalyelxor en el marco del proyecto Part IV #40 de la Universidad de Auckland, y deriva del modelo OpenVLA-7B (concretamente de la variante afinada con OFT sobre LIBERO spatial object goal 10, de moojink). El modelo combina un backbone de lenguaje Llama 2 de 7.000 millones de parametros con un codificador visual y una cabeza de acciones que produce comandos motores de 7 dimensiones.

El repositorio no contiene un unico modelo final, sino tres checkpoints intermedios (pasos 302500, 305000 y 307500 de entrenamiento) de la politica de camara Azure del proyecto, junto con sus pesos fusionados, adaptadores LoRA, cabezas de accion y proyectores de propiocepcion. Se conservan como registro de linaje de entrenamiento: el checkpoint elegido por el equipo (310000) reside en un repositorio aparte. La relevancia es acotada: se trata de material de investigacion reproducible para evaluar el comportamiento de politicas VLA en un entorno de robotica concreto, no de un modelo de proposito general.

El contexto de uso es estrictamente robotico: entrada de imagen cenital de 256x256 (cuadrado central, rotada 180 grados) mas estado propioceptivo, salida de acciones de efector final. El rendimiento declarado en la tarea "bowl on plate" sobre 16 episodios estrictos es de 8/16, 13/16 y 11/16 para los tres checkpoints, respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action basada en transformer (backbone OpenVLA-7B con Llama 2, afinado con OFT: codificador visual + proyector de propiocepcion + cabeza de acciones) |
| Parametros totales | 7.000 millones (backbone); parametros de cabeza de accion y proyectores no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors en precision original) |
| Idiomas soportados | no disponibles (modelo orientado a control robotico, no a dialogo) |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors (pesos fusionados y adaptador LoRA por separado) |

## Arquitectura y entrenamiento

El modelo sigue la receta OpenVLA-OFT: un backbone de lenguaje Llama 2 de 7.000 millones de parametros preentrenado, al que se anaden un codificador visual para procesar la imagen de camara, un proyector de propiocepcion para el estado del robot y una cabeza de acciones que emite comandos continuos de 7 dimensiones (posicion y orientacion del efector final mas pinza). El ajuste se realiza mediante LoRA sobre el backbone, con la cabeza de acciones y el proyector entrenados desde cero o adaptados. El repositorio incluye tanto los pesos fusionados como el adaptador LoRA y los artefactos de politica (`policy_artifact.json`).

El entrenamiento parte del checkpoint moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10 y se afina sobre demostraciones del entorno Franka FR3 con la configuracion de camara `fr3_azure_overhead_v1` (imagen cenital, recorte cuadrado central, rotacion de 180 grados, resolucion 256x256). Los checkpoints publicados corresponden a los pasos 302500, 305000 y 307500 de la ejecucion `20261003T230324Z`. No se detalla en la informacion disponible el numero de demostraciones usado para esta politica Azure (la politica de hardware real se entreno con ocho demostraciones, dos de diez grabaciones reservadas), ni la composicion del dataset, ni si hubo RLHF o DPO (no aplica en el sentido habitual para un modelo de accion).

## Capacidades

- Generacion de acciones de efector final de 7 dimensiones para un brazo Franka FR3 a partir de imagen cenital y estado propioceptivo.
- Manipulacion visomotora: la tarea evaluada es colocar un bol sobre un plato ("bowl on plate").
- Percepcion visual integrada mediante codificador de imagen a 256x256 con recorte central y rotacion de 180 grados.
- Fusion de vision, lenguaje (instruccion de tarea) y propiocepcion en una unica politica.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso en el sentido de razonamiento textual; la "planificacion" es implicita en la politica de accion.
- Capacidades multilingues: no disponibles; el modelo no esta orientado a generacion de texto libre.
- No dispone de modo de razonamiento explicito (thinking mode), vision general, audio ni otras capacidades multimodales fuera del control robotico.

## Casos de uso

- Investigacion en aprendizaje por imitacion robotico: utilizar los checkpoints como linea base reproducible para comparar tecnicas de afinado (LoRA, OFT) sobre OpenVLA en un brazo FR3 real o simulado.
- Evaluacion de robustez de politicas VLA: los tres checkpoints con distinto numero de pasos permiten estudiar la evolucion del exito en la tarea "bowl on plate" (8/16, 13/16, 11/16) y detectar sobreajuste o inestabilidad en el entrenamiento.
- Reproduccion de experimentos academicos: el repositorio incluye manifiestos SHA256 y artefactos de politica, lo que facilita la verificacion de resultados en publicaciones.
- Desarrollo de pipelines de robotica con camara cenital: sirve como referencia de configuracion de entrada (recorte central, rotacion, 256x256) para integrar una camara Azure en un montaje FR3.
- Transferencia a politica de hardware: el checkpoint 305000 se uso como inicializacion de la politica de hardware real (`fr3_real_bowl_oft`), por lo que estos pesos documentan el punto de partida de esa transferencia.
- Docencia y formacion: material didactico para cursos de robotica y aprendizaje profundo que quieran mostrar el ciclo completo de entrenamiento y evaluacion de un VLA.
- Auditoria de linaje de modelos: los checkpoints intermedios permiten rastrear como cambia el comportamiento de la politica a lo largo del entrenamiento, util en estudios de interpretabilidad.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son las tasas de exito en la tarea "bowl on plate" sobre 16 episodios (semillas 0-15, criterio estricto):

| Checkpoint | Pasos FR3 | Exito (episodios) | SHA256 (manifiesto) |
|---|---:|---:|---|
| 302500 | 2.500 | 8 / 16 | `bd3f547c3e4abe8ea95085ba3c64cc7cab2c64a90d725b5415fbb08746a02ffb` |
| 305000 | 5.000 | 13 / 16 | `0dc09a93c67dc53217c74a8a71a289e5437374a50b914e16080084f9f49721f4` |
| 307500 | 7.500 | 11 / 16 | `f7885a7f2ccbc69de0631b9bdbcc87b1be3610cf7ac53e0f1adcd1b2527799d9` |
| 310000 (otro repositorio) | 10.000 | 13 / 16 | `42f1729d4c01d5abbac2744c09c05655a0a99376ebfb2da2c7163aba2fe69d4a` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo que es esperable en un modelo de accion robotica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, un backbone de 7.000 millones de parametros en safetensors fp16 requiere aproximadamente 14 GB solo para los pesos, mas el codificador visual, la cabeza de accion y las activaciones.
- GPU recomendadas: no especificadas por el autor. Para fp16, una GPU con 24 GB o mas (RTX 4090, A100 40 GB, H100) es el minimo practico; para cuantizacion a 8 bits podria caber en 16-24 GB, aunque no se documentan recetas de cuantizacion.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en fp16, y en GPUs de 16 GB solo con cuantizacion no documentada.
- Opciones de despliegue: no se indican en la model card; al ser un modelo de robotica con cabeza de accion personalizada, el despliegue requerira el codigo del proyecto (no se enlaza repositorio de inferencia en la informacion disponible). vLLM, llama.cpp u Ollama no son aplicables directamente por la naturaleza de la salida de acciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLAP4P FR3 Azure-checkpoints (este) | 7.000 M | no disponible | Control FR3, tarea bowl on plate | Llama 2 | Publico, sin aprobacion |
| moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10 (modelo base) | 7.000 M | no disponible | Manipulacion en simulacion LIBERO | Llama 2 | Publico |
| OpenVLA-7B (original) | 7.000 M | no disponible | Manipulacion generalista | Llama 2 | Publico |
| taalyelxor/vlap4p-fr3-310000 (politica de camara de referencia) | 7.000 M | no disponible | Control FR3 con camara de referencia | Llama 2 | Publico |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada, salvo las tasas de exito del propio repositorio. La comparativa se limita a parametros, linaje y licencia.

## Limitaciones y advertencias

- Modelo especializado: solo genera acciones para un montaje FR3 concreto con camara cenital Azure; no es util para otras tareas, robots o camaras sin reentrenamiento.
- Los checkpoints son intermedios y no representan la mejor politica del equipo; el autor recomienda el checkpoint 310000 (en otro repositorio) para uso practico.
- La evaluacion se limita a 16 episodios de una unica tarea, lo que da una estimacion de exito con alta varianza; no hay validacion cruzada ni resultados en otros entornos.
- Riesgo de sobreajuste: el exito baja de 13/16 (paso 305000) a 11/16 (paso 307500), lo que sugiere inestabilidad en el entrenamiento.
- Sin datos sobre sesgos, alucinacion o comportamiento fuera de distribucion; en robotica, el fallo se traduce en acciones fisicas incorrectas con riesgo para el entorno y las personas.
- Restricciones de licencia: Llama 2 Community License, que impone condiciones de uso (incluida la politica de uso aceptable de Meta) y obligaciones de atribucion; revisar antes de uso comercial.
- El autor advierte que cualquier texto anterior que identificara esta politica Azure como la politica de hardware queda sustituido: la politica de hardware real es `fr3_real_bowl_oft/20261005T130437Z-real-bowl--310000` en `taalyelxor/real-fine-tuned`, inicializada desde el paso 305000 de camara medida y entrenada con ocho demostraciones reales.
- Los resultados de comparacion entre camara Azure y camara medida son evidencia de simulacion, no de hardware.
- No se documentan requisitos de hardware, latencia ni recetas de cuantizacion, lo que dificulta el despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/taalyelxor/vlap4p-fr3-azure-checkpoints
- Checkpoint elegido (310000): https://huggingface.co/taalyelxor/vlap4p-fr3-azure-310000
- Politica de camara de referencia: https://huggingface.co/taalyelxor/vlap4p-fr3-310000
- Politica de hardware real: https://huggingface.co/taalyelxor/real-fine-tuned
- Modelo base: https://huggingface.co/moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10
- Politica de uso aceptable de Llama 2: https://ai.meta.com/llama/use-policy
