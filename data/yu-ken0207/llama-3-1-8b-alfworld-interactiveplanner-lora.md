# yu-ken0207/Llama-3.1-8B-ALFWorld-InteractivePlanner-LoRA

## Resumen

Llama-3.1-8B-ALFWorld-InteractivePlanner-LoRA es un adaptador LoRA de tipo PEFT construido sobre `unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit`, es decir, sobre la variante de Meta Llama 3.1 de 8.000 millones de parametros en formato Instruct cuantizado a 4 bits. Lo desarrolla el usuario yu-ken0207 y su proposito es muy concreto: actuar como planificador interactivo paso a paso dentro de ALFWorld, un entorno de texto que simula tareas domesticas para agentes embodied. El modelo no genera texto libre, sino que elige la siguiente instruccion valida (un comando del juego) a partir de la tarea, un plan de alto nivel, la descripcion de la habitacion, las ultimas seis acciones con sus respuestas y la lista de comandos aceptados en ese turno.

La relevancia del adaptador esta en los resultados declarados: sobre las 134 partidas de `valid_unseen` (habitaciones nunca vistas en entrenamiento) el modelo base con prompting few-shot resuelve el 11,2 % de las tareas, mientras que el adaptador LoRA alcanza el 72,4 %; en `valid_seen` pasa del 8,6 % al 77,1 %. Son cifras cercanas al 71 % que el paper de ReAct reporta con PaLM-540B, aunque el autor advierte que la comparacion no es equivalente porque su agente ve la lista de comandos aceptados y fue entrenado con partidas de expertos.

Se trata de un artefacto de investigacion pequeno (unos 0,1 GB) pensado para integrarse en un pipeline de dos etapas junto a un descomponedor de tareas (TaskDecomposer) y un bucle de juego que ejecuta los comandos. No es un modelo de proposito general: su utilidad esta acotada al dominio ALFWorld y a la replicacion de experimentos de planificacion agentica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 3.1 8B Instruct, base cuantizada a 4 bits (bnb-4bit) |
| Parametros totales | 8B en el modelo base; el adaptador LoRA anade un numero de parametros no especificado en la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base Llama 3.1; el prompt de entrenamiento usa una ventana mucho menor (no cuantificada en la model card) |
| Tipos de cuantizacion | base en 4 bits (bitsandbytes); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | en, zh (la instruccion de ejemplo del prompt esta en chino tradicional) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre un Llama 3.1 8B Instruct cuantizado a 4 bits mediante bitsandbytes, cargado a traves de Unsloth. La arquitectura subyacente es un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, con 128.000 tokens de contexto nominal en el modelo original; el adaptador no modifica esa arquitectura, solo anade matrices de bajo rango entrenadas para la tarea. El entrenamiento se realizo con el dataset `yu-ken0207/ALFWorld-InteractivePlanner-ExpertSteps`, compuesto por pasos de partidas de expertos en ALFWorld, y el codigo de entrenamiento y evaluacion esta en el repositorio LlamaLoRAFinetuner.

El prompt de entrenamiento sigue una plantilla estricta tipo Alpaca con indentacion de 8 espacios y un cierre de 7 espacios tras `### Response:`; el autor insiste en que la inferencia debe reproducirla caracter a caracter. La innovacion tecnica no esta en la arquitectura sino en el diseno del bucle: el modelo recibe en cada turno la lista cerrada de comandos que el juego acepta y responde copiando uno de ellos, lo que reduce drasticamente las salidas invalidas (el 97,7 % de los comandos son aceptados en `valid_unseen` frente al 17,8 % del base con prompting). El checkpoint publicado es el de paso 1320, seleccionado entre cuatro checkpoints guardados cada 440 pasos segun su tasa de exito en 50 partidas de entrenamiento reservadas (46 %, 46 %, 64 % y 62 %).

## Capacidades

