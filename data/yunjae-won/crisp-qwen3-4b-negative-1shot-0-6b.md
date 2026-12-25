# yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-0.6B

## Resumen

CRISP-Qwen3-4B-Negative-1Shot-0.6B es un ajuste fino del modelo Qwen3-4B de Alibaba Qwen, publicado por el autor yunjae-won el 22 de diciembre de 2026. Se trata de un modelo de generacion de texto orientado a matematicas que aplica una destilacion contrastiva por refuerzos (CRISP, Contrastive Rewards from Instruction-Steered Policies) en lugar de un ajuste supervisado clasico. El objetivo es mejorar el razonamiento matematico del estudiante (Qwen3-4B) usando como senal de recompensa la comparacion entre dos politicas docentes: Qwen3-14B bajo un prompt matematico estandar y Qwen3-0.6B guiado negativamente con un ejemplo resuelto incorrecto (de ahi el nombre "Negative-1Shot").

La contribucion metodologica procede del articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv 2612.15491, ICLR 2027), donde un profesor peor pero fiable proporciona ejemplos negativos utiles para el estudiante. El modelo mantiene la arquitectura y el tamano de Qwen3-4B (4.022.468.096 parametros, no MoE) y se distribuye en formato safetensors compatible con transformers y text-generation-inference. Es relevante porque demuestra un metodo de destilacion por refuerzos que alcanza 35,89 % de Accuracy@12 medio en un conjunto de competiciones matematicas con solo 50 pasos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B; sin detalle adicional en la model card) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No disponible (no es MoE; el modelo tiene 4,02 B parametros densos) |
| Longitud de contexto | No disponible en la model card; el base Qwen3-4B soporta hasta 32 768 tokens, pero no se especifica para este checkpoint |
| Tipos de cuantizacion | No disponible (la model card no publica variantes cuantizadas; solo pesos safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (no consta en la model card ni en los metadatos del Hub) |
| Formato de pesos | safetensors (tamano del repo: 40,2 GB; incluye checkpoints por paso) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen/Qwen3-4B y se entrena con el metodo de destilacion contrastiva descrito por Won et al. (2026). La senal de recompensa compara dos politicas: en el numerador Qwen3-14B con un prompt matematico estandar, y en el denominador Qwen3-0.6B con un prompt de referencia que incluye un ejemplo resuelto que empieza con un enfoque invalido ("Negative-1Shot"). Se aplica una penalizacion KL inversa (coeficiente beta = 1) que regulariza al estudiante hacia su politica inicial. Los datos de entrenamiento son el split de matematicas de OpenThoughts (`yunjae-won/openthoughts_math_30k_opsd_split`).

El entrenamiento se realizo en 50 pasos. El checkpoint por defecto es `step-50` y se publican tags cada 10 pasos (`step-10` a `step-50`). No se reportan detalles sobre RLHF/DPO tradicional, composicion exacta del dataset ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en modo instruct (pipeline text-generation).
- Razonamiento matematico: el modelo esta especificamente optimizado para resolver problemas de competicion (AMC23, AIME24, AIME25, HMMT25).
- Modo de razonamiento: la evaluacion publicada se realizo con el modo "thinking" desactivado; no se reporta si el modelo conserva capacidades de thinking de Qwen3.
- Capacidad multilingue: no disponible (los metadatos de idioma no estan publicados).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede generar explicaciones paso a paso de problemas de competicion (AMC, AIME, HMMT) y proponer verificaciones de resultado, aprovechando su entrenamiento especifico en matematicas.
- Generacion de soluciones con muestreo multiple: para problemas con respuesta verificable, se pueden generar 12 completions y seleccionar por votacion de mayoria, replicando la Accuracy@12 reportada en la evaluacion.
- Benchmark interno de destilacion: util como linea base para equipos que investiguen metodos de destilacion contrastiva, ya que se liberan checkpoints cada 10 pasos (step-10 a step-50).
- Preprocesamiento de problemas STEM: el modelo puede reformular enunciados matematicos, crear ejemplos resueltos y generar variaciones negativas para datos de entrenamiento.
- Aplicaciones educativas offline: con 4 B parametros y pesos safetensors, puede desplegarse en un unico servidor para atender consultas matematicas de bajo trafico (91 descargas registradas, uso limitado).
- Evaluacion de modelos de matematicas: util como sujeto de pruebas en pipelines que comparan estrategias de ajuste fino (SFT frente a RL/distilacion) sobre el mismo base Qwen3-4B.
- Generacion de datos sinteticos de razonamiento: el modelo puede enriquecer conjuntos de problemas matematicos con soluciones paso a paso para alimentar otros ajustes.

## Benchmarks y rendimiento

La model card reporta unicamente un resultado agregado:

| Metrica | Valor | Notas |
|---|---|---|
| Mean Accuracy@12 (step 50) | 35,89 % | Media sobre AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre; thinking desactivado; 12 completions por problema; temperature 1,0; top-p 1,0; sin top-k; hasta 16 384 tokens nuevos |

No se han publicado resultados individuales por benchmark ni comparativas directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: alrededor de 8 GB de pesos (4,02 B x 2 bytes) mas cache KV y overhead, aproximadamente 10-12 GB en funcion de la longitud de contexto.
- En cuantizacion de 8 bits: aproximadamente 4-5 GB de VRAM; en 4 bits: alrededor de 2,5-3 GB. El repositorio no publica variantes cuantizadas, por lo que habria que generarlas con herramientas como llama.cpp o bitsandbytes.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue en produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) sobran en BF16.
- Consumidor: cabe en tarjetas de 12-16 GB (RTX 4080, 4070 Ti, 3060 12 GB) en BF16, y en 8 GB en cuantizacion de 8 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun los tags; tecnicamente compatible con vLLM y llama.cpp tras conversion, aunque no esta explicitamente verificado en la model card.
- Latencia y throughput: no disponibles.
- Tamano del repo: 40,2 GB, lo que sugiere que contiene multiples checkpoints (step-10 a step-50) ademas de los pesos principales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Negative-1Shot-0.6B | 4,02 B | No disponible (base Qwen3-4B: 32 768 tokens) | Accuracy@12 medio 35,89 % en AMC23/AIME24/AIME25/HMMT25 | No disponible | Hub (91 descargas) |
| Qwen/Qwen3-4B (base) | 4,02 B | 32 768 tokens | No comparable en la informacion disponible | Apache 2.0 (segun Qwen, no verificado en esta busqueda) | Hub |
| Qwen/Qwen3-0.6B (profesor negativo) | 0,6 B | 32 768 tokens (segun Qwen) | No disponible | Apache 2.0 (segun Qwen) | Hub |
| Qwen/Qwen3-14B (profesor positivo) | 14 B | 32 768 tokens (segun Qwen) | No disponible | Apache 2.0 (segun Qwen) | Hub |

