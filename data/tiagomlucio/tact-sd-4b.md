# TiagoMLucio/TACT-SD-4B

## Resumen

TACT-SD-4B es un ajuste fino de Qwen3.5-4B publicado por TiagoMLucio, entrenado con el metodo TACT-SD (reinforcement learning con self-distillation contrastiva a nivel de turno). El modelo parte de la arquitectura multimodal de Qwen3.5-4B (4.539 millones de parametros, torre de vision incluida) y se especializa en tareas de ingenieria de software agéntica, en concreto resolucion de issues de repositorios Python dentro del entorno SWE-smith.

El entrenamiento aplica GRPO sobre 5.173 tareas de SWE-smith durante 40 pasos, combinado con una destilacion a un solo turno en la que el modelo actua como su propio profesor: tras un intento fallido, se le proporciona una pista generada por un modelo externo (gpt-6-luna) a partir de la salida de tests y una solucion correcta, y esa pista se contrasta con pistas de otras tareas. El checkpoint publicado corresponde a la semilla 42 y reporta un 62,5 % de resolucion en SWE-bench Verified frente al 59,8 % del modelo base.

Es relevante porque demuestra que un ajuste con RL y destilacion contrastiva de bajo coste (641 GPU-horas en 4 nodos con 4 GH200) puede mejorar de forma medible las capacidades agénticas de codigo de un modelo de 4B, manteniendo la licencia Apache-2.0 y el contexto original de 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de Qwen3.5 (torre de vision incluida), sin capas de multi-token prediction |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del modelo base Qwen/Qwen3.5-4B (commit 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a), incluyendo la torre de vision, aunque el entrenamiento se realizo solo con texto. La exportacion no incluye capas de multi-token prediction, por lo que no es posible usar decodificacion especulativa con ellas.

El entrenamiento combina GRPO con destilacion a un solo turno. Los datos son 5.173 tareas de SWE-smith sobre 113 proyectos Python con sandboxes arm64. Se ejecutaron 40 pasos, cada uno con 64 tareas x 8 intentos repartidos en 4 pasos de optimizador, con learning rate 1e-6 tras 10 pasos de warmup. Las pistas se generaron con gpt-6-luna tras cada intento fallido, a partir de la salida de tests y una solucion correcta, y se contrastaron con pistas de otras tareas. El coste total fue de 641 GPU-horas en 4 nodos con 4 GH200. La configuracion esta en `experiments/tactsd_4b.yaml` del repositorio.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (hasta 12.288 tokens por turno en la evaluacion).
- Ingenieria de software agéntica: resolucion de issues y edicion de repositorios Python en entornos con tests.
- Soporte de tool calling y ejecucion multi-turno (hasta 250 turnos en la evaluacion).
- Capacidades multilingues: solo ingles.
- Torre de vision heredada del modelo base, aunque no fue entrenada en esta fase.
- No dispone de capas de multi-token prediction para decodificacion especulativa.

## Casos de uso

- Resolucion automatica de issues en repositorios Python: el modelo recibe el issue y el arbol del proyecto, ejecuta comandos y edita ficheros hasta que pasan los tests, aprovechando el contexto de 262.144 tokens y el soporte de hasta 250 turnos.
- Integracion en pipelines de CI/CD como agente de correccion: ante un test roto, el modelo inspecciona la salida, propone y aplica un parche, y verifica la ejecucion en el sandbox.
- Asistente de desarrollo en IDE con tool calling: el modelo puede invocar herramientas de lectura y escritura de ficheros y de ejecucion de comandos dentro de un bucle agéntico.
- Generacion de parches y revision de codigo: con el modo thinking activado, el modelo razona sobre el fallo y produce un diff contrastado con los tests.
- Evaluacion de tecnicas de RL para agentes: sirve como checkpoint reproducible de referencia (semilla 42) para comparar metodos de self-distillation en tareas SWE.
- Prototipado de agentes de software en entornos de investigacion: al ser un modelo de 4B con licencia Apache-2.0, permite experimentar con despliegues en vLLM y harnesses como uni-agent sin restricciones comerciales.

## Benchmarks y rendimiento

SWE-bench Verified, 500 tareas, segun la tesis del autor (Tabla 6.1 y Apendice D):

| Modelo | Resueltas (%) |
|---|---|
| Qwen3.5-4B (base, ocho ejecuciones) | 59,8 |
| TACT-SD, tres semillas (media ± desviacion tipica) | 62,1 ± 0,5 |
| TACT-SD-4B (semilla 42, cuatro ejecuciones) | 62,5 |

Configuracion de evaluacion: harness uni-agent, vLLM 0.19.1 y transformers 5.9.0, thinking activado con maximo de 12.288 tokens por turno, temperatura 1.0, top-p 0.95, top-k 20, contexto de 262.144 tokens y hasta 250 turnos.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,1 GB de pesos mas overhead de activaciones y KV cache; el contexto de 262.144 tokens exige memoria adicional considerable.
- GPU recomendadas: GH200 (usadas en el entrenamiento), H100, A100 80 GB para contexto largo; en consumer, RTX 4090 (24 GB) puede alojar los pesos en bf16 pero limitara la longitud de contexto.
- Opciones de despliegue: vLLM (comando de referencia `vllm serve TiagoMLucio/TACT-SD-4B --max-model-len 262144`), transformers; no se documentan recetas para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia |
|---|---|---|---|---|
| TACT-SD-4B | 4,54 B | 262.144 | 62,5 % | Apache-2.0 |
| Qwen3.5-4B (base) | 4,54 B | 262.144 | 59,8 % | Apache-2.0 |
| Otras alternativas de 4B para codigo | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada es frente al modelo base Qwen3.5-4B, con una mejora de 2,7 puntos porcentuales en SWE-bench Verified.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion multilingue.
- Entrenado exclusivamente con texto: la torre de vision heredada no fue ajustada en esta fase.
- Sin capas de multi-token prediction, no se puede usar decodificacion especulativa con ellas.
- El ajuste se limita a tareas SWE-smith sobre proyectos Python; el rendimiento en otros lenguajes o dominios no esta documentado.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos para este checkpoint.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones adicionales conocidas para uso comercial.
- El checkpoint corresponde a una unica semilla (42) y a 40 pasos de entrenamiento; la variabilidad entre semillas reportada es de ±0,5 puntos.

## Enlaces

- Hugging Face: https://huggingface.co/TiagoMLucio/TACT-SD-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio TACT-SD: https://github.com/TiagoMLucio/tact-sd
- Harness uni-agent: https://github.com/TiagoMLucio/uni-agent
- Dataset SWE-smith: https://huggingface.co/datasets/TiagoMLucio/tact-sd-swe-smith
- Informe W&B: https://wandb.ai/tiagolucio-eth-zurich/tact-sd/reports/TACT-SD:-results--VmlldzoxODQ0NjAwMA==
- Tesis (BibTeX en la model card): https://github.com/TiagoMLucio/tact-sd
