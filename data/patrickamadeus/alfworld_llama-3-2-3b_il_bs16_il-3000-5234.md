# patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.3000.5234

## Resumen

alfworld_Llama-3.2-3B_IL_bs16_IL.3000.5234 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en ALFWorld, un entorno de texto con tareas de manipulacion domestica (buscar objetos, moverlos, examinarlos e iluminar habitaciones). Lo publica el usuario de Hugging Face patrickamadeus y se enmarca en el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), usando el conjunto de datos osunlp/early-experience.

El modelo no es un LLM de proposito general, sino un checkpoint intermedio de un entrenamiento supervisado (imitation learning) sobre 21.335 filas expertas generadas a partir de las soluciones oficiales de los juegos de ALFWorld. Los pesos corresponden a la actualizacion 3.000 de un calendario de 5.234, es decir, aproximadamente 2,25 epocas sobre dichos datos. No se incluye el estado del optimizador.

Su relevancia es acotada pero concreta: demuestra que un modelo de 3.600 millones de parametros, con ajuste fino completo y sin RL, alcanza un 78,1 % de exito en 128 episodios de la particion `valid_seen` de ALFWorld. Es util como referencia reproducible para investigacion en agentes basados en lenguaje y como punto de partida para experimentos de "early experience".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2, derivado de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; el modelo base soporta mas, pero no se especifica en la model card) |
| Tipos de cuantizacion | no disponible en la model card; al ser pesos safetensors en bf16, admite cuantizacion estandar (8-bit, 4-bit) con herramientas como bitsandbytes o llama.cpp, sin validacion publicada |
| Idiomas soportados | no disponible (hereda el multilingueismo del modelo base, pero el ajuste es en ingles sobre ALFWorld) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion causal estandar, y se somete a un ajuste fino completo (todos los parametros) con LlamaFactory en bf16 y gradient checkpointing. El entrenamiento se distribuye en 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos. Se usa el optimizador paged AdamW de 8 bits, tasa de aprendizaje 1e-5, calendario coseno con 3 % de warmup, semilla 0, tamano de lote de 16 filas por actualizacion (4 por GPU) y longitud maxima de 4.096 tokens.

La perdida se calcula sobre cada turno del asistente de una fila, de modo que en las filas multiturno cada respuesta es un objetivo. Los datos son las 21.335 filas expertas publicadas en osunlp/early-experience, derivadas de las guias oficiales de los juegos de entrenamiento de ALFWorld. No hay conjunto de validacion separado: los checkpoints (cada 500 actualizaciones y el ultimo) se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista. El checkpoint publicado corresponde a la actualizacion 3.000 de 5.234.

## Capacidades

- Generacion de texto y razonamiento secuencial en el dominio de ALFWorld: interpretar observaciones, elegir acciones y encadenar pasos hacia un objetivo.
- Planificacion de acciones multi-paso en entornos textuales (hasta 50 pasos por episodio en la evaluacion).
- Ejecucion de tareas de manipulacion: localizar objetos, tomarlos, moverlos, examinarlos, calentarlos, enfriarlos, limpiarlos o iluminar una habitacion.
- Seguimiento de instrucciones en ingles propias del benchmark ALFWorld.
- No se documenta soporte de tool calling ni function calling fuera del esquema de acciones de ALFWorld.
- No se documenta modo thinking, vision ni audio.
- Capacidades multilingues: no disponibles como capacidad evaluada; el ajuste se realiza sobre datos en ingles.

## Casos de uso

- Investigacion en agentes de lenguaje: servir como linea base reproducible de imitation learning sobre ALFWorld para comparar con metodos de RL o de "early experience".
- Evaluacion de tecnicas de ajuste fino: al estar publicados el calendario, el lote y el hardware, permite replicar el entrenamiento y medir el efecto de cambios en hiperparametros.
- Generacion de trayectorias sinteticas: usar el modelo para producir rollouts en ALFWorld que alimenten posteriores fases de entrenamiento o filtrado de datos.
- Estudio de planificacion a corto plazo: analizar en que punto de la secuencia de acciones falla el agente (busqueda, transporte, transformacion del objeto).
- Docencia y divulgacion: ejemplo compacto (3,6 B de parametros) de como se construye un agente sobre un LLM Instruct mediante SFT.
- Pruebas de infraestructura de agentes: integrar el modelo en frameworks como verl-agent para validar pipelines de evaluacion con semillas y limites de pasos fijos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld `valid_seen` (128 episodios, max. 50 pasos, temperatura 0,4, top-p 1,0) | Tasa de exito | 78,1 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales para este checkpoint.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 7,2 GB solo para pesos, mas memoria de activaciones y cache KV; con 4.096 tokens de contexto conviene reservar 10-12 GB.
- En cuantizacion 8-bit: aproximadamente 4 GB de pesos; en 4-bit, alrededor de 2 GB, mas overhead.
- GPU recomendadas para entrenamiento: 4 x A100 40 GB, tal como se uso (DeepSpeed ZeRO-2).
- GPU para inferencia: cabe en GPUs de consumo con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090); en 4-bit puede ejecutarse en GPUs de 8 GB.
- Opciones de despliegue: transformers con accelerate, vLLM o TGI para servicio; llama.cpp u Ollama si se convierte a GGUF (no se publica conversion oficial).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_IL, update 3.000) | 3,6 B | 4.096 tokens de entrenamiento | 78,1 % en `valid_seen` (128 episodios) | llama3.2 | Pesos en Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 128 K tokens (segun model card oficial) | no disponible para ALFWorld en esta informacion | llama3.2 | Hugging Face |
| Otros agentes ALFWorld publicados en osunlp/early-experience | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas especificas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: son los pesos en la actualizacion 3.000 de 5.234; no es el modelo final del calendario y su rendimiento puede no ser el maximo alcanzable.
- Evaluacion optimista: no existe conjunto de validacion separado; los checkpoints se comparan sobre el mismo test usado para reportar el 78,1 %, lo que infla la cifra.
- Dominio muy restringido: entrenado exclusivamente con filas expertas de ALFWorld; fuera de ese entorno su comportamiento como agente no esta caracterizado.
- Riesgo de alucinacion y de acciones invalidas: como todo LLM, puede emitir acciones no permitidas o repetir bucles; la evaluacion limita a 50 pasos.
- Idioma: los datos de ajuste estan en ingles; el rendimiento en castellano no esta evaluado.
- Licencia: Llama 3.2 Community License, con obligaciones de atribucion ("Built with Llama") y restricciones de uso; revisar los terminos antes de un uso comercial.
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este punto.
- Sin datos de sesgos ni de evaluaciones de seguridad especificas para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.3000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo (Agent Learning via Early Experience): arXiv 2510.08558
- Dataset: https://huggingface.co/datasets/osunlp/early-experience
- Framework de evaluacion mencionado (verl-agent): no disponible como enlace en la informacion proporcionada
