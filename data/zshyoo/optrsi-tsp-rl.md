# zshyoo/optrsi-tsp-rl

## Resumen

OptRSI one-shot TSP GRPO es un ajuste fino del modelo Qwen3-4B-Instruct-2507 (4.022.468.096 parametros) realizado por el usuario zshyoo mediante aprendizaje por refuerzo con GRPO sobre la libreria verl. El objetivo concreto es que el modelo escriba, en una sola respuesta, un programa Python que resuelva instancias del problema del viajante (TSP) leyendo ficheros CSV locales, sin acceso a librerias de optimizacion como Gurobi, OR-Tools o PuLP. El programa generado se ejecuta en un sandbox y se puntua con un verificador segun la calidad de la ruta producida.

El modelo es relevante como ejemplo de especializacion de un LLM pequeno (4B) en una tarea de optimizacion combinatoria mediante RL con recompensa verificable, y por publicar junto a los pesos todo el rastro de entrenamiento: logs de verl, rollouts, evaluaciones y configuracion. Los pesos del repositorio corresponden al actor fusionado en el paso 30 de la ejecucion `tsp-oneshot-qwen3-4b-anytime-ep10-20261219-1240`, con protocolo de salida "anytime" inspirado en FrontierCO.

La ficha refleja que se trata de un checkpoint de investigacion con limitaciones declaradas por el propio autor, no de un modelo generalista listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Instruct-2507); detalles internos de capas no disponibles |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (solo safetensors en el repo) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 y se ajusta con GRPO (Group Relative Policy Optimization) implementado en verl, con FSDP2 y rollout mediante vLLM sobre 4 GPU. La configuracion de entrenamiento usa 32 tareas por paso con 8 muestras cada una, mini-batch de 8 (4 actualizaciones por paso), learning rate 1e-6, sin termino KL, temperatura 0.7, top-p 0.8, top-k 20 y 10 epocas, lo que suma 30 pasos. La configuracion resuelta de verl esta en `scripts/cfg.yaml`.

Los datos son 103 instancias unicas de TSP (sinteticas y derivadas de TSPLIB, de 11 a 1889 nodos), todas con longitud optima demostrada. El autor advierte explicitamente que se usan las mismas 103 instancias para entrenamiento y evaluacion, sin conjunto de validacion reservado. El protocolo de salida "anytime" (siguiendo FrontierCO) exige que el programa imprima una linea JSON con `{"tour": [...], "objective_value": int}` cada vez que mejora la solucion; a los 60 s de CPU el proceso se mata y se puntua la ultima linea completa. La recompensa es -1 ante fallo (error de formato, crash, timeout sin respuesta, ruta infactible u objetivo incorrecto) y `1 + min(optimal / cost, 2)` para una ruta factible.

## Capacidades

- Generacion de codigo Python para resolver instancias de TSP a partir de ficheros CSV locales, sin librerias de solucionadores.
- Razonamiento de un solo turno ("one-shot"): el modelo emite un programa completo en una respuesta.
- Salida en protocolo "anytime": impresion de lineas JSON con mejoras sucesivas de la ruta.
- Capacidades conversacionales heredadas del modelo base Qwen3-4B-Instruct-2507 (etiqueta `conversational`), aunque no se documentan en la model card.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de heuristicas TSP para instancias pequenas y medianas: el modelo produce un programa Python con vecino mas cercano y 2-opt que, para n <= 280, termina dentro del limite de 60 s con una brecha mediana de aproximadamente el 4 % respecto al optimo. Es adecuado como generador de codigo base para prototipos de optimizacion.
- Investigacion en RL con recompensa verificable: el repositorio incluye logs de verl, rollouts y evaluaciones de tres ejecuciones, lo que permite reproducir y analizar el efecto de GRPO sobre la generacion de codigo.
- Estudio de colapso de politica en GRPO: el autor documenta que la politica colapso a vecino mas cercano + 2-opt ingenuo en practicamente todas las muestras, con senal de GRPO solo en 1 de las 103 tareas; el checkpoint sirve como caso de estudio de este fenomeno.
- Evaluacion comparativa de protocolos de salida: permite comparar el protocolo "final-answer" frente al "anytime" sobre el mismo conjunto de 103 tareas, con metricas de factibilidad y ratio de optimalidad.
- Benchmark de generacion de codigo para optimizacion combinatoria: util como linea base para medir modelos que generan solvers sin librerias externas en entornos sandbox.
- Docencia y formacion en RL para LLM: el material de entrenamiento y evaluacion publicado facilita explicar el ciclo completo (tarea, verificador, recompensa, GRPO) con un modelo de 4B ejecutable en hardware modesto.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 103 tareas x 8 muestras:

