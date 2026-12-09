# yu-ken0207/Llama-3.1-8B-ALFWorld-InteractivePlanner-NoList-LoRA

## Resumen

Llama-3.1-8B-ALFWorld-InteractivePlanner-NoList-LoRA es un adaptador LoRA desarrollado por el usuario yu-ken0207 sobre el modelo base unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit. Su proposito es actuar como planificador interactivo en ALFWorld, un entorno de simulacion textual de tareas domesticas (tipo TextWorld/ALFRED) en el que un agente debe completar tareas del hogar emitiendo comandos en lenguaje natural. A diferencia de su version predecesora, este adaptador no recibe una lista de comandos validos: debe escribir cada comando por si mismo a partir de la tarea, un plan de alto nivel, la descripcion de la habitacion y las ultimas seis interacciones con el juego.

El modelo resuelve un cuello de botella concreto de los agentes en entornos interactivos: la dependencia de un conjunto predefinido de acciones admisibles. Al eliminar esa lista, el adaptador puede desplegarse en escenarios donde el entorno no expone las acciones validas, algo habitual en robotica y en juegos textuales abiertos. Se entrena sobre el dataset yu-ken0207/ALFWorld-InteractivePlanner-ExpertSteps y se apoya en un segundo adaptador, TaskDecomposer, que genera el plan de alto nivel.

Es relevante ahora porque demuestra que un modelo de 8B de parametros, con un ajuste fino LoRA ligero (repo de 0,1 GB), alcanza tasas de exito cercanas a las de metodos de exploracion mas costosos como ETO (67,2%-72,4% en valid_unseen), manteniendo un 94% de comandos aceptados tal cual se escriben. La ficha se basa exclusivamente en la model card publicada; los datos no presentes en ella se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 8.030 millones en el modelo base; el adaptador LoRA ocupa 0,1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Llama 3.1, 128k tokens, no confirmada en la model card) |
| Tipos de cuantizacion | el modelo base de referencia esta en bnb-4bit; el adaptador se distribuye en safetensors (precision del adaptador no especificada) |
| Idiomas soportados | en, zh (la instruccion de ejemplo esta en chino tradicional) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base en bnb-4bit o bfloat16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-3.1-8B-Instruct, un transformer decoder-only denso de 8B parametros. El ajuste se realiza con LoRA mediante PEFT, sobre la version cuantizada a 4 bits de unsloth, lo que reduce el coste de entrenamiento e inferencia. El entrenamiento usa el dataset ALFWorld-InteractivePlanner-ExpertSteps, compuesto por trayectorias expertas en las que el agente recibe tarea, plan, descripcion de habitacion y las ultimas seis interacciones (comando y respuesta del juego), y debe generar el siguiente comando. El prompt de entrenamiento tiene un formato fijo (indentacion de 8 espacios y terminacion con 7 espacios) que debe reproducirse caracter por caracter en inferencia.

La innovacion principal es la eliminacion de la lista de comandos admisibles: el modelo aprende a redactar comandos validos sin copiarlos de un conjunto cerrado. La evaluacion se hace con decodificacion greedy, maximo de 50 comandos por partida y planes generados por el adaptador TaskDecomposer. Se selecciono el checkpoint del paso 1760 tras evaluar checkpoints cada 440 pasos (38%, 44%, 60% y 62% de exito en 50 partidas de entrenamiento retenidas). No se detalla en la model card el numero de tokens de entrenamiento ni si hubo RLHF/DPO; se indica implicitamente aprendizaje supervisado sobre pasos expertos.

## Capacidades

- Generacion de comandos de accion para entornos interactivos textuales (ALFWorld), un comando por turno.
- Planificacion interactiva de tareas domesticas de varios pasos (localizar, coger, abrir, colocar objetos).
- Escritura autonoma de comandos sin depender de una lista de acciones validas.
- Seguimiento de un plan de alto nivel generado por un modulo externo (TaskDecomposer).
- Uso de memoria de corto plazo: incorpora las ultimas seis interacciones con el juego para evitar repetir acciones fallidas.
- Capacidad multilingue limitada a en y zh (la instruccion de ejemplo esta en chino tradicional).
- No se documenta soporte de tool calling generico, function calling, agentes multi-herramienta, vision ni audio.
- No se documenta modo de razonamiento explicito (thinking mode) ni etiquetas think.

## Casos de uso

- Agentes en entornos textuales tipo ALFWorld/TextWorld: el adaptador emite comandos validos sin lista de acciones, lo que permite integrarlo en juegos o simuladores que no exponen las acciones admisibles.
- Robotica domestica simulada: sirve como modulo de traduccion de un plan de alto nivel a comandos ejecutables en un simulador de hogar, con memoria de las ultimas interacciones para corregir errores.
- Investigacion en planificacion de agentes: permite comparar estrategias con y sin lista de acciones admisibles manteniendo el mismo modelo base y datos, como hace la model card con la version list.
- Evaluacion de robustez de agentes LLM: al escribir comandos libres, el 94% son aceptados tal cual, lo que lo hace util para medir la tasa de comandos invalidos en pipelines de agentes.
- Generacion de trayectorias sinteticas: puede usarse para producir datos de interaccion en entornos de simulacion y ampliar datasets de entrenamiento de agentes.
- Prototipado de asistentes de tareas paso a paso: con un plan generado por otro modelo, el adaptador convierte instrucciones de alto nivel en acciones concretas, util para demos de asistentes domesticos.
- Despliegue ligero en GPU de consumo: al ser un adaptador LoRA sobre un base de 8B en 4 bits, cabe en GPUs de gama alta de consumo para experimentacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion estandar de ALFWorld, greedy, maximo 50 comandos, planes de TaskDecomposer):

