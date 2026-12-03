# patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.4000.5248

## Resumen

webshop_Llama-3.2-3B_IL_bs4_IL.4000.5248 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno WebShop, un benchmark de compra electronica simulada en el que el modelo debe navegar un catalogo, buscar productos y completar pedidos a partir de instrucciones en lenguaje natural. Lo desarrolla el usuario patrickamadeus y se publica bajo la licencia comunitaria llama3.2.

El modelo se entrena mediante aprendizaje por imitacion sobre las filas de experto del dataset osunlp/early-experience (webshop/), es decir, sobre demostraciones humanas. Se trata de un fine-tune de parametros completos en bf16 con LlamaFactory, no de un adaptador LoRA, y los pesos publicados corresponden a la actualizacion 4.000 de un calendario de 5.248 (aproximadamente 1,02 epocas sobre 15.678 filas de entrenamiento).

Su relevancia es acotada y experimental: sirve como referencia reproducible de un agente de talla 3B entrenado con la metodologia "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), con una tasa de exito declarada del 35,2% en el conjunto de prueba del autor. No es un modelo de proposito general ni un asistente conversacional; es un artefacto de investigacion para el entorno WebShop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponible (heredados de Llama-3.2-3B-Instruct; el entrenamiento es en ingles por el entorno WebShop) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.606 millones de parametros con atencion causal estandar y tokenizador Llama 3. El ajuste es de parametros completos en bf16 con gradient checkpointing, usando LlamaFactory para el supervised fine-tuning. El entrenamiento se ejecuto en 4 x A100 de 40 GB con DeepSpeed ZeRO-2 en paralelismo de datos, optimizador paged AdamW de 8 bits, learning rate 1e-05, calendario coseno con 3% de warmup y semilla 0. El lote es de 4 filas por actualizacion (una por GPU) con longitud maxima de 4.096 tokens, y la perdida se calcula sobre cada turno del asistente en filas multiturno.

Los datos son las 15.678 filas de experto publicadas del dataset osunlp/early-experience (webshop/), derivadas de demostraciones humanas sobre el catalogo completo. El checkpoint publicado corresponde a la actualizacion 4.000 de 5.248 programadas, es decir, 1,02 epocas. No se incluye el estado del optimizador. La evaluacion se hace sobre 256 episodios generados como en la validacion de verl-agent (semillas 1000+), con un catalogo WebShop de 1.000 productos y objetivos sinteticos, maximo 15 pasos, temperatura 0,4 y top-p 1,0. No hay conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de prueba, por lo que la puntuacion del mejor checkpoint es optimista.

## Capacidades

- Navegacion de entornos WebShop: busqueda de productos, seleccion de resultados y finalizacion de compra mediante acciones estructuradas.
- Razonamiento multi-paso dentro de un episodio de hasta 15 pasos.
- Generacion de texto y seguimiento de instrucciones heredados del modelo base Llama-3.2-3B-Instruct.
- Comprension de instrucciones de compra en lenguaje natural (objetivos sinteticos en ingles).
- Soporte de tool calling / function calling: no disponible de forma especifica en este fine-tune (el modelo base lo soporta, pero el ajuste no lo refuerza).
- Capacidades de agente general fuera de WebShop: no verificadas.
- Vision y audio: no soportados.
- Modo thinking explicito: no disponible.

## Casos de uso

- Investigacion en agentes de compra simulada: el modelo sirve como punto de partida reproducible para comparar metodos de aprendizaje por imitacion frente a RL en WebShop, gracias a que el checkpoint y la receta estan documentados.
- Evaluacion de tecnicas de early experience: permite medir el efecto de entrenar sobre filas de experto antes de pasar a refuerzo, usando la tasa de exito del 35,2% como linea base.
- Generacion de trayectorias sinteticas: puede producir secuencias de acciones en WebShop que sirvan como datos de arranque para otros agentes o para analisis de errores.
- Estudio de robustez ante objetivos sinteticos: util para analizar como generaliza un agente 3B entrenado con demostraciones humanas a instrucciones generadas automaticamente.
- Baseline en pipelines de evaluacion de agentes: integrable en frameworks tipo verl-agent para comparar checkpoints y configuraciones de decodificacion.
- Analisis de coste y latencia de agentes pequenos: al caber en una sola GPU, permite experimentar con muchos episodios sin infraestructura grande.
- Docencia y prototipado de agentes: ejemplo completo de fine-tune de parametros completos con LlamaFactory y DeepSpeed ZeRO-2 sobre un benchmark conocido.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tasa de exito en WebShop | 35,2% | 256 episodios, catalogo de 1.000 productos, objetivos sinteticos, max. 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La cifra del 35,2% es la del checkpoint publicado y procede de un conjunto de prueba usado tambien para seleccionar checkpoint, por lo que es optimista.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos de 4.096 tokens.
- VRAM en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no se publican pesos cuantizados, habria que generarlos).
- GPU recomendadas: A100 40GB o H100 para reproducir el entrenamiento (4 x A100 40GB); para inferencia basta una RTX 4090, RTX 3090, L4 o incluso una RTX 3060 de 12 GB en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en 4-6 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama y transformers con accelerate.
- Latencia y throughput: no disponibles. Al ser un modelo de 3B en una sola GPU, se espera un throughput alto, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IL_bs4_IL.4000.5248 | 3,6B | 4.096 | Agente WebShop | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (modelo base) | Asistente general | llama3.2 | Hugging Face |
| Agentes WebShop de referencia (verl-agent, early-experience) | variable | variable | Agente WebShop | no disponible | Repos de investigacion |

La comparacion directa con otros agentes WebShop no es posible con los datos disponibles: no se publican tasas de exito de las alternativas en las mismas condiciones. Frente al Llama-3.2-3B-Instruct original, este fine-tune sacrifica generalidad y ventana de contexto en favor de la tarea de agente.

## Limitaciones y advertencias

- Especifico de WebShop: fuera de ese entorno el modelo puede degradar su comportamiento respecto al base; no debe usarse como asistente general sin evaluacion previa.
- Puntuacion optimista: el 35,2% se obtiene sobre el mismo conjunto usado para comparar checkpoints, sin validacion independiente.
- Desajuste entre entrenamiento y prueba: el entrenamiento usa demostraciones humanas sobre el catalogo completo y la prueba objetivos sinteticos sobre 1.000 productos, lo que limita la extrapolacion.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede inventar acciones, productos o pasos no validos en el entorno.
- Idiomas: no hay informacion sobre capacidades multilingues del fine-tune; el entrenamiento es en ingles.
- Contexto limitado a 4.096 tokens en entrenamiento, aunque el base soporta 128K.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos de la Llama 3.2 Community License antes de cualquier despliegue productivo.
- Sin estado del optimizador ni pesos cuantizados publicados; solo safetensors en bf16.
- Uso previsto de investigacion: no hay evidencia de validacion en produccion ni de robustez ante distribuciones distintas de WebShop.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.4000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper de la metodologia: Agent Learning via Early Experience (Zhang et al.), arXiv 2510.08558, https://arxiv.org/abs/2510.08558
- Framework de evaluacion mencionado: verl-agent, https://github.com/langfengQ/verl-agent
- Framework de entrenamiento: LlamaFactory, https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
