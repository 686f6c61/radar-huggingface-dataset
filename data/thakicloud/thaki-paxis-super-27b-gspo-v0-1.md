# ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1

## Resumen

Thaki-Paxis-Super-27B-GSPO-v0.1 es un adaptador LoRA de rango 96 desarrollado por ThakiCloud sobre el modelo Qwen/Qwen3.8-27B, orientado especificamente a agentes de tool-calling que reparan bugs en repositorios de codigo. El adaptador parte del checkpoint harness-hub/Qwen3.8-27B-super-adapter y se entrena adicionalmente con aprendizaje por refuerzo GSPO (Group Sequence Policy Optimization) sobre entornos de ejecucion reales, donde el agente dispone de herramientas de shell y de lectura/escritura de ficheros dentro de un sandbox aislado.

El problema que aborda es concreto: reducir la tasa de "falsa finalizacion" (el agente declara que ha terminado pero los tests ocultos fallan) y mejorar la tasa de exito en tareas de reparacion de bugs en librerias Python. En la evaluacion sellada pre-registrada de 400 episodios, el modelo alcanza un 81,3 % de exito frente al 77,3 % de su punto de partida, con una diferencia pareada de +4,0 pp cuyo intervalo de confianza del 95 % incluye el cero, por lo que el autor declara explicitamente que no se ha demostrado superioridad estadistica.

Es relevante ahora porque documenta un caso de RL aplicado a agentes de codigo con verificacion por tests ocultos y con un protocolo de evaluacion pre-registrado y transparente sobre resultados negativos. No es un modelo de proposito general: es un adaptador de investigacion para misiones de bug-fixing en Python, y el autor acota sus afirmaciones a ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida (modelo base Qwen3.8-27B) con adaptador LoRA de rango 96 sobre 256 modulos (q/k/v/o/gate/up/down_proj) |
| Parametros totales | No disponible (el adaptador ocupa 3,8 GB en el repo; los parametros del base no se detallan en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No evaluados; el autor indica que NVFP4 u otras cuantizaciones no han sido probadas. El entrenamiento y la evaluacion se hicieron en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors y variante en peft-causal-lm/); incluye checksums.sha256 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B, descrito en la model card como arquitectura hibrida, con el adaptador inyectado en los modulos de atencion (q, k, v, o) y en los modulos MLP (gate, up, down) de las capas del modelo de lenguaje. El LoRA tiene rango 96 y alpha 192 sobre 256 modulos. Existen dos layouts de claves: `adapter_model.safetensors` con claves `...model.language_model.layers...` para vLLM con `Qwen3_5ForConditionalGeneration`, y `peft-causal-lm/` con claves sin `language_model` para `AutoModelForCausalLM` mas PEFT. El autor advierte que con el layout de claves incorrecto vLLM omite el adaptador en silencio y se ejecuta el modelo base.

El entrenamiento consiste en 24 iteraciones de GSPO con 4 tareas y 8 rollouts por iteracion, learning rate 2e-5, clip range [0.8, 1.28] y ponderacion por episodio. La recompensa se basa en la verificacion por tests ocultos, con una penalizacion de 0,25 por falsa finalizacion. Los datos de entrenamiento son rollouts sobre tareas de mutacion construidas a partir de librerias Python de codigo abierto con licencias permisivas (MIT, BSD, Apache-2.0); no se usaron datos propietarios ni de clientes. La evaluacion se realizo con thinking desactivado, temperatura 0,8, hasta 20 turnos de herramienta y 4 intentos por tarea con vLLM 0.29.0.

## Capacidades

- Reparacion de bugs en repositorios Python mediante herramientas `bash`, `read_file`, `write_file` y `claim` en un sandbox aislado.
- Tool calling y ejecucion de comandos de shell dentro del entorno de evaluacion.
- Razonamiento multi-paso orientado a agentes: hasta 20 turnos de herramienta por episodio en la configuracion evaluada.
- Verificacion de finalizacion: el modelo emite una reclamacion de tarea completada via la herramienta `claim`, cuya validez se comprueba con tests ocultos.
- Capacidades del modelo base (generacion de texto, codigo, matematicas, multilingue) no documentadas especificamente para este adaptador; el autor no reclama nada al respecto.
- No se documenta soporte de vision, audio ni modo thinking en este adaptador (la evaluacion se hizo con thinking off).

## Casos de uso

- Reparacion automatica de bugs en CI: integrar el adaptador en un pipeline que, ante un test rojo, levante un agente con acceso a shell y ficheros del repositorio para localizar y corregir el fallo, validando el parche con la propia suite de tests.
- Mantenimiento de librerias Python de codigo abierto: usar el agente para resolver issues de tipo bug-fix sobre repos con tests existentes, aprovechando que fue entrenado con librerias MIT/BSD/Apache-2.0.
- Generacion de parches verificados en entornos controlados: desplegar en un sandbox por tarea (contenedor efimero) donde el agente pueda ejecutar comandos sin riesgo sobre el sistema anfitrion.
- Investigacion en RL para agentes: servir como punto de partida reproducible para experimentos de GSPO sobre tareas de codigo, dado que el autor publica el protocolo de evaluacion y los scripts de servicio.
- Evaluacion de robustez de agentes: medir tasas de falsa finalizacion y consumo de tokens por exito en pipelines propios, comparando contra el adaptador Super original.
- Prototipado de asistentes de desarrollo con tool calling: usar el adaptador como capa de especializacion sobre Qwen3.8-27B en flujos de edicion de codigo acotados a Python.

