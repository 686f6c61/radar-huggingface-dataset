# patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.500.5248

## Resumen

webshop_Llama-3.2-3B_IL_bs4_IL.500.5248 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno WebShop, un banco de pruebas de compra electronica en el que el modelo debe navegar un catalogo, seleccionar productos y completar objetivos sinteticos. Lo publica el usuario patrickamadeus dentro de una linea de experimentos sobre aprendizaje por experiencia temprana (early experience), y el checkpoint corresponde a la actualizacion 500 de un plan de 5.248 actualizaciones, es decir, solo el 0,13 de una epoca sobre 15.678 filas de entrenamiento.

El modelo no es un asistente generalista mejorado, sino un artefacto de investigacion: un agente entrenado por imitacion sobre las filas expertas del dataset osunlp/early-experience. Su interes ahora mismo es metodologico, porque permite reproducir y comparar la curva de aprendizaje de un agente de 3.600 millones de parametros en una tarea de interaccion multi-turno con acciones discretas, y porque el autor documenta con detalle la receta (LlamaFactory, DeepSpeed ZeRO-2, 4 x A100 40 GB) y el protocolo de evaluacion.

La relevancia practica es limitada fuera de ese contexto: el checkpoint esta a una fraccion minima del entrenamiento previsto, no incluye estado del optimizador y su tasa de exito medida es del 18,8 por ciento en el conjunto de test del autor. Se distribuye bajo licencia llama3.2 y en formato safetensors, con un tamano de repositorio de 7,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens de longitud maxima durante el entrenamiento; contexto nativo de Llama 3.2 3B no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.606 millones de parametros. Sobre el se aplica un ajuste fino supervisado de todos los parametros en bf16 con gradient checkpointing, usando LlamaFactory y DeepSpeed ZeRO-2 en modo de paralelismo de datos sobre 4 GPU A100 de 40 GB. El optimizador es paged AdamW de 8 bits con tasa de aprendizaje 1e-05, planificacion coseno con un 3 por ciento de calentamiento y semilla 0. El lote es de 4 filas por actualizacion (una por GPU) y la longitud maxima es de 4.096 tokens. La funcion de perdida se calcula sobre todos los turnos del asistente, de modo que en las filas multi-turno cada respuesta es un objetivo de entrenamiento.

Los datos proceden de las filas expertas publicadas en osunlp/early-experience (subdirectorio webshop/), derivadas de demostraciones humanas sobre el catalogo completo: 15.678 filas. El checkpoint publicado corresponde a la actualizacion 500 de un plan de 5.248, lo que equivale a 0,13 epocas. El metodo declarado es Agent Learning via Early Experience (Zhang et al., arXiv 2510.08558). No se menciona RLHF ni DPO; el regimen es puramente imitacion supervisada. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Llama-3.2-3B-Instruct.
- Actuacion como agente en el entorno WebShop: emision de acciones de busqueda, clic y compra en formato textual segun el protocolo del banco de pruebas.
- Razonamiento multi-paso dentro de un episodio, con hasta 15 pasos por episodio en la evaluacion del autor.
- Entrenamiento multi-turno: el modelo ha sido optimizado para producir cada respuesta de la trayectoria, no solo la final.
- Soporte de tool calling y function calling: no disponible de forma especifica en la informacion proporcionada; solo se garantiza el formato de acciones de WebShop.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible; el modelo es exclusivamente de texto.
- Capacidad destacable: es un checkpoint intermedio reproducible de una curva de aprendizaje por imitacion, util para estudiar la evolucion del rendimiento de un agente a lo largo del entrenamiento.

## Casos de uso

