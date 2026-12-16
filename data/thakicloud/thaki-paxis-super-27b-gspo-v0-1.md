# ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1

## Resumen

Thaki-Paxis-Super-27B-GSPO-v0.1 es un adaptador LoRA de rango 96 publicado por ThakiCloud sobre el modelo base Qwen/Qwen3.8-27B, especializado en agentes de tool calling que corrigen errores en repositorios de código. El adaptador parte de harness-hub/Qwen3.8-27B-super-adapter (revision 3358a715, Apache-2.0) y anade una fase de entrenamiento con aprendizaje por refuerzo GSPO sobre entornos de ejecucion reales, con recompensa basada en la verificacion mediante tests ocultos y una penalizacion de 0.25 por finalizacion falsa.

El modelo resuelve un problema muy concreto: reparar un bug inyectado en una libreria Python a traves de las herramientas `bash`, `read_file`, `write_file` y `claim` dentro de un sandbox aislado, donde el exito lo decide una bateria de tests oculta. En la evaluacion sellada pre-registrada (100 tareas de 30 repositorios, 400 episodios por modelo) obtiene un 81,3% de exito frente al 77,3% de su punto de partida, una diferencia emparejada de +4,0 puntos porcentuales con intervalo de confianza del 95% de [−1,0, +9,0]. El umbral de superioridad pre-registrado (+5 pp con ambos limites inferiores por encima de cero) no se alcanzo; si se superaron los criterios de no inferioridad (margen de −5 pp) y las comprobaciones de comportamiento.

