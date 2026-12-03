# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.2000.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4_ILSR.2000.5248 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct especializado en la tarea de agente WebShop, un entorno de compra simulada en el que el modelo debe navegar por un catalogo de productos, buscar articulos y completar pedidos a partir de instrucciones en lenguaje natural. Lo desarrolla el usuario patrickamadeus y se enmarca en la metodologia "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina demostraciones expertas con reflexiones autogeneradas por el propio modelo base a partir de resultados reales de acciones alternativas ejecutadas en el entorno.

El modelo parte de la arquitectura Llama 3.2 (transformer decoder-only denso) con 3.606.752.256 parametros totales y un contexto de entrenamiento de 4096 tokens. El checkpoint publicado corresponde a la actualizacion 2000 de un calendario de 5248 actualizaciones, es decir, aproximadamente 0,38 epocas sobre 20.992 filas de entrenamiento. Se distribuye unicamente en safetensors (7,2 GB de repositorio) y no incluye el estado del optimizador, por lo que esta pensado como punto de partida para evaluacion o para continuar el entrenamiento.

Su relevancia es fundamentalmente metodologica: es un artefacto de investigacion que ilustra como el auto-reflejo con resultados reales del entorno puede mezclarse con datos expertos para entrenar agentes, y sirve como referencia reproducible para quien quiera estudiar el paradigma de "early experience" en agentes LLM. No es un modelo de proposito general ni un asistente conversacional; su rendimiento esta acotado al entorno WebShop y su tasa de exito publicada es del 4,3%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene safetensors en bf16; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin evaluacion especifica publicada) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tuning) de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de la familia Llama 3.2. El entrenamiento se realizo con LlamaFactory en modo supervisado (SFT), con todos los parametros actualizables, precision bf16 y gradient checkpointing, sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos. Se uso el optimizador paged AdamW de 8 bits, learning rate 1e-05, schedule coseno con 3% de warmup, semilla 0 y un batch efectivo de 4 filas por actualizacion (una por GPU) con longitud maxima de 4096 tokens. La perdida se calcula sobre cada turno del asistente en las filas multiturno, de modo que cada respuesta es un objetivo de entrenamiento.

El dataset combina 15.678 filas expertas liberadas del entorno WebShop (osunlp/early-experience, ruta `webshop/`, procedentes de demostraciones humanas) con 5.314 filas de reflexion generadas por el propio modelo base. Para construir estas reflexiones, dado cada estado experto el modelo base propuso acciones alternativas, cada una se ejecuto en el entorno y el modelo escribio cinco reflexiones con el prompt de la seccion 4.3 del paper; se conservo una reflexion si era completa, evitaba las palabras prohibidas del release y llevaba al mismo modelo a la accion experta, usando la primera valida y descartando el estado si ninguna lo era. El checkpoint publicado corresponde a la actualizacion 2000 de 5248 (0,38 epocas sobre 20.992 filas). La evaluacion se hizo sobre 256 episodios generados con semillas 1000+ en el WebShop de 1000 productos de verl-agent, con objetivos sinteticos, maximo 15 pasos, temperatura 0,4 y top-p 1,0; no hubo conjunto de validacion separado, por lo que la mejor puntuacion entre checkpoints es optimista.

## Capacidades

