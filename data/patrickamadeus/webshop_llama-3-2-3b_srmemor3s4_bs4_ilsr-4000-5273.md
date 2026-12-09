# patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.4000.5273

## Resumen

webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.4000.5273 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio indica que se trata de un entrenamiento orientado a la tarea WebShop (un entorno de compra simulada para agentes), con una configuracion de entrenamiento concreta: memoria de estado recurrente (SRmemoR3S4), tamano de batch 4 y un aprendizaje por refuerzo o instrucciones etiquetado como ILSR, detenido en el paso 4000 de un total de 5273.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct: un transformer decoder-only de 3.212.749.824 parametros, con licencia llama3.2 y pesos en formato safetensors. No se trata de un modelo nuevo ni de una arquitectura propia, sino de un artefacto de investigacion que documenta un experimento de entrenamiento concreto sobre una base conocida.

La relevancia de esta ficha es limitada para produccion: el modelo tiene cero descargas y cero likes, no incluye model card detallada mas alla de metadatos de entrenamiento, y no se han publicado resultados de benchmarks. Su interes es principalmente para reproducibilidad de experimentos de investigacion sobre agentes en entornos WebShop y para estudiar el efecto de la memoria de estado recurrente en el ajuste fino de Llama 3.2 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos originales en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible (hereda los del modelo base, no documentado en esta ficha) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint meta-llama/Llama-3.2-3B-Instruct, por lo que mantiene la arquitectura transformer decoder-only de Llama 3.2, con atencion causal estandar y los mismos hiperparametros de capas y dimensiones que el modelo base. No se introduce ninguna modificacion arquitectonica documentada en la informacion disponible.

El entrenamiento se realizo sobre la tarea WebShop con un esquema identificado en el nombre como SRmemoR3S4, batch size 4 y una senal de aprendizaje ILSR. El checkpoint corresponde al paso 4000 de un total de 5273, y el autor indica que los pesos se publican sin el estado del optimizador, que permanece en la maquina de entrenamiento. El directorio `resume/` del repositorio contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad. No se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales sobre el modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados de Llama 3.2 3B Instruct.
- Ajuste especifico para la tarea WebShop: interaccion con un entorno de compra simulado, probablemente con seleccion de acciones y busqueda de productos.
- Soporte de tool calling y function calling heredado del modelo base Instruct (no verificado especificamente en este checkpoint).
- Capacidades multilingues heredadas del modelo base (no documentadas en esta ficha).
- No se documentan capacidades de vision, audio ni modo thinking en la informacion proporcionada.
- No se documentan capacidades de agente multi-paso mas alla del entorno WebShop para el que fue ajustado.

## Casos de uso

- Reproduccion de experimentos de investigacion: el repositorio incluye configuracion, hashes de dataset y commit de git, lo que permite replicar el entrenamiento y comparar el efecto de la memoria de estado recurrente en el paso 4000 frente a otros checkpoints.
- Estudio de agentes en entornos WebShop: el modelo puede utilizarse para evaluar politicas de compra simulada y comparar la calidad de las decisiones frente al modelo base sin ajustar.
- Analisis de checkpoints intermedios: al ser un paso intermedio (4000 de 5273), sirve para estudiar la evolucion del aprendizaje y el olvido catastrofico en fine-tuning de Llama 3.2 3B.
- Base para experimentos de ajuste con refuerzo: el esquema ILSR sugiere un pipeline de aprendizaje por instrucciones o refuerzo que puede reutilizarse como punto de partida en otros entornos.
- Evaluacion de la degradacion de capacidades generales: comparar este checkpoint con Llama 3.2 3B Instruct en tareas genericas permite medir cuanto se especializa y cuanto pierde el modelo tras el ajuste en WebShop.
- Docencia y formacion: como ejemplo practico de publicacion de checkpoints intermedios con metadatos de reproducibilidad en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 8-10 GB.
- VRAM estimada en cuantizacion 8 bits: alrededor de 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors; al no publicarse GGUF, la cuantizacion requiere conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.4000.5273 | 3.212.749.824 | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128k (segun model card oficial) | llama3.2 | Hugging Face, ampliamente utilizado |
| Qwen2.5-3B-Instruct | 3.090M aprox. | 32k (segun model card oficial) | Apache 2.0 | Hugging Face, alta disponibilidad |
| Gemma-2-2B-it | 2.600M aprox. | 8k (segun model card oficial) | Gemma | Hugging Face, alta disponibilidad |

La comparativa se limita a tamano y licencia: no hay datos de rendimiento publicados para este checkpoint, por lo que no es posible comparar calidad de forma rigurosa. Frente al modelo base, la diferencia principal es el ajuste en WebShop y el paso intermedio de entrenamiento; frente a Qwen2.5-3B y Gemma-2-2B, la licencia llama3.2 es mas restrictiva que Apache 2.0 y comparable en disponibilidad a Gemma.

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion externa.
- No se documentan sesgos conocidos especificos de este checkpoint; hereda los del modelo base Llama 3.2 3B Instruct.
- Riesgo de alucinacion: al ser un fine-tuning sobre un modelo de 3B, el riesgo es alto en tareas genericas y en entornos fuera de WebShop.
- Limitaciones de contexto e idioma: no documentadas en la informacion proporcionada; se desconoce si el ajuste degrada el contexto largo o el multilingusimo del modelo base.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere aceptar los terminos de Meta; no es una licencia permisiva tipo Apache 2.0.
- Checkpoint intermedio (paso 4000 de 5273): no es el modelo final del entrenamiento y puede presentar un rendimiento inferior al checkpoint completo.
- Ausencia de estado del optimizador: no se puede reanudar el entrenamiento exactamente desde este repositorio sin recuperar el estado desde la maquina original.
- No se publican datos de evaluacion, por lo que no se recomienda su uso en produccion sin una evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.4000.5273
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de codigo del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal, segun la model card)
- No se han encontrado papers, blogs, demos ni otros repositorios en la informacion proporcionada.