## Benchmarks y rendimiento

Evaluacion sellada pre-registrada: 100 tareas de 30 repositorios, 400 episodios por modelo, base BF16 + LoRA, thinking off, temperatura 0,8, hasta 20 turnos, 4 intentos por tarea, vLLM 0.29.0.

| Metrica | Thaki-Paxis-Super-27B-GSPO-v0.1 | HF Super (punto de partida) |
|---|---|---|
| Exito | 325/400 (81,3 %) | 309/400 (77,3 %) |
| Falsa finalizacion (declara hecho, tests fallan) | 13,0 % | 17,3 % |
| Llamadas a herramienta por episodio | 10,7 | 9,8 |
| Tokens totales por exito | 60k | 54k |

Diferencia pareada: +4,0 pp, IC 95 % [−1,0, +9,0] (bootstrap por tarea) y [−1,2, +9,0] (clusters por repositorio). El umbral de superioridad pre-registrado (al menos +5 pp con ambos limites inferiores por encima de 0) no se alcanzo. La no inferioridad (margen de −5 pp) y las comprobaciones de comportamiento si se superaron. El modelo consume aproximadamente un 11 % mas de tokens por exito que su punto de partida. Tres episodios perdidos por fallos de arranque del sandbox se repitieron con el mismo evaluador y semillas a menor concurrencia.

Conjunto de desarrollo (40 tareas, 160 episodios, exploratorio): 88,1 % frente a 76,9 % de HF Super; el autor indica que la brecha no se reprodujo en el conjunto sellado y recomienda usar las cifras selladas.

## Requisitos de hardware

- El adaptador pesa 3,8 GB; requiere cargar el modelo base Qwen3.8-27B en BF16 para la inferencia, por lo que la VRAM total depende del base y no solo del adaptador.
- VRAM estimada para el base en BF16: no disponible en la informacion proporcionada; para un modelo de 27B en BF16 el orden de magnitud es de decenas de GB, pero no se confirma en la model card.
- GPU recomendadas: no especificadas por el autor. La evaluacion se realizo con vLLM 0.29.0, lo que implica GPUs de datacenter compatibles con vLLM.
- Cabe en GPU de consumo: no confirmado; con cuantizacion no evaluada por el autor.
- Despliegue: vLLM (script `serve/serve_vllm.sh` y cliente `serve/example_client.py` incluidos); PEFT con `AutoModelForCausalLM` mediante el layout `peft-causal-lm/`.
- Latencia y throughput: no disponibles. El autor reporta 10,7 llamadas a herramienta por episodio y 60k tokens por exito como referencia de coste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito en bug-fix Python (protocolo del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thaki-Paxis-Super-27B-GSPO-v0.1 | LoRA rango 96 sobre Qwen3.8-27B | No disponible | 81,3 % (325/400) | Apache-2.0 | Hugging Face |
| harness-hub/Qwen3.8-27B-super-adapter | LoRA sobre Qwen3.8-27B | No disponible | 77,3 % (309/400) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B (segun nombre) | No disponible | No evaluado en el protocolo del autor | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada; la comparativa se limita al linaje directo del adaptador.

## Limitaciones y advertencias

- Evaluado unicamente en misiones de reparacion de bugs en Python del tipo descrito; el autor no reclama nada para otros lenguajes, tareas de horizonte largo, calidad de chat ni seguridad.
- Evaluado solo con base en BF16; NVFP4 y otras cuantizaciones no han sido evaluadas.
- Evaluado solo con thinking desactivado.
- HF Super fue entrenado con conjuntos publicos de tareas de agente, por lo que algunos repositorios de evaluacion podrian haberse visto antes.
- Con LoRA sobre esta arquitectura hibrida en vLLM, el autor ha observado salidas bajo peticiones concurrentes distintas de las secuenciales.
- Superioridad estadistica no demostrada: el IC del +4,0 pp incluye el cero y no se alcanzo el umbral pre-registrado de +5 pp.
- Consume aproximadamente un 11 % mas de tokens por exito que el punto de partida, lo que encarece el despliegue.
- Riesgo de falsa finalizacion del 13,0 %: el agente puede declarar la tarea completada aunque los tests fallen, por lo que en produccion es imprescindible validar con la suite de tests antes de aceptar un parche.
- Riesgo de alucinacion y sesgos: no documentados especificamente por el autor; aplican los del modelo base, no evaluados aqui.
- Con el layout de claves incorrecto, vLLM omite el adaptador en silencio y se ejecuta el modelo base sin aviso.
- Restricciones de licencia: Apache-2.0, derivada de Qwen3.8-27B y de harness-hub/Qwen3.8-27B-super-adapter (ambos Apache-2.0); consultar el fichero NOTICE para los cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador de partida: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Script de servicio vLLM y cliente de ejemplo: incluidos en el repositorio del modelo (`serve/serve_vllm.sh`, `serve/example_client.py`)
- Checksums: `checksums.sha256` en el repositorio del modelo
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