| Modelo / protocolo | Factible | Ratio si factible | Ratio global | Optimo alcanzado |
|---|---|---|---|---|
| Base, protocolo final-answer | 15,0 % | 0,783 | 0,118 | 0,1 % |
| GRPO run `b32` paso 30, protocolo final-answer | 92,5 % | 0,908 | 0,840 | 2,9 % |
| Base, protocolo anytime | 35,7 % | 0,784 | 0,280 | 1,1 % |
| Este modelo (anytime, paso 30), protocolo anytime | 99,9 % | 0,903 | 0,902 | 2,9 % |

Ratio = longitud optima / longitud producida (1,0 = optimo); la columna global cuenta las muestras infactibles como 0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 4.022.468.096 parametros en safetensors (repo de 8,1 GB), en bf16 se situaria en torno a 8 GB de pesos mas overhead de contexto, y en cuantizacion de 4 bits alrededor de 2-3 GB, aunque estas cifras no las publica el autor.
- GPU recomendadas: no disponibles. El entrenamiento se realizo con FSDP2 + vLLM sobre 4 GPU, sin especificar el modelo.
- Encaje en GPU de consumo: no confirmado por el autor; por tamano (4B) seria viable en GPUs consumer con suficiente VRAM, pero no hay datos publicados.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`); no se mencionan vLLM, llama.cpp ni Ollama para inferencia del checkpoint.
- Latencia y throughput: no disponibles. El unico limite temporal documentado es el de 60 s de CPU para la ejecucion del programa generado en el sandbox de evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OptRSI one-shot TSP GRPO (este) | 4,02B | No disponible | 99,9 % factible, ratio global 0,902 (protocolo anytime) | apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 35,7 % factible, ratio global 0,280 (protocolo anytime) | No disponible en la informacion | Hugging Face |
| GRPO run `b32` paso 30 (mismo autor) | 4,02B | No disponible | 92,5 % factible, ratio global 0,840 (protocolo final-answer) | apache-2.0 | Checkpoints no conservados |

El autor menciona ademas sondas de comparacion con Qwen3.5-4B en `eval/qwen35_probes/`, pero no se publican resultados numericos de esa comparacion en la informacion disponible. No se dispone de comparativas con otros modelos especializados en generacion de codigo para TSP.

## Limitaciones y advertencias

- Colapso de politica: el autor indica que la politica colapso a vecino mas cercano + 2-opt ingenuo en practicamente todas las muestras; las 8 muestras de una tarea dan la misma puntuacion y la senal de GRPO solo permanecio en 1 de las 103 tareas.
- Escalabilidad: para n > 280 (36 tareas), 2-opt nunca termina dentro del limite de 60 s, por lo que la respuesta puntuada es la ruta de vecino mas cercano, con una brecha mediana de aproximadamente el 25 % respecto al optimo. Para n <= 280 (67 tareas), la brecha mediana es de aproximadamente el 4 %.
- Fuga de datos en la evaluacion: las mismas 103 instancias se usan para entrenamiento y evaluacion, sin conjunto reservado; las metricas publicadas no miden generalizacion a instancias nuevas.
- Tasa de optimo muy baja: solo el 2,9 % de las muestras alcanzan la ruta optima.
- Especializacion estrecha: el modelo esta ajustado para una tarea concreta (TSP one-shot en Python sobre CSV locales); su comportamiento fuera de ese dominio no esta documentado.
- Idiomas y contexto: no disponibles en la informacion proporcionada.
- Licencia apache-2.0: permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que no se detalla en la ficha; conviene verificar sus terminos antes de un uso en produccion.
- Checkpoint de investigacion: no hay evidencia de validacion en produccion ni de robustez ante entradas mal formadas fuera del protocolo de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/zshyoo/optrsi-tsp-rl
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Libreria verl: no se proporciona enlace en la informacion disponible
- Paper de FrontierCO (protocolo anytime): no se proporciona enlace en la informacion disponible
- Repositorio de codigo, demo o paper propio: no disponibles en la informacion proporcionada
