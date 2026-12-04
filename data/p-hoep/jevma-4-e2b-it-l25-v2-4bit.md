# p-hoep/jevma-4-E2B-it-L25-v2-4bit

## Resumen

jevma-4-E2B-it-L25-v2-4bit es una cuantizacion de 4 bits (NF4, via bitsandbytes) del modelo jevma-4-E2B-it-L25-v2, desarrollado por el usuario p-hoep. No es un modelo generativo de proposito general, sino un modelo de decision de un solo paso ("System 1") construido sobre una base Gemma 4 E2B de 25 capas, con una cabeza de clasificacion denominada EquivariantOptionHead en float32, seis tokens de pausa latentes, temperatura aprendida por prompt y soporte de un numero ilimitado de opciones.

El modelo resuelve una tarea concreta: dado un contexto y una lista de opciones, seleccionar la mas adecuada y devolver una salida estructurada con un esquema estricto. Se evalua mediante el banco JevBench, donde el modelo base en bf16 alcanza el 84,72% en el split original, mientras que esta variante cuantizada obtiene el 75,00% con una latencia mediana de 90,9 ms en GPU.

Su relevancia practica radica en el binomio latencia-coste: con 3.303.875.865 parametros y un repositorio de 4,8 GB, ofrece decisiones en decenas de milisegundos y un 100% de validez estricta de esquema en JevBench, lo que lo hace apto para enrutamiento, triaje y automatizacion de decisiones dentro de pipelines, a cambio de una perdida de precision medible frente a la version bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 E2B (25 capas) con cabeza EquivariantOptionHead en float32; modelo de decision System 1 de un solo paso |
| Parametros totales | 3.303.875.865 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048+ tokens (contextos truncados por el medio, "middle-truncated") |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes); existen variantes bf16, 8-bit INT8 y ONNX-Q4 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (runtime PyTorch / bitsandbytes) |

## Arquitectura y entrenamiento

El modelo parte de una base Gemma 4 E2B de 25 capas y sustituye la generacion autoregresiva por un cabezal de decision de un solo paso (System 1). Sobre el tronco se anade una EquivariantOptionHead en float32 que puntua simultaneamente cualquier numero de opciones, seis tokens de pausa latentes que actuan como estado interno de computo antes de decidir, y una temperatura aprendida por prompt que calibra la distribucion de salida. Los contextos se truncan por el medio para conservar el inicio y el final de la informacion, una tecnica habitual para mantener senales relevantes cuando la entrada supera la ventana.

El entrenamiento se apoya en el corpus de destilacion SargeDev/jev-distill-corpus-v3 y en un proceso de calibracion de un solo paso. La model card no detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO; esa informacion no esta disponible. La innovacion principal es el diseno como clasificador calibrado: la evaluacion reporta ECE y Brier, lo que indica que el objetivo de entrenamiento prioriza probabilidades bien calibradas sobre la generacion libre de texto.

## Capacidades

- Decision entre opciones multiples con un numero ilimitado de alternativas, devolviendo una seleccion unica.
- Salida con esquema estricto: 100,0% de validez estricta de esquema en las 231 tareas publicas de JevBench.
- Calibracion de confianza: reporta ECE y Brier por split, util para umbrales de derivacion.
- Inferencia de un solo paso (sin cadena de razonamiento larga), con latencia mediana de 90,9 ms en el split original.
- Manejo de contextos truncados por el medio para entradas de 2048+ tokens.
- Capacidad multilingue limitada al ingles.
- No se documentan tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Triaje de incidentes en operaciones: dado un contexto de alerta (por ejemplo, CPU al 100% en una replica y pool de conexiones agotado) y un conjunto de acciones posibles, el modelo selecciona la accion recomendada en torno a 90 ms, lo que permite integrarlo en bucles de respuesta automatica.
- Enrutamiento de peticiones en un gateway: clasificar cada consulta entrante entre un conjunto de rutas o modelos especializados, aprovechando el soporte de opciones ilimitadas y la validez estricta de esquema para el parseo posterior.
- Clasificacion de tickets de soporte: asignar categoria o cola a partir del texto del ticket y una lista de categorias, con la confianza calibrada (ECE) como criterio para derivar casos ambiguos a revision humana.
- Automatizacion de decisiones en pipelines CI/CD: elegir entre acciones como reintentar, revertir o escalar ante un fallo de build, con latencia compatible con ejecucion en linea.
- Moderacion y politica de contenido: seleccionar la etiqueta de politica aplicable entre un catalogo de categorias, usando el Brier score para fijar umbrales conservadores.
- Sistemas de recomendacion de accion en asistentes: dado el estado de una conversacion y varias respuestas candidatas, elegir la mas adecuada en un solo paso, sin coste de generacion autoregresiva.
- Despliegue en el navegador o en entornos con poca VRAM: la variante ONNX-Q4 del mismo modelo (2,02 GB) permite ejecutar la misma tarea via WebGPU si el presupuesto de memoria es muy ajustado.

