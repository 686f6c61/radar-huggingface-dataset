# sojeongrhee/robotalk-rlvr

## Resumen

RoboTalk-RLVR es un conjunto de adaptadores LoRA publicados por sojeongrhee sobre el modelo base Qwen3-VL-8B-Instruct, disenados para actuar como politicas descentralizadas en tareas de cocina colaborativas entre dos robots dentro del entorno RoboTalk. Cada robot ejecuta su propia copia de la politica, procesa sus propias imagenes de camara y se comunica con su companero en lenguaje natural mientras invoca habilidades de alto nivel como mirar, navegar, coger, colocar o esperar. El modelo resuelve el problema de la coordinacion multiagente con planificacion implicita en lenguaje natural y uso de herramientas, sin necesidad de un planificador central.

El repositorio contiene dos variantes: `sft15`, punto de partida entrenado con supervisión sobre 615 demostraciones (15 por tarea en 41 tareas), y `rl`, obtenido tras 90 actualizaciones de aprendizaje por refuerzo con recompensas verificables (RLVR). La innovacion principal es que la recompensa la calcula un verificador simbolico de la tarea, sin modelo de recompensa aprendido ni demostraciones adicionales durante la fase RL. El modelo base aporta arquitectura vision-lenguaje de 8B parametros y una ventana de contexto amplia, adecuada para episodios multi-turno con observaciones visuales.

Es relevante ahora porque demuestra que el RLVR puede mejorar de forma sustancial (de 40,0 % a 67,0 % de exito estricto en el escenario L0 AA) sobre un SFT con pocas demostraciones, superando incluso a un adaptador oficial entrenado con 10 veces mas datos (SFT-150). La publicacion esta vinculada al paper arXiv 2609.23997 y al dataset DorianAtSchool/RoboTalk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-lenguaje Qwen3-VL-8B-Instruct |
| Parametros totales | no disponible (adaptadores LoRA; el modelo base es de 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bfloat16 en el ejemplo de uso) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |
| Rango LoRA | r = 16, alpha = 32, dropout 0 durante RL |
| Modulos adaptados | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Revision del modelo base | 0c351dd01ed87e9c1b53cbc748cba10e6187ff3b |
| Tamano del repo | 0,3 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo no es un transformer entrenado desde cero, sino un conjunto de adaptadores LoRA de rango 16 y alpha 32 aplicados sobre las proyecciones de atencion y MLP del Qwen3-VL-8B-Instruct. La politica es compartida por ambos robots: una unica copia de los pesos se ejecuta en cada agente, que ve sus propias observaciones y produce mensajes en lenguaje natural y llamadas a habilidades. El entrenamiento se divide en dos fases. La primera, `sft15`, es un ajuste supervisado sobre 615 demostraciones oficiales del dataset RoboTalk (15 por tarea, 41 tareas). La segunda, `rl`, parte de `sft15` y aplica 90 actualizaciones de RLVR con 8 condiciones de inicio por actualizacion y 8 episodios por condicion (64 episodios por actualizacion), usando 720 condiciones de inicio distintas, cada una una sola vez, y sin mostrar las acciones demostradas.

La recompensa es simbolica y verificable: R = S + 0,5 (Psi_fin - Psi_ini) - 0,1 [llamada rechazada] - 0,1 N_repeat, donde S vale 1 solo si se alcanza el objetivo sin llamadas rechazadas, Psi combina la fase de apertura (25 %) y la media de condiciones de objetivo no satisfechas al inicio (75 %), y N_repeat penaliza mensajes, observaciones o esperas repetidas sin cambio de estado. La ventaja de cada episodio es su retorno menos la media de los otros 7 episodios de la misma condicion de inicio, asignada a todas las decisiones de ambos robots y reescalada si la magnitud media del lote supera un valor de referencia. Se usa coeficiente KL de 0,01 contra el modelo `sft15` congelado, learning rate 7e-5, 3 actualizaciones de warm-up, recorte de norma de gradiente a 1,0, sin bonus de entropia, temperatura de muestreo 1,0 y semilla 0 (una sola ejecucion).

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa imagenes de camara junto con texto para decidir la siguiente accion.
- Uso de herramientas (tool calling): invoca habilidades de alto nivel como look, navigate, pick, place y wait.
- Coordinacion multiagente: se comunica en lenguaje natural con un robot companero para acordar un plan y repartir tareas.
- Razonamiento multi-paso: ejecuta episodios largos con multiples turnos de observacion, dialogo y accion.
- Planificacion implicita: la fase de apertura del episodio requiere que ambos robots acuerden un plan antes de actuar.
- Capacidades multilingues: solo ingles (segun la model card).
- Capacidades especiales: politica descentralizada compartida, entrenada con RLVR y verificador simbolico; no se documentan modos de pensamiento, audio ni otras capacidades fuera del formato RoboTalk.

## Casos de uso

- Investigacion en coordinacion multi-robot: sirve como politica de referencia para experimentos de dos robots en tareas de cocina, con episodios reproducibles mediante el repositorio de codigo.
- Benchmark de RLVR en robotica: permite comparar RL con recompensas verificables frente a SFT con muchas demostraciones, ya que el repo incluye ambos adaptadores (`sft15` y `rl`) sobre el mismo modelo base.
- Estudio de comunicacion emergente en lenguaje natural: el modelo genera mensajes entre robots para acordar planes, util para analizar protocolos de dialogo en tareas colaborativas.
- Evaluacion de generalizacion a verificadores mas estrictos: el conjunto L1-v5 rechaza picks y places fuera de alcance, lo que permite medir robustez ante reglas no vistas durante el entrenamiento.
- Prototipado de agentes con tool calling visual: el formato de prompt, definiciones de herramientas y observaciones puede reutilizarse para construir agentes que combinan vision y llamadas a habilidades.
- Docencia y divulgacion: el par `sft15`/`rl` ilustra de forma concreta el ciclo SFT + RLVR con recompensa simbolica y ventaja por grupo, adecuado para materiales formativos.
- Base para extension a nuevos entornos: los adaptadores pueden servir de inicializacion para otras tareas de manipulacion colaborativa, aunque fuera del formato RoboTalk su comportamiento no esta probado.

