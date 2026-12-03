# patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.1500.5334

## Resumen

alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.1500.5334 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct desarrollado por el usuario patrickamadeus para actuar como agente en el entorno ALFWorld, un benchmark de tareas de manipulacion de objetos en texto con estructura de juego tipo aventura. El modelo aprende a resolver episodios multi-paso combinando filas de experto (walkthroughs dorados del propio entorno) con filas de autorreflexion generadas por el propio modelo, siguiendo el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558).

Se trata de un checkpoint intermedio: los pesos corresponden a la actualizacion 1.500 de un calendario de 5.334 actualizaciones, lo que equivale a 0,56 epocas sobre 42.666 filas de entrenamiento. El autor reporta una tasa de exito del 76,6% sobre 128 episodios del split valid_seen de ALFWorld. Es un artefacto de investigacion centrado en agentes, no un modelo de proposito general: su interes esta en demostrar una receta de entrenamiento con experiencias tempranas y autorreflexion sobre un modelo base pequeno de 3B parametros.

El modelo conserva la arquitectura y licencia del Llama 3.2 original (licencia comunitaria llama3.2) y se distribuye unicamente en safetensors, sin versiones cuantizadas ni pipeline declarado en el Hub. Con 34 descargas y 0 likes, su difusion es muy limitada y no hay documentacion de benchmarks mas alla de la tasa de exito reportada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento); contexto nativo del Llama 3.2-3B-Instruct: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base, sin documentar) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.2-3B-Instruct sin modificaciones estructurales: transformer decoder-only denso con 3.606.752.256 parametros. El ajuste es completo (todos los parametros), en bf16 y con gradient checkpointing, usando LlamaFactory como framework y DeepSpeed ZeRO-2 sobre 4 GPU A100 de 40 GB en paralelo de datos. El optimizador es paged AdamW de 8 bits con tasa de aprendizaje 1e-05, calendario coseno con 3% de warmup y semilla 0. El lote es de 16 filas por actualizacion (4 por GPU) con longitud maxima de 4.096 tokens, y la perdida se calcula sobre cada turno del asistente en filas multi-turno.

Los datos de entrenamiento son los juegos de entrenamiento publicados de ALFWorld dentro del dataset osunlp/early-experience: 21.335 filas de experto procedentes de los walkthroughs dorados del entorno y 21.331 filas de autorreflexion del propio modelo, sumando 42.666 filas. El checkpoint publicado corresponde a la actualizacion 1.500 de 5.334 (0,56 epocas) y no incluye el estado del optimizador. La innovacion metodologica es el uso de experiencias tempranas y autorreflexion como senal de aprendizaje para agentes, en lugar de depender solo de trayectorias expertas. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a la resolucion de episodios de ALFWorld (buscar objetos, transformarlos, colocarlos en ubicaciones).
- Planificacion de acciones secuenciales en entornos textuales con recompensa dispersa.
- Autorreflexion sobre trayectorias propias, capacidad inducida por las filas de reflexion del entrenamiento.
- Seguimiento de instrucciones de tarea dentro de un episodio de hasta 50 pasos.
- Capacidades generales del Llama 3.2-3B-Instruct subyacente (generacion, codigo basico, matematicas basicas), potencialmente degradadas por el ajuste especifico.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades multimodales, de audio o modo thinking explicito: no disponibles.
- Capacidades multilingues: no documentadas; el entrenamiento se realizo sobre un entorno en ingles.

## Casos de uso

- Investigacion en aprendizaje de agentes: sirve como checkpoint de referencia para reproducir la receta de early experience y autorreflexion sobre ALFWorld y comparar tasas de exito con otras variantes de la misma familia de experimentos.
- Evaluacion de agentes en entornos textuales: util para medir la capacidad de un modelo de 3B de completar tareas de manipulacion de objetos con recompensa dispersa en episodios de hasta 50 pasos.
- Generacion de datos sinteticos de trayectorias: el modelo puede producir rollouts de agente que alimenten pipelines de entrenamiento por imitacion o filtrado por exito.
- Estudio de ajuste fino completo en hardware modesto: la receta (4 x A100 40GB, ZeRO-2, LlamaFactory) es replicable y sirve de plantilla para experimentos con modelos de 3B.
- Analisis de autorreflexion: permite estudiar como las filas de reflexion afectan al comportamiento del agente comparando con un ajuste solo sobre filas de experto.
- Prototipado de agentes en dominios tipo ALFWorld (tareas domesticas simuladas) antes de escalar a modelos mayores o entornos mas complejos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld valid_seen | Tasa de exito | 76,6% | 128 episodios, maximo 50 pasos, temperatura 0,4, top-p 1,0, semillas de worker 1000+ |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que no existe conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos; con cache KV y overhead de runtime, aproximadamente 9-12 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB de pesos; en 4 bits, aproximadamente 2,5-3 GB (requiere convertir los safetensors a GGUF o AWQ, no publicado por el autor).
- GPU recomendadas para entrenamiento reproducido: 4 x A100 40GB con DeepSpeed ZeRO-2, segun la receta del autor.
- GPU de consumo: cabe en RTX 3090, RTX 4090, RTX 4080 y GPUs con 12 GB o mas en bf16; en cuantizacion 4 bits cabria en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama previa conversion a GGUF; transformers con los pesos safetensors directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.1500.5334 | 3,6B | 4.096 (entrenamiento) | Agente ALFWorld | llama3.2 | Hugging Face, 34 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (nativo) | Proposito general | llama3.2 | Hugging Face, ampliamente difundido |
| Otros ajustes ALFWorld de la misma familia (patrickamadeus) | 3,6B | 4.096 | Agente ALFWorld | llama3.2 | Hugging Face, difusion limitada |

La comparacion con alternativas de la misma categoria (agentes especializados en ALFWorld) no esta disponible con detalle: no se han publicado en la informacion proporcionada tasas de exito de otros checkpoints de la misma receta ni de modelos competidores en este benchmark.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualizacion 1.500 de 5.334; el autor no publica los pesos finales del calendario en esta ficha.
- Sin conjunto de validacion separado: la tasa de exito del 76,6% es optimista porque los checkpoints se seleccionan sobre el mismo conjunto de test.
- Especializacion estrecha: el ajuste esta orientado a ALFWorld; el rendimiento en tareas generales puede haberse degradado respecto al modelo base.
- Riesgo de alucinacion: como todo modelo de 3B, puede generar acciones invalidas o inventar objetos y ubicaciones no presentes en el entorno.
- Idiomas: el entrenamiento se realizo en un entorno en ingles; no hay documentacion sobre rendimiento en castellano.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de la licencia comunitaria de Llama 3.2 antes de cualquier despliegue en produccion.
- Sin cuantizaciones oficiales ni pipeline declarado: el despliegue requiere conversion manual a GGUF u otros formatos.
- Difusion minima (34 descargas, 0 likes) y ausencia de revision independiente: no hay garantias de calidad mas alla de la metrica reportada por el autor.
- Contexto limitado a 4.096 tokens en entrenamiento: episodios largos o prompts extensos pueden degradar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.1500.5334
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo (Agent Learning via Early Experience, Zhang et al.): arXiv 2510.08558
- Dataset de entrenamiento (osunlp/early-experience): https://huggingface.co/datasets/osunlp/early-experience
- Framework de ajuste (LlamaFactory): https://github.com/hiyouga/LLaMA-Factory
