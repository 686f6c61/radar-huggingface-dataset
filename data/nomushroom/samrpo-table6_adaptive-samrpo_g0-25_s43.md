# noMushroom/samrpo-table6_adaptive-samrpo_g0.25_s43

## Resumen

samrpo-table6_adaptive-samrpo_g0.25_s43 es un checkpoint de investigacion derivado de deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, publicado por el usuario noMushroom. Se trata de un ajuste fino mediante aprendizaje por refuerzo con la metodologia SA-MRPO (multi-reward), orientado especificamente al razonamiento matematico y al control de la longitud de las respuestas. El checkpoint corresponde a la configuracion adaptativa con gamma = 0.25 y semilla 43, empleada en la Tabla 6 y la Figura 2 del trabajo asociado.

El modelo hereda la arquitectura Qwen2 del modelo base, con 7.615.616.512 parametros (aproximadamente 7,6 mil millones). El entrenamiento se realizo durante una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de 4096 tokens por respuesta. La recompensa combina correccion con una penalizacion cuadratica de longitud en el rango (L_min, L_max) = (1024, 2048) tokens.

Su relevancia es fundamentalmente academica: sirve como evidencia reproducible de una variante concreta de RL multi-recompensa aplicada a un modelo destilado de Razonamiento. No es un modelo orientado a produccion, sino un artefacto de investigacion con evaluacion externa publicada en cuatro benchmarks de matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (heredada de DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el base Qwen2 soporta hasta 32 768 tokens; no confirmado para este checkpoint) |
| Tipos de cuantizacion | No disponible en la model card; pesos publicados en float32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |
| Tamano del repositorio | 30,5 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-7B |
| Metodo de entrenamiento | SA-MRPO (gamma = 0.25), semilla 43 |
| Dataset de entrenamiento | DeepScaleR-Preview |
| Limite de respuesta en entrenamiento | 4096 tokens |
| Pasos de entrenamiento | 149 (1 epoca) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen2, resultado de aplicar un ajuste fino por refuerzo sobre DeepSeek-R1-Distill-Qwen-7B. No se introducen cambios arquitectonicos respecto al base; la innovacion reside en el procedimiento de optimizacion: SA-MRPO con recompensa multiple que combina una senal de correccion con una recompensa cuadratica de longitud acotada entre 1024 y 2048 tokens. El objetivo es inducir razonamiento adaptativo, es decir, que el modelo ajuste la extension de su cadena de pensamiento segun la dificultad del problema en lugar de generar siempre respuestas largas.

El entrenamiento se llevo a cabo durante una epoca (149 pasos) sobre DeepScaleR-Preview, generando 4 respuestas por prompt y procesando 256 prompts por paso, con tasa de aprendizaje 1e-6 y un limite de generacion de 4096 tokens. No se indica en la informacion disponible el numero total de tokens de entrenamiento ni si se emplearon tecnicas adicionales como DPO o RLHF clasico. Los pesos se publican en float32, lo que explica el tamano de 30,5 GB del repositorio.

## Capacidades

- Generacion de texto en formato conversacional, heredada del modelo base.
- Razonamiento matematico con cadenas de pensamiento, incluyendo etiquetas think (heredadas de DeepSeek-R1-Distill) para estructurar el razonamiento.
- Razonamiento adaptativo: el modelo modula la longitud de la respuesta segun el problema, efecto directo de la recompensa de longitud cuadratica.
- Resolucion de problemas de competicion matematica (AIME, AMC, MATH, Minerva).
- Generacion de codigo y capacidades generales heredadas del base Qwen2-7B, aunque no evaluadas en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible de forma explicita; el razonamiento en multiples pasos se limita al formato de cadena de pensamiento.

## Casos de uso