Su relevancia ahora es doble: por un lado, documenta un caso de evaluacion rigurosa con pre-registro y analisis de intervalos de confianza en el ambito de agentes de codigo; por otro, advierte de un fallo silencioso relevante en produccion, ya que con el layout de claves incorrecto vLLM omite el adaptador sin avisar y se ejecuta el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.8-27B; arquitectura hibrida del modelo base (claves `model.language_model.layers...`), no detallada en la informacion disponible |
| Parametros totales | No disponible (adaptador LoRA de rango 96 sobre 256 modulos; el modelo base Qwen3.8-27B no detalla su desglose en la informacion proporcionada) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el autor indica que solo se ha evaluado con base en BF16 y que NVFP4 u otra cuantizacion no ha sido evaluada |
| Idiomas soportados | No disponible (campo de idiomas vacio en la ficha de Hugging Face) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors` para vLLM; `peft-causal-lm/` para AutoModelForCausalLM + PEFT; `checksums.sha256` para verificacion) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 96 y alpha 192 aplicado sobre 256 modulos de Qwen3.8-27B (`q/k/v/o/gate/up/down_proj`). Se distribuye en dos variantes de layout de claves: `adapter_model.safetensors` con claves `...model.language_model.layers...` para vLLM con `Qwen3_5ForConditionalGeneration`, y `peft-causal-lm/` con las mismas tensiones pero con las claves renombradas sin `language_model` para `AutoModelForCausalLM` + PEFT. El autor advierte que con el layout incorrecto vLLM omite el adaptador en silencio y se ejecuta el modelo base.

El entrenamiento anade una fase de RL con el algoritmo GSPO: 24 iteraciones de 4 tareas por 8 rollouts, tasa de aprendizaje 2e-5, rango de clipping [0.8, 1.28] y ponderacion por episodio. La recompensa es el exito en la verificacion con tests ocultos, con una penalizacion de 0.25 por finalizacion falsa (el agente declara haber terminado cuando los tests fallan). Los rollouts se generan sobre tareas de mutacion construidas a partir de librerias Python de codigo abierto con licencias permisivas (MIT, BSD, Apache-2.0); no se emplean datos propietarios ni de clientes. La evaluacion se realizo con base en BF16, modo thinking desactivado, temperatura 0.8, hasta 20 turnos de herramienta, 4 intentos por tarea y vLLM 0.29.0.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de ingenieria, heredados del modelo base Qwen3.8-27B.
- Tool calling con cuatro herramientas concretas en el entorno evaluado: `bash`, `read_file`, `write_file` y `claim`.
- Ejecucion de agentes multi-turno: hasta 20 turnos de herramienta por episodio en la evaluacion.
- Reparacion de bugs en librerias Python mediante edicion de ficheros y ejecucion de comandos en sandbox.
- Autoverificacion mediante la herramienta `claim`, con penalizacion explicita en entrenamiento por declarar exito sin que pasen los tests.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio, modo thinking: no disponible; el autor indica que la evaluacion se hizo con thinking desactivado y no reclama nada sobre otras modalidades.

## Casos de uso

- Reparacion automatica de bugs en librerias Python: el modelo encaja directamente en el escenario evaluado, con un 81,3% de exito en 400 episodios sobre 100 tareas de 30 repositorios y un 13,0% de finalizaciones falsas. Es adecuado para pipelines internos donde los tests actuan como red de seguridad.
- Integracion en pipelines de CI/CD como agente de parcheo: el modelo opera con `bash`, `read_file` y `write_file` en un sandbox aislado, por lo que puede conectarse a un runner que ejecute los tests del repositorio y acepte el parche solo si pasan.
- Triage de issues con reproduccion automatica: el agente puede leer el codigo, ejecutar comandos para reproducir el fallo y proponer un parche, aprovechando su capacidad de hasta 20 turnos de herramienta por episodio.
- Generacion de parches con verificacion por tests ocultos: el entrenamiento con penalizacion de 0.25 por finalizacion falsa reduce la tasa de declaraciones de exito sin pruebas, lo que resulta util en entornos donde el coste de un falso positivo es alto.
- Evaluacion de agentes de codigo en investigacion: el modelo y su protocolo (pre-registro, 400 episodios, intervalos de confianza por bootstrap de tareas y por clusters de repositorios) sirven como referencia metodologica para comparar adaptadores RL sobre el mismo base.
- Despliegue de bajo coste sobre un modelo base grande: al ser un adaptador LoRA de 3,8 GB de repositorio, permite servir Qwen3.8-27B con un unico base en BF16 y varios adaptadores intercambiables en vLLM, siempre que se use el layout de claves correcto.
- Prototipado de agentes de edicion de codigo en entornos aislados: el repositorio incluye `serve/serve_vllm.sh` y `serve/example_client.py`, lo que facilita montar un entorno de pruebas reproducible con vLLM 0.29.0.

## Benchmarks y rendimiento

Evaluacion sellada pre-registrada: 100 tareas de 30 repositorios, 400 episodios por modelo, base BF16 + LoRA, thinking off, temperatura 0.8, hasta 20 turnos de herramienta, 4 intentos por tarea, vLLM 0.29.0.

| Metrica | Este modelo | HF Super (punto de partida) |
|---|---|---|
| Exito | 325/400 (81,3%) | 309/400 (77,3%) |
| Finalizacion falsa (declara hecho, tests fallan) | 13,0% | 17,3% |
| Llamadas a herramienta por episodio | 10,7 | 9,8 |
| Tokens totales por exito | 60k | 54k |

Diferencia emparejada: +4,0 pp, IC 95% [−1,0, +9,0] (bootstrap por tarea) y [−1,2, +9,0] (clusters de repositorios). El umbral de superioridad pre-registrado (al menos +5 pp con ambos limites inferiores por encima de cero) no se cumplio; si se cumplieron la no inferioridad (margen de −5 pp) y las comprobaciones de comportamiento. El modelo consume aproximadamente un 11% mas de tokens por exito que su punto de partida. Tres episodios perdidos por fallos de arranque del sandbox se repitieron con el mismo evaluador y las mismas semillas, a menor concurrencia de peticiones.

Conjunto de desarrollo (40 tareas, 160 episodios, exploratorio y consultado repetidamente): este modelo 88,1%, HF Super 76,9%. El autor indica que la brecha no se reprodujo en el conjunto sellado y recomienda usar las cifras selladas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador pesa 3,8 GB en el repositorio, pero el consumo depende del modelo base Qwen3.8-27B en BF16, cuyo tamano no se detalla.
- GPU recomendadas: no disponibles. El autor solo documenta la evaluacion con vLLM 0.29.0 y base en BF16, sin especificar GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (con `Qwen3_5ForConditionalGeneration` y el layout de claves `adapter_model.safetensors`) y `AutoModelForCausalLM` + PEFT (con `peft-causal-lm/`). El repositorio incluye `serve/serve_vllm.sh` y `serve/example_client.py`.
- Latencia y throughput: no disponibles. Se conoce el consumo de tokens por exito (60k frente a 54k del punto de partida) y las llamadas a herramienta por episodio (10,7 frente a 9,8), pero no cifras de latencia ni de tokens por segundo.
- Advertencia de despliegue: con LoRA sobre esta arquitectura hibrida en vLLM, el autor ha observado salidas bajo peticiones concurrentes distintas de las obtenidas en secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea evaluada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thaki-Paxis-Super-27B-GSPO-v0.1 | LoRA rango 96 sobre Qwen3.8-27B | No disponible | 81,3% de exito (325/400); 13,0% de finalizacion falsa | Apache-2.0 | Hugging Face, 32 descargas, 0 likes |
| harness-hub/Qwen3.8-27B-super-adapter | LoRA sobre Qwen3.8-27B | No disponible | 77,3% de exito (309/400); 17,3% de finalizacion falsa | Apache-2.0 | Hugging Face (punto de partida declarado) |
| Qwen/Qwen3.8-27B | 27B (segun nombre del modelo) | No disponible | No disponible | Apache-2.0 | Hugging Face (modelo base) |

No se dispone de datos de benchmarks de otros adaptadores o modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluado unicamente en misiones de reparacion de bugs en Python del tipo descrito; el autor no reclama nada sobre otros lenguajes, tareas de horizonte largo, calidad de chat ni seguridad.
- Evaluado solo con base en BF16; NVFP4 u otra cuantizacion para servicio no ha sido evaluada.
- Evaluado solo con thinking desactivado.
- HF Super se entreno con conjuntos publicos de tareas de agentes, por lo que algunos repositorios de evaluacion podrian haberse visto antes.
- Con LoRA sobre esta arquitectura hibrida en vLLM, se han observado salidas bajo peticiones concurrentes distintas de las secuenciales.
- Riesgo de despliegue silencioso: con el layout de claves incorrecto, vLLM omite el adaptador sin avisar y se ejecuta el modelo base. Verificar el layout antes de servir.
- Superioridad no demostrada: la mejora de +4,0 pp tiene un intervalo de confianza que cruza el cero (−1,0 en el limite inferior) y no alcanza el umbral pre-registrado de +5 pp.
- Mayor coste en tokens: aproximadamente un 11% mas de tokens por exito que el punto de partida (60k frente a 54k).
- Tasa de finalizacion falsa del 13,0%: uno de cada ocho episodios declara exito con tests fallidos, por lo que no debe confiarse en la herramienta `claim` sin verificacion externa.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion en otros dominios: no evaluado; las cifras solo cubren la tarea de reparacion de bugs.
- Restricciones de licencia: Apache-2.0, derivada de Qwen3.8-27B y de harness-hub/Qwen3.8-27B-super-adapter, ambos Apache-2.0; consultar el fichero `NOTICE` del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador de partida: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter (revision `3358a715`)
- Ficheros relevantes del repositorio: `adapter_model.safetensors`, `peft-causal-lm/`, `serve/serve_vllm.sh`, `serve/example_client.py`, `checksums.sha256`, `NOTICE`
