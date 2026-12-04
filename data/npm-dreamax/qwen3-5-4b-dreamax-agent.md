# npm-DreaMaX/Qwen3.5-4B-DreaMax-Agent

## Resumen

Qwen3.5-4B-DreaMax-Agent es un ajuste fino de posentrenamiento de Qwen/Qwen3.5-4B, desarrollado por el autor independiente npm-DreaMaX, orientado a tareas de ingenieria de software y uso de terminal en horizontes largos. El modelo parte de la arquitectura multimodal image-text-to-text de Qwen3.5-4B (4.205.751.296 parametros) y se especializa en bucles de agente: leer un repositorio, ejecutar comandos, editar ficheros y verificar su propio trabajo dentro de un contenedor hasta completar la tarea.

El entrenamiento combina dos fases: un SFT por destilacion sobre trayectorias de agente generadas por un modelo mas fuerte, conservando unicamente aquellas en las que pasaron los tests ocultos, seguido de aprendizaje por refuerzo con los tests ejecutables como unica recompensa (gradiente de politica relativo a grupo, contexto largo, hasta cien turnos de uso de herramientas por episodio y modo thinking activado). Cada checkpoint se publica en su propia rama; la revision `main` corresponde a `rl-update19`.

Es relevante porque demuestra que un modelo de solo 4B parametros, sometido a RL con verificacion ejecutable, puede mejorar de forma medible en tareas de agente reales: pass@1 en el conjunto de validacion held-out pasa del 40,6% en el modelo base al 60,7% tras el ajuste. El autor advierte que los numeros son internos, no de un benchmark publico, y que el conjunto de evaluacion es pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen3.5; arquitectura sin cambios respecto a Qwen3.5-4B |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (segun los comandos de servicio del autor con `--max-model-len 262144`) |
| Tipos de cuantizacion | no disponible (repo en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo mantiene intactas la arquitectura, el tokenizer y la plantilla de chat de Qwen3.5-4B, un transformer multimodal de 4,2B parametros con capacidad de entrada de imagen y texto. El posentrenamiento se aplica a todos los parametros (full-parameter) y se estructura en dos etapas. La primera es un SFT por destilacion sobre trayectorias de agente de un modelo mas fuerte, filtradas por verificacion: solo se conservan los episodios cuyos tests ocultos pasaron. La segunda es RL con recompensa exclusivamente ejecutable (los tests), usando gradiente de politica relativo a grupo, contexto largo, hasta cien turnos de herramientas por episodio y modo thinking activado.

El checkpoint `sft-step217` sirve como inicializacion del RL. Sobre el conjunto held-out de 56 tareas (correcciones de repositorios Python y multilenguaje, tareas de terminal), el SFT alcanza 57,6% de pass@1 y el RL lo eleva a 60,7% en `rl-update19`. El autor senala que el conjunto es pequeno y que diferencias inferiores a unos ±9 puntos entre checkpoints no son resolubles con los intervalos de confianza disponibles. No se documentan innovaciones de decodificacion especulativa ni atencion lineal mas alla de las propias de la familia base.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think), activado durante el entrenamiento y la evaluacion.
- Uso de herramientas en bucle: shell y edicion de ficheros, con soporte de tool calling y parsers `qwen3_coder` en vLLM y SGLang.
- Razonamiento multi-paso y agentes de horizonte largo: hasta cien turnos de herramientas por episodio y decenas de miles de tokens por tarea.
- Ingenieria de software: lectura de repositorios, ejecucion de comandos, edicion de codigo y verificacion contra tests ejecutables.
- Tareas de terminal y automatizacion de linea de comandos en contenedor.
- Capacidad multimodal de entrada (image-text-to-text) heredada del modelo base, aunque el posentrenamiento se hizo solo con texto.
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada.

## Casos de uso

- Reparacion automatica de repositorios: el modelo lee el arbol de un proyecto, localiza el fallo, aplica un parche y ejecuta la suite de tests para confirmar la correccion, aprovechando su contexto de 262.144 tokens para mantener el estado de repositorios grandes.
- Agente de CI/CD: integrado en un pipeline, puede recibir un fallo de build o de tests y ejecutar comandos en un contenedor hasta dejar el pipeline en verde, con verificacion objetiva del resultado.
- Automatizacion de tareas de terminal: ejecucion de secuencias de comandos de administracion, migraciones o despliegues con comprobacion posterior del estado del sistema.
- Asistente de desarrollo en IDE o CLI: bucle de edicion-verificacion sobre ficheros concretos, con tool calling nativo y modo thinking para tareas que requieren planificacion.
- Generacion y validacion de scripts: producir scripts de shell o Python y validarlos ejecutandolos en sandbox, reduciendo errores antes de la entrega.
- Investigacion en RL para agentes: los checkpoints intermedios publicados en ramas separadas permiten estudiar la evolucion del rendimiento y comparar SFT frente a RL sobre el mismo conjunto de tareas.
- Evaluacion de pipelines de agentes: servir el modelo con vLLM o SGLang y medir pass@k sobre tareas propias con tests ocultos, replicando la metodologia del autor.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones internas del autor sobre un conjunto held-out de 56 tareas, no un benchmark publico. pass@k se calcula con el estimador no sesgado por tarea y se promedia; los intervalos son bootstrap al 95% a nivel de tarea.