- Investigacion en RL multi-recompensa: el checkpoint sirve como punto de comparacion reproducible para estudiar el efecto de la recompensa de longitud en el razonamiento adaptativo, gracias a que la configuracion exacta (gamma = 0.25, semilla 43, Tabla 6) esta documentada.
- Evaluacion de tecnicas de control de longitud: permite analizar como una penalizacion cuadratica entre 1024 y 2048 tokens afecta la precision en AIME24, AMC23, MATH500 y Minerva frente a checkpoints con otras configuraciones.
- Generacion de soluciones matematicas paso a paso: el modelo produce cadenas de razonamiento con etiquetas think, util para construir datasets sinteticos de soluciones matematicas etiquetadas.
- Benchmarking academico de modelos destilados: util como linea base en estudios que comparan destilaciones de Razonamiento con 7B parametros.
- Prototipado de tutores matematicos: en un entorno controlado, puede servir para generar explicaciones de problemas de nivel bachillerato o competicion, aunque con verificacion humana obligatoria.
- Analisis de eficiencia computacional: el checkpoint permite medir el compromiso entre precision y numero medio de tokens generados (596 de media en la evaluacion publicada), relevante para disenar politicas de coste en inferencia.

## Benchmarks y rendimiento

Evaluacion externa con decodificacion greedy y limite de 4096 tokens:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 20,00 | 743 |
| AMC23 | 83 | 50,60 | 640 |
| MATH500 | 500 | 71,40 | 515 |
| Minerva | 272 | 23,90 | 485 |
| Media | - | 41,48 | 596 |

No se han publicado en la informacion disponible resultados comparativos frente a otros checkpoints del mismo estudio ni frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo de pesos, mas overhead de activaciones y cache KV; se recomienda al menos 40 GB para una ejecucion comoda.
- En cuantizacion a 8 bits: aproximadamente 8 GB de pesos; en 4 bits: aproximadamente 4 GB. Estas cuantizaciones no estan publicadas en el repo y requeririan conversion propia (por ejemplo, con llama.cpp o bitsandbytes).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para float32 o fp16. En consumer GPU, una RTX 4090 (24 GB) no puede cargar los pesos en float32 pero si en cuantizacion 8 bits o 4 bits.
- Opciones de despliegue: transformers (soporte nativo indicado en la model card), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp tras conversion a GGUF. Ollama requeriria crear un Modelfile a partir de un GGUF convertido.
- Latencia y throughput: no disponibles. La evaluacion publicada usa greedy decoding con limite de 4096 tokens y un script con tensor parallelism configurable (4 GPUs por defecto), lo que sugiere que el autor lo ejecuto en un nodo multi-GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| samrpo-table6_adaptive-samrpo_g0.25_s43 | 7,6B | No disponible | MIT | Checkpoint RL de investigacion; media 41,48% en 4 benchmarks matematicos |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6B | 32 768 (segun Qwen2 base) | MIT | Modelo base; sin ajuste RL especifico de longitud |
| Qwen2-7B | 7,6B | 32 768 | Apache 2.0 | Modelo generalista, sin entrenamiento especifico de razonamiento |
| DeepSeek-R1-Distill-Llama-8B | 8B | 32 768 (segun Llama 3) | MIT | Alternativa destilada de Razonamiento en familia Llama |

La comparativa de rendimiento frente al modelo base no esta disponible en la informacion proporcionada; solo se dispone de las cifras absolutas del checkpoint.

## Limitaciones y advertencias

- Es un checkpoint de investigacion con 42 descargas y 0 likes; no ha pasado por validacion comunitaria ni auditoria de calidad.
- La evaluacion se limita a cuatro benchmarks de matematicas; no hay datos de rendimiento en codigo, razonamiento general, multilingue ni tareas conversacionales.
- Riesgo de alucinacion en razonamiento matematico: la precision media del 41,48% implica que mas de la mitad de las respuestas en los benchmarks son incorrectas.
- El limite de respuesta durante el entrenamiento fue de 4096 tokens; respuestas mas largas pueden degradar la calidad.
- Los pesos se publican en float32 (30,5 GB), lo que dificulta el despliegue en hardware consumer sin cuantizacion previa.
- No se especifican sesgos conocidos ni composicion del dataset de entrenamiento (DeepScaleR-Preview) en la informacion disponible.
- La licencia MIT del base se hereda, pero conviene verificar las condiciones del dataset DeepScaleR-Preview antes de uso comercial.
- El modelo puede generar etiquetas think heredadas del base; en produccion habria que filtrarlas o gestionarlas en el parseo de la salida.
- No hay garantia de soporte a tool calling ni a agentes; su uso en pipelines de produccion requeriria validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g0.25_s43
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuracion de entrenamiento referenciada en la model card: `samrpo/configs/table6_adaptive.yaml` (repositorio de codigo del autor, no enlazado en la informacion disponible)
