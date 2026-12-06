# Patrick34811/swarm-selforg-qwen3-4b-grpo-r4-online

## Resumen

swarm-selforg-qwen3-4b-grpo-r4-online es un ajuste fino del modelo Qwen3-4B-Instruct-2507 desarrollado por el usuario Patrick34811 para la competicion WhiteCircle Halo, en la pista de post-entrenamiento `ft-hf`. El modelo esta especializado en una tarea muy concreta: la auto-organizacion descentralizada de enjambres multi-agente bajo observabilidad local estricta de orden O(d), con formacion dinamica de mallas de pares, prestamo atomico de capacidades y tolerancia a caidas del 5% de los nodos.

El entrenamiento se realizo con la herramienta Halo v1.3.0 sobre GPUs H100 en Modal, siguiendo un pipeline de cuatro etapas que combina SFT de arranque en caliente, GRPO offline, GRPO de auto-juego iterativo y, finalmente, GRPO online multi-turno en entorno. El modelo base tiene 4.022.468.096 parametros y hereda la licencia Apache-2.0 de Qwen3-4B-Instruct-2507.

La relevancia de esta ficha es doble: por un lado, documenta un caso de especializacion extrema mediante RL sobre un modelo pequeno; por otro, los resultados reportados muestran una mejora sustancial en la tarea objetivo (61,87% frente a 4,75% del base en episodios no vistos con N=64/256) manteniendo practicamente intactas las capacidades generales de razonamiento matematico (GSM8K) y generacion de codigo (HumanEval).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precision completa) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4.000 millones de parametros. Sobre esa base se aplico un pipeline de cuatro etapas con Halo v1.3.0: primero un SFT de arranque en caliente (`r2`); despues un GRPO offline (`r2-fix`) con `kl_beta=0.08` y la opcion `--keep-invalid`; a continuacion un GRPO de auto-juego iterativo (`r3_selfplay`); y finalmente un GRPO online multi-turno en entorno (`r4_online`) usando el modulo `environmental.py` de Halo 1.3.0 con vLLM 0.32.0 colocado, paridad NCCL de 0,000 nats, `beta=0.05` y `lr=3e-6`.

La tarea de entrenamiento es la auto-organizacion de enjambres sin difusion global (zero-broadcast): cada agente solo observa su vecindario local de orden O(d), debe formar mallas de pares mediante mensajes `offer`/`accept`, prestar capacidades de forma atomica con `grant`/`revoke` y recuperarse de caidas del 5% de nodos con `reclaim`. El entrenamiento se ejecuto en GPUs H100 sobre Modal. No se detalla en la informacion disponible el volumen de tokens ni la composicion exacta del dataset, aunque se enlaza un repositorio de datasets especifico.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento matematico: GSM8K del 94,0% en el conjunto de test de 100 ejemplos.
- Generacion de codigo: HumanEval con 85,37% de `pass@1` en 164 problemas de Python.
- Auto-organizacion multi-agente descentralizada: formacion de mallas de pares, prestamo de capacidades y recuperacion ante fallos de nodos.
- Protocolo de mensajes estructurado con acciones `offer`, `accept`, `grant`, `revoke` y `reclaim`.
- Tolerancia a escala: funciona con N=64, N=256 y hasta N=1.024 nodos en zero-shot.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Simulacion de enjambres de agentes autonomos: el modelo puede actuar como politica de decision para cada nodo en un sistema multi-agente descentralizado, formando mallas de colaboracion sin coordinador central gracias a su entrenamiento especifico en protocolos `offer`/`accept`.
- Investigacion en sistemas multi-agente: util como baseline o componente en experimentos de auto-organizacion, formacion de topologias y tolerancia a fallos, con metricas de eficiencia de concesion de capacidades (grant efficiency) del 72-73%.
- Computacion distribuida tolerante a fallos: el modelo aprende a gestionar `reclaim` tras caidas del 5% de nodos, lo que lo hace adecuado para prototipos de orquestacion resiliente en clusters.
- Evaluacion de escalado zero-shot: sirve para estudiar como se degrada el rendimiento al pasar de N=64 a N=1.024 nodos (40,48% de completitud en el caso reportado), un escenario relevante en diseno de sistemas distribuidos a gran escala.
- Benchmarking de tecnicas de RL: el pipeline Halo (SFT + GRPO offline + self-play + GRPO online) puede reproducirse sobre esta receta para comparar metodos de post-entrenamiento en tareas de control multi-agente.
- Generacion de codigo y matematicas en produccion ligera: al retener HumanEval 85,37% y GSM8K 94,0%, el modelo puede usarse como asistente de codigo o resolutor de problemas numericos en entornos con recursos limitados (4B parametros, safetensors de 8,1 GB).

