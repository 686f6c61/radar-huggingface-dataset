# ThorOdinson246/nl2sh-1.5b-Q4_K_M

## Resumen

nl2sh-1.5b es un modelo de generacion de comandos de shell a partir de instrucciones en lenguaje natural, desarrollado por el usuario ThorOdinson246. Se trata de un fine-tune con LoRA del modelo base Qwen2.5-Coder-1.5B-Instruct, entrenado sobre 125.770 pares de peticion en ingles y comando de shell, y distribuido como GGUF cuantizado en Q4_K_M (941 MB) junto con el adaptador LoRA original.

El modelo resuelve un problema muy concreto: traducir una peticion cotidiana ("find files bigger than 100MB in this folder") en una unica linea de comando POSIX/bash, sin prosa ni explicaciones. Su relevancia radica en que, pese a su tamano reducido, iguala estadisticamente a modelos cinco veces mayores en el benchmark InterCode-ALFA (0,620 frente a 0,613 de Qwen2.5-Coder-7B-Instruct sin ajustar), y funciona en CPU a traves de llama.cpp sin necesidad de GPU.

La arquitectura subyacente es la del transformer decoder de Qwen2.5-Coder, con la adaptacion LoRA fusionada en los pesos base y posteriormente cuantizada. El contexto y los parametros activos no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2.5-Coder) con LoRA fusionado (r=32, alfa=64) |
| Parametros totales | 1,5B (modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (941 MB) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (inferencia) y safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B-Instruct y aplica un fine-tune LoRA con rango 32, alfa 64 y dropout 0,05 sobre las proyecciones q, k, v, o, gate, up y down. La perdida se calcula unicamente sobre el turno del asistente. El adaptador resultante se fusiono en los pesos base y se cuantizo a GGUF Q4_K_M, que es el artefacto principal distribuido.

El conjunto de entrenamiento, ThorOdinson246/nl2sh-train, contiene 125.770 pares de lenguaje natural y comando de shell, de los cuales 123.700 se usaron para entrenamiento. El prompt de sistema empleado durante el entrenamiento fuerza al modelo a emitir una sola linea de comando sin texto adicional; ese prompt se incluye en el repositorio y es determinante para obtener el comportamiento esperado. Se usaron 64 tokens de presupuesto de generacion y decodificacion voraz (temperatura 0) en la evaluacion. No se informa de RLHF ni DPO.

## Capacidades

- Generacion de comandos de shell POSIX/bash a partir de peticiones en ingles.
- Salida restringida a una unica linea de comando, sin prosa ni bloques de codigo, cuando se usa el prompt de sistema entrenado.
- Ejecucion determinista con decodificacion voraz (temperatura 0).
- Inferencia en CPU mediante llama.cpp, con respuesta en aproximadamente un segundo segun el autor.
- Soporte de chat template de Qwen para integracion con transformers y peft.
- No dispone de capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Herramienta de linea de comandos local: utilidad como la del proyecto whatisit, que traduce una peticion a un comando y lo muestra o ejecuta, funcionando completamente en local y sin GPU.
- Generacion de comandos para administracion de sistema: un operador describe una tarea (buscar archivos grandes, gestionar permisos) y el modelo devuelve una linea de bash que puede ejecutarse tras revision.
- Integracion en scripts y pipelines: al devolver una salida limpia de una sola linea, se puede encadenar en automatizaciones que generen comandos dinamicamente a partir de parametros en lenguaje natural.
- Asistente embebido en terminales: integracion en un CLI que pida comandos al instante, aprovechando el bajo coste (941 MB) y la ejecucion en CPU.
- Entornos sin GPU: estaciones de trabajo modestas, contenedores o portatiles donde no hay acelerador, con lo que la inferencia en CPU cubre el caso de uso.
- Generacion de comandos para documentacion o tutoriales: creacion de ejemplos reproducibles a partir de descripciones, revisados posteriormente por el autor.

## Benchmarks y rendimiento

Evaluacion en InterCode-ALFA, 300 tareas, ejecucion real de comandos en contenedor, temperatura 0, presupuesto de 64 tokens, comparacion emparejada por tarea:

| Modelo | Tamano | Tasa de exito |
|---|---|---|
| GPT-4o (API en la nube, dato publicado por los autores del benchmark) | — | 0,73 |
| nl2sh-1.5b (este modelo) | 941 MB | 0,620 |
| Qwen2.5-Coder-7B-Instruct sin ajustar | 4,4 GB | 0,613 |
| Qwen2.5-Coder-1.5B-Instruct sin ajustar (base) | 941 MB | 0,540 |

El fine-tune mejora al modelo base en +0,080 puntos (p = 0,004, McNemar exacto). Frente al 7B sin ajustar la diferencia es de 0,007 con IC del 95 % [−0,050, +0,063] y p = 0,91; el autor subraya que se trata de un limite, no de una afirmacion de paridad: con 300 tareas solo se descartan diferencias superiores a unos 5 puntos. GPT-4o sigue por delante con unos 11 puntos de ventaja.

## Requisitos de hardware

- VRAM y RAM: aproximadamente 941 MB para el GGUF Q4_K_M, segun el autor cabe en cualquier maquina con CPU y suficiente RAM.
- GPU: no disponible informacion especifica; el modelo no requiere GPU y se ejecuta por defecto en CPU con llama.cpp.
- Cabe en cualquier tarjeta consumer, aunque el uso previsto es sin GPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-completion), PEFT + transformers sobre el adaptador, y el CLI whatisit.
- Latencia: respuesta en aproximadamente un segundo en CPU segun el autor.
- Rendimiento de tokens/s: no disponible.
- Advertencia practica: es necesario pasar --repeat-penalty 1.08 explicitamente; llama.cpp por defecto usa 1.0 y sin esa penalizacion la decodificacion voraz puede entrar en bucles de repeticion (por ejemplo, flags repetidas) y no lee el generation_config.json del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | InterCode-ALFA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nl2sh-1.5b | 1,5B | no disponible | 0,620 | Apache 2.0 | GGUF Q4_K_M + LoRA en HF |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | no disponible | 0,540 | Apache 2.0 | HF |
| Qwen2.5-Coder-7B-Instruct | 7B | no disponible | 0,613 | Apache 2.0 | HF |
| GPT-4o | no disponible | no disponible | 0,73 | propietaria | API |

