# YuyangZhao/NonCorp-Qwen3.5-4B-Multitask-RL-SFT-Step80

## Resumen

NonCorp-Qwen3.5-4B-Multitask-RL-SFT-Step80 es un checkpoint de ajuste fino completo (full-parameter fine-tuning) derivado del modelo base Qwen/Qwen3.5-4B, publicado por el usuario YuyangZhao. Se trata de la version "buyer" (comprador) del experimento de negociacion multitarea NonCorp, extraida en el paso 80 del optimizador. El modelo conserva la naturaleza multimodal del Qwen3.5-4B original (pipeline image-text-to-text) y se especializa en tareas de negociacion mediante una combinacion de aprendizaje por refuerzo (GRPO) y aprendizaje supervisado.

El modelo resuelve un problema muy concreto: simular el comportamiento de un agente comprador en negociaciones multi-turno, incluyendo la prediccion de costes (entrenada con RL) y la prediccion de la respuesta del vendedor (entrenada con objetivos supervisados). La innovacion principal es el uso de GRPO sobre negociaciones completas con una penalizacion temprana por abandono (early walk-away penalty), lo que incentiva al modelo a no romper la negociacion prematuramente.

Es relevante para investigadores que trabajan en agentes de negociacion, simulacion economica y RL aplicado a modelos de lenguaje de tamano medio. Al estar construido sobre un modelo de ~5.170 millones de parametros con licencia Apache 2.0, es accesible para experimentacion academica y prototipado. No obstante, se trata de un checkpoint intermedio de un experimento, no de un modelo de produccion pulido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-4B |
| Parametros totales | 5.174.964.736 (~5,17 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal capaz de procesar imagen y texto (pipeline image-text-to-text). Sobre esa base se realizo un ajuste fino completo de todos los parametros (full-parameter), no un ajuste con adaptadores. El checkpoint corresponde al paso 80 del optimizador dentro del experimento multitarea NonCorp.

El entrenamiento combina dos regimenes: la tarea de prediccion de costes se entrena con GRPO (Group Relative Policy Optimization) sobre negociaciones completas, incorporando una penalizacion temprana por abandono; la tarea de prediccion de la respuesta del vendedor se entrena con objetivos supervisados clasicos (SFT). El codigo de entrenamiento esta fijado en el commit `329f34c5517d71c07fed7a42f1f60cd9fc7482d3`, lo que permite reproducibilidad. El repositorio incluye un fichero `SHA256SUMS` con los checksums de los siete ficheros originales del checkpoint, y el SHA-256 de `model.safetensors` es `567453747da565bf1aa2de10adcf431589d3d8308df954261cf2c7d75188b59c`. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno en el contexto de negociacion.
- Simulacion de un agente comprador (buyer) en escenarios de regateo y negociacion.
- Prediccion de costes dentro del proceso de negociacion (entrenada via RL).
- Prediccion de la respuesta del vendedor (entrenada via SFT).
- Capacidades multimodales heredadas del base Qwen3.5-4B (entrada image-text-to-text).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (probablemente heredado del base, pero no confirmado).
- Capacidades de agente multi-paso: orientadas especificamente a negociaciones completas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Simulacion de compradores en entornos de negociacion automatizada: el modelo puede actuar como contraparte compradora en un simulador de regateo, generando ofertas y contraofertas coherentes a lo largo de multiples turnos.
- Investigacion en RL aplicado a LLM: sirve como referencia reproducible (commit y checksums fijados) para estudiar el efecto de GRPO con penalizacion por abandono en tareas de negociacion.
- Prediccion de comportamiento del vendedor: el modulo supervisado permite estimar como respondera un vendedor ante una oferta dada, util para construir agentes que anticipen reacciones.
- Generacion de datos sinteticos de negociacion: el modelo puede producir trayectorias de negociacion etiquetadas para entrenar otros agentes o para aumentar datasets.
- Evaluacion de estrategias de compra: integrado en un pipeline, permite comparar politicas de oferta (agresiva, gradual, walk-away) midiendo el coste final alcanzado.
- Prototipado academico de agentes economicos: al ser Apache 2.0 y de ~5,17 mil millones de parametros, es viable en entornos de investigacion con GPUs de gama alta consumer.
- Analisis de robustez conversacional: util para estudiar como un modelo multimodal mantiene coherencia en dialogos largos con objetivos de optimizacion (minimizar coste).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 10-11 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda 16-24 GB.
- Cuantizacion a 8 bits: ~6 GB de pesos; a 4 bits: ~3-4 GB de pesos, aunque no se han publicado ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o inferencia a gran escala; RTX 4090 (24 GB) para inferencia en fp16; RTX 3090/4080 (16-24 GB) para inferencia cuantizada.
- Cabe en GPU consumer: si, en RTX 4090 en fp16 y en GPUs de 16 GB con cuantizacion (previa conversion, no incluida en el repo).
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NonCorp-Qwen3.5-4B-Multitask-RL-SFT-Step80 | ~5,17 B | no disponible | Negociacion (RL+SFT) sobre Qwen3.5-4B | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4 B (nominal) | no disponible | Modelo general multimodal | Apache 2.0 (segun base) | Hugging Face |
| Alternativas de negociacion RL de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este checkpoint y alternativas, por lo que la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 80) de un experimento, no un modelo final pulido; su comportamiento puede ser inestable fuera del dominio de negociacion.
- Especializado en la perspectiva del comprador (buyer); no se ha publicado el checkpoint del vendedor en esta ficha.
- Riesgo de alucinacion inherente a los LLM, especialmente al predecir respuestas del vendedor sin acceso a informacion real del mercado.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del base Qwen3.5-4B.
- Idiomas soportados no declarados; el comportamiento multilingue no esta garantizado.
- Longitud de contexto no documentada; no se debe asumir la del base sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye "tal cual", sin garantias; conviene auditar sesgos y calidad antes de produccion.
- No se incluyen cuantizaciones (GGUF/GPTQ/AWQ) en el repositorio, lo que limita el despliegue en hardware modesto sin trabajo adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuyangZhao/NonCorp-Qwen3.5-4B-Multitask-RL-SFT-Step80
- Modelo base Qwen3.5-4B (revision fijada): https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
