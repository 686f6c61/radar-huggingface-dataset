# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.2500.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4_ILSR.2500.5248 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus. El modelo está especializado en actuar como agente en el entorno WebShop, un benchmark de compras online donde el agente debe navegar un catálogo de productos, buscar artículos y completar pedidos a partir de instrucciones en lenguaje natural. El nombre del repositorio codifica la receta: variante de self-reflection (SRreal), batch size 4, integración de reflexiones con filas expertas (ILSR), checkpoint en la actualización 2.500 de una programación de 5.248.

La relevancia del modelo es fundamentalmente metodológica: implementa el enfoque "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), en el que un modelo base genera reflexiones sobre acciones alternativas ejecutadas realmente en el entorno, y esas reflexiones se mezclan con las demostraciones humanas expertas para el entrenamiento supervisado. No es un modelo de propósito general ni un lanzamiento de un laboratorio: es un artefacto de investigación reproducible que documenta una receta concreta de entrenamiento de agentes.

Arquitectura transformer decoder-only de la familia Llama 3.2, con 3.606.752.256 parámetros totales, contexto de entrenamiento de 4.096 tokens y licencia Llama 3.2. El checkpoint publicado corresponde a un estado intermedio del entrenamiento (0,48 épocas sobre 20.992 filas), con un success rate del 12,5% en el conjunto de test descrito por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento); contexto nativo de Llama 3.2 3B Instruct: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en bf16; no se documentan versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible (heredados del modelo base, no documentados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (tamano del repo: 7,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.600 millones de parametros, y se somete a un ajuste fino completo de todos los parametros en bf16 con gradient checkpointing. El entrenamiento se realizo con LlamaFactory en modo supervisado (SFT), sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelismo de datos. El optimizador es paged AdamW de 8 bits con learning rate 1e-05, programacion coseno con 3% de warmup y semilla 0. El batch es de 4 filas por actualizacion (una por GPU) y la longitud maxima de secuencia es de 4.096 tokens. La perdida se calcula sobre cada turno del asistente en las filas multi-turno, de modo que cada respuesta es un objetivo de entrenamiento.

El dataset combina 15.678 filas expertas liberadas del conjunto osunlp/early-experience (demostraciones humanas del entorno WebShop) con 5.314 filas de reflexion generadas por el propio modelo base. El proceso de reflexion, descrito en la seccion 4.3 del paper de referencia, funciona asi: para cada estado experto, el modelo base propone acciones alternativas, cada una se ejecuta realmente en el entorno, y el modelo escribe cinco reflexiones con el prompt del paper. Una reflexion se conserva solo si es completa, evita las palabras prohibidas del release y lleva al mismo modelo a la accion experta; se usa la primera que cumple los criterios y se descarta el estado si ninguna los cumple. El checkpoint publicado corresponde a la actualizacion 2.500 de una programacion de 5.248, es decir, 0,48 epocas sobre las 20.992 filas totales. Solo se publican los pesos, no el estado del optimizador.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base Llama-3.2-3B-Instruct.
- Actuacion como agente en el entorno WebShop: interpretar instrucciones de compra, emitir acciones de busqueda y navegacion sobre un catalogo de productos y completar pedidos.
- Razonamiento multi-paso con un maximo de 15 pasos por episodio en la evaluacion.
- Formato de accion orientado a entorno (observacion-accion) propio de los agentes WebShop.
- Capacidad de auto-reflexion sobre acciones alternativas, adquirida mediante las filas de reflexion del entrenamiento.
- Soporte de tool calling y function calling generico: no documentado especificamente para este checkpoint; el modelo base lo soporta, pero el ajuste fino esta orientado a WebShop.
- Capacidades multilingues: no documentadas.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Investigacion en aprendizaje de agentes: reproducir y extender la receta "Agent Learning via Early Experience" comparando este checkpoint con el modelo base y con variantes sin reflexiones, gracias a que el nombre del repositorio codifica todos los hiperparametros.
- Evaluacion de agentes en WebShop: usar el checkpoint como baseline entrenado para medir success rate en el entorno de 1.000 productos con objetivos sinteticos, con la configuracion de test documentada (256 episodios, semillas 1000+, temperatura 0,4, top-p 1,0).
- Estudio de self-reflection en entornos ejecutables: analizar como las reflexiones generadas por el propio modelo a partir de resultados reales de acciones alternativas afectan a la politica aprendida.
- Generacion de datos sinteticos de agente: emplear el modelo para producir trayectorias de navegacion de compras que sirvan como datos de arranque en frio para otros entrenamientos.
- Prototipado de asistentes de compra acotados: en un entorno controlado con catalogo cerrado, el modelo puede gestionar busquedas y seleccion de productos dentro de su ventana de 4.096 tokens.
- Docencia y divulgacion: ejemplo completo y trazable de un pipeline de SFT con LlamaFactory, DeepSpeed ZeRO-2 y datos mixtos expertos/reflexion, util para cursos de agentes y RL aplicado.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuracion |
|---|---|---|
| WebShop success rate | 12,5% | 256 episodios, semillas 1000+, catalogo de 1.000 productos, objetivos sinteticos, maximo 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general en la informacion disponible. El autor advierte que no existe un conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para secuencias cortas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: A100 40GB u 80GB para entrenamiento o inferencia de alto throughput; el entrenamiento documentado uso 4 x A100 40GB.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 y tarjetas con 12 GB o mas en bf16; en 8 GB con cuantizacion de 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son viables tras convertir los pesos safetensors a GGUF; el autor no publica artefactos de despliegue.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4_ILSR.2500.5248 | 3,6B | 4.096 (entrenamiento) | Agente WebShop con self-reflection | llama3.2 | Hugging Face, 33 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (nativo) | Proposito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Checkpoints de la misma receta (otras actualizaciones y variantes) | 3,6B | 4.096 | Agente WebShop | llama3.2 | Repositorios del mismo autor, no listados en la informacion disponible |

La comparacion con modelos de proposito general no es directa: este checkpoint esta ajustado para un entorno concreto y su rendimiento fuera de WebShop no esta documentado. Frente al modelo base, la diferencia medible es la especializacion en el formato de accion del entorno, a costa de un contexto de entrenamiento mucho menor (4.096 frente a los 128K nativos de Llama 3.2 3B Instruct).

## Limitaciones y advertencias

- El success rate del 12,5% es bajo en terminos absolutos y corresponde a un checkpoint intermedio (actualizacion 2.500 de 5.248), no al modelo final de la programacion.
- La puntuacion es optimista: no hay conjunto de validacion separado y los checkpoints se comparan sobre el mismo test.
- Desajuste entre entrenamiento y test: el entrenamiento usa demostraciones humanas sobre el catalogo completo, mientras que el test usa objetivos sinteticos sobre un catalogo de 1.000 productos.
- El modelo esta especializado en WebShop; su rendimiento en tareas generales de lenguaje o codigo puede degradarse respecto al modelo base.
- Riesgo de alucinacion en la generacion de acciones y en la seleccion de productos, especialmente fuera de la distribucion del entorno de entrenamiento.
- Sesgos conocidos: no documentados en la model card; hereda los del modelo base Llama 3.2.
- Limitaciones de idioma: no documentadas; el entrenamiento se realizo presumiblemente en ingles (WebShop es un benchmark en ingles), aunque no se explicita.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y de atribucion; debe revisarse la politica de la licencia de Meta antes de cualquier despliegue en produccion.
- Solo se publican pesos, no el estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde este checkpoint.
- Contexto limitado a 4.096 tokens en entrenamiento, insuficiente para conversaciones o catalogos extensos.
- No hay datos de benchmarks de proposito general, por lo que no puede evaluarse su calidad fuera del entorno WebShop.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.2500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper de referencia: Agent Learning via Early Experience (Zhang et al.), arXiv 2510.08558, https://arxiv.org/abs/2510.08558
- Dataset: osunlp/early-experience, https://huggingface.co/datasets/osunlp/early-experience
- Framework de entrenamiento: LlamaFactory, https://github.com/hiyouga/LLaMA-Factory
- Entorno de evaluacion: verl-agent, https://github.com/volcengine/verl
- Benchmark WebShop: https://webshop-pnlp.github.io/
