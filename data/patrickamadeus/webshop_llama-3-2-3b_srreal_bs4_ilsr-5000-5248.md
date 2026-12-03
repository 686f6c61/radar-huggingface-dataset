# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.5000.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4_ILSR.5000.5248 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct especializado en actuar como agente en el entorno WebShop, un banco de pruebas de compra electronica simulada. Lo desarrolla el usuario patrickamadeus y se publica bajo la licencia Llama 3.2. El objetivo es que el modelo complete episodios de compra (buscar productos, navegar el catalogo y seleccionar el articulo que satisface un objetivo sintetico) en un maximo de 15 pasos.

El modelo parte de la arquitectura transformer decoder-only de Llama 3.2 con 3.606.752.256 parametros totales y una ventana de contexto de entrenamiento de 4.096 tokens. El ajuste se realiza con LlamaFactory en precision bf16 sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2, aplicando perdida supervisada en todos los turnos del asistente de cada fila multi-turno.

La relevancia de esta ficha es acotada: no es un modelo de proposito general, sino un checkpoint de investigacion sobre aprendizaje de agentes con "early experience" (Zhang et al., arXiv 2510.08558), que mezcla demostraciones expertas con reflexiones autogeneradas por el modelo base a partir de resultados reales de acciones alternativas. Su interes esta en la metodologia y en el resultado reportado (41,0 % de tasa de exito en el conjunto de test descrito), no en un uso como asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct, un transformer decoder-only denso con 3.606.752.256 parametros. El ajuste es completo (todos los parametros, sin LoRA ni adaptadores), en bf16 con gradient checkpointing, sobre 4 x A100 40 GB con DeepSpeed ZeRO-2 en paralelo de datos. Se usa el optimizador paged AdamW de 8 bits con tasa de aprendizaje 1e-05, schedule coseno con 3 % de warmup, semilla 0, batch de 4 filas por actualizacion (1 por GPU) y longitud maxima de 4.096 tokens. La perdida se calcula en todos los turnos del asistente de cada fila, de modo que en filas multi-turno cada respuesta es objetivo de entrenamiento.

Los datos combinan 15.678 filas expertas publicadas del dataset osunlp/early-experience (demostraciones humanas de WebShop) con 5.314 filas de reflexion generadas por el propio modelo base. Para generar estas reflexiones, para cada estado experto el modelo base propuso acciones alternativas, cada una se ejecuto en el entorno y el modelo escribio 5 reflexiones con el prompt del articulo (seccion 4.3); se conservo una reflexion si era completa, evitaba las palabras prohibidas del release y llevaba al mismo modelo a la accion experta, usando la primera valida y descartando estados sin ninguna. El total son 20.992 filas, sobre las que el checkpoint publicado corresponde a la actualizacion 5.000 de un schedule de 5.248 (0,95 epocas). Se publican solo los pesos, sin estado del optimizador.

## Capacidades

- Ejecucion de episodios de agente en el entorno WebShop: busqueda de productos, navegacion del catalogo y seleccion de un articulo para satisfacer un objetivo de compra sintetico.
- Razonamiento multi-paso acotado a un maximo de 15 pasos por episodio, segun la configuracion de evaluacion.
- Generacion de texto y respuestas conversacionales heredadas del modelo base Llama 3.2 3B Instruct.
- Capacidad de reflexion sobre acciones alternativas, inducida durante el entrenamiento mediante las filas de reflexion autogeneradas.
- Soporte de tool calling y function calling: no documentado especificamente para este checkpoint; se heredaria, en su caso, del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion en aprendizaje de agentes: reproducir o extender el metodo de "early experience" comparando este checkpoint con el modelo base sin ajustar en el mismo entorno WebShop y con la misma configuracion de evaluacion (256 episodios, semillas 1000+, temperatura 0,4, top-p 1,0).
- Evaluacion de agentes de compra simulada: usar el modelo como politica de referencia en pipelines de evaluacion de agentes sobre el catalogo de 1.000 productos de verl-agent, midiendo tasa de exito y numero de pasos.
- Estudio de self-reflection en entornos interactivos: analizar como las reflexiones generadas por el propio modelo base, filtradas por completitud, palabras prohibidas y consistencia con la accion experta, afectan al comportamiento del agente.
- Generacion de datos de entrenamiento para agentes: emplear los episodios que produce el modelo como fuente de trayectorias adicionales para otros ajustes, dado que opera sobre un entorno con recompensa verificable.
- Baseline en experimentos de ajuste fino completo: servir como punto de comparacion para variantes con LoRA, otras mezclas de datos o distintos schedules, ya que el nombre del checkpoint codifica arm, batch, etiqueta de datos y actualizacion.
- Demostraciones de agentes en entornos con acciones discretas: ilustrar en docencia o divulgacion como un modelo de 3,6B parametros puede encadenar busquedas y selecciones dentro de un catalogo estructurado.