## Benchmarks y rendimiento

Resultados oficiales de JevBench (231 tareas publicas: 48 easy, 72 original, 111 hard), evaluados via `/v1/systemone`:

| Split | Precision | ECE (menor es mejor) | Brier (menor es mejor) | Parafraseo | Latencia p50 |
|---|---|---|---|---|---|
| easy | 100,00% | 0,0367 | 0,0213 | no disponible | 90,3 ms |
| original | 75,00% | 0,0975 | 0,2737 | 88,9% | 90,9 ms |
| hard | 41,44% | 0,2172 | 0,7485 | no disponible | 99,2 ms |

Comparativa dentro de la familia L25-v2:

| Variante | Disco (GB) | easy acc | easy ECE | original acc | original ECE | original parafraseo | hard acc | hard Brier | original p50 |
|---|---|---|---|---|---|---|---|---|---|
| bf16 (flagship) | 6,28 | 100,00% | 0,0171 | 84,72% | 0,0703 | 86,1% | 45,95% | 0,7325 | 55,2 ms |
| 8-bit INT8 | 5,06 | 100,00% | 0,0197 | 81,94% | 0,0619 | 80,6% | 45,95% | 0,7280 | 231,4 ms |
| 4-bit NF4 (esta) | 4,51 | 100,00% | 0,0367 | 75,00% | 0,0975 | 88,9% | 41,44% | 0,7485 | 90,9 ms |
| ONNX-Q4 (WebGPU) | 2,02 | 100,00% | 0,0190 | 80,56% | 0,0557 | 88,9% | 48,65% | 0,7152 | 68,0 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 4,5-5 GB para los pesos en 4-bit NF4; el runtime es PyTorch con bitsandbytes, por lo que se recomienda al menos 6-8 GB de VRAM para margen de activaciones.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y bitsandbytes; una RTX 3060 de 12 GB o superior es suficiente. Para despliegues de alto volumen, A100 o H100 no son necesarias por tamano, pero aportan mayor throughput.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas (RTX 3060, 4060, 4070, 4080, 4090; tambien en GPUs de portatil con 8 GB).
- Opciones de despliegue: PyTorch + bitsandbytes como runtime documentado; la model card no menciona vLLM, llama.cpp, Ollama ni TGI para esta variante. Para entornos sin CUDA existe la variante ONNX-Q4 con WebGPU.
- Latencia: mediana de 90,9 ms en el split original y 99,2 ms en hard, medida en el hardware de evaluacion del autor (no especificado). El throughput no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (original) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jevma-4-E2B-it-L25-v2-4bit (esta) | 3,30 B | 2048+ | 75,00% | Apache 2.0 | Hugging Face, 0 descargas |
| jevma-4-E2B-it-L25-v2 (bf16) | 3,30 B | 2048+ | 84,72% | Apache 2.0 | Hugging Face |
| jevma-4-E2B-it-L25-v2-8bit | 3,30 B | 2048+ | 81,94% | Apache 2.0 | Hugging Face |
| jevma-4-E2B-it-L25-v2-ONNX-Q4 | 3,30 B | 2048+ | 80,56% | Apache 2.0 | Hugging Face |

No se dispone de comparacion con modelos de decision de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision por cuantizacion: cae del 84,72% al 75,00% en el split original y del 45,95% al 41,44% en hard respecto al bf16, con peor calibracion (ECE 0,0975 frente a 0,0703).
- Rendimiento bajo en tareas dificiles: 41,44% de precision en el split hard, insuficiente para decisiones criticas sin supervision humana.
- Solo ingles: la model card declara unicamente el idioma en; no hay evidencia de comportamiento en castellano.
- No es un modelo generativo: no produce texto libre, sino una seleccion entre opciones; no sirve para chat, redaccion ni generacion de codigo.
- Contexto limitado a 2048+ tokens con truncado por el medio, lo que puede eliminar informacion relevante de la parte central de entradas largas.
- Sesgos: no se documentan analisis de sesgo; al derivar de Gemma 4 y de un corpus de destilacion especifico, puede heredar sesgos de ambos.
- Riesgo de alucinacion: bajo en el sentido generativo (no inventa texto), pero puede elegir opciones incorrectas con alta confianza; usar los valores de ECE y Brier para fijar umbrales.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Gemma 4 del que deriva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-4bit
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2
- Variante 8-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-8bit
- Variante ONNX-Q4: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-ONNX-Q4
- Repositorio de codigo, notebooks y exportadores: https://github.com/P-Hoep/Jevma-2b
- Dataset de destilacion: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- JevBench: https://huggingface.co/fstandhartinger/jevbench
