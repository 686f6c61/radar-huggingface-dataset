# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4_ILSR.1000.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4_ILSR.1000.5052 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno WebShop, un banco de pruebas de compra online simulada donde el modelo debe navegar un catalogo, buscar productos y completar pedidos a partir de instrucciones en lenguaje natural. Lo publica el usuario patrickamadeus y forma parte de una linea de experimentos sobre aprendizaje por experiencia temprana (early experience) en agentes.

El modelo se entrena con supervisión sobre 20.207 filas: 15.678 demostraciones expertas liberadas por el dataset osunlp/early-experience y 4.529 filas de reflexion generadas por Qwen3.8-27B a partir de resultados reales de acciones alternativas del modelo base. Se trata de un full fine-tune en bf16 con LlamaFactory sobre 4 x A100 40GB, y los pesos publicados corresponden a la actualizacion 1.000 de un calendario de 5.052 (0,20 epocas). El checkpoint declara una tasa de exito del 17,2% en su conjunto de test.

Su relevancia es acotada: no es un modelo de proposito general, sino un artefacto de investigacion reproducible para estudiar como inyectar reflexiones sinteticas en el entrenamiento de agentes con modelos pequenos. La licencia Llama 3.2 condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 (3,6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento; el contexto nativo de Llama 3.2 3B es mayor, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible en la model card; al ser pesos safetensors en bf16, son convertibles a GGUF/AWQ mediante herramientas externas |
| Idiomas soportados | no disponibles (heredados de Llama 3.2 Instruct, sin evaluacion especifica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion causal estandar y RoPE. El ajuste es completo (todos los parametros, no LoRA) en bf16 con gradient checkpointing, usando LlamaFactory y DeepSpeed ZeRO-2 en 4 x A100 40GB con paralelismo de datos. El optimizador es paged AdamW de 8 bits, learning rate 1e-05, schedule coseno con 3% de warmup, semilla 0 y batch efectivo de 4 filas por actualizacion (1 por GPU), con longitud maxima de 4.096 tokens. La perdida se calcula sobre todos los turnos del asistente en filas multi-turno.

Los datos combinan demostraciones humanas del dataset osunlp/early-experience (15.678 filas expertas) con 4.529 reflexiones sinteticas: para cada estado experto, el modelo base propuso acciones alternativas, se ejecutaron en el entorno y Qwen3.8-27B (sin modo thinking) redacto tres reflexiones siguiendo el prompt de la seccion 4.3 del paper de referencia; se conservo la primera que fuera completa, evitara las palabras prohibidas del release y llevara al modelo base a la accion experta. El metodo subyacente es Agent Learning via Early Experience (Zhang et al., arXiv 2510.08558). No se aplico RLHF ni DPO; es supervision pura sobre trayectorias.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Instruct.
- Ejecucion de tareas de agente en el entorno WebShop: busqueda de productos, navegacion por resultados, seleccion de variantes y finalizacion de compra.
- Formato de acciones estructuradas propio del entorno (comandos de busqueda y clic), aprendido de las demostraciones.
- Razonamiento multi-paso dentro de un episodio de hasta 15 pasos.
- Seguimiento de instrucciones multi-turno con perdida sobre cada respuesta del asistente.
- Capacidades multilingues: no evaluadas; se asumen las del modelo base, sin garantia.
- Tool calling y function calling genericos: no documentados en la model card.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion en aprendizaje de agentes: sirve como checkpoint intermedio reproducible para comparar estrategias de inyeccion de reflexiones sinteticas frente a supervision pura con demostraciones expertas.
- Reproduccion de experimentos: los metadatos de entrenamiento (framework, hiperparametros, hardware, semilla) permiten replicar el ajuste y validar la tasa de exito declarada del 17,2%.
- Evaluacion de agentes en WebShop: util como linea base de un modelo de 3,6B en el benchmark, con el protocolo de test documentado (256 episodios, semillas 1000+, 15 pasos, temperatura 0,4).
- Estudio de destilacion de reflexiones: el pipeline con Qwen3.8-27B como generador de reflexiones y el modelo base como filtro es reutilizable para otros entornos con recompensa verificable.
- Prototipado de agentes de compra en entornos simulados: permite iterar sobre prompts y formatos de accion sin coste de API, aunque con tasas de exito bajas.
- Analisis de fallos en planificacion: al ser un checkpoint temprano (0,20 epocas), es util para estudiar modos de error en las primeras fases del entrenamiento de agentes.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop (256 episodios, catalogo de 1.000 productos, max. 15 pasos, temp. 0,4, top-p 1,0) | Tasa de exito | 17,2% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que no existe conjunto de validacion separado y que los checkpoints se comparan sobre el mismo test, por lo que la cifra del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 7,2 GB solo de pesos; con cache KV para 4.096 tokens, entre 9 y 11 GB en funcion del batch.
- VRAM en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (conversion no publicada por el autor).
- GPU recomendadas: A100 40GB u H100 para entrenamiento o inferencia de alto throughput; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16 con batch moderado.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 y en tarjetas de 8 GB con cuantizacion de 4 u 8 bits.
- Despliegue: compatible con vLLM, TGI, llama.cpp y Ollama tras conversion a los formatos correspondientes; el repositorio solo distribuye safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38 (este) | 3,6B | 4.096 (entrenamiento) | Agente WebShop | llama3.2 | Hugging Face, 29 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (nativo) | Proposito general | llama3.2 | Hugging Face, ampliamente extendido |
| Checkpoints previos del mismo autor (mismo esquema de nombre) | 3,6B | 4.096 | Agente WebShop | llama3.2 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en el entorno WebShop dentro de la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Tasa de exito baja (17,2%) en el benchmark objetivo: no es adecuado para produccion real de agentes de compra.
- Checkpoint intermedio: corresponde a la actualizacion 1.000 de 5.052, con solo 0,20 epocas completadas; el modelo no ha terminado su calendario de entrenamiento.
- Evaluacion optimista: no hay conjunto de validacion separado y los checkpoints se comparan sobre el mismo test.
- Desajuste entre entrenamiento y test: las filas de entrenamiento provienen de demostraciones humanas sobre el catalogo completo, mientras que el test usa objetivos sinteticos de verl-agent sobre 1.000 productos.
- Dependencia del entorno: el formato de acciones esta ligado a WebShop; fuera de el, el comportamiento no esta garantizado.
- Sesgos: no documentados; hereda los del modelo base y los del dataset de demostraciones.
- Alucinacion: riesgo presente en la generacion de acciones y en la seleccion de productos inexistentes, sin evaluacion especifica.
- Idiomas: sin evaluacion; el entrenamiento es presumiblemente en ingles por el dataset de origen.
- Licencia: Llama 3.2 impone restricciones de uso comercial, obligaciones de atribucion y politicas de uso aceptable que deben revisarse antes de cualquier despliegue.
- Estado del optimizador no incluido: no es posible reanudar el entrenamiento exactamente desde este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4_ILSR.1000.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper del metodo: https://arxiv.org/abs/2510.08558
- Framework de entrenamiento: https://github.com/hiyouga/LLaMA-Factory