## Limitaciones y advertencias

- Sesgos: no se informa de analisis de sesgos; es un modelo de generacion de comandos.
- Riesgo de alucinacion: puede producir comandos incorrectos o con flags inventadas; la evaluacion mide coincidencia exacta y solo el 62 % de las tareas pasan.
- Entrenado exclusivamente en ingles; no hay soporte multilingue declarado.
- La salida debe pasar por un extractor (inference/extract.py) que elimina bloques markdown, prompts `$` y preambulos, porque el modelo a veces no devuelve la linea limpia.
- Requiere el prompt de sistema entrenado para funcionar de forma fiable.
- Sin la penalizacion de repeticion adecuada, la decodificacion voraz puede entrar en bucles de repeticion.
- En las versiones recientes de llama.cpp, llama-cli -no-cnv no devuelve nada; hay que usar -sys/-st o llama-completion.
- Licencia Apache 2.0: permite uso comercial, aunque el modelo hereda las condiciones del Qwen2.5-Coder-1.5B-Instruct subyacente, tambien Apache 2.0.
- La comparativa con el 7B solo descarta diferencias superiores a unos 5 puntos; no se puede afirmar paridad.

## Enlaces

- Modelo: https://huggingface.co/ThorOdinson246/nl2sh-1.5b-Q4_K_M
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/ThorOdinson246/nl2sh-train
- CLI whatisit: https://github.com/ThorOdinson246/whatisit-nl2sh
- Benchmark InterCode-ALFA: https://github.com/westenfelder/InterCode-ALFA
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PEFT: https://github.com/huggingface/peft
