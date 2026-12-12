# yu-ken0207/Llama-3.1-8B-ALFWorld-InteractivePlanner-LoRA

## Resumen

Llama-3.1-8B-ALFWorld-InteractivePlanner-LoRA es un adaptador LoRA desarrollado por yu-ken0207 sobre el modelo base unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit. Su proposito es actuar como planificador interactivo dentro de ALFWorld, un entorno de simulacion de tareas domesticas en formato de juego de texto, donde el agente debe completar instrucciones del tipo "coloca el salero en el armario junto a la nevera" emitiendo un comando por turno.

El adaptador recibe en cada paso la tarea, un plan de alto nivel generado por un modelo auxiliar (TaskDecomposer), la descripcion de la habitacion, los ultimos seis comandos con las respuestas del entorno y la lista de comandos aceptados en ese momento. Devuelve el siguiente comando copiado de esa lista, lo que garantiza que la accion sea sintacticamente valida para el simulador.

Es relevante porque demuestra que un modelo de 8B con un adaptador ligero (repo de 0,1 GB) puede pasar de un 11,2 % de tareas completadas en modo few-shot a un 72,4 % en el split `valid_unseen` de ALFWorld, acercandose a resultados de referencia de modelos mucho mayores como ReAct con PaLM-540B (71 %), aunque con una configuracion de evaluacion distinta que incluye la lista de comandos aceptados en cada turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 3.1 8B Instruct |
| Parametros totales | 8B en el modelo base; el adaptador LoRA ocupa 0,1 GB en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta hasta 128k tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | modelo base en bnb-4bit; el adaptador se distribuye en safetensors |
| Idiomas soportados | en, zh |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (adaptador LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Llama 3.1 8B Instruct en una variante cuantizada a 4 bits con bitsandbytes (bnb-4bit) publicada por unsloth. Se trata de un ajuste fino mediante LoRA, no de un modelo completo, por lo que hereda la arquitectura transformer decoder-only del base. El entrenamiento se realiza con el dataset yu-ken0207/ALFWorld-InteractivePlanner-ExpertSteps, compuesto por trayectorias expertas de ALFWorld con el formato de prompt exacto que el adaptador espera en inferencia.

El prompt de entrenamiento incluye tarea, plan, descripcion de habitacion, los ultimos seis comandos con sus respuestas y la lista de comandos aceptados; el objetivo es seleccionar el siguiente comando de esa lista. El autor indica que se guardaron checkpoints cada 440 pasos y que el adaptador publicado corresponde al paso 1320, elegido por su rendimiento en 50 partidas de entrenamiento reservadas (64 % de tareas completadas). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de comandos de accion para ALFWorld, copiados de una lista de comandos aceptados por el entorno.
- Planificacion interactiva paso a paso: dado un plan de alto nivel, lo traduce en comandos concretos turno a turno.
- Exploracion activa: cuando no conoce la ubicacion de un objeto, busca abriendo contenedores y visitando ubicaciones.
- Seguimiento de estado a corto plazo mediante los ultimos seis comandos y sus respuestas.
- Soporte de instrucciones en ingles y chino (segun la model card, con instruccion de ejemplo en chino).
- Capacidad de operar sin plan explicito (el autor reporta 68,7 % y 67,1 % en `valid_unseen` y `valid_seen` respectivamente), aunque el plan mejora el rendimiento en habitaciones vistas.
- No se documenta soporte de tool calling generico, agentes multi-paso fuera de ALFWorld, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en agentes embodied simulados: permite reproducir experimentos de ALFWorld con un modelo de 8B y un adaptador ligero, sin necesidad de GPUs de gran escala, como base para comparar estrategias de planificacion.
- Evaluacion de tecnicas de prompting y descomposicion de tareas: sirve para medir el impacto de incluir o no un plan de alto nivel en el exito de tareas (el autor reporta diferencias significativas en `valid_seen`, p = 0,013).
- Prototipado de asistentes de robotica domestica en simulacion: el adaptador traduce instrucciones en lenguaje natural a comandos validos del entorno, util para validar pipelines antes de pasar a un robot real.
- Generacion de datos sinteticos de trayectorias: al jugar partidas completas, puede producir secuencias de comandos y respuestas que alimenten otros entrenamientos o evaluaciones.
- Estudio de robustez ante formatos de accion: el autor compara el uso de lista de comandos frente a generacion libre, lo que permite analizar cuanto depende el exito de la restriccion del espacio de acciones.
- Benchmarking de adaptadores LoRA en tareas de planificacion: con 0,1 GB de pesos, es un candidato practico para comparar variantes de ajuste fino en entornos con recursos limitados.
- Docencia y divulgacion: ejemplo reproducible de ajuste fino con PEFT sobre Llama 3.1 para tareas de agentes, con codigo de entrenamiento y evaluacion publico.

## Benchmarks y rendimiento

Resultados reportados por el autor en los splits estandar de ALFWorld, con decodificacion greedy:

| Split | Metrica | Base con prompting few-shot | Con LoRA | Con LoRA sin plan | Con LoRA sin lista de comandos | Sin lista, mapeado al comando mas cercano |
|---|---|---:|---:|---:|---:|---:|
| `valid_unseen` | Tareas completadas | 15/134 (11,2 %) | 97/134 (72,4 %) | 92/134 (68,7 %) | 0/134 (0,0 %) | 30/134 (22,4 %) |
| | Comandos aceptados | 17,8 % | 97,7 % | 98,0 % | 4,5 % | 80,9 % |
| `valid_seen` | Tareas completadas | 12/140 (8,6 %) | 108/140 (77,1 %) | 94/140 (67,1 %) | 0/140 (0,0 %) | 43/140 (30,7 %) |
| | Comandos aceptados | 23,2 % | 97,2 % | 96,1 % | 0,8 % | 80,3 % |

El autor senala que la comparacion con la base con prompting es significativa (McNemar p = 9,7e-23 en `valid_unseen` y 2,5e-29 en `valid_seen`). Como referencia externa, cita ReAct con PaLM-540B (71 % en los mismos 134 juegos de `valid_unseen`, mejor de 6 prompts) y ETO con Llama-2-7B-Chat ajustado sobre partidas expertas (67,2 %), aunque advierte que no son comparaciones equivalentes porque este adaptador ve la lista de comandos aceptados en cada turno y se entrena con partidas expertas.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa 0,1 GB; el modelo base en 4 bits requiere aproximadamente 5-6 GB de VRAM para inferencia, aunque este dato no se especifica en la informacion proporcionada y depende de la implementacion.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del base en 4 bits, es plausible en GPUs de consumo con 8-12 GB, pero no se confirma.
- Cabe en GPU de consumo: no confirmado explicitamente; el uso de bnb-4bit sugiere que si en GPUs con suficiente VRAM para el base cuantizado.
- Opciones de despliegue: transformers con peft, tal como muestra el ejemplo de la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-ALFWorld-InteractivePlanner-LoRA (este) | 8B (base) + LoRA | no disponible | 72,4 % `valid_unseen`, 77,1 % `valid_seen` | llama3.1 | Hugging Face |
| Llama-3.1-8B-ALFWorld-InteractivePlanner-NoList-LoRA | 8B (base) + LoRA | no disponible | 93/134 y 107/140 (sin lista de comandos) | llama3.1 | Hugging Face |
| ReAct con PaLM-540B | 540B | no disponible | 71 % en `valid_unseen` (mejor de 6 prompts) | no disponible | referencia en paper |
| ETO con Llama-2-7B-Chat | 7B | no disponible | 67,2 % en `valid_unseen` | no disponible | referencia en paper |

## Limitaciones y advertencias

- Dependencia critica de la lista de comandos aceptados: sin ella, el adaptador completa 0 partidas porque sus comandos no coinciden con el formato del juego.
- El prompt debe coincidir caracter a caracter con la plantilla de entrenamiento (indentacion de 8 espacios y terminacion con 7 espacios); cualquier desviacion puede degradar el rendimiento.
- El adaptador esta especializado en ALFWorld y no es un modelo generalista; su uso fuera de ese entorno no esta validado.
- Riesgo de alucinacion en la seleccion de comandos si la lista de acciones no se proporciona correctamente o si el estado del juego se describe de forma ambigua.
- Idiomas: solo en y zh segun la model card; no se garantiza comportamiento en castellano.
- Licencia llama3.1: el uso comercial esta sujeto a los terminos de la licencia de Llama 3.1, que deben revisarse antes de desplegar en produccion.
- Comparaciones con ReAct y ETO no son equivalentes, segun advierte el propio autor, por diferencias en el acceso a la lista de comandos y en el entrenamiento con partidas expertas.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera de ALFWorld.

## Enlaces

- Hugging Face: https://huggingface.co/yu-ken0207/Llama-3.1-8B-ALFWorld-InteractivePlanner-LoRA
- Modelo base: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit
- Adaptador TaskDecomposer: https://huggingface.co/yu-ken0207/Llama-3.1-8B-ALFWorld-TaskDecomposer-LoRA
- Adaptador NoList: https://huggingface.co/yu-ken0207/Llama-3.1-8B-ALFWorld-InteractivePlanner-NoList-LoRA
- Dataset: https://huggingface.co/datasets/yu-ken0207/ALFWorld-InteractivePlanner-ExpertSteps
- Codigo de entrenamiento y evaluacion: https://github.com/yu-ken0207/llama-lora-finetuner
- Resultados detallados: https://github.com/yu-ken0207/llama-lora-finetuner/blob/main/eval/RESULTS.md
- Resultados por partida: https://github.com/yu-ken0207/llama-lora-finetuner/tree/main/eval/results
- Paper ReAct: https://arxiv.org/abs/2210.03629
- Paper ETO: https://arxiv.org/abs/2403.02502
