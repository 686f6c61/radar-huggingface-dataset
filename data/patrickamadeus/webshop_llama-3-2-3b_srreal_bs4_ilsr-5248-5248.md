# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.5248.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4_ILSR.5248.5248 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno WebShop, un banco de pruebas de compra electronica simulada donde el modelo debe navegar un catalogo, buscar productos y completar objetivos de compra expresados en lenguaje natural. Lo desarrolla el usuario patrickamadeus y se distribuye en Hugging Face con licencia llama3.2 y pesos en formato safetensors.

El modelo parte de la arquitectura Llama 3.2 de 3B parametros (3.606.752.256 parametros segun los safetensors) y se entrena con supervised fine-tuning de todos los parametros sobre 20.992 filas: 15.678 filas expertas procedentes de las demostraciones humanas del dataset osunlp/early-experience y 5.314 filas de reflexion generadas por el propio modelo base a partir de resultados reales de acciones alternativas ejecutadas en el entorno. El checkpoint publicado corresponde a la actualizacion 5.248 de un plan de 5.248, es decir, una epoca completa.

Su relevancia es acotada y experimental: no es un modelo de proposito general, sino un artefacto de investigacion que reproduce el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) sobre WebShop, con una tasa de exito reportada del 41,4% en un conjunto de test de 256 episodios. Resulta util para quien quiera estudiar agentes entrenados con reflexiones autogeneradas, no como sustituto de un modelo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; contexto nativo de Llama 3.2 3B: 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluacion especifica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.2 con 3.606.752.256 parametros, inicializado desde meta-llama/Llama-3.2-3B-Instruct y sometido a un ajuste fino completo de todos los parametros en bf16 con gradient checkpointing. El entrenamiento se realizo con LlamaFactory en 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 (paralelismo de datos), optimizador paged AdamW de 8 bits, learning rate 1e-05, schedule coseno con 3% de warmup, semilla 0, batch de 4 filas por actualizacion (una por GPU) y longitud maxima de 4.096 tokens. La perdida se calcula sobre todos los turnos del asistente, de modo que en filas multiturno cada respuesta es un objetivo.

El dataset combina 15.678 filas expertas (demostraciones humanas del split webshop de osunlp/early-experience) con 5.314 filas de reflexion. Estas ultimas se construyeron siguiendo la seccion 4.3 del paper: para cada estado experto, el modelo base propuso acciones alternativas, cada una se ejecuto en el entorno y el modelo escribio cinco reflexiones con el prompt del articulo; se conservo la primera reflexion que fuera completa, evitara las palabras prohibidas del release y llevara al mismo modelo a la accion experta, descartando los estados sin ninguna valida. Se trata de una innovacion de aprendizaje por experiencia temprana (early experience) sin refuerzo explicito, orientada a inducir comportamiento de agente a partir de trayectorias y reflexiones.

## Capacidades

- Navegacion de entornos WebShop: busqueda de productos, seleccion de resultados y ejecucion de acciones de compra en el simulador.
- Razonamiento multi-paso dentro de un episodio de hasta 15 pasos.
- Aprendizaje por reflexion: incorpora reflexiones autogeneradas sobre acciones alternativas ejecutadas en el entorno.
- Generacion de texto y comprension de instrucciones heredadas del modelo base Llama-3.2-3B-Instruct.
- Soporte multilingue: no evaluado especificamente; depende del modelo base.
- Tool calling / function calling: no documentado para este ajuste.
- Vision, audio o modo thinking explicito: no disponible.

## Casos de uso

- Investigacion sobre agentes con early experience: reproducir o comparar el metodo del paper sobre WebShop usando este checkpoint como referencia entrenada, ya que el autor documenta el plan completo de actualizaciones y el dataset exacto.
- Evaluacion de reflexiones autogeneradas: analizar como influyen las 5.314 filas de reflexion filtradas en la tasa de exito frente a un ajuste solo con filas expertas, usando el mismo protocolo de test del autor.
- Baseline para experimentos de RL de agentes: servir como punto de partida (politica inicial) en pipelines de aprendizaje por refuerzo sobre entornos de compra simulada, dado que ya esta especializado en el dominio.
- Estudio de generalizacion de agentes: comparar el rendimiento en el catalogo de 1.000 productos del test con el catalogo completo de las demostraciones humanas para medir transferencia.
- Docencia y formacion: ilustrar en un curso de agentes LLM el ciclo completo de recogida de demostraciones, generacion de reflexiones, filtrado y evaluacion por tasa de exito.
- Reproducibilidad de articulos: validar los resultados de Zhang et al. (arXiv 2510.08558) en la variante SRreal con batch 4, ya que el nombre del modelo codifica el brazo experimental y el numero de actualizaciones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tasa de exito en WebShop (test del autor) | 41,4% |
| Episodios de test | 256 (semillas 1000+, catalogo de 1.000 productos, maximo 15 pasos) |
| Parametros de decodificacion en test | temperatura 0,4, top-p 1,0 |
| Comparacion con otros modelos | no disponible en la informacion proporcionada |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que no existe conjunto de validacion separado y que los checkpoints se compararon sobre el mismo test, por lo que la cifra del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 7,2 GB solo para pesos; con overhead de activaciones y cache KV, aproximadamente 10-12 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, aproximadamente 2,5 GB.
- GPU recomendadas para entrenamiento: 4 x A100 40GB con DeepSpeed ZeRO-2, configuracion usada por el autor.
- GPU para inferencia: cualquier GPU consumer con 12 GB o mas en bf16 (RTX 3060 12GB, RTX 4070, RTX 4090); en cuantizacion 4 bits cabe en GPUs de 6-8 GB.
- Cabe en GPU consumer: si, con cuantizacion o en bf16 en tarjetas de 12 GB o superiores.
- Opciones de despliegue: no documentadas por el autor; al ser pesos safetensors de Llama, es compatible con vLLM, TGI, llama.cpp y Ollama previa conversion a GGUF (no se distribuye GGUF oficial).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal (este) | 3,6B | 4.096 en entrenamiento | Agente WebShop | llama3.2 | Hugging Face, 32 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 | Proposito general | llama3.2 | Hugging Face, ampliamente usado |
| Otros ajustes WebShop sobre Llama 3.2 3B | no disponible | no disponible | Agente WebShop | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada; la unica cifra publicada es la tasa de exito del 41,4% de este checkpoint.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado exclusivamente para WebShop; su uso como asistente general no esta validado y probablemente degrade el comportamiento del modelo base.
- Evaluacion optimista: no hay conjunto de validacion separado y los checkpoints se compararon sobre el mismo test de 256 episodios, por lo que el 41,4% puede sobreestimar el rendimiento real.
- Desajuste de distribucion: el test usa objetivos sinteticos sobre un catalogo de 1.000 productos, mientras que el entrenamiento proviene de demostraciones humanas sobre el catalogo completo.
- Riesgo de alucinacion: como todo modelo generativo, puede emitir acciones o identificadores de producto inexistentes en el entorno.
- Sesgos: no documentados por el autor; hereda los del modelo base y los de las demostraciones humanas de WebShop.
- Idiomas: sin evaluacion especifica; el ajuste se realizo sobre datos en ingles del benchmark.
- Licencia llama3.2: impone restricciones y obligaciones de atribucion ("Built with Llama"); revisar los terminos de la licencia Llama 3.2 antes de cualquier uso comercial.
- Solo pesos: no se incluye el estado del optimizador, por lo que no es posible reanudar el entrenamiento exactamente desde este checkpoint.
- Repositorio de bajisima traccion (32 descargas, 0 likes) y sin pipeline declarado; no hay garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.5248.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
