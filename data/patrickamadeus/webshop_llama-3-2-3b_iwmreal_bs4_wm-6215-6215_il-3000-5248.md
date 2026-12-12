# patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.3000.5248

## Resumen

webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.3000.5248 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento mas largo: concretamente, los pesos corresponden al paso 3.000 de un calendario de 5.248 pasos, dentro de una ejecucion identificada como NR_RUN=srrwsiwm, brazo IWM, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (navegacion web y compra simulada) con un esquema de "imagined experience" o experiencia imaginada.

El modelo conserva la arquitectura base de Llama 3.2 3B Instruct, un transformer denso de aproximadamente 3.600 millones de parametros, y se distribuye en formato safetensors con un tamano de repositorio de 7,2 GB. No incluye el estado del optimizador, que permanece en la maquina de entrenamiento; el directorio `resume/` contiene la configuracion exacta de entrenamiento, los hashes de los conjuntos de datos y el commit de git.

Por su naturaleza de checkpoint intermedio de un experimento de investigacion, la relevancia practica es limitada para produccion: no hay model card descriptiva de capacidades, no se han publicado resultados de benchmarks ni detalles sobre el dataset de ajuste. Resulta de interes, sin embargo, para quienes investigan el ajuste fino de modelos pequenos en entornos de agente y quieran reproducir o comparar el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del base: 128.000 tokens segun la familia Llama 3.2, sin confirmar en este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer denso con atencion por cabezas agrupadas (GQA) y tokenizador de la familia Llama 3. El checkpoint publicado no modifica la topologia, sino que aplica un ajuste fino supervisado (o algun esquema de RL/preferencias, no especificado) sobre los pesos del modelo base.

Segun la model card, el entrenamiento forma parte de una ejecucion mas larga de 5.248 pasos con tamano de lote 4 (bs4), de la cual se publican los pesos en el paso 3.000. El identificador incluye las etiquetas "IWM", "WM.6215.6215" e "IL.3000.5248", que probablemente codifican el brazo experimental, la ventana de memoria de trabajo y la longitud de interaccion, aunque no se documenta su significado. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El proyecto `imagined-experience` sugiere un enfoque de aprendizaje a partir de experiencias simuladas o imaginadas, pero no hay informacion tecnica publicada al respecto en la model card.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Seguimiento de instrucciones en formato chat (el modelo base es Instruct).
- Posible especializacion en tareas de agente web o compra simulada (WebShop), segun el nombre del checkpoint, aunque no confirmado en la documentacion.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido, vision o audio: no disponible.

## Casos de uso

- Investigacion en ajuste fino de agentes: el checkpoint sirve como punto de partida o de comparacion en experimentos de entrenamiento de agentes para entornos tipo WebShop, ya que se publica con la configuracion y los hashes del dataset en `resume/`.
- Reproducibilidad de experimentos: al incluir el commit de git y la configuracion exacta, permite reproducir el paso 3.000 de la ejecucion y contrastar resultados con otros brazos del mismo estudio.
- Evaluacion de checkpoints intermedios: util para estudiar como evoluciona el rendimiento a lo largo del entrenamiento comparando este paso con el final (5.248).
- Prototipado de asistentes de compra simulada: si el ajuste esta orientado a WebShop, puede emplearse en entornos de prueba para generar acciones de navegacion y seleccion de productos.
- Base para experimentos de "experiencia imaginada": investigadores interesados en tecnicas de aprendizaje con trayectorias simuladas pueden usar los pesos como referencia.
- Docencia y formacion: ejemplo practico de publicacion de checkpoints intermedios con trazabilidad de configuracion y datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 7-8 GB para los pesos mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 4 GB; en 4 bits, alrededor de 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa con contexto largo; RTX 4090 o RTX 3090 para fp16 en contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070) en fp16, y en 4-6 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate, siempre que se conviertan los pesos a GGUF si se usa llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMreal (este) | 3.606 M | no disponible | llama3.2 | Hugging Face, checkpoint intermedio |
| meta-llama/Llama-3.2-3B-Instruct | 3.212 M | 128.000 tokens | llama3.2 | Hugging Face, modelo oficial |
| Qwen2.5-3B-Instruct | 3.090 M | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.820 M | 128.000 tokens | MIT | Hugging Face |

La comparacion con el modelo base es la mas directa: este checkpoint anade un ajuste fino especifico de un experimento de agente, pero carece de la documentacion y validacion del modelo oficial. Frente a Qwen2.5-3B y Phi-3.5-mini, la diferencia clave es la licencia (llama3.2 frente a Apache 2.0 y MIT) y la ausencia de benchmarks publicados en este caso.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.000 de 5.248): su rendimiento puede ser inferior al de un modelo entrenado hasta el final.
- No hay model card descriptiva ni benchmarks: no se puede evaluar su calidad sin pruebas propias.
- Riesgo de alucinacion inherente a los modelos de 3B, potencialmente agravado por un ajuste fino sobre un dominio especifico.
- Sesgos desconocidos: no se documenta la composicion del dataset de ajuste.
- Idiomas soportados no declarados; se asume el comportamiento del base, pero sin garantia.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos de la licencia Llama 3.2 antes de cualquier despliegue.
- El estado del optimizador no esta incluido, por lo que reanudar el entrenamiento exactamente requiere acceso a la maquina original o reconstruirlo.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.3000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
