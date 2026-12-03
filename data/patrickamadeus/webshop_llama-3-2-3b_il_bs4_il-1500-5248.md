# patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.1500.5248

## Resumen

webshop_Llama-3.2-3B_IL_bs4_IL.1500.5248 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus para la tarea de agente en WebShop, un entorno de compra simulada donde un agente debe navegar por un catalogo de productos y completar objetivos sinteticos. El modelo se entrena mediante aprendizaje por imitacion (imitation learning) sobre las filas expertas del conjunto de datos osunlp/early-experience, en el marco del metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558).

Se trata de un checkpoint intermedio: los pesos corresponden a la actualizacion 1.500 de un calendario de 5.248 actualizaciones, lo que equivale a 0,38 epocas sobre 15.678 filas de entrenamiento. El autor publica unicamente los pesos, sin el estado del optimizador, y reporta una tasa de exito del 10,9% en su conjunto de prueba de 256 episodios. El modelo tiene 3.606.752.256 parametros y un repositorio de 7,2 GB en formato safetensors.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de un agente de navegacion web entrenado con aprendizaje por imitacion sobre un modelo base pequeno, y como punto de partida para experimentos de "early experience" en entornos de comercio electronico. No es un modelo de proposito general ni un asistente conversacional; es un artefacto de investigacion orientado a una unica tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (hereda el modelo base, sin evaluacion especifica) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Framework de entrenamiento | LlamaFactory (supervised fine-tuning, bf16, gradient checkpointing) |
| Hardware de entrenamiento | 4 x A100 40GB, DeepSpeed ZeRO-2 |
| Optimizador | paged AdamW 8-bit, lr 1e-05, cosine con 3% warmup, seed 0 |
| Batch | 4 filas por actualizacion (1 por GPU) |
| Checkpoint | actualizacion 1.500 de 5.248 |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only de 3.606 millones de parametros con atencion causal estandar y tokenizador de Llama 3. El ajuste fino es completo (todos los parametros, no LoRA ni adaptadores), en precision bf16 con gradient checkpointing, distribuido en 4 A100 de 40 GB mediante DeepSpeed ZeRO-2 en paralelo de datos. La perdida se calcula sobre cada turno del asistente en las filas multi-turno, de modo que cada respuesta del agente es un objetivo de entrenamiento.

Los datos provienen de las filas expertas liberadas en osunlp/early-experience (subdirectorio webshop/), derivadas de demostraciones humanas sobre el catalogo completo de WebShop: 15.678 filas. El checkpoint publicado corresponde a la actualizacion 1.500 de 5.248, es decir, 0,38 epocas. No se aplica RLHF ni DPO en esta fase; el metodo es aprendizaje por imitacion puro sobre trayectorias expertas. El nombre del artefacto codifica el esquema `<benchmark>_<model>_<arm>_bs<batch>_<data label>.<update>.<scheduled updates>`.

## Capacidades

- Navegacion de entornos WebShop: busqueda de productos, seleccion de resultados y ejecucion de acciones de compra dentro del entorno.
- Generacion de acciones de agente multi-paso: el modelo produce la siguiente accion dado el historial de observaciones y acciones, con un maximo de 15 pasos por episodio en la evaluacion.
- Razonamiento orientado a objetivos sinteticos: interpreta una descripcion de producto objetivo y planifica la secuencia de acciones para alcanzarla.
- Aprendizaje por imitacion de demostraciones humanas: reproduce patrones de navegacion observados en las trayectorias expertas.
- Capacidades heredadas del modelo base (generacion de texto, codigo, matematicas, tool calling basico) presentes pero no evaluadas ni garantizadas tras el ajuste fino.
- Capacidades multilingues: no disponibles; no se documenta evaluacion por idioma.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion en agentes web: usar el checkpoint como linea base reproducible de aprendizaje por imitacion en WebShop para comparar con metodos de RL o "early experience". Su tasa de exito del 10,9% sirve como referencia cuantitativa.
- Entrenamiento de agentes de compra simulada: el modelo puede integrarse en pipelines de evaluacion de agentes que operan sobre catalogos de productos con objetivos sinteticos, midiendo tasa de exito por episodio.
- Estudio de checkpoints intermedios: al ser la actualizacion 1.500 de 5.248, permite analizar la evolucion del rendimiento a lo largo del calendario de entrenamiento y la relacion entre epocas y tasa de exito.
- Reproduccion de experimentos: el autor documenta framework, hiperparametros, hardware y datos, lo que facilita replicar el ajuste fino con LlamaFactory y DeepSpeed ZeRO-2 en 4 A100.
- Generacion de trayectorias sinteticas: el modelo puede producir secuencias de acciones que, filtradas por exito, alimenten tecnicas de destilacion o aprendizaje por refuerzo sobre el propio entorno.
- Analisis de fallos en navegacion: al tener una tasa de exito baja y conocida, es util para estudiar modos de error tipicos (busquedas erroneas, seleccion de producto incorrecto) en agentes de talla pequena.

