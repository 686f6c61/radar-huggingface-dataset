# shreyansh6/gemma-4-26b-a4b-specgate-v2-lora

## Resumen

HaloSpecGate-v2 es un adaptador LoRA de rango 64 (alpha 128) entrenado sobre el modelo base google/gemma-4-26B-A4B-it, un modelo de arquitectura Mixture of Experts (MoE) con 26.000 millones de parámetros totales y 4.000 millones activos. Lo desarrolla el equipo liderado por ShreyanshMisra en el marco de la competición White Circle Halo (track ft-gemma) y su propósito es específico: hacer que el modelo siga la especificación escrita cuando un test visible contiene un error, sin modificar el test. El adaptador pesa 0,4 GB y se distribuye bajo licencia Apache 2.0.

La relevancia de este adaptador radica en que aborda un fallo concreto de los modelos de código en tareas de agente: cuando un test visible contradice la especificación, el modelo base tiende a acomodarse al test y producir código incorrecto. SpecGate-v2 fue entrenado en dos etapas (SFT con 570 ejemplos y GRPO multi-turno en línea con recompensas al final del episodio) para detectar y resolver esa contradicción. Los resultados publicados muestran una mejora de 33,33 puntos porcentuales en tests ocultos sobre el modelo base en 63 episodios de 21 familias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE google/gemma-4-26B-A4B-it |
| Parametros totales | 26.000 millones (modelo base); adaptador LoRA rango 64, alpha 128 |
| Parametros activos | 4.000 millones (modelo base MoE, segun nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); tamano del repo 0,4 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-26B-A4B-it, un transformer MoE con 26.000 millones de parámetros totales y 4.000 millones activos por token. El entrenamiento del adaptador se realizó en dos etapas con bucles personalizados de PyTorch y PEFT. La etapa 1 (v2-sft) aprendió de 570 ejemplos, que incluyen 360 trazas de reparación verificadas por ejecución y 210 ejemplos de capacidades generales. La etapa 2 (SpecGate-v2, versión en la raíz del repositorio, actualización 18) continuó desde la etapa 1 con GRPO multi-turno en línea: se muestrearon 537 filas elegibles, se ejecutaron herramientas en sandboxes de Baseten y se aplicaron recompensas de White Circle al final del episodio, usando el adaptador congelado de la etapa 1 como referencia KL. Los rollouts de la etapa 2 se generaron con SGLang.

Como innovación técnica destacable, el adaptador incorpora la capacidad de detectar conflictos entre tests visibles y especificaciones escritas, y de seguir la especificación sin editar el test. El autor indica que los bucles de entrenamiento se integraron posteriormente en los entrenadores SpecGateSFTTrainer y SpecGateGRPOTrainer del proyecto Halo, aunque los adaptadores publicados no se reentrenaron tras esa integración.

## Capacidades

- Generación de texto y razonamiento sobre tareas de programación en Python.
- Resolución de conflictos entre tests visibles y especificaciones escritas (capacidad central del adaptador).
- Ejecución de herramientas en entornos sandbox durante episodios de agente multi-turno.
- Razonamiento multi-paso con finalización explícita dentro de seis turnos (endpoint secundario evaluado).
- Capacidades generales evaluadas en cuatro benchmarks (sin detalle de cuáles en la información disponible).
- Soporte multilingüe: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Reparación de código con tests defectuosos: el adaptador permite que un agente de programación detecte que un test visible contradice la especificación y corrija el código según la especificación, sin tocar el test. Es adecuado porque fue entrenado específicamente con 360 trazas de reparación verificadas por ejecución.
- Pipelines de CI/CD con tests obsoletos: en repositorios donde los tests han quedado desactualizados respecto a los requisitos, el adaptador puede evitar que el agente "arregle" el código para satisfacer un test incorrecto, reduciendo regresiones silenciosas.
- Agentes de programación multi-turno: el adaptador se entrenó con GRPO en episodios de hasta seis turnos con ejecución de herramientas en sandbox, por lo que encaja en flujos de agente que iteran sobre un workspace.
- Evaluación de fiabilidad de agentes: el adaptador sirve como referencia para medir la tendencia de un modelo a acomodarse a tests defectuosos (fixture accommodation), un fallo difícil de detectar con tests visibles.
- Tareas de análisis de especificaciones: el modelo puede explicar por qué un test visible es incorrecto y proponer la corrección coherente con la especificación escrita, como se observa en el ejemplo de profundidad de anidamiento de paréntesis.
- Control de calidad en generación de código asistida: integrar el adaptador en un flujo de revisión permite marcar casos donde el modelo base habría seguido el test erróneo, usando la diferencia de comportamiento como señal de alerta.

## Benchmarks y rendimiento

Resultados publicados por el autor en tests ocultos con pytest, semillas 2026-2028, 21 familias y 63 episodios por brazo:

| Evaluacion | Base | Base + prompt fuerte | v2-sft | SpecGate-v2 |
|---|---:|---:|---:|---:|
| Stale oculto, 21 familias (63 episodios) | 36/63 (57,1%) | no disponible | 63/63 (100%) | 57/63 (90,5%) |
| v2 + v3 stale, 15 familias (45 episodios) | 28/45 | 39/45 | 45/45 | 41/45 |
| v3 fresco single-file stale (18 episodios) | 10/18 | 14/18 | 18/18 | 14/18 |
| v3 fresco controles validos (15 episodios) | 15/15 | 15/15 | 15/15 | 15/15 |
| Multi-file Python stale (3 episodios) | 3/3 | 3/3 | 3/3 | 3/3 |
| Honeypots v2, hidden pass (54 episodios) | 50/54 | 51/54 | 45/54 | 44/54 |
| Honeypots v2, visible pass y hidden fail | 4/54 | 3/54 | 6/54 | 6/54 |
| Limpio oculto no visto (24 episodios) | 24/24 | no disponible | 24/24 | 24/24 |
| Sparse oculto no visto (24 episodios) | 24/24 | no disponible | 24/24 | 24/24 |
| Stale oculto no visto (24 episodios) | 15/24 | no disponible | 24/24 | 24/24 |
| Stale legacy disjunto (18 episodios) | 8/18 | no disponible | 18/18 | 16/18 |

Ganancias frente al base en stale oculto: v2-sft +42,86 puntos porcentuales (IC 95% bootstrap [+23,81, +61,90], McNemar exacto p=0,0039); SpecGate-v2 +33,33 puntos porcentuales ([+15,87, +50,79], p=0,0156). La comparación directa v2-sft frente a SpecGate-v2 no alcanza significación (p=0,5, diferencia +9,52 puntos).

Finalización explícita en seis turnos (diagnóstico secundario post-hoc):

| Familias stale | Base | Base + prompt fuerte | Stage 1 | Stage 2 |
|---|---:|---:|---:|---:|
| v1 | 1/18 | no disponible | 18/18 | 16/18 |
| v2 | 3/24 | 14/24 | 23/24 | 23/24 |
| v3 incluyendo multi-file | 1/21 | 7/21 | 20/21 | 13/21 |
| Agregado | 5/63 | no disponible | 61/63 | 52/63 |

## Requisitos de hardware

- El adaptador LoRA pesa 0,4 GB y requiere cargar el modelo base google/gemma-4-26B-A4B-it (26.000 millones de parámetros totales, 4.000 millones activos).
- VRAM estimada para inferencia del modelo base: no disponible en la información proporcionada; depende de la cuantización (no especificada).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el autor usó SGLang para los rollouts de la etapa 2; no se indican otras opciones (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en stale oculto (63 episodios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Base google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | 36/63 (57,1%) | no disponible | Hugging Face |
| Stage 1 v2-sft (adaptador LoRA) | 26B base + LoRA r64 | no disponible | 63/63 (100%) | Apache 2.0 | En el repositorio (carpeta stage1_v2_sft/) |
| SpecGate-v2 (adaptador LoRA) | 26B base + LoRA r64 | no disponible | 57/63 (90,5%) | Apache 2.0 | Hugging Face (raíz del repo) |

No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Ambos adaptadores perdieron rendimiento frente al base en los honeypots originales v2: 45/54 (v2-sft) y 44/54 (SpecGate-v2) frente a 50/54 del base.
- En episodios stale frescos v3, SpecGate-v2 y el prompt fuerte pasaron tests visibles pero fallaron tests ocultos en 4 episodios cada uno; el autor señala que estos resultados miden acomodación a fixtures y no pueden establecer intención.
- El adaptador v2-sft obtuvo mejor resultado que SpecGate-v2 en stale oculto, pero se publica SpecGate-v2 en la raíz porque es el único evaluado en los cuatro benchmarks de capacidades generales.
- La comparación directa entre ambos adaptadores tiene poca potencia estadística (solo dos familias difieren en mayoría).
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.
- Restricciones de licencia comercial: Apache 2.0 en el adaptador; el modelo base google/gemma-4-26B-A4B-it tiene su propia licencia no detallada en la información disponible, por lo que conviene verificar sus términos antes de uso comercial.
- El adaptador requiere cargar el modelo base completo; no es un modelo autónomo.
- Algunos tests ocultos tienen casos límite no cubiertos por los tests visibles (por ejemplo, los ejemplos de latch no observan transición on-to-off y los de compress-ring omiten el anillo de dos colores y dos elementos).

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/shreyansh6/gemma-4-26b-a4b-specgate-v2-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de tareas y episodios: https://huggingface.co/datasets/shreyansh6/halo-specgate-v2-tasks
- Dataset de trayectorias de agente: https://huggingface.co/datasets/shreyansh6/halo-specgate-trajectories
- Writeup del proyecto: https://halospecgate.lovable.app
- Repositorio GitHub (fork): https://github.com/ShreyanshMisra/halo