## Benchmarks y rendimiento

| Metrica | Resultado | Configuracion |
|---|---|---|
| Tasa de exito en WebShop | 41,0 % | 256 episodios, semillas 1000+, catalogo de 1.000 productos, maximo 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de proposito general para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia de orden de magnitud para un modelo denso de 3,6B parametros, en bf16 los pesos ocupan aproximadamente 7,2 GB (coincide con el tamano del repo), a los que hay que sumar cache KV y overhead del runtime.
- GPU de entrenamiento utilizadas: 4 x A100 40 GB con DeepSpeed ZeRO-2.
- GPU recomendadas para inferencia: no especificadas por el autor; por tamano, una GPU con al menos 16 GB de VRAM es un punto de partida razonable en bf16, y menos con cuantizacion, aunque no hay datos publicados.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 16-24 GB en bf16 (por ejemplo, RTX 4090), aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: no documentadas para este checkpoint; al ser pesos safetensors de un modelo Llama, serian aplicables runtimes estandar como vLLM, TGI o llama.cpp/Ollama previa conversion, sin garantia del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4_ILSR.5000.5248 | 3,6B | 4.096 tokens (entrenamiento) | Agente WebShop | llama3.2 | Hugging Face, 36 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens (modelo base) | Proposito general | llama3.2 | Hugging Face |
| Otros checkpoints de agente WebShop de patrickamadeus | No disponible | No disponible | Agente WebShop | llama3.2 | Hugging Face (variantes por nombre) |

No se dispone de datos de rendimiento de los modelos comparables en el mismo conjunto de test, por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado para WebShop y su comportamiento fuera de ese entorno no esta documentado; no debe tratarse como un asistente general.
- Evaluacion optimista: no hay conjunto de validacion separado; los checkpoints se comparan sobre el mismo conjunto de test, por lo que la tasa de exito del mejor checkpoint esta sesgada al alza.
- Desajuste entre entrenamiento y test: el entrenamiento usa demostraciones humanas sobre el catalogo completo, mientras que el test usa objetivos sinteticos de validacion de verl-agent sobre un catalogo de 1.000 productos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas de agente puede manifestarse como seleccion de productos inexistentes o acciones invalidas.
- Sesgos: no documentados.
- Idiomas: no documentados; el ajuste se realiza sobre datos de WebShop en ingles presumiblemente, sin confirmacion.
- Licencia: llama3.2, con las restricciones de la licencia comunitaria de Llama 3.2 para uso comercial; deben revisarse sus terminos antes de cualquier despliegue productivo.
- Pesos parciales: el checkpoint corresponde a la actualizacion 5.000 de 5.248, es decir, un schedule incompleto (0,95 epocas), y no incluye estado del optimizador, lo que limita reanudar el entrenamiento tal cual.
- Madurez: 36 descargas y 0 likes en el momento de la consulta; sin pipeline declarado ni idiomas declarados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.5000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Articulo del metodo: Agent Learning via Early Experience (Zhang et al.), arXiv 2510.08558, https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento: osunlp/early-experience, https://huggingface.co/datasets/osunlp/early-experience
- Framework de ajuste: LlamaFactory, https://github.com/hiyouga/LLaMA-Factory