| Split | Metrica | Version list (elige de la lista) | Version no-list (tal cual) | No-list con comandos rechazados sustituidos |
|---|---|---:|---:|---:|
| valid_unseen | Tareas completadas | 97/134 (72,4%) | 93/134 (69,4%) | 94/134 (70,1%) |
| valid_unseen | Comandos aceptados tal cual | 97,7% | 94,0% | 96,6% |
| valid_seen | Tareas completadas | 108/140 (77,1%) | 107/140 (76,4%) | 98/140 (70,0%) |
| valid_seen | Comandos aceptados tal cual | 97,2% | 94,9% | 95,8% |

Comparacion estadistica: McNemar p = 0,39 (valid_unseen) y p = 1,00 (valid_seen) frente a la version list, sin diferencias detectables. La sustitucion de comandos rechazados no mejora y en valid_seen empeora (p = 0,035). Referencia externa: ETO reporta 67,2% (Llama-2-7B-Chat ajustado con partidas expertas) y 72,4% tras entrenamiento con exploracion en los mismos 134 juegos de valid_unseen; la model card advierte que la comparacion es orientativa por diferencias de base, prompt y datos.

## Requisitos de hardware

- VRAM estimada: el base en bnb-4bit ronda los 5-6 GB; en bfloat16 completo, unos 16 GB. El adaptador LoRA anade un coste minimo (0,1 GB en disco).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el base en 4 bits; A100/H100 para evaluacion a gran escala o bfloat16.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 con el base cuantizado a 4 bits.
- Opciones de despliegue: transformers + PEFT (metodo documentado), llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF (no documentado en la model card), vLLM/TGI no documentados.
- Latencia y throughput: no disponibles en la informacion proporcionada. La generacion es de 32 tokens nuevos por turno con decodificacion greedy, lo que sugiere latencias bajas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld valid_unseen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (no-list) | 8B (LoRA) | no disponible | 69,4% tareas (94,0% comandos aceptados) | llama3.1 | Hugging Face, 0 descargas |
| Llama-3.1-8B-ALFWorld-InteractivePlanner-LoRA (list) | 8B (LoRA) | no disponible | 72,4% tareas (97,7% comandos aceptados) | llama3.1 | Hugging Face |
| ETO (Llama-2-7B-Chat + exploracion) | 7B | no disponible | 67,2%-72,4% tareas | no disponible | paper arXiv 2403.02502 |
| Base Llama-3.1-8B-Instruct sin ajuste | 8B | 128k | no disponible (no evaluado en la model card) | llama3.1 | Hugging Face, ampliamente disponible |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado solo para ALFWorld; no es un modelo generalista y su uso fuera de ese entorno no esta validado.
- Dependencia del formato de prompt: debe coincidir caracter por caracter con la plantilla de entrenamiento (indentacion de 8 espacios, terminacion con 7 espacios); cualquier variacion degrada el rendimiento.
- Dependencia de TaskDecomposer para el plan de alto nivel; sin plan, el comportamiento no esta documentado.
- Tasa de comandos no aceptados del 6% en valid_unseen; la mayoria son "go to" a lugares inaccesibles, con la respuesta "Nothing happens.".
- Riesgo de alucinacion de acciones o lugares no presentes en la habitacion; no se documenta mitigacion.
- Idiomas limitados a en y zh; no se garantiza comportamiento en castellano.
- Licencia llama3.1: uso comercial sujeto a los terminos de la licencia de Llama 3.1, que incluyen restricciones y obligaciones de atribucion.
- Repo con 0 descargas y 0 likes: sin validacion externa por la comunidad; evaluacion de una sola ejecucion de entrenamiento y una sola evaluacion por split.
- El modelo base de referencia esta cuantizado a 4 bits, lo que puede introducir perdida de precision frente a bfloat16.
- No se documentan sesgos especificos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/yu-ken0207/Llama-3.1-8B-ALFWorld-InteractivePlanner-NoList-LoRA
- Modelo base: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit
- Version list: https://huggingface.co/yu-ken0207/Llama-3.1-8B-ALFWorld-InteractivePlanner-LoRA
- TaskDecomposer: https://huggingface.co/yu-ken0207/Llama-3.1-8B-ALFWorld-TaskDecomposer-LoRA
- Dataset: https://huggingface.co/datasets/yu-ken0207/ALFWorld-InteractivePlanner-ExpertSteps
- Codigo de entrenamiento y evaluacion: https://github.com/yu-ken0207/llama-lora-finetuner
- Resultados detallados: https://github.com/yu-ken0207/llama-lora-finetuner/blob/main/eval/RESULTS.md
- Directorio de resultados por partida: https://github.com/yu-ken0207/llama-lora-finetuner/tree/main/eval/results
- Paper ETO: https://arxiv.org/abs/2403.02502
