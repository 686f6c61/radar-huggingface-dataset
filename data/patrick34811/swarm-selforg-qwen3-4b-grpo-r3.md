# Patrick34811/swarm-selforg-qwen3-4b-grpo-r3

## Resumen

swarm-selforg-qwen3-4b-grpo-r3 es un ajuste fino del modelo Qwen3-4B-Instruct-2507 desarrollado por el usuario Patrick34811 para la competicion WhiteCircle Halo (pista de post-entrenamiento `ft-hf`). El modelo esta especializado en un dominio muy concreto: la auto-organizacion descentralizada de enjambres multi-agente bajo observabilidad parcial, formacion dinamica de mallas entre pares, cesion de capacidades mediante operaciones `grant` y tolerancia a caidas de nodos. No es un modelo de proposito general, sino una prueba de concepto de como el aprendizaje por refuerzo (GRPO) puede inducir comportamientos colectivos emergentes en un modelo de lenguaje pequeno.

El entrenamiento se realizo con la herramienta Halo v1.3.0 sobre GPUs H100 en Modal, combinando un calentamiento supervisado (SFT) con dos rondas de GRPO offline y una ronda final de auto-juego iterativo on-policy. El resultado es un modelo de 4.022 millones de parametros que conserva las capacidades base de Qwen3 (GSM8K, HumanEval) con variaciones minimas, lo que sugiere que la especializacion no ha degradado significativamente el rendimiento general.

Su relevancia radica en que demuestra que un modelo de 4B puede superar a heuristicas clasicas de coordinacion distribuida (`backoff`, `greedy`, `central-greedy`) en escenarios de hasta 1024 agentes, con tasas de finalizacion de tarea del 37,3% frente al 30,7% del mejor baseline descentralizado. Es un caso de estudio util para investigadores interesados en RL aplicado a sistemas multi-agente y en la generalizacion de escala zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parametros con licencia Apache-2.0. Sobre esa base se aplico un pipeline de tres fases documentado en la model card: primero un calentamiento SFT (`r2`), despues un GRPO offline (`r2-fix`, con `kl_beta=0.08` y flag `--keep-invalid`) y finalmente una ronda de auto-juego iterativo on-policy (`r3_selfplay`, tambien con `kl_beta=0.08`, 160 pasos sobre Halo 1.3.0). Todo el entrenamiento se ejecuto en GPUs H100 en Modal.

La tarea de entrenamiento es un entorno de enjambre descentralizado sin difusion central (zero-broadcast), con observabilidad parcial, formacion dinamica de mallas entre pares, cesion de capacidades mediante `grant` y caidas de nodos. El modelo debe emitir acciones estructuradas (el prefijo `Action:` se usa en evaluacion, aunque los benchmarks de retencion se hicieron sin ese prefill). La innovacion principal es el uso de GRPO iterativo con auto-juego para inducir politicas de coordinacion que generalizan a escalas no vistas durante el entrenamiento (hasta N=1024 agentes). No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque los datasets estan publicados en Hugging Face.

## Capacidades

- Generacion de acciones de coordinacion multi-agente en entornos descentralizados con observabilidad parcial.
- Formacion dinamica de mallas entre pares (peer-mesh) sin coordinador central.
- Cesion de capacidades entre nodos mediante la operacion `grant`.
- Tolerancia a caidas de nodos y a condiciones de red dinamicas.
- Razonamiento multi-paso orientado a la resolucion de tareas colectivas.
- Retencion de capacidades generales del modelo base: razonamiento matematico (GSM8K) y generacion de codigo (HumanEval).
- Salida estructurada de acciones con tasa de error de parseo muy baja (0,0016% en la evaluacion a N=1024).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en sistemas multi-agente: el modelo sirve como politica de coordinacion para enjambres simulados de hasta 1024 nodos, permitiendo estudiar comportamientos emergentes de auto-organizacion sin coordinador central. Es adecuado porque fue entrenado especificamente para esa tarea y generaliza a escalas no vistas.
- Simulacion de redes de sensores distribuidas: cada nodo podria usar el modelo para decidir a que pares conectarse y como repartir capacidades de sensing, aprovechando la formacion dinamica de mallas y la operacion `grant`.
- Tolerancia a fallos en sistemas distribuidos: el modelo ha sido entrenado con caidas de nodos, por lo que puede emplearse para probar estrategias de recuperacion y reasignacion de tareas en entornos simulados.
- Benchmarking de algoritmos de coordinacion: sirve como baseline aprendido frente a heuristicas clasicas (`backoff`, `greedy`, `central-greedy`) en experimentos academicos de comparacion.
- Educacion e investigacion en RL: el pipeline SFT + GRPO offline + auto-juego on-policy es reproducible con Halo y los datasets publicados, lo que lo hace util como caso de estudio docente.
- Evaluacion de retencion de capacidades: al conservar GSM8K y HumanEval con variaciones minimas, puede usarse para estudiar como el ajuste fino especializado afecta al rendimiento general en modelos pequenos.
- Prototipado de agentes autonomos con restricciones de comunicacion: en escenarios donde el ancho de banda es limitado y no hay servidor central, el modelo puede generar politicas de comunicacion esporadica entre pares.