## Benchmarks y rendimiento

El unico dato publicado por el autor es la tasa de exito en su conjunto de prueba.

| Metrica | Valor | Condiciones |
|---|---|---|
| Tasa de exito en WebShop | 10,9% | 256 episodios, semillas 1000+, catalogo de 1.000 productos, objetivos sinteticos, maximo 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. El autor advierte que no existe conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de prueba, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas cache KV y overhead; en la practica unos 10-12 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: unos 4-5 GB; en 4 bits: unos 2,5-3 GB (estimaciones a partir del numero de parametros, no documentadas por el autor).
- GPU recomendadas: A100 40GB u H100 para servir en bf16 con paralelismo; RTX 4090 (24 GB) para inferencia en bf16 sin problemas; RTX 3090/4080 (16-24 GB) tambien viable.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16, y en 8 GB o mas con cuantizacion de 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2, aunque el autor solo publica safetensors y no proporciona versiones GGUF. Para usarlo en llama.cpp u Ollama habria que convertir los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IL_bs4_IL.1500.5248 | 3,6B | 4.096 | Agente WebShop (imitation learning) | llama3.2 | Hugging Face, 40 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Asistente general | llama3.2 | Hugging Face, ampliamente disponible |
| Otros checkpoints del mismo autor (mismo esquema de nombre) | 3,6B | 4.096 | Agente WebShop | llama3.2 | Hugging Face, no disponibles en la informacion proporcionada |

No se dispone de datos de rendimiento de alternativas comparables en WebShop dentro de la informacion proporcionada, por lo que no es posible una comparacion cuantitativa de tasa de exito.

## Limitaciones y advertencias

- Tasa de exito baja: 10,9% en el conjunto de prueba del autor, insuficiente para uso en produccion real de compras o navegacion.
- Checkpoint intermedio: solo 0,38 epocas de un calendario de 5.248 actualizaciones; el modelo no ha completado el entrenamiento previsto.
- Evaluacion optimista: no hay conjunto de validacion separado; los checkpoints se comparan sobre el mismo conjunto de prueba, lo que infla la puntuacion del mejor checkpoint.
- Desajuste entre entrenamiento y prueba: el entrenamiento usa demostraciones humanas sobre el catalogo completo, mientras que la prueba usa objetivos sinteticos sobre un catalogo de 1.000 productos.
- Sesgos: no documentados; al derivar de demostraciones humanas y del modelo base, puede heredar sesgos de ambos.
- Riesgo de alucinacion: alto en tareas fuera de WebShop; el ajuste fino no preserva necesariamente las capacidades conversacionales del modelo base.
- Limitaciones de idioma: no se documenta evaluacion multilingue; el entorno WebShop es en ingles.
- Restricciones de licencia: Llama 3.2 Community License; el uso comercial esta sujeto a los terminos de Meta, incluidos requisitos de atribucion y restricciones para entidades con mas de 700 millones de usuarios mensuales.
- Solo se publican pesos, sin estado del optimizador, lo que impide reanudar el entrenamiento desde este checkpoint.
- No se proporcionan versiones cuantizadas ni formatos GGUF; la conversion corre a cargo del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.1500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Conjunto de datos: https://huggingface.co/datasets/osunlp/early-experience
- Paper del metodo: Zhang et al., "Agent Learning via Early Experience", arXiv 2510.08558 (https://arxiv.org/abs/2510.08558)
- Entorno WebShop: https://github.com/princeton-nlp/WebShop
- Framework de entrenamiento: https://github.com/hiyouga/LLaMA-Factory
