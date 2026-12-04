# patrickamadeus/webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.1500.5474

## Resumen

webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.1500.5474 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo esta especializado en actuar como agente dentro del entorno WebShop, un banco de pruebas de compra electronica simulada donde el agente debe navegar por un catalogo, buscar productos y completar objetivos de compra expresados en lenguaje natural. El entrenamiento sigue la metodologia "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) y utiliza el conjunto de datos osunlp/early-experience.

El checkpoint publicado corresponde a la actualizacion 1.500 de una planificacion de 5.474 actualizaciones, lo que equivale aproximadamente a 0,27 epocas sobre 21.894 filas de entrenamiento. Se distribuyen unicamente los pesos, sin el estado del optimizador. El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 con 3.606.752.256 parametros y una ventana de contexto de 128.000 tokens en su configuracion base, aunque el entrenamiento se realizo con una longitud maxima de 4.096 tokens.

La relevancia de esta ficha es doble: por un lado, documenta un experimento de investigacion sobre aprendizaje de agentes con auto-reflexion en un entorno concreto; por otro, sirve como ejemplo de los riesgos de interpretar checkpoints intermedios y de evaluar modelos de agentes con conjuntos de validacion compartidos con el conjunto de test. El resultado declarado es una tasa de exito del 2,3% en 256 episodios de validacion, una cifra muy baja que conviene contextualizar antes de cualquier uso practico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; entrenado con 4.096 tokens |
| Tipos de cuantizacion | no disponible en el repositorio (pesos en bf16; admite cuantizacion posterior a GGUF/AWQ mediante herramientas externas) |
| Idiomas soportados | no disponibles (heredados del modelo base Llama 3.2, predominantemente ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Checkpoint | actualizacion 1.500 de 5.474 (0,27 epocas) |
| Framework de entrenamiento | LlamaFactory (SFT, parametros completos, bf16, gradient checkpointing) |
| Hardware de entrenamiento | 4 x A100 40GB, DeepSpeed ZeRO-2 |
| Optimizador | paged AdamW 8-bit, LR 1e-05, cosine con 3% warmup, seed 0 |
| Batch | 4 filas por actualizacion (1 por GPU) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU, atencion con RoPE y GQA (grouped-query attention), disenado para instrucciones y conversacion. El ajuste fino es completo (todos los parametros), no LoRA ni adaptadores, y se ejecuto con LlamaFactory en bf16 con gradient checkpointing sobre 4 A100 de 40 GB usando DeepSpeed ZeRO-2 en paralelo de datos. La perdida se calcula sobre cada turno del asistente en las filas multi-turno, de modo que todas las respuestas del agente son objetivos de entrenamiento.

Los datos combinan 15.678 filas expertas (demostraciones humanas del conjunto osunlp/early-experience `webshop/`) con 6.216 filas de reflexion del propio release, mezcladas con las expertas. El checkpoint publicado corresponde a la actualizacion 1.500 de 5.474, es decir, 0,27 epocas sobre las 21.894 filas totales; no se incluye el estado del optimizador, por lo que no es posible reanudar el entrenamiento de forma exacta desde este punto. La evaluacion se realizo sobre 256 episodios generados con la validacion de verl-agent (semillas 1000+), con un catalogo de 1.000 productos, objetivos sinteticos, maximo de 15 pasos, temperatura 0,4 y top-p 1,0. No existe un conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, lo que hace optimista la puntuacion del mejor checkpoint.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, heredados del modelo base Instruct.
- Razonamiento multi-paso orientado a agentes: el modelo esta entrenado para producir secuencias de acciones (busqueda, navegacion, seleccion) dentro del entorno WebShop.
- Auto-reflexion: parte del entrenamiento usa filas de reflexion, de modo que el modelo puede generar texto de analisis sobre sus propias acciones previas.
- Comprension de objetivos de compra en lenguaje natural y traduccion a acciones sobre un catalogo de productos.
- Soporte de conversaciones multi-turno con historial de acciones y observaciones del entorno.
- Capacidades multilingues: no documentadas especificamente; se asume el comportamiento del modelo base, predominantemente en ingles.
- No se documenta soporte de tool calling generico, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion en aprendizaje de agentes: el checkpoint sirve como punto de partida o referencia para reproducir el metodo "Early Experience" y comparar curvas de aprendizaje en WebShop.
- Evaluacion de recetas de ajuste fino: permite analizar el efecto de mezclar filas expertas y de reflexion en un modelo de 3B con recursos moderados (4 A100 de 40 GB).
- Generacion de datos sinteticos de trayectorias: el modelo puede producir secuencias de acciones que, filtradas por exito, alimenten pipelines de imitacion o RL.
- Prototipado de agentes de compra simulada: util para validar infraestructura de entornos (verl-agent, WebShop) antes de escalar a modelos mayores.
- Estudio de alineacion y auto-reflexion: las filas de reflexion permiten analizar si el modelo verbaliza estrategias coherentes con sus acciones.
- Docencia y experimentacion con Llama 3.2: al ser un fine-tune completo de 3B en safetensors, es adecuado para practicas de despliegue con vLLM o TGI en laboratorio.
- No se recomienda su uso en produccion real de atencion al cliente ni en comercio electronico real: la tasa de exito declarada (2,3%) y el dominio sintetico lo desaconsejan.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Tasa de exito en WebShop | 2,3% | 256 episodios, catalogo de 1.000 productos, objetivos sinteticos, max. 15 pasos, temperatura 0,4, top-p 1,0 |
| Epocas completadas | 0,27 | 1.500 de 5.474 actualizaciones sobre 21.894 filas |
| Filas de entrenamiento | 21.894 | 15.678 expertas + 6.216 de reflexion |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible. La unica metrica reportada es la tasa de exito en WebShop, y el propio autor advierte que el mejor checkpoint se selecciona sobre el mismo conjunto de test, por lo que la cifra es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o lotes grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 (16 GB) e incluso en GPUs de 8-12 GB con cuantizacion a 4 u 8 bits.
- Opciones de despliegue: vLLM y TGI para servido en bf16; llama.cpp y Ollama para cuantizaciones GGUF; transformers con accelerate para prototipos.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran del hardware y del backend. Para un modelo de 3B en una RTX 4090 se esperan decenas de tokens por segundo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.1500.5474 | 3,6B | 128k (entrenado a 4k) | Agente WebShop | llama3.2 | Hugging Face, 32 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | Instrucciones generales | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Instrucciones generales y codigo | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128k | Instrucciones generales | MIT | Hugging Face |

La comparacion con alternativas generales es solo orientativa: este checkpoint esta especializado en un entorno sintetico y su rendimiento fuera de WebShop no esta documentado. Frente al Llama-3.2-3B-Instruct original, la diferencia principal es el ajuste completo sobre trayectorias de agente, no una mejora general de capacidades.

## Limitaciones y advertencias

- Tasa de exito muy baja (2,3%) en el propio entorno de evaluacion; no es apto para tareas de compra reales.
- Checkpoint intermedio: solo se completa el 0,27% de las epocas previstas (1.500 de 5.474 actualizaciones), por lo que el modelo esta subentrenado respecto a la receta completa.
- No se incluye el estado del optimizador; no es posible reanudar el entrenamiento de forma exacta.
- El conjunto de test se usa tambien para seleccionar checkpoint, sin validacion separada; la metrica reportada es optimista.
- Dominio sintetico: el catalogo de evaluacion tiene 1.000 productos y objetivos sinteticos, mientras que el entrenamiento usa demostraciones humanas sobre el catalogo completo; existe desajuste de distribucion.
- Riesgo de alucinacion y de acciones invalidas fuera del entorno WebShop; el modelo no esta disenado para uso conversacional general.
- Idiomas no documentados; se hereda el sesgo hacia el ingles del modelo base.
- Licencia Llama 3.2: restricciones de uso comercial y obligaciones de atribucion; revisar los terminos antes de cualquier despliegue.
- Sin garantias de soporte, mantenimiento ni actualizaciones por parte del autor.
- No se documentan sesgos especificos, pero al derivar de Llama 3.2 hereda los sesgos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.1500.5474
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Conjunto de datos: https://huggingface.co/datasets/osunlp/early-experience
- Entorno WebShop (repositorio original): https://github.com/princeton-nlp/WebShop
- verl-agent (evaluacion): https://github.com/volcengine/verl
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