- Seleccion de la siguiente accion en entornos de texto tipo ALFWorld, copiada de una lista cerrada de comandos validos.
- Planificacion interactiva multi-paso: mantiene el hilo de la tarea a lo largo de hasta 50 comandos por partida.
- Busqueda activa de objetos: cuando no conoce la ubicacion de un objeto, explora habitaciones y abre contenedores hasta encontrarlo.
- Uso de un plan de alto nivel generado por otro modelo (TaskDecomposer) como contexto; tambien funciona sin plan, con rendimiento algo inferior en habitaciones vistas.
- Comprension de descripciones de habitaciones y de las respuestas del entorno en ingles.
- Seguimiento de instrucciones en chino tradicional (la instruccion del prompt de ejemplo esta en zh).
- Generacion de texto en ingles y chino heredada del modelo base Llama 3.1 Instruct.
- No dispone de tool calling generico, vision, audio ni modo de razonamiento explicito; su "herramienta" es la lista de comandos del juego.

## Casos de uso

- Investigacion en agentes embodied: reproducir el benchmark ALFWorld con un agente de 8B en lugar de modelos de cientos de miles de millones de parametros, abaratando la experimentacion. El adaptador esta entrenado especificamente para las partidas estandar de `valid_seen` y `valid_unseen`.
- Evaluacion de planificadores jerarquicos: emparejar este modelo con TaskDecomposer para estudiar como afecta la calidad del plan a la ejecucion, ya que el autor publica resultados con y sin plan.
- Baselines en articulos academicos: usar el adaptador como linea base fuerte (72,4 % en `valid_unseen`) frente a metodos de prompting como ReAct o BUTLER, con la cautela de que la comparacion no es like-for-like.
- Prototipado de asistentes de robotica domestica en simulacion: el bucle tarea-plan-habitacion-comandos es un esqueleto reutilizable para entornos de texto con acciones discretas, antes de trasladar el diseno a un simulador fisico.
- Docencia y divulgacion sobre agentes LLM: el repositorio LlamaLoRAFinetuner incluye el codigo de formateo de datos y de evaluacion completa, lo que facilita montar practicas sobre fine-tuning con LoRA y evaluacion con metricas de exito.
- Analisis de robustez ante ausencia de plan: el autor reporta que el plan ayuda de forma significativa en habitaciones vistas (p = 0,013) pero no en no vistas (p = 0,47), un caso de estudio util para quienes investigan la dependencia de contexto estructurado.
- Experimentos de eficiencia: al ser un adaptador de 0,1 GB sobre una base de 8B en 4 bits, permite iterar rapidamente en una sola GPU consumer, algo inviable con los modelos de referencia del paper original.

## Benchmarks y rendimiento

Resultados declarados por el autor en las partidas estandar de ALFWorld, con decodificacion greedy:

| Split | Metrica | Base con prompting few-shot | Con LoRA | Con LoRA sin plan |
|---|---|---:|---:|---:|
| `valid_unseen` | Tareas completadas | 15/134 (11,2 %) | 97/134 (72,4 %) | 92/134 (68,7 %) |
| `valid_unseen` | Comandos aceptados por el juego | 17,8 % | 97,7 % | 98,0 % |
| `valid_seen` | Tareas completadas | 12/140 (8,6 %) | 108/140 (77,1 %) | 94/140 (67,1 %) |
| `valid_seen` | Comandos aceptados por el juego | 23,2 % | 97,2 % | 96,1 % |

Significacion estadistica declarada: McNemar p = 9,7e-23 en `valid_unseen` y p = 2,5e-29 en `valid_seen` al comparar LoRA frente al base con prompting, emparejando por partida. Como referencia externa, el paper de ReAct reporta 71 % con PaLM-540B y 37 % con BUTLER en las mismas 134 partidas de `valid_unseen`, aunque el autor advierte que su agente ve la lista de comandos aceptados y fue entrenado con partidas de expertos.

## Requisitos de hardware

