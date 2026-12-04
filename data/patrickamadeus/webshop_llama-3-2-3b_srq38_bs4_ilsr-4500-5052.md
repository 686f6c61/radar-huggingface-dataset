# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4_ILSR.4500.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4_ILSR.4500.5052 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a tareas de agente en el entorno WebShop, un benchmark de compra simulada en el que el modelo debe navegar un catalogo, seleccionar productos y ejecutar acciones de compra a partir de objetivos en lenguaje natural. Lo desarrolla el usuario patrickamadeus y se publica bajo licencia llama3.2, con 3.606.752.256 parametros en formato safetensors.

El modelo aplica la metodologia "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina demostraciones expertas con reflexiones autogeneradas sobre acciones alternativas ejecutadas en el entorno. El checkpoint liberado corresponde a la actualizacion 4.500 de un calendario de 5.052, es decir, 0,89 epocas sobre 20.207 filas de entrenamiento, y reporta una tasa de exito del 38,3 % en su conjunto de prueba.

Es relevante como ejemplo practico de ajuste fino de un modelo pequeno (3B) para agentes con interaccion multi-turno y contexto de 4.096 tokens, con un pipeline de datos reproducible y una receta de entrenamiento documentada. No es un modelo de proposito general: es un artefacto de investigacion especializado en WebShop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; el contexto nativo de Llama 3.2 es mayor) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en bf16 es convertible a GGUF/AWQ/GPTQ con herramientas estandar |
| Idiomas soportados | no disponibles (el modelo base soporta multilinguismo, pero el ajuste esta orientado a instrucciones en ingles de WebShop) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion causal estandar, y se somete a un ajuste fino completo de todos los parametros en bf16 con gradient checkpointing. El entrenamiento se realizo con LlamaFactory y DeepSpeed ZeRO-2 sobre 4 GPU A100 de 40 GB, con optimizador paged AdamW de 8 bits, learning rate de 1e-05, scheduler coseno con 3 % de warmup, semilla 0 y batch de 4 filas por actualizacion (una por GPU). La perdida se calcula sobre todos los turnos del asistente en cada fila, de modo que en las filas multi-turno cada respuesta es un objetivo.

El conjunto de datos combina 15.678 filas expertas liberadas del dataset osunlp/early-experience (demostraciones humanas de WebShop) con 4.529 filas de reflexion generadas por Qwen3.8-27B. Para cada estado experto, el modelo base propuso acciones alternativas, cada una se ejecuto en el entorno y Qwen3.8-27B (sin modo thinking) redacto tres reflexiones con el prompt de la seccion 4.3 del paper. Una reflexion se conservaba si era completa, evitaba las palabras prohibidas del release y llevaba al modelo base a la accion experta; se usaba la primera valida y se descartaba el estado si ninguna lo era. El checkpoint publicado corresponde a la actualizacion 4.500 de 5.052 (0,89 epocas); solo se incluyen pesos, no el estado del optimizador.

## Capacidades

- Interaccion multi-turno con un entorno de compra simulado (WebShop): busqueda, seleccion de producto y finalizacion de compra.
- Seguimiento de objetivos en lenguaje natural y descomposicion en acciones secuenciales.
- Razonamiento de agente con hasta 15 pasos por episodio en la evaluacion.
- Generacion de texto y comprension de instrucciones heredadas de Llama-3.2-3B-Instruct.
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card; el modelo base lo soporta, pero el ajuste no lo documenta.
- Capacidades multilingues: no documentadas para este ajuste.
- Modo thinking: no disponible.
- Vision o audio: no disponibles.

## Casos de uso

- Investigacion en agentes de compra: reproducir el pipeline de Early Experience sobre WebShop con un modelo de 3B y comparar tasas de exito frente a otros checkpoints del mismo autor.
- Evaluacion de metodologias de reflexion sintetica: usar el modelo como referencia para medir el efecto de las reflexiones generadas por un modelo mayor (Qwen3.8-27B) sobre el comportamiento de un modelo pequeno.
- Prototipado de agentes de navegacion web: el modelo puede integrarse en un bucle de observacion-accion con un entorno simulado para validar logicas de planificacion antes de pasar a modelos mayores.
- Generacion de datos de entrenamiento: sus trayectorias en WebShop pueden servir como datos de imitacion o para filtrar acciones alternativas en experimentos posteriores.
- Benchmarking de infraestructura: al ser un modelo de 3B en bf16, es util para medir throughput y latencia de pipelines de agentes en GPU consumer o en servicios de inferencia.
- Docencia y divulgacion: ejemplo compacto y reproducible de ajuste fino completo con LlamaFactory y DeepSpeed ZeRO-2 para explicar tecnicas de RL implicito y datos sinteticos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop (256 episodios, seeds 1000+, 1.000 productos, max. 15 pasos, temperatura 0,4, top-p 1,0) | Tasa de exito | 38,3 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general en la informacion disponible. El autor advierte que no existe un conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de prueba, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,2 GB de pesos mas overhead de activaciones y cache KV; en la practica, 10-12 GB para inferencia con contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (conversiones no publicadas por el autor).
- GPU recomendadas: A100 40GB u H100 para entrenamiento o inferencia de alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas en bf16, y en tarjetas de 8 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, previa conversion a los formatos correspondientes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4_ILSR.4500.5052 | 3,6B | 4.096 tokens (entrenamiento) | Agente WebShop | llama3.2 | Hugging Face, 31 descargas |
| Llama-3.2-3B-Instruct (base) | 3,2B | 128K tokens (nativo) | Proposito general | llama3.2 | Hugging Face, ampliamente disponible |
| Otros checkpoints del mismo autor (misma familia webshop_Llama-3.2-3B) | 3,6B | 4.096 tokens | Agente WebShop | llama3.2 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de tasas de exito.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado para WebShop y su rendimiento fuera de ese entorno no esta documentado; no debe usarse como asistente general sin evaluacion previa.
- Pesos parciales: corresponde a la actualizacion 4.500 de 5.052, no al final del calendario; el estado del optimizador no se incluye, por lo que reanudar el entrenamiento exacto no es posible con este release.
- Evaluacion optimista: no hay conjunto de validacion separado y los checkpoints se comparan sobre el mismo test, lo que infla la metrica reportada.
- Desajuste entre entrenamiento y prueba: el entrenamiento usa demostraciones humanas sobre el catalogo completo y el test usa objetivos sinteticos sobre un catalogo de 1.000 productos, lo que limita la generalizacion de la tasa de exito.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar acciones o identificadores de producto inexistentes; en un agente real conviene validar las acciones contra el entorno.
- Sesgos: no documentados por el autor; hereda los del modelo base y los del dataset de demostraciones humanas.
- Idiomas: no se documenta soporte multilingue para este ajuste; las instrucciones de WebShop estan en ingles.
- Licencia: llama3.2, con las restricciones de uso comercial y las obligaciones de atribucion de la Llama 3.2 Community License; conviene revisar los terminos antes de un despliegue en produccion.
- Uso en produccion: al ser un artefacto de investigacion con 31 descargas y sin pipeline declarado, no hay garantias de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4_ILSR.4500.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper del metodo: https://arxiv.org/abs/2510.08558
- Framework de entrenamiento: https://github.com/hiyouga/LLaMA-Factory
- Entorno de evaluacion (verl-agent): https://github.com/langfengQ/verl-agent
