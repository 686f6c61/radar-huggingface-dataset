# patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.4500.5334

## Resumen

alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.4500.5334 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno ALFWorld, un banco de pruebas de tareas de manipulacion de objetos en texto donde el modelo debe navegar entre habitaciones, recoger objetos y ejecutar acciones encadenadas. Lo publica el usuario patrickamadeus en Hugging Face y sigue la metodologia "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), combinando filas expertas con filas de autorreflexion generadas por el propio modelo.

El modelo tiene 3.606.752.256 parametros (dato real de los pesos safetensors), se distribuye en formato safetensors y ocupa 7,2 GB en el repositorio. Es un ajuste fino de parametros completos en bf16, no un adaptador LoRA, entrenado sobre 42.666 filas durante 1,69 epocas con una ventana maxima de 4.096 tokens. El checkpoint publicado corresponde a la actualizacion 4.500 de un calendario de 5.334, es decir, un modelo intermedio y no el final del entrenamiento.

Su relevancia es acotada pero concreta: demuestra que un modelo de 3B puede alcanzar una tasa de exito del 81,2% en el split valid_seen de ALFWorld mediante ajuste supervisado sobre trayectorias expertas y reflexiones, sin necesidad de RL. Es util para quien investigue agentes basados en modelos pequenos, destilacion de trayectorias o el metodo de early experience, y no esta pensado como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct, un transformer decoder-only denso con atencion por grupos (GQA) y tokenizador BPE de Llama 3. El ajuste es de parametros completos en bf16 con LlamaFactory, checkpointing de gradientes y DeepSpeed ZeRO-2 sobre 4 GPU A100 de 40 GB en paralelo de datos. El optimizador es paged AdamW de 8 bits con learning rate 1e-05, calendario coseno con 3% de warmup y semilla 0. El lote es de 16 filas por actualizacion (4 por GPU) y la perdida se calcula sobre cada turno del asistente, de modo que en filas multiturno cada respuesta es un objetivo.

Los datos provienen del conjunto osunlp/early-experience, seccion alfworld: 21.335 filas expertas extraidas de los recorridos dorados de los juegos de entrenamiento de ALFWorld y 21.331 filas de reflexion generadas por el propio modelo, hasta un total de 42.666 filas. La innovacion metodologica es precisamente esa mezcla: el modelo no solo imita la trayectoria optima, sino que tambien aprende de sus propios errores y de la reflexion posterior, siguiendo el planteamiento de Agent Learning via Early Experience. El checkpoint publicado esta en la actualizacion 4.500 de 5.334 y no incluye el estado del optimizador.

## Capacidades

- Generacion de texto y razonamiento de tipo agentico en entornos textuales: interpretar observaciones, elegir acciones y mantener un plan a lo largo de hasta 50 pasos.
- Manipulacion de objetos en ALFWorld: localizar contenedores, recoger, calentar, enfriar, limpiar y colocar objetos segun la tarea.
- Navegacion entre ubicaciones y gestion de inventario en el mundo textual.
- Autorreflexion: el entrenamiento incluye filas de reflexion, por lo que el modelo esta expuesto a producir analisis de sus propios fallos.
- Seguimiento de instrucciones multiturno con historial de acciones y observaciones.
- Capacidades heredadas del modelo base Llama 3.2 3B Instruct (generacion general, codigo basico, multilingueismo limitado), aunque el ajuste fino las puede haber degradado.
- No se documenta soporte de tool calling, function calling, vision ni audio en la informacion proporcionada.

## Casos de uso