- Navegacion de entornos WebShop: busqueda de productos, seleccion de articulos y finalizacion de pedidos a partir de instrucciones en lenguaje natural.
- Razonamiento multi-paso dentro de un episodio acotado (hasta 15 pasos en evaluacion).
- Generacion de texto y comprension de instrucciones heredadas del modelo base Llama 3.2 Instruct.
- Auto-reflexion sobre acciones alternativas, capacidad inducida por el entrenamiento con filas de reflexion.
- Soporte de tool calling / function calling: no documentado especificamente para este checkpoint; heredado potencialmente del modelo base, sin evaluacion publicada.
- Soporte de agentes: si, es su proposito principal, aunque limitado al entorno WebShop.
- Capacidades multilingues: no disponibles como dato especifico; dependen del modelo base.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en aprendizaje de agentes: reproducir o extender el paradigma de "early experience" comparando este checkpoint con el modelo base y con variantes sin reflexiones, usando la misma configuracion de evaluacion descrita en la model card.
- Punto de partida para continuar el ajuste fino: al publicarse en la actualizacion 2000 de 5248 y sin estado del optimizador, sirve para reanudar el entrenamiento desde un checkpoint intermedio con hiperparametros documentados (lr 1e-05, AdamW 8-bit, batch 4).
- Evaluacion de agentes en WebShop: utilizar el checkpoint como baseline de tasa de exito (4,3%) en el conjunto de validacion sintetico de verl-agent para comparar nuevas tecnicas de entrenamiento.
- Estudio de auto-reflexion: analizar cualitativamente las reflexiones generadas y su efecto en la politica del agente, dado que el proceso de filtrado esta detallado en la model card.
- Docencia y divulgacion: ejemplo concreto y reproducible de pipeline SFT con LlamaFactory, DeepSpeed ZeRO-2 y datos de interaccion con entorno para cursos de agentes LLM.
- Analisis de robustez y sesgos en agentes de compra: examinar como el modelo maneja objetivos sinteticos y catalogos reducidos (1000 productos) frente a las demostraciones humanas sobre el catalogo completo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuracion |
|---|---|---|
| WebShop success rate (verl-agent, 256 episodios, semillas 1000+) | 4,3% | maximo 15 pasos, temperatura 0,4, top-p 1,0, catalogo de 1000 productos |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que, al no existir conjunto de validacion separado, la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB para contexto de 4096 tokens.
- GPU recomendadas: A100 40 GB u H100 para entrenamiento o inferencia con lotes grandes; el entrenamiento documentado uso 4 x A100 40 GB con DeepSpeed ZeRO-2.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 y en GPUs de 16 GB con cuantizacion, aunque no se publican pesos cuantizados; seria necesario generarlos a partir de los safetensors.
- Opciones de despliegue: vLLM, TGI o llama.cpp tras conversion a GGUF; Ollama tambien seria viable previa conversion. No se documentan configuraciones oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4_ILSR.2000.5248 | 3,6 B | 4096 | Agente WebShop | llama3.2 | Hugging Face (36 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (modelo base) | Proposito general | llama3.2 | Hugging Face |
| Otros checkpoints de la familia webshop_Llama-3.2-3B del mismo autor | 3,6 B | 4096 | Agente WebShop | llama3.2 | Hugging Face (no disponibles en detalle) |

No se dispone de datos de rendimiento de las alternativas en el mismo conjunto de evaluacion, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Tasa de exito muy baja (4,3%) en el entorno WebShop; no es adecuado para uso productivo real de compras.
- Evaluacion sobre un WebShop reducido (1000 productos) con objetivos sinteticos, distinto del catalogo completo usado en entrenamiento; la generalizacion no esta demostrada.
- Ausencia de conjunto de validacion separado: la puntuacion publicada es optimista y puede no reflejar el rendimiento real.
- Checkpoint intermedio (2000 de 5248 actualizaciones, 0,38 epocas); el entrenamiento no esta completado.
- No incluye estado del optimizador, lo que limita la reanudacion exacta del entrenamiento.
- Sesgos conocidos: no documentados especificamente; hereda los del modelo base Llama 3.2 Instruct.
- Riesgo de alucinacion: alto en tareas fuera de WebShop, ya que el ajuste fino esta muy especializado.
- Limitaciones de idioma: no hay evaluacion multilingue publicada; el entrenamiento se realizo sobre datos de WebShop en ingles.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos de la licencia Llama 3.2 antes de cualquier uso.
- No se publican pesos cuantizados ni configuraciones de despliegue probadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.2000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper de la metodologia: Agent Learning via Early Experience (Zhang et al.), arXiv 2510.08558, https://arxiv.org/abs/2510.08558
- Dataset: osunlp/early-experience, https://huggingface.co/datasets/osunlp/early-experience
- Entorno y evaluacion: verl-agent (repositorio de Volcengine), https://github.com/volcengine/verl
- Framework de entrenamiento: LlamaFactory, https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
