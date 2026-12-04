# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.4500.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4_ILSR.4500.5248 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno WebShop, un banco de pruebas de compra electronica simulada. Lo desarrolla el usuario patrickamadeus y se publica bajo la licencia Llama 3.2. El modelo no es un asistente generalista: es un checkpoint intermedio (actualizacion 4.500 de una programacion de 5.248) entrenado para emitir acciones validas dentro de WebShop, combinando demostraciones humanas con reflexiones generadas por el propio modelo base.

La relevancia es metodologica: implementa el enfoque "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que mezcla filas de demostracion experta con filas de reflexion autogeneradas a partir de resultados reales de acciones alternativas ejecutadas en el entorno. El checkpoint alcanza una tasa de exito del 37,1% en un conjunto de prueba de 256 episodios.

Al tratarse de un fine-tune de Llama-3.2-3B-Instruct, hereda la arquitectura transformer decoder-only de 3.606.752.256 parametros del modelo base, con contexto de entrenamiento limitado a 4.096 tokens. El repositorio ocupa 7,2 GB y contiene unicamente pesos en safetensors, sin estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; contexto nativo del modelo base no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.606 millones de parametros. El ajuste fino es completo (todos los parametros), en bf16, con gradient checkpointing, usando LlamaFactory para supervised fine-tuning y DeepSpeed ZeRO-2 sobre 4 GPU A100 de 40 GB en paralelo de datos. El optimizador es paged AdamW de 8 bits con learning rate 1e-05, programacion coseno con 3% de warmup y semilla 0. El lote es de 4 filas por actualizacion (una por GPU) y la longitud maxima es de 4.096 tokens. La perdida se calcula sobre cada turno del asistente en filas multiturno.

El conjunto de entrenamiento consta de 20.992 filas: 15.678 filas expertas liberadas del dataset osunlp/early-experience (demostraciones humanas) y 5.314 filas de reflexion escritas por el propio modelo base. Para generar estas reflexiones, para cada estado experto el modelo base propuso acciones alternativas, cada una se ejecuto en el entorno y el modelo escribio 5 reflexiones con el prompt del articulo (seccion 4.3); se conservo una reflexion si era completa, evitaba las palabras prohibidas del release y llevaba al mismo modelo a la accion experta. El checkpoint publicado corresponde a la actualizacion 4.500 de 5.248 (0,86 epocas sobre las 20.992 filas); no se incluye el estado del optimizador.

## Capacidades

- Ejecucion de acciones dentro del entorno WebShop (busqueda de productos, seleccion de articulos, compra) mediante generacion de texto estructurado.
- Razonamiento de agente de multiples pasos: hasta 15 pasos por episodio en la evaluacion.
- Generacion de reflexiones sobre resultados de acciones alternativas (capacidad inducida por el entrenamiento con early experience).
- Aprendizaje por imitacion de demostraciones humanas combinado con auto-reflexion.
- Generacion de texto general heredada del modelo base Llama-3.2-3B-Instruct (no evaluada en esta ficha).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking: no disponibles.

## Casos de uso

- Investigacion en aprendizaje de agentes: reproducir el experimento de "Agent Learning via Early Experience" sobre WebShop usando este checkpoint como referencia de la rama SRreal con lote 4.
- Punto de partida para ajustes posteriores: al ser un checkpoint intermedio (4.500 de 5.248 actualizaciones), sirve para estudiar la curva de aprendizaje y comparar con el checkpoint final.
- Evaluacion de agentes en entornos simulados de comercio electronico: medir tasa de exito en episodios sinteticos con el protocolo de validacion de verl-agent (semillas 1000+, 1.000 productos, maximo 15 pasos, temperatura 0,4, top-p 1,0).
- Ablacion de estrategias de datos: comparar el efecto de mezclar reflexiones autogeneradas con filas expertas frente a entrenar solo con demostraciones.
- Estudio de fidelidad de reflexiones: analizar si las reflexiones que superan el filtro de palabras prohibidas y de consistencia con la accion experta correlacionan con mejor tasa de exito.
- Base para experimentos de destilacion o imitacion en dominios de decision secuencial con recompensa escasa.
- Analisis de robustez ante objetivos sinteticos: el desajuste entre objetivos de prueba sinteticos y demostraciones humanas sobre el catalogo completo permite estudiar generalizacion fuera de distribucion.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tasa de exito (success rate) | 37,1% | 256 episodios, semillas 1000+, catalogo de 1.000 productos, maximo 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que no existe conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de prueba, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- Entrenamiento: 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 y gradient checkpointing en bf16.
- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas memoria para el contexto (hasta 4.096 tokens) y el estado de inferencia; en la practica se recomienda al menos 10-12 GB en bf16.
- Cuantizacion: el repositorio solo publica safetensors; no se han publicado versiones GGUF ni cuantizadas. Para desplegar en GPU de consumo habria que convertir los pesos a 8 o 4 bits con herramientas externas.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en bf16 sin cuantizar; RTX 4090 (24 GB) y RTX 3090 (24 GB) pueden alojar el modelo en bf16 o fp16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16/fp16; en 8 bits cabria en tarjetas de 8-10 GB, aunque esa cuantizacion no esta publicada.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama tras conversion a GGUF; el formato safetensors es compatible directamente con transformers y vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4_ILSR.4500.5248 | 3.606 M | 4.096 (entrenamiento) | Agente WebShop | llama3.2 | Hugging Face, 33 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3.606 M | contexto nativo del base | Asistente general | llama3.2 | Hugging Face |
| Otros checkpoints de la misma serie (ramas y actualizaciones del autor) | 3.606 M | 4.096 (entrenamiento) | Agente WebShop | llama3.2 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de tasas de exito.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualizacion 4.500 de 5.248; no es el modelo final de la programacion.
- Evaluacion optimista: no hay conjunto de validacion separado y los checkpoints se comparan sobre el mismo conjunto de prueba, por lo que el 37,1% de tasa de exito esta sesgado al alza.
- Desajuste de distribucion: el entrenamiento usa demostraciones humanas sobre el catalogo completo, mientras que la prueba usa objetivos sinteticos de verl-agent sobre un catalogo de 1.000 productos.
- Especializacion estrecha: el modelo esta ajustado para WebShop; su comportamiento como asistente general no se ha evaluado y puede degradarse respecto al modelo base.
- Sesgos conocidos: no disponible en la informacion proporcionada; hereda los del modelo base Llama-3.2-3B-Instruct.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; en entornos de agente puede manifestarse como acciones invalidas o seleccion de productos inexistentes.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso comercial y de atribucion ("Built with Llama"); revisar los terminos antes de uso en produccion.
- Idiomas: no disponible; el entrenamiento se realiza sobre WebShop, predominantemente en ingles.
- Formato: solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones oficiales, lo que limita el despliegue en hardware modesto sin conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.4500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Articulo de referencia: Agent Learning via Early Experience (Zhang et al., arXiv 2510.08558), https://arxiv.org/abs/2510.08558
- Dataset: osunlp/early-experience, https://huggingface.co/datasets/osunlp/early-experience
- Framework de entrenamiento: LlamaFactory, https://github.com/hiyouga/LLaMA-Factory
- Entorno de evaluacion: verl-agent, https://github.com/langfengQ/verl-agent