| Revision | Etapa | Muestras/tarea | pass@1 [IC 95%] | pass@2 | Delta pareado pass@1 [IC 95%] |
|---|---|---|---|---|---|
| base model (Qwen3.5-4B) | — | x4 | 40,6 [31,7; 49,6] | 57,4 | — |
| `sft-step217` | SFT | x4 | 57,6 [48,2; 66,5] | 74,1 | +17,0 [+7,6; +25,9] vs base |
| `rl-update9` | RL | x2 | 54,5 [43,8; 65,2] | 72,7 | -3,1 [-12,1; +5,4] vs inicializacion RL |
| `rl-update19` (`main`) | RL | x2 | 60,7 [49,1; 71,4] | 74,5 | +3,1 [-7,1; +13,4] vs inicializacion RL |

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4,2B parametros, en fp16 se situa en torno a 8-9 GB de pesos, y en cuantizaciones de 8 o 4 bits bajaria aproximadamente a 4-5 GB y 2-3 GB respectivamente (estimacion, no dato del autor).
- Contexto largo: servir 262.144 tokens exige memoria adicional para la cache KV, muy superior a la de los pesos; no se documentan cifras concretas.
- GPU recomendadas: no disponibles en la informacion; para contexto completo se requieren GPUs de datacenter (A100, H100) por la cache KV, mientras que en contexto reducido podria caber en consumer GPU de gama alta (RTX 4090, 24 GB) con cuantizacion.
- Despliegue: vLLM (`vllm serve ... --revision rl-update19 --max-model-len 262144 --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder`) y SGLang (`python -m sglang.launch_server ... --context-length 262144 --reasoning-parser qwen3 --tool-call-parser qwen3_coder`); llama.cpp, Ollama y TGI no se mencionan en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-DreaMax-Agent (`rl-update19`) | 4,2B | 262.144 | pass@1 60,7% en conjunto held-out interno de 56 tareas | Apache 2.0 | Hugging Face, ramas por checkpoint |
| Qwen/Qwen3.5-4B (base) | 4,2B | 262.144 (heredado) | pass@1 40,6% en el mismo conjunto interno | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos es frente al modelo base, que es el punto de partida del ajuste. No se dispone de resultados de otros modelos de agente de tamano similar evaluados sobre el mismo conjunto, por lo que la comparativa externa queda como no disponible.

## Limitaciones y advertencias

- Entrenado solo con trayectorias de agente de texto: las entradas de imagen y video no formaron parte del posentrenamiento, aunque el pipeline declarado sea image-text-to-text.
- Optimizado para completar tareas contra tests; no incluye ajuste adicional de seguridad ni de preferencias mas alla del modelo base.
- Los checkpoints intermedios de RL son artefactos de investigacion y la puntuacion held-out de cualquier checkpoint individual es ruidosa.
- El conjunto de evaluacion tiene solo 56 tareas; diferencias inferiores a unos ±9 puntos entre checkpoints no son resolubles, y los numeros son internos, no de un benchmark publico.
- Ejecuta comandos de shell arbitrarios: debe desplegarse siempre en sandbox.
- Riesgo de alucinacion y sesgos: no documentados de forma especifica; hereda los del modelo base.
- Restricciones de licencia: Apache 2.0, igual que el modelo base, sin restricciones adicionales indicadas para uso comercial.
- Idiomas soportados no documentados; el rendimiento fuera de los escenarios de entrenamiento (agente, terminal, ingenieria de software) no esta caracterizado.
- Repositorio de 25,3 GB con multiples ramas de checkpoint; conviene fijar la revision al desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/npm-DreaMaX/Qwen3.5-4B-DreaMax-Agent
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Informe de entrenamiento en vivo (curvas, resultados held-out, inventario de checkpoints): https://dreamax.pages.dev/train/qwen35-4b/