No se dispone de comparativas publicadas en la model card frente a otros modelos del mismo tamano o tarea.

## Limitaciones y advertencias

- Licencia no declarada en la model card ni en los metadatos del Hub: no se puede asumir uso comercial libre hasta que el autor la especifique. La licencia del base Qwen3-4B es Apache 2.0 segun Qwen, pero la del ajuste no esta confirmada.
- Idiomas no declarados: no hay garantia de calidad fuera de ingles (los benchmarks matematicos son en ingles).
- Riesgo de alucinacion en razonamiento matematico: el modelo puede producir cadenas de razonamiento plausibles con respuestas incorrectas; la guia metodologica del articulo ("Let's Fail Step by Step") sugiere que el entrenamiento con profesores negativos aumenta el riesgo de pasos incorrectos.
- Evaluacion con "thinking" desactivado: el rendimiento reportado no cubre el modo de razonamiento extendido de Qwen3, que podria cambiar significativamente la calidad y el coste de inferencia.
- Entrenamiento muy corto (50 pasos) y con un unico dataset (OpenThoughts math 30k): riesgo de sobreajuste al dominio matematico y falta de generalizacion a otras tareas.
- Sin cuantizaciones oficiales: los pesos solo se publican en safetensors, por lo que el despliegue en entornos de bajos recursos requiere conversion adicional.
- Tamano del repo (40,2 GB) por la inclusion de multiples checkpoints: conviene descargar solo el checkpoint deseado para no saturar el almacenamiento.
- Sin resultados por benchmark ni comparativa con el base Qwen3-4B: no es posible cuantificar la mejora frente al modelo original con los datos publicados.
- Descargas y likes muy bajos (91 descargas, 0 likes): modelo recien publicado, con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-0.6B
- Checkpoint por defecto (step-50): https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-0.6B/tree/step-50
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Articulo: https://arxiv.org/abs/2612.15491