## Benchmarks y rendimiento

| Benchmark | Base (Qwen3-4B-Instruct-2507) | r3 (self-play) | r4 (GRPO online) |
|---|---|---|---|
| Tarea enjambre, 20 episodios unseen N=64/256 | 4,75% | no disponible | 61,87% |
| Tarea enjambre, train_fam N=256 (10 eps) | no disponible | no disponible | 52,85% |
| Tarea enjambre, train_fam N=64 (10 eps) | no disponible | no disponible | 70,89% |
| Tarea enjambre, zero-shot N=1.024 (3 eps) | no disponible | no disponible | 40,48% |
| Tarea enjambre, held_out N=32 | no disponible | no disponible | 41,67% |
| Tarea enjambre, held_out N=64 | no disponible | no disponible | 35,85% |
| GSM8K (100 test) | 93,0% | no disponible | 94,0% |
| HumanEval (164 Python pass@1) | 86,6% | 84,1% | 85,37% |

Datos adicionales reportados: eficiencia de concesion (grant efficiency) del 72,3% en N=256 y 73,4% en N=64; 0,0033% de errores de parseo sobre 184.320 acciones en el escenario N=1.024; 0,0% de fuga de formato en GSM8K y HumanEval. En el escenario N=1.024, el modelo supera a `backoff` (30,7%), `greedy` (20,4%) y `central-greedy` con presupuesto (3,3%), y queda por debajo del limite superior `central-unbounded` (88,2%).

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (safetensors, ~8,1 GB de pesos): aproximadamente 9-10 GB contando overhead de activaciones y KV cache en contextos cortos.
- En cuantizacion de 8 bits: alrededor de 5-6 GB de VRAM; en 4 bits: alrededor de 3-4 GB (estimaciones orientativas, no confirmadas en la informacion disponible).
- GPU recomendadas: H100 (usadas en el entrenamiento), A100 40/80 GB para despliegue a gran escala; RTX 4090 (24 GB) suficiente para inferencia en precision completa.
- Cabe en GPUs de consumo: si, en RTX 3090, RTX 4090 y tarjetas con 12 GB o mas en cuantizacion.
- Opciones de despliegue: vLLM (usado en el entrenamiento con la version 0.32.0), llama.cpp, Ollama y TGI son compatibles con el formato safetensors/HF, aunque no se documenta configuracion especifica.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| swarm-selforg-qwen3-4b-grpo-r4-online | 4,02 B | no disponible | Auto-organizacion multi-agente | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | ~4 B | no disponible | Proposito general | Apache-2.0 | Hugging Face |
| Qwen3-4B (variante base) | ~4 B | no disponible | Proposito general | Apache-2.0 | Hugging Face |

No se dispone de modelos directamente comparables en la misma tarea de auto-organizacion de enjambres; las alternativas mas cercanas son el propio modelo base y otras variantes de Qwen3-4B, sobre las que este ajuste mejora en la tarea especifica (61,87% frente a 4,75%) manteniendo capacidades generales similares (GSM8K 94,0% frente a 93,0%; HumanEval 85,37% frente a 86,6%).

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta entrenado para un protocolo concreto de mensajes (`offer`, `accept`, `grant`, `revoke`, `reclaim`); fuera de ese formato su comportamiento puede degradarse.
- Rendimiento dependiente de la escala: cae del 70,89% en N=64 al 40,48% en N=1.024, por lo que no debe asumirse un rendimiento constante al aumentar el numero de nodos.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar el base Qwen3-4B, puede arrastrar los sesgos de sus datos de preentrenamiento.
- Riesgo de alucinacion: no evaluado especificamente; el modelo puede generar acciones invalidas fuera de distribucion (aunque se reporta solo 0,0033% de errores de parseo en el escenario N=1.024).
- Idiomas: no se especifica que idiomas soporta; el entrenamiento parece orientado a instrucciones en ingles.
- Uso comercial: permitido bajo Apache-2.0, pero conviene verificar la licencia del modelo base y de los datasets enlazados.
- Madurez: el repositorio tiene 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-06), sin pipeline declarado; no hay evidencia de uso en produccion.
- Contexto: no se documenta la longitud de contexto efectiva, lo que impide garantizar conversaciones largas o historiales extensos de acciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Patrick34811/swarm-selforg-qwen3-4b-grpo-r4-online
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Writeup interactivo y replay visual a 7 escalas: https://huggingface.co/spaces/Patrick34811/swarm-selforg-halo
- Codigo y recetas (Halo): https://github.com/PatrickEleeve/halo
- Repositorio Halo referenciado en la model card: https://github.com/whitecircle/halo
- Datasets de entrenamiento: https://huggingface.co/datasets/Patrick34811/swarm-selforg-halo-datasets