## Benchmarks y rendimiento

Los datos de la model card se refieren al entorno de enjambre, no a benchmarks de lenguaje general salvo en los dos ultimos casos.

| Benchmark / escenario | Resultado del modelo | Baseline comparativo |
|---|---|---|
| Escala zero-shot N=1024 (3 episodios) | 37,3% finalizacion de tarea | backoff 30,7%, greedy 20,4%, central-greedy 3,3%, central-unbounded 88,2% |
| Errores de parseo a N=1024 | 0,0016% (3 / 184.320 acciones) | no disponible |
| train_fam N=256 (10 episodios, semilla 900000+) | 46,3% (10/10 victorias, p=0,0020) | backoff 36,6%, greedy 29,7%, central-greedy 11,2% |
| train_fam N=64 (10 episodios, semilla 900000+) | 73,3% (9/10 victorias, p=0,0215) | backoff 55,7%, central-greedy 58,1% |
| GSM8K (100 test) | 95,0% (base 93,0%, +2,0 pp) | Qwen3-4B-Instruct-2507 base 93,0% |
| HumanEval (164 Python) | 84,1% (base 86,6%, -2,4 pp) | Qwen3-4B-Instruct-2507 base 86,6% |
| Fugas de formato en GSM8K/HumanEval | 0,0% | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 4B parametros en safetensors, los pesos en fp16 ocupan aproximadamente 8 GB; en cuantizacion de 8 bits unos 4 GB y en 4 bits unos 2-3 GB, aunque estos calculos no estan confirmados por el autor.
- GPU recomendadas: el entrenamiento se realizo en H100. Para inferencia, una GPU con al menos 8-10 GB de VRAM seria suficiente en fp16, aunque no hay datos oficiales.
- Cabe en GPU consumer: probablemente si en RTX 3090, RTX 4090 o superiores en fp16, y en GPUs con 6-8 GB en cuantizacion de 4-8 bits, pero no confirmado por el autor.
- Opciones de despliegue: no disponible en la informacion proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| swarm-selforg-qwen3-4b-grpo-r3 | 4,02B | no disponible | Coordinacion multi-agente (GRPO) | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Proposito general | Apache-2.0 | Hugging Face |
| Heuristicas clasicas (backoff, greedy, central-greedy) | no aplica | no aplica | Coordinacion distribuida | no aplica | Implementaciones de referencia |

La comparacion mas directa es con el modelo base Qwen3-4B-Instruct-2507, del que hereda arquitectura y licencia. Frente a las heuristicas clasicas, el modelo supera a `backoff` y `greedy` en todos los escenarios reportados, aunque queda por debajo del limite superior `central-unbounded` (88,2%) a N=1024. No se dispone de comparacion con otros modelos ajustados para tareas similares.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera del entorno de enjambre multi-agente no esta evaluado mas alla de GSM8K y HumanEval.
- Sesgos conocidos: no disponible en la informacion proporcionada; al heredar de Qwen3-4B-Instruct-2507, podria arrastrar los sesgos del modelo base, pero no se documentan.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada. En tareas de coordinacion, el riesgo principal es generar acciones invalidas, aunque la tasa de error de parseo reportada es muy baja (0,0016%).
- Limitaciones de contexto o idioma: no disponible. No se especifica la ventana de contexto efectiva ni los idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y de los datasets de entrenamiento.
- Caveat para produccion: el modelo tiene 0 descargas y 0 likes en Hugging Face, y fue creado para una competicion; no hay evidencia de uso en produccion ni de robustez fuera de los entornos simulados descritos.
- La evaluacion se realizo con y sin prefill `Action:`; los resultados de retencion general se obtuvieron sin ese prefill, lo que es relevante para integraciones que no controlen el prompt.
- El rendimiento a N=1024 (37,3%) esta lejos del limite centralizado (88,2%), por lo que en escenarios de alta escala la coordinacion descentralizada sigue siendo costosa en terminos de finalizacion de tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Patrick34811/swarm-selforg-qwen3-4b-grpo-r3
- Writeup: https://huggingface.co/spaces/Patrick34811/swarm-selforg-halo
- Codigo y recetas (Halo): https://github.com/PatrickEleeve/halo
- Repositorio Halo referenciado en la model card: https://github.com/whitecircle/halo
- Datasets de entrenamiento: https://huggingface.co/datasets/Patrick34811/swarm-selforg-halo-datasets
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