- VRAM estimada: la base se carga en 4 bits, por lo que cabe en torno a 6-8 GB para los pesos; con contexto y cache de atencion conviene reservar 10-12 GB.
- GPU consumer: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090). En 8 GB puede requerir reducir el contexto, que en esta tarea es corto.
- GPU de datacenter: A100, H100 o L40S para evaluar muchas partidas en paralelo con vLLM o TGI; el adaptador LoRA puede servirse sin fusionar.
- Despliegue: transformers + peft (ruta oficial del ejemplo), llama.cpp/Ollama si se fusiona el adaptador en un GGUF, vLLM y TGI con soporte de adaptadores LoRA.
- Latencia y throughput: no disponibles en la model card; al ser decodificacion greedy con salidas cortas (un comando por turno), la latencia por paso es baja en relacion con la generacion libre.
- Almacenamiento: repositorio de 0,1 GB para el adaptador; la base cuantizada anade varios GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld `valid_unseen` | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este adaptador (Llama 3.1 8B + LoRA) | 8B | 128k (base) | 72,4 % (97/134) | llama3.1 | Hugging Face, PEFT |
| Llama 3.1 8B Instruct con prompting few-shot | 8B | 128k | 11,2 % (15/134) | llama3.1 | Hugging Face |
| ReAct con PaLM-540B (paper) | 540B | no disponible | 71 % (mejor de 6 prompts) | no disponible | no disponible |
| BUTLER (paper) | no disponible | no disponible | 37 % (mejor de 8) | no disponible | no disponible |

La comparacion con ReAct y BUTLER no es equivalente segun el propio autor: este agente recibe la lista de comandos aceptados en cada turno y fue entrenado con partidas de expertos, ventajas que los metodos citados no tienen. Frente al mismo modelo base sin adaptador, la mejora es de mas de seis veces en tasa de exito.

## Limitaciones y advertencias

- Dominio cerrado: solo funciona bien en ALFWorld; fuera de ese entorno o de tareas domesticas de texto su comportamiento no esta validado.
- Dependencia estricta del prompt: el autor exige reproducir la plantilla caracter a caracter (indentacion de 8 espacios y cierre de 7 espacios); cualquier desviacion puede degradar la seleccion de comandos.
- Requiere la lista de comandos aceptados en cada turno; sin ese contexto el modelo no puede garantizar salidas validas.
- El plan de alto nivel proviene de otro modelo (TaskDecomposer); su calidad condiciona el resultado, aunque el adaptador funciona sin plan con una caida moderada.
- Riesgo de alucinacion: puede emitir comandos no presentes en la lista si el prompt no se respeta, aunque el entrenamiento lo penaliza.
- Sesgos: hereda los del modelo base Llama 3.1 Instruct; no se documentan evaluaciones de sesgo especificas para el adaptador.
- Idiomas: la evaluacion se realiza en ingles (ALFWorld) y la instruccion de ejemplo esta en chino tradicional; no hay evidencia de rendimiento en castellano.
- Licencia Llama 3.1 Community License: permite uso comercial con condiciones (atribucion "Built with Llama", restricciones de uso aceptable y limite de 700 millones de usuarios mensuales para ciertos supuestos); conviene revisar el texto completo antes de produccion.
- Madurez: cero descargas y cero likes en el momento de la consulta, creado y actualizado el mismo dia; no hay validacion independiente de los resultados.
- Tamano de muestra: la evaluacion se hizo una sola vez por split, con 134 y 140 partidas respectivamente.

## Enlaces

- Hugging Face: https://huggingface.co/yu-ken0207/Llama-3.1-8B-ALFWorld-InteractivePlanner-LoRA
- Modelo base: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit
- TaskDecomposer (modelo complementario): https://huggingface.co/yu-ken0207/Llama-3.1-8B-ALFWorld-TaskDecomposer-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/yu-ken0207/ALFWorld-InteractivePlanner-ExpertSteps
- Codigo de entrenamiento y evaluacion: https://github.com/yu-ken0207/LlamaLoRAFinetuner
- Resultados detallados: https://github.com/yu-ken0207/LlamaLoRAFinetuner/blob/main/eval/RESULTS.md
- Resultados por partida: https://github.com/yu-ken0207/LlamaLoRAFinetuner/tree/main/eval/results
- Paper de ReAct: https://arxiv.org/abs/2210.03629
