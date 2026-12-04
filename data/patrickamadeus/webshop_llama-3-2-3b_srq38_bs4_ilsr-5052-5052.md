# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4_ILSR.5052.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4_ILSR.5052.5052 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct llevado a cabo por el usuario patrickamadeus para la tarea de agente en el entorno WebShop (compra de productos en una tienda simulada mediante lenguaje natural). El modelo no es un asistente generalista, sino un agente especializado que aprende a navegar el catalogo, buscar productos y completar pedidos a partir de instrucciones en lenguaje natural, combinando filas de demostraciones humanas con filas de reflexion generadas por otro modelo (Qwen3.8-27B).

La relevancia del modelo es metodologica: aplica el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) sobre el conjunto de datos osunlp/early-experience, en el que el modelo base propone acciones alternativas, estas se ejecutan en el entorno y un modelo mayor redacta reflexiones sobre los resultados reales que luego se mezclan con los datos expertos para el ajuste fino supervisado. El checkpoint publicado corresponde a la actualizacion 5.052 de un calendario de 5.052 actualizaciones (1,00 epocas sobre 20.207 filas de entrenamiento).

El modelo tiene 3.606.752.256 parametros en formato safetensors, un repositorio de 7,2 GB y una tasa de exito declarada del 41,0 % en un conjunto de prueba de 256 episodios. Se distribuye bajo la licencia llama3.2 y esta pensado para investigacion sobre agentes y aprendizaje por experiencia temprana, no para uso comercial generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, densa) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (el modelo base Llama 3.2 soporta oficialmente 8 idiomas, pero la model card no lo declara) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.600 millones de parametros, y se somete a un ajuste fino completo de todos los parametros en bf16 con gradient checkpointing. El entrenamiento se realizo con LlamaFactory en modo de ajuste fino supervisado (SFT) sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos, optimizador paged AdamW de 8 bits, tasa de aprendizaje 1e-05, calendario coseno con 3 % de warmup, semilla 0, tamano de lote de 4 filas por actualizacion (1 por GPU) y longitud maxima de 4.096 tokens. La perdida se calcula sobre cada turno del asistente en las filas multi-turno.

Los datos de entrenamiento son 20.207 filas en total: 15.678 filas expertas procedentes de demostraciones humanas del conjunto osunlp/early-experience (carpeta `webshop/`) y 4.529 filas de reflexion escritas por Qwen3.8-27B a partir de resultados reales de acciones alternativas del modelo base. El proceso de reflexion consistio en que, para cada estado experto, el modelo base propuso acciones alternativas, cada una se ejecuto en el entorno y Qwen3.8-27B (con modo thinking desactivado) redacto 3 reflexiones con el prompt de la seccion 4.3 del articulo; se conservo una reflexion si era completa, evitaba las palabras prohibidas del release y llevaba al modelo base a la accion experta, usando la primera valida y descartando el estado si ninguna lo era. El conjunto de reflexiones esta publicado en patrickamadeus/early-experience-srr_Qwen3.8-27B. No se aplico RLHF ni DPO; el entrenamiento es exclusivamente SFT.

## Capacidades

- Generacion de texto y razonamiento de agente en el dominio WebShop: interpretar instrucciones de compra, buscar productos, seleccionar opciones y finalizar pedidos.
- Planificacion multi-paso con un maximo de 15 pasos por episodio en el entorno de evaluacion.
- Formato de acciones del entorno WebShop (comandos de busqueda, clic y compra) aprendido de demostraciones humanas.
- Capacidad de reflexion destilada: el modelo ha visto reflexiones sobre consecuencias reales de acciones alternativas, lo que favorece la correccion de decisiones.
- Capacidades generales heredadas del modelo base Llama-3.2-3B-Instruct (generacion, codigo, matematicas basicas), aunque no se han evaluado de forma independiente en esta ficha.
- Soporte de tool calling / function calling: no disponible de forma explicita; el modelo emite acciones del entorno, no llamadas a herramientas genericas.
- Capacidades multilingues: no disponibles en la model card.

## Casos de uso

