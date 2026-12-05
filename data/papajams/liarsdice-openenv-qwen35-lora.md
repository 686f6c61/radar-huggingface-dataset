# Papajams/liarsdice-openenv-qwen35-lora

## Resumen

El modelo `Papajams/liarsdice-openenv-qwen35-lora` es un adaptador LoRA de PEFT construido sobre el modelo base `Qwen/Qwen3.5-4B`. Lo desarrolla el usuario Papajams como artefacto reproducible de un entorno de aprendizaje por refuerzo (RL) para el juego de dados Mentiroso (Liar's Dice), dentro del contexto de un hackathon de reproducción de NeurIPS 2026 asociado al paper 2605.19235 (VRPO). No es un modelo de propósito general: es una política entrenada para emitir exactamente una acción por turno en el formato `ACTION: BID <quantity> <face>` o `ACTION: CALL`.

La relevancia de esta ficha es acotada y conviene subrayarlo: se trata de un adaptador de investigación de 0,2 GB, con 0 descargas y 0 likes en el momento de la consulta, entrenado con Tinker mediante `stable_reinforce` durante solo 8 pasos sobre un currículo de 64 tareas. Su interés técnico reside en la metodología (RL con recompensa verificable, contrato de salida estricto, comprobaciones anti-reward-hacking) y en la conversión de adaptadores LoRA divididos de la atención lineal de Qwen3.5 a un formato PEFT estándar fusionado.

No debe confundirse con un fine-tuning generalista: el autor lo describe explícitamente como un artefacto de investigación y recomienda verificar en el stack de servicio antes de usarlo en producción. La información disponible sobre el modelo base Qwen3.5-4B es limitada en la model card, por lo que muchos parámetros se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5 con atención lineal; rango 16 / alpha 32 (excepto `in_proj_qkv` con rango 48 / alpha 96) |
| Parametros totales | No disponible (adaptador de 0,2 GB; el modelo base Qwen3.5-4B ronda los 4B, dato no confirmado en la card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3.5-4B, un transformer con atención lineal en determinadas capas. Tinker entrena adaptadores LoRA divididos para `in_proj_q`, `in_proj_k` e `in_proj_v`; el repositorio los fusiona de forma block-diagonal en un único objetivo `in_proj_qkv` con rango 48 y alpha 96, mientras el resto de módulos adaptados mantienen rango 16 y alpha 32. El autor verificó numéricamente la equivalencia de la fusión (diferencia absoluta máxima de aproximadamente 9,46e-11 en una capa de prueba) y validó cada módulo contra el índice de safetensors del modelo base, aunque no realizó una prueba de carga completa contra los 9,3 GB del modelo base por limitaciones de disco de la máquina de empaquetado.

El entrenamiento usa el renderizador `qwen3_5_disable_thinking` (sin etiquetas think), la pérdida `stable_reinforce`, tasa de aprendizaje 1e-5, tamaño de grupo 4, 8 grupos por lote y un máximo de 64 tokens de generación por turno. Se completaron 8 pasos (una pasada sobre un currículo de 64 tareas que mezcla oponentes aleatorios y heurísticos), limitado por `num_epochs=1` frente a un `max_steps=20`. El consumo reportado por Tinker fue de 3.164 tokens muestreados, 58.028 de prefill sin caché, 129.408 de prefill cacheado y 190.121 tokens entrenados, con un coste en ejecución de 0,170989165 dólares. Las observaciones del entorno contienen únicamente información legal para el jugador (dados privados, historial público de apuestas, apuesta actual y acciones legales), sin semillas de episodio ni dados del oponente.

## Capacidades

- Generación de una única acción de juego por turno en formato estricto (`ACTION: BID <quantity> <face>` o `ACTION: CALL`).
- Razonamiento de política en un juego de información imperfecta con apuestas incrementales.
- Cumplimiento de contrato de salida: acciones inválidas o no parseables terminan el episodio con recompensa -1.
- Juego contra oponentes heurísticos y aleatorios dentro del entorno empaquetado.
- No soporta tool calling, function calling, agentes multi-paso generales, visión, audio ni modo thinking (el renderizador lo desactiva explícitamente).
- Capacidades multilingües: no disponibles; el formato de salida es fijo y en inglés técnico.

## Casos de uso

- Investigación en RL con recompensa verificable: sirve como referencia reproducible de un pipeline Tinker + OpenEnv con coste documentado (0,17 USD) y curvas de entrenamiento auditables.
- Evaluación de robustez frente a reward hacking: el entorno emite solo información legal y el verificador reconstruye resultados terminales, lo que permite estudiar si la política explota atajos.
- Benchmark compacto de políticas en juegos de información imperfecta: con episodios de 1,4 a 2,5 turnos, es útil para comparar variantes de algoritmo (REINFORCE estable frente a otras pérdidas) en un entorno controlado.
- Docencia y divulgación: ejemplo mínimo y barato de post-entrenamiento con LoRA sobre un modelo de 4B para ilustrar RLHF/RL con recompensa de entorno.
- Prueba de integración de adaptadores PEFT fusionados: permite validar en un stack de servicio (vLLM, TGI, transformers + PEFT) la carga de un adaptador con objetivos `in_proj_qkv` fusionados.
- Reproducción de experimentos: el repositorio incluye rutas de checkpoint de Tinker y resúmenes de rollouts de evaluación final, lo que facilita la réplica del experimento.
- No es adecuado para atención al cliente, generación de código en producción ni tareas generales de texto: su política está sobreajustada al contrato de salida del juego.

## Benchmarks y rendimiento

Evaluación independiente en held-out con archivos de tarea fijos, tres rollouts estocásticos por tarea, temperatura 1,0 y el checkpoint final del sampler. Cada celda son 60 episodios.

| Oponente held-out | Recompensa media base | Recompensa media entrenada | Δ pareado | IC bootstrap 95% para Δ | Tasa de victoria base | Tasa de victoria entrenada | Tasa de acción válida |
|---|---:|---:|---:|---|---:|---:|---:|
| heurístico | -0,3333 | 0,1667 | +0,5000 | [+0,2000, +0,8000] | 33,3% | 58,3% | 98,3% / 98,3% |
| aleatorio | 0,6000 | 0,6333 | +0,0333 | [-0,2667, +0,3333] | 80,0% | 81,7% | 95,0% / 95,0% |

Resumen de la curva de entrenamiento del run de Tinker:

| Paso | Recompensa de entrenamiento | Recompensa held-out | Tasa de acción válida |
|---:|---:|---:|---|
| 0 | -0,2500 | -0,3000 | train 94,5%, held-out 96,3% |
| 5 | 0,4375 | 0,3000 | 100% / 100% |
| 7 | 0,5000 | — | 100% train |
| Evaluación final (paso 8) | — | 0,2000 | 100% held-out |

El autor advierte que la mejora es clara frente al oponente heurístico (diferencia pareada positiva bajo bootstrap de 10.000 remuestreos) pero pequeña y no significativa frente al aleatorio, y que esto no constituye evidencia de menor explotabilidad ni una reproducción del VRPO profundo.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,2 GB; el modelo base Qwen3.5-4B requiere aproximadamente 8 GB en fp16 y entre 2,5 y 3 GB en cuantización de 4 bits, aunque estos valores no están confirmados en la card.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del modelo base, una RTX 4090 (24 GB) o una A100/H100 son suficientes para fp16.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más en fp16, y en 4-6 GB con cuantización, pero no verificado por el autor.
- Opciones de despliegue: PEFT + transformers como vía natural para cargar el adaptador; vLLM y TGI son compatibles con LoRA, pero la fusión `in_proj_qkv` no se ha probado en carga completa contra el modelo base.
- Latencia y throughput: no disponibles; el entrenamiento generó como máximo 64 tokens por turno, lo que da una idea del tamaño de salida esperado.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros adaptadores de RL para Liar's Dice en la información proporcionada. Como referencia de categoría (adaptadores LoRA de RL sobre modelos de 4B), se puede contrastar con el modelo base sin adaptar, que ya aparece en la tabla de benchmarks.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Papajams/liarsdice-openenv-qwen35-lora | Adaptador LoRA sobre 4B | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | No disponible | Hugging Face |
| Otros adaptadores RL de Liar's Dice | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenamiento muy corto (8 pasos, 64 tareas) y sobreajustado a un contrato de salida concreto; no generaliza a diálogo abierto ni a otras tareas.
- La mejora frente al oponente aleatorio no es estadísticamente significativa; la evidencia de mejora se limita al oponente heurístico.
- Episodios cortos (1,4 a 2,5 turnos de media), por lo que el benchmark es compacto y no demuestra competencia general en Liar's Dice.
- El autor no realizó prueba de carga completa del adaptador fusionado contra el modelo base; puede fallar en stacks de servicio no verificados.
- Riesgo de alucinación y de acciones inválidas fuera del entorno empaquetado; en el entorno, una acción inválida termina el episodio con -1.
- Sesgos conocidos: no documentados; al ser una política de juego, los sesgos de texto del modelo base quedan enmascarados por el formato de salida.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- No usar en producción como asistente conversacional: el renderizador desactiva el modo thinking y el modelo solo emite acciones de juego.
- El coste total de la sesión de entrenamiento no está cerrado en la card (los datos de facturación de Tinker iban con retraso); el autor remite a la documentación del hackathon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Papajams/liarsdice-openenv-qwen35-lora
- Dataset del entorno: https://huggingface.co/datasets/Papajams/liarsdice-openenv
- Servidor OpenEnv en vivo: https://huggingface.co/spaces/Papajams/repro-2605.19235-vrpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper de referencia (VRPO, 2605.19235): no disponible como enlace directo en la información proporcionada.