## Benchmarks y rendimiento

Exito estricto en % (objetivo alcanzado y ninguna llamada rechazada). Conjunto de test de 100 escenas de 10 tareas no vistas en entrenamiento. Decodificacion greedy.

| Modelo | Demostraciones | L0 AA | L0 AB | L0 AC | L1-v5 AB |
|---|---:|---:|---:|---:|---:|
| `sft15` | 615 | 40,0 (2 evaluaciones) | 45,8 (45,5-46,0; 2) | 40,0 (1) | 17,5 (1) |
| SFT-150 | 6.450 | 61,3 (61,0-62,0; 3) | 61,5 (61,0-62,0; 3) | 63,5 (1) | 30,5 (30,0-31,0; 2) |
| `rl` | 615 | 67,0 (66,0-68,0; 3) | 66,8 (65,5-68,0; 3) | 67,0 (1) | 40,8 (39,5-42,0; 2) |

Notas de lectura: los equipos son A = Panda sobre base movil Omron, B = GR1 sobre base flotante y C = UR5e sobre base movil Omron. AA son 100 episodios; AB y AC son 200 episodios (cada escena se ejecuta dos veces, una con cada robot como coordinador). L0 mantiene las reglas y habilidades de RoboTalk sin comprobar alcance; L1-v5 rechaza picks y places cuando el brazo no alcanza el objeto o el destino, y ningun modelo se entreno con esta comprobacion. `rl` proviene de una sola ejecucion (semilla 0), reevaluar los mismos pesos cambia el exito estricto hasta 3 puntos porcentuales, y checkpoints entre las actualizaciones 50 y 94 dieron 56-68 % en L0 AA y 56,5-66 % en L0 AB.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al cargar el modelo base Qwen3-VL-8B-Instruct en bfloat16 se requiere aproximadamente 16 GB solo para pesos, mas memoria para el procesador visual y las activaciones, por lo que en la practica conviene disponer de 24 GB o mas.
- GPU recomendadas: A100, H100 o L40S para evaluacion por lotes de episodios; RTX 4090 (24 GB) es viable para inferencia en bfloat16 con un solo episodio a la vez.
- GPU de consumo: cabe en RTX 4090 y, con cuantizacion del modelo base (no incluida en el repo de adaptadores), podria intentarse en GPUs de 16 GB, aunque no esta documentado por el autor.
- Despliegue: transformers + peft (ejemplo oficial con `AutoModelForImageTextToText` y `PeftModel`); vLLM, llama.cpp, Ollama y TGI no estan documentados para estos adaptadores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito estricto (L0 AA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboTalk-RLVR (`rl`) | LoRA sobre Qwen3-VL-8B | no disponible | 67,0 % | apache-2.0 | Hugging Face (este repo) |
| RoboTalk-RLVR (`sft15`) | LoRA sobre Qwen3-VL-8B | no disponible | 40,0 % | apache-2.0 | Hugging Face (este repo) |
| RoboTalk-Qwen3-VL-8B-Instruct-150traj (SFT-150) | LoRA sobre Qwen3-VL-8B | no disponible | 61,3 % | no disponible | Hugging Face (DorianAtSchool) |
| Qwen3-VL-8B-Instruct (base, sin adaptar) | 8B | no disponible | no disponible | no disponible | Hugging Face (Qwen) |

## Limitaciones y advertencias

- El modelo solo se entreno y evaluo con el formato de prompt, definiciones de herramientas y observaciones de RoboTalk; fuera de ese formato su comportamiento no esta probado.
- Solo soporta ingles segun la model card.
- Los resultados provienen de una unica ejecucion de RL (semilla 0); se desconoce la varianza entre ejecuciones y la reevaluacion de los mismos pesos puede variar hasta 3 puntos porcentuales.
- El rendimiento en L1-v5 (verificador mas estricto, no visto en entrenamiento) cae a 40,8 %, lo que indica fragilidad ante reglas mas realistas de alcanzabilidad.
- Riesgo de alucinacion en los mensajes entre robots y en la seleccion de habilidades; el propio diseno de recompensa penaliza llamadas rechazadas y repeticiones, lo que sugiere que estos fallos son frecuentes en modelos menos entrenados.
- Sesgos conocidos: no documentados por el autor; al ser un adaptador de robotica entrenado en un simulador concreto, puede heredar sesgos del dataset RoboTalk y del modelo base.
- Licencia apache-2.0 para los adaptadores, pero el uso comercial del modelo base Qwen3-VL-8B-Instruct debe verificarse por separado.
- No apto para produccion fuera de investigacion sin validacion adicional; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sojeongrhee/robotalk-rlvr
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset RoboTalk: https://huggingface.co/datasets/DorianAtSchool/RoboTalk
- Paper RoboTalk: https://arxiv.org/abs/2609.23997
- Repositorio de codigo: https://github.com/sojeongrhee/robotalk-rlvr
- Adaptador oficial SFT-150: https://huggingface.co/DorianAtSchool/RoboTalk-Qwen3-VL-8B-Instruct-150traj
