# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.1500.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4_ILSR.1500.5248 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno WebShop, un banco de pruebas de compra electronica simulada. Lo publica el usuario patrickamadeus en Hugging Face y su proposito es servir como material experimental para el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina demostraciones expertas con reflexiones generadas por el propio modelo base a partir de resultados reales de acciones alternativas.

El modelo no es un asistente generalista: es un checkpoint intermedio de un entrenamiento supervisado de 5.248 actualizaciones, liberado en la actualizacion 1.500 (0,29 epocas sobre 20.992 filas). Conserva la arquitectura Transformer densa de Llama 3.2 3B Instruct, con 3.606.752.256 parametros en safetensors y un peso de repositorio de 7,2 GB. Su interes es acotado pero claro para investigadores de agentes: documenta de forma reproducible como se construyen datos de reflexion y como rinde un ajuste fino completo a mitad de entrenamiento en una tarea de interaccion multi-paso.

La relevancia actual es metodologica, no de producto. El autor reporta una tasa de exito del 13,7% en 256 episodios de validacion sintetica de verl-agent sobre un catalogo de 1.000 productos, con un maximo de 15 pasos. Es un dato con sesgo optimista reconocido por el propio autor, ya que no existe conjunto de validacion separado y los checkpoints se comparan sobre el mismo test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2), ajuste fino completo supervisado |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens de longitud maxima durante el entrenamiento; contexto nativo de Llama 3.2 3B Instruct no especificado en la informacion disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La base es Llama 3.2 3B Instruct, un Transformer denso con atencion causal estandar; el ajuste no introduce cambios estructurales, solo actualiza todos los parametros mediante supervisicion completa (full fine-tune) con LlamaFactory, precision bf16 y gradient checkpointing. El entrenamiento se ejecuto en 4 x A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos, optimizador paged AdamW de 8 bits, tasa de aprendizaje 1e-05, schedule coseno con 3% de warmup, semilla 0, lote de 4 filas por actualizacion (1 por GPU) y longitud maxima de 4.096 tokens. La perdida se calcula en todos los turnos del asistente de cada fila, de modo que en filas multi-turno cada respuesta es objetivo.

Los datos combinan 15.678 filas expertas del release WebShop de osunlp/early-experience con 5.314 filas de reflexion escritas por el propio modelo base. Para generar cada reflexion, el modelo base propuso acciones alternativas para un estado experto, cada una se ejecuto en el entorno y el modelo escribio 5 reflexiones con el prompt de la seccion 4.3 del paper; se conservo la primera reflexion completa, sin palabras prohibidas del release y que llevaba al mismo modelo a la accion experta, descartando estados sin ninguna valida. El checkpoint publicado corresponde a la actualizacion 1.500 de 5.248 y solo incluye pesos, no el estado del optimizador.

## Capacidades

- Interaccion multi-paso en el entorno WebShop: seleccion de acciones de busqueda y compra a partir de observaciones textuales, con hasta 15 pasos por episodio en la evaluacion.
- Generacion de texto y seguimiento de instrucciones heredados de Llama 3.2 3B Instruct, aunque el ajuste esta especializado en la tarea de agente.
- Razonamiento sobre estados del entorno y objetivos sinteticos de compra.
- Aprendizaje por experiencia temprana: el modelo fue entrenado con reflexiones derivadas de resultados reales de acciones alternativas, no solo con demostraciones expertas.
- Soporte de tool calling / function calling: no documentado en la informacion disponible para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: si, es su proposito principal, limitado al entorno WebShop.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en aprendizaje de agentes: usar el checkpoint como linea base reproducible para comparar metodos de reflexion (early experience frente a imitacion pura) en WebShop, aprovechando que el autor documenta datos, hiperparametros y particion de test.
- Reproduccion de experimentos: cargar los pesos en LlamaFactory o transformers para replicar la evaluacion con 256 episodios, semillas 1000+ y temperatura 0.4, y contrastar la tasa de exito del 13,7%.
- Estudio de datos sinteticos de reflexion: analizar las 5.314 filas de reflexion generadas por el modelo base y su efecto en la politica final, comparando con un ajuste solo sobre filas expertas.
- Evaluacion de checkpoints intermedios: al ser la actualizacion 1.500 de 5.248, sirve para medir como evoluciona la tasa de exito a lo largo del schedule y detectar saturacion o sobreajuste.
- Docencia y divulgacion: ejemplo concreto y de bajo coste (3B parametros) para explicar pipelines de datos de agentes, filtrado de reflexiones y evaluacion en entornos simulados.
- Pruebas de infraestructura de agentes: validar orquestadores, memorias y bucles de accion contra un modelo pequeno antes de pasar a modelos mayores, dado que el checkpoint cabe en una sola GPU de 40 GB en bf16.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tasa de exito WebShop | 13,7% | 256 episodios, semillas 1000+, catalogo de 1.000 productos, maximo 15 pasos, temperatura 0.4, top-p 1.0 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que la cifra de 13,7% es optimista porque los checkpoints se comparan sobre el mismo conjunto de test sin validacion separada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 10-12 GB para contexto corto.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB. Estas cuantizaciones no estan publicadas en el repo y requeririan conversion propia.
- GPU recomendadas: A100 40GB (usada en entrenamiento), H100, L40S o RTX 4090 para inferencia.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y tarjetas con 12 GB o mas en bf16; en 8 GB con cuantizacion.
- Opciones de despliegue: transformers, vLLM, TGI y llama.cpp tras conversion a GGUF; Ollama solo si se genera el Modelfile a partir de los pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4_ILSR.1500.5248 | 3,6B | 4.096 en entrenamiento | Agente WebShop | llama3.2 | Hugging Face, 34 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K segun model card original | Asistente general | llama3.2 | Hugging Face, ampliamente usado |
| Otros checkpoints WebShop del mismo autor (no listados) | no disponible | no disponible | Agente WebShop | llama3.2 | no disponible |

La comparacion directa con alternativas de la misma categoria es limitada: no hay en la informacion proporcionada resultados de otros agentes WebShop ni de modelos de 3B especializados en la misma tarea. La referencia natural es el modelo base sin ajustar, pero no se aporta su tasa de exito en el mismo test.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado para WebShop y su rendimiento fuera de ese entorno no esta documentado; no debe usarse como asistente general.
- Checkpoint intermedio: corresponde a la actualizacion 1.500 de 5.248 (0,29 epocas), por lo que no representa el resultado final del schedule.
- Evaluacion sesgada: sin conjunto de validacion separado, la tasa de 13,7% es optimista y no comparable directamente con cifras de terceros.
- Dominio de test distinto al de entrenamiento: el test usa objetivos sinteticos de verl-agent sobre un catalogo de 1.000 productos, mientras que el entrenamiento usa demostraciones humanas sobre el catalogo completo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas de agente puede traducirse en acciones invalidas o bucles.
- Sesgos conocidos: no documentados; hereda los del modelo base Llama 3.2 3B Instruct.
- Idiomas: no disponibles; el entrenamiento se realizo sobre datos WebShop en ingles.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar la licencia de Meta antes de cualquier despliegue productivo.
- Solo pesos: no se incluye el estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde este punto.
- Sin pipeline declarado ni cuantizaciones publicadas: requiere trabajo adicional para desplegarlo en entornos ligeros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.1500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo: Agent Learning via Early Experience (Zhang et al.), arXiv 2510.08558, https://arxiv.org/abs/2510.08558
- Dataset: osunlp/early-experience, https://huggingface.co/datasets/osunlp/early-experience
- Entorno de evaluacion: verl-agent, https://github.com/volcengine/verl