- Investigacion en agentes de texto: reproducir el experimento de early experience sobre ALFWorld y comparar la tasa de exito con la del modelo base sin ajustar.
- Punto de partida para ajustes posteriores: al ser un checkpoint intermedio de un modelo de 3B con licencia Llama, sirve como inicializacion para recetas de RL o DPO sobre tareas de agente.
- Destilacion de trayectorias: usar el modelo para generar rollouts en ALFWorld y filtrar los exitosos como datos de entrenamiento de modelos mayores o de politicas mas robustas.
- Evaluacion de robustez de agentes pequenos: medir cuantos pasos necesita y donde falla en tareas de composicion larga, con un coste de inferencia bajo.
- Prototipado de asistentes de instrucciones paso a paso en dominios con estado textual (formularios, configuracion de sistemas, tutoriales interactivos), aprovechando el formato observacion-accion.
- Docencia y demostraciones: ejecutar un agente de 3B en una unica GPU consumer para ilustrar el bucle percepcion-accion-reflexion sin infraestructura grande.
- Baseline en competiciones o papers sobre agentes: referencia reproducible con hiperparametros y datos documentados.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld valid_seen (128 episodios) | Tasa de exito | 81,2% |

Condiciones de evaluacion segun la model card: 128 episodios del split valid_seen, semillas de worker 1000+, maximo 50 pasos, temperatura 0,4 y top-p 1,0. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de comparativas con otros modelos en la informacion disponible. El autor advierte que no existe un conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM en bf16: aproximadamente 7,2 GB solo para pesos, mas activaciones y cache KV; en la practica unos 8-10 GB para inferencia con contexto moderado.
- VRAM en cuantizacion de 8 bits: entorno a 4 GB de pesos; en 4 bits, entorno a 2,5 GB. Estas cuantizaciones no las publica el autor y habria que generarlas.
- GPU recomendadas: A100 40GB o H100 para reproducir el entrenamiento (4 x A100 40GB con ZeRO-2); para inferencia basta una RTX 3090, RTX 4090, L40S o A10.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas de 6-8 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (previa conversion a GGUF), Transformers con accelerate. Para el bucle de agente conviene un servidor con batching dinamico por la cantidad de llamadas cortas.
- Latencia y throughput: no disponibles en la informacion proporcionada. Con 3B parametros en una RTX 4090 se puede esperar una generacion interactiva, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld valid_seen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.4500.5334 | 3,6B | 4.096 (entrenamiento) | 81,2% | llama3.2 | Hugging Face, 28 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base sin ajustar) | 3,2B | 128K nativo | no disponible | llama3.2 | Hugging Face |
| Otros ajustes de agente sobre Llama 3.2 3B | no disponible | no disponible | no disponible | llama3.2 | no disponible |

La comparacion con el modelo base es la mas informativa, pero el autor no publica la tasa de exito del Llama 3.2 3B Instruct sin ajustar en ALFWorld, por lo que no se puede cuantificar la mejora. No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta hecho exclusivamente sobre ALFWorld; el rendimiento en conversacion general, codigo o matematicas puede haberse degradado respecto al modelo base y no se ha medido.
- Checkpoint intermedio: corresponde a la actualizacion 4.500 de 5.334, no al final del calendario; el autor no publica los pesos finales en esta ficha.
- Evaluacion optimista: no hay conjunto de validacion separado y los checkpoints se seleccionan sobre el mismo test de 128 episodios, por lo que el 81,2% esta sesgado al alza.
- Riesgo de alucinacion: como cualquier modelo de 3B, puede inventar ubicaciones, objetos o acciones no presentes en la observacion; en un agente esto se traduce en acciones invalidas y bucles.
- Sesgos: no documentados por el autor; hereda los del corpus de Llama 3.2 y los de las trayectorias de ALFWorld, que son sinteticas y en ingles.
- Idiomas: no se declaran idiomas soportados; el entrenamiento es en ingles y el uso en castellano no esta validado.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial, obligacion de atribucion "Built with Llama" y clausulas de uso aceptable; revisar antes de desplegar en produccion.
- Sin cuantizaciones oficiales ni pipeline declarado en Hugging Face; hay que preparar el formato de inferencia.
- El estado del optimizador no se incluye, por lo que reanudar el entrenamiento exactamente desde este punto no es posible.
- Trazas de entrenamiento y reflexion generadas por el propio modelo: pueden contener errores que el ajuste ha aprendido a reproducir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.4500.5334
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- ALFWorld (entorno de evaluacion): https://alfworld.github.io/
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