- Investigacion en agentes con aprendizaje por imitacion: sirve como punto de comparacion en la actualizacion 500 frente a checkpoints posteriores del mismo plan, permitiendo trazar la curva de exito frente a numero de actualizaciones en WebShop.
- Reproduccion de experimentos de early experience: al estar construido sobre osunlp/early-experience y el metodo de Zhang et al., permite replicar resultados y contrastar recetas de ajuste fino con LlamaFactory y DeepSpeed ZeRO-2.
- Evaluacion de protocolos de validacion de agentes: el autor documenta el protocolo de verl-agent (256 episodios, semillas 1000+, catalogo de 1.000 productos, maximo 15 pasos, temperatura 0,4, top-p 1,0), lo que facilita reutilizar ese arnes con este checkpoint.
- Estudio de sobreajuste y sesgo de seleccion de checkpoint: al no existir conjunto de validacion separado, este modelo es un caso practico para analizar como la seleccion sobre el mismo test infla las metricas reportadas.
- Generacion de trayectorias sinteticas para aumento de datos: las respuestas del modelo en episodios de WebShop pueden servir como datos intermedios para entrenar agentes mas capaces, filtrando por exito.
- Analisis de degradacion de capacidades generales: comparar este ajuste con Llama-3.2-3B-Instruct en tareas de texto permite medir cuanto olvida el modelo base tras un ajuste fino completo orientado a una unica tarea.
- Docencia y divulgacion: ejemplo compacto (3.600 millones de parametros, 7,2 GB) de pipeline completo de ajuste fino de agente que cabe en infraestructura de laboratorio con 4 A100 de 40 GB.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Tasa de exito en WebShop | 18,8 % | Checkpoint de la actualizacion 500; 256 episodios, semillas 1000+, catalogo de 1.000 productos, maximo 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El propio autor advierte que la cifra de 18,8 por ciento es optimista, porque los checkpoints se comparan sobre el mismo conjunto de test y no hay validacion separada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo de pesos, mas memoria para el contexto y el runtime; en la practica, entre 8 y 10 GB con secuencias cortas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque el repositorio no publica versiones cuantizadas.
- GPU recomendadas para entrenamiento: 4 x A100 40 GB, configuracion usada por el autor con DeepSpeed ZeRO-2.
- GPU para inferencia: cabe en GPU de consumo como RTX 4090 (24 GB), RTX 4080 (16 GB) o RTX 3090 (24 GB) en bf16; en 8 o 4 bits cabria en tarjetas de 8 GB.
- Opciones de despliegue: vLLM o TGI para servicio con concurrencia; llama.cpp u Ollama si se convierte a GGUF; transformers con accelerate para uso directo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IL_bs4_IL.500.5248 | 3.606 M | 4.096 tokens de entrenamiento | 18,8 % de exito en WebShop (test del autor) | llama3.2 | Hugging Face, 39 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 M (aproximado, no confirmado en la informacion) | no disponible | no evaluado en WebShop en la informacion disponible | llama3.2 | Hugging Face, ampliamente distribuido |
| Otros checkpoints del mismo plan (actualizaciones posteriores a 500) | 3.606 M | 4.096 tokens de entrenamiento | no disponible | llama3.2 | no confirmado en la informacion proporcionada |

La comparacion con alternativas de la misma categoria (agentes WebShop de 3.000 a 4.000 millones de parametros) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se han completado 500 de 5.248 actualizaciones (0,13 epocas); el rendimiento esta lejos del que podria alcanzar el plan completo.
- Sin estado del optimizador: el repositorio contiene solo pesos, por lo que no es posible reanudar el entrenamiento de forma exacta desde este punto.
- Metrica optimista: no hay conjunto de validacion separado y los checkpoints se comparan sobre el mismo test, de modo que el 18,8 por ciento sobreestima la capacidad real.
- Desajuste entre entrenamiento y test: el entrenamiento usa demostraciones humanas sobre el catalogo completo y el test usa objetivos sinteticos sobre un catalogo de 1.000 productos, lo que introduce una brecha de distribucion.
- Especializacion estrecha: el ajuste fino completo sobre una unica tarea puede degradar capacidades generales del modelo base; no debe usarse como asistente general sin evaluacion previa.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en tareas de agente se manifiesta como acciones invalidas o productos inexistentes.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los del modelo base y los de las demostraciones humanas del dataset.
- Idiomas: no disponibles; el entrenamiento se realiza sobre un entorno en ingles, por lo que el uso en castellano no esta validado.
- Licencia llama3.2: impone condiciones de uso, incluida la obligacion de mostrar "Built with Llama" y restricciones para usos prohibidos; debe revisarse antes de cualquier despliegue comercial.
- Sin cuantizaciones publicadas: habria que generarlas a partir de los safetensors, con el riesgo de degradacion adicional en una tarea sensible a formato como WebShop.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper del metodo (Agent Learning via Early Experience, Zhang et al.): https://arxiv.org/abs/2510.08558
- Framework de ajuste fino (LlamaFactory): https://github.com/hiyouga/LLaMA-Factory
- Entorno de evaluacion (verl-agent): https://github.com/langfengQ/verl-agent
