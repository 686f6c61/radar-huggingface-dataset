# patrickamadeus/webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.2500.5474

## Resumen

webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.2500.5474 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno WebShop, un banco de pruebas de compra electronica simulada donde el modelo debe navegar un catalogo, buscar productos y completar objetivos sinteticos en varios pasos. Lo desarrolla el usuario de Hugging Face patrickamadeus y se enmarca en la metodologia "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina filas de demostracion experta con filas de autorreflexion generadas por el propio modelo.

El modelo parte de la arquitectura Llama 3.2 de 3.000 millones de parametros (3.606.752.256 parametros reales en safetensors) y se entrena con supervisión completa en bf16 sobre 21.894 filas (15.678 de experto y 6.216 de reflexion) durante 5.474 actualizaciones planificadas. El checkpoint publicado corresponde a la actualización 2.500, es decir, aproximadamente 0,46 epocas del total. No es un modelo de proposito general: es un artefacto de investigacion para evaluar el aprendizaje de agentes con experiencia temprana.

Su relevancia es acotada pero concreta: sirve como referencia reproducible para estudiar como el ajuste fino sobre trayectorias de agente afecta a la tasa de exito en WebShop, y como punto de comparacion para recetas de entrenamiento de agentes con Llama 3.2 de 3B. No esta pensado para despliegue en produccion ni para tareas fuera del entorno WebShop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2 no especificado en la informacion disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.2, inicializado desde meta-llama/Llama-3.2-3B-Instruct y ajustado con todos los parametros (full fine-tune), en bf16 y con gradient checkpointing, usando LlamaFactory para el supervised fine-tuning. El entrenamiento se ejecuto sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos, optimizador paged AdamW de 8 bits, learning rate 1e-05, schedule coseno con 3% de warmup, semilla 0 y batch de 4 filas por actualizacion (una por GPU). La perdida se calcula sobre cada turno del asistente en las filas multiturno, de modo que cada respuesta es objetivo de entrenamiento.

Los datos provienen del conjunto osunlp/early-experience, carpeta webshop/: 15.678 filas de experto procedentes de demostraciones humanas y 6.216 filas de reflexion generadas por el propio modelo en la version de la receta. El checkpoint publicado corresponde a la actualizacion 2.500 de un plan de 5.474 actualizaciones (0,46 epocas sobre 21.894 filas). La evaluacion se realizo sobre 256 episodios muestreados como la validacion de verl-agent (semillas 1000+), con un catalogo WebShop de 1.000 productos, objetivos sinteticos, maximo de 15 pasos, temperatura 0,4 y top-p 1,0. No hay conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Capacidades

- Navegacion de entornos WebShop: busqueda de productos, seleccion de opciones y finalizacion de compras simuladas en episodios de hasta 15 pasos.
- Razonamiento multi-paso orientado a objetivos: el modelo encadena acciones de busqueda y clic dentro del entorno.
- Autorreflexion: entrenado con filas de reflexion propias, lo que le permite generar trazas de razonamiento sobre acciones previas.
- Generacion de texto y seguimiento de instrucciones heredados del modelo base Llama-3.2-3B-Instruct.
- Soporte de tool calling y function calling: no disponible de forma especifica en la informacion proporcionada; hereda lo que ofrezca el modelo base.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Investigacion en aprendizaje de agentes: usar el checkpoint como referencia reproducible para medir el efecto de la experiencia temprana (early experience) en la tasa de exito de un agente WebShop, comparando la actualizacion 2.500 con otros checkpoints de la misma receta.
- Reproduccion de experimentos: validar la receta de LlamaFactory con DeepSpeed ZeRO-2 sobre 4 x A100 40GB y el dataset osunlp/early-experience, comprobando que la tasa de exito reportada (29,7%) se reproduce en el mismo conjunto de test.
- Linea base para comparativas de agentes: emplear el modelo como baseline de 3B parametros frente a agentes mas grandes o a metodos alternativos de entrenamiento (RL, imitacion pura) en WebShop.
- Estudio de autorreflexion: analizar como las filas de reflexion mezcladas con filas de experto afectan al comportamiento del agente, aislando el efecto de la composicion del dataset.
- Evaluacion de robustez en entornos sinteticos: probar el modelo con catalogos de 1.000 productos y objetivos sinteticos para medir la degradacion frente a demostraciones humanas sobre el catalogo completo.
- Docencia y divulgacion: ilustrar en un curso o articulo como se construye un agente de compra simulado con un modelo de 3B y un pipeline de ajuste fino supervisado.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tasa de exito en WebShop | 29,7% | Checkpoint 2.500; 256 episodios; catalogo de 1.000 productos; objetivos sinteticos; maximo 15 pasos; temperatura 0,4; top-p 1,0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La cifra de 29,7% es optimista segun el propio autor, porque el checkpoint se selecciono sobre el mismo conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (cuantizaciones no publicadas en el repo, seria necesario generarlas).
- GPU recomendadas: A100 40GB u H100 para entrenamiento o inferencia a gran escala; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y tarjetas con 12 GB o mas usando cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son viables tras convertir los pesos a los formatos correspondientes (el repo solo incluye safetensors).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de exito WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.2500.5474 | 3,61B | 4.096 (entrenamiento) | 29,7% | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,21B | 128K (nativo) | no disponible | llama3.2 | Hugging Face |
| Otros checkpoints de la misma receta | 3,61B | 4.096 | no disponible | llama3.2 | Hugging Face (mismo autor) |

La comparacion con el modelo base no es directa: Llama-3.2-3B-Instruct no esta entrenado para WebShop y no se ha publicado su tasa de exito en este entorno en la informacion disponible. No se han identificado otros modelos comparables de la misma categoria con datos publicos de WebShop en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado exclusivamente para WebShop; su comportamiento fuera de ese entorno no esta caracterizado y probablemente degrade el rendimiento del modelo base.
- Puntuacion optimista: el checkpoint 2.500 se selecciono sobre el mismo conjunto de test usado para reportar el 29,7%, sin validacion separada.
- Checkpoint intermedio: corresponde a la actualizacion 2.500 de 5.474 planificadas (0,46 epocas), por lo que no representa el resultado final de la receta.
- Desajuste entre entrenamiento y test: el entrenamiento usa demostraciones humanas sobre el catalogo completo, mientras que el test usa objetivos sinteticos sobre un catalogo de 1.000 productos; esto puede inflar o desinflar la tasa de exito de forma no controlada.
- Solo pesos: el estado del optimizador no se incluye, lo que impide reanudar el entrenamiento exactamente desde este punto.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar acciones o productos inexistentes en el catalogo; no se han publicado evaluaciones especificas de este riesgo.
- Sesgos: no se han documentado sesgos conocidos en la informacion disponible; hereda los del modelo base Llama 3.2.
- Licencia: la Llama 3.2 Community License impone restricciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; revisar antes de cualquier despliegue productivo.
- Idiomas: no se especifica que idiomas soporta el ajuste fino; el entrenamiento parece centrado en el entorno WebShop en ingles.
- Uso en produccion: no recomendado; es un artefacto de investigacion con 31 descargas y sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.2500.5474
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper de la metodologia: Agent Learning via Early Experience (Zhang et al., arXiv 2510.08558), https://arxiv.org/abs/2510.08558
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Framework de entrenamiento: https://github.com/hiyouga/LLaMA-Factory
- Entorno de evaluacion verl-agent: no disponible en la informacion proporcionada