- Investigacion en aprendizaje por experiencia temprana: reproducir o extender el metodo de Zhang et al. usando este checkpoint como referencia de partida y comparar con el modelo base sin ajustar.
- Evaluacion de agentes en WebShop: servir como baseline ajustado para medir tasas de exito en el entorno de 1.000 productos con objetivos sinteticos, siguiendo el protocolo de verl-agent (semillas 1000+, 15 pasos, temperatura 0,4, top-p 1,0).
- Destilacion de reflexiones: estudiar como influyen las reflexiones generadas por un modelo mayor (Qwen3.8-27B) en el comportamiento de un modelo pequeno de 3B en tareas secuenciales.
- Generacion de datos sinteticos de agente: usar el modelo para producir trayectorias etiquetadas en WebShop que alimenten posteriores ciclos de ajuste o evaluacion.
- Comparacion de metodos de SFT frente a RL: emplear el checkpoint como punto de control para contrastar SFT con reflexiones frente a tecnicas de aprendizaje por refuerzo en el mismo entorno.
- Estudio de robustez y alucinacion en agentes: analizar como un modelo de 3B maneja estados ambiguos del catalogo y cuando falla al seleccionar productos.
- Prototipado de agentes de compra en entornos simulados: validar pipelines de decision antes de trasladarlos a entornos reales con herramientas externas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| WebShop (256 episodios, semillas 1000+) | 41,0 % de tasa de exito | Temperatura 0,4, top-p 1,0, maximo 15 pasos, catalogo de 1.000 productos, objetivos sinteticos |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible. El autor advierte que no existe un conjunto de validacion separado y que los checkpoints se comparan sobre el mismo conjunto de prueba, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas memoria para el contexto (hasta 4.096 tokens) y el estado del runtime; en la practica, entre 8 y 10 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,6-4 GB de pesos; en 4 bits, aproximadamente 2-2,5 GB de pesos.
- GPU recomendadas para entrenamiento o inferencia de referencia: 4 x A100 40GB (configuracion usada en el entrenamiento con DeepSpeed ZeRO-2); una sola A100 40GB o H100 es suficiente para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 (RTX 3060 Ti 8 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090) y en tarjetas con 4-6 GB usando cuantizacion de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al ser un modelo denso de 3B, el despliegue es sencillo en cualquiera de estos runtimes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4_ILSR.5052.5052 | 3,6B | 4.096 tokens | 41,0 % de exito | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128.000 tokens (oficial) | no disponible en esta ficha | llama3.2 | Hugging Face |
| Modelos de agente WebShop de referencia (p. ej. los del paper de Early Experience) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables en la informacion proporcionada; la comparativa con alternativas de la misma categoria queda como no disponible salvo el modelo base.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado exclusivamente para WebShop y su comportamiento fuera de ese entorno no esta evaluado; no debe usarse como asistente generalista.
- Puntuacion optimista: no hay conjunto de validacion separado y los checkpoints se comparan sobre el mismo conjunto de prueba, por lo que el 41,0 % de exito puede sobreestimar el rendimiento real.
- Desajuste entre entrenamiento y prueba: el entrenamiento usa demostraciones humanas sobre el catalogo completo y la prueba usa objetivos sinteticos sobre un catalogo de 1.000 productos, lo que puede introducir sesgos de distribucion.
- Riesgo de alucinacion: como modelo de 3B en tareas secuenciales, puede generar acciones invalidas o productos inexistentes en el catalogo.
- Contexto limitado a 4.096 tokens en entrenamiento, muy inferior a los 128.000 tokens del modelo base; no se ha validado su comportamiento con contextos mas largos.
- Idiomas no declarados: la model card no especifica que idiomas soporta el ajuste fino; se heredan los del modelo base pero sin garantia.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos de la licencia Llama 3.2 antes de cualquier despliegue en produccion.
- Sin estado del optimizador: el repositorio solo contiene pesos, por lo que no es posible reanudar el entrenamiento desde este checkpoint.
- Fecha de creacion futura (2026-12-02) en los metadatos de Hugging Face, lo que sugiere que el repositorio puede ser experimental o de prueba.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4_ILSR.5052.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Conjunto de datos de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Articulo del metodo: https://arxiv.org/abs/2510.08558
- Licencia Llama 3.2: https://llama.meta.com/llama3_2/license/
