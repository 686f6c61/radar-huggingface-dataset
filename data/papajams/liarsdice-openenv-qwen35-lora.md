# Papajams/liarsdice-openenv-qwen35-lora

## Resumen

Liarsdice-OpenEnv-Qwen35-LoRA es un adaptador PEFT LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario Papajams como entrada individual al hackathon de reproduccion de NeurIPS 2026. El adaptador ha sido post-entrenado con Tinker mediante aprendizaje por refuerzo (variante stable-REINFORCE) sobre un entorno OpenEnv de Liar's Dice, un juego de informacion imperfecta. Su proposito no es ser un modelo de proposito general, sino un artefacto compacto y auditable que demuestra que un LLM de 4B puede aprender una politica de accion valida en un entorno de RL multiagente con un presupuesto de entrenamiento minimo (8 pasos, 0,17 USD).

El modelo resuelve un problema muy concreto: evaluar si el ajuste por RL sobre un modelo pequeno mejora el juego contra un oponente heuristico en un juego de faroles, y si esa mejora generaliza a oponentes mas fuertes. El resultado es mixto: mejora clara contra el heuristico (de -0,3333 a +0,1667 de recompensa media, ganancia de +0,5 con IC bootstrap del 95% [+0,2, +0,8]) pero transferencia negativa contra el checkpoint MARVEL de los autores. Es relevante ahora porque ejemplifica el uso de entornos OpenEnv como bancos de prueba reproducibles para RL con LLMs pequenos, y porque documenta de forma transparente el coste, la configuracion y las limitaciones del experimento.

El adaptador ocupa 0,2 GB en el repositorio, usa LoRA con rango 16 y alpha 32, y produce respuestas con un contrato de salida estricto: `ACTION: BID <cantidad> <cara>` o `ACTION: CALL`. No es un modelo de chat general; es una politica entrenada para un juego concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5 (atencion lineal en proyecciones q/k/v) |
| Parametros totales | no disponible (adaptador LoRA; base Qwen3.5-4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA | 16 (alpha 32) |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repo | 0,2 GB |
| Renderer de entrenamiento | qwen3_5_disable_thinking |
| Perdida | stable_reinforce |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer con atencion lineal en las proyecciones `in_proj_q`, `in_proj_k` e `in_proj_v`. Tinker entrena adaptadores LoRA separados para esas tres proyecciones y el repositorio los fusiona de forma block-diagonal en un unico adaptador estilo PEFT. El rango es 16 con alpha 32, learning rate 1e-5, group size 4 y 8 grupos por batch.

El entrenamiento usa stable-REINFORCE sobre un curriculum de 64 tareas que mezcla oponentes aleatorios y heuristicos, con 20 tareas heuristicas de monitorizacion held-out. Se completaron 8 pasos (una pasada sobre el curriculum; `max_steps=20` quedo limitado por `num_epochs=1`), con 64 tokens maximos de generacion por turno. El uso de tokens reportado por Tinker fue de 3.164 muestreados, 58.028 de prefill no cacheado, 129.408 de prefill cacheado y 190.121 entrenados. La duracion del bucle de pasos fue de 182,73 s (3,05 min) y el coste reportado en ejecucion de 0,170989165 USD. El renderer desactiva el modo thinking del base, de modo que el modelo no emite etiquetas think durante la inferencia.

## Capacidades

- Generacion de acciones estructuradas en un juego de informacion imperfecta: produce exactamente `ACTION: BID <cantidad> <cara>` o `ACTION: CALL`.
- Razonamiento limitado sobre estado parcial: observa solo sus dados privados, el historial publico de apuestas, la apuesta actual y las acciones legales.
- Juego multi-turno corto: los episodios tienen de media 1,4 a 2,5 turnos del modelo en la distribucion de tareas actual.
- Tasa de accion valida del 98,3% contra heuristico y 95,0% contra aleatorio en evaluacion independiente.
- No soporta tool calling ni function calling.
- No soporta agentes de proposito general ni razonamiento multi-paso fuera del juego.
- Capacidades multilingues: no disponibles; el contrato de salida es en ingles tecnico.
- No tiene vision, audio ni modo thinking activo (el renderer lo desactiva).

## Casos de uso

- Investigacion en RL con LLMs pequenos: sirve como artefacto reproducible para estudiar stable-REINFORCE sobre entornos OpenEnv con presupuesto minimo, ya que documenta configuracion, coste y curvas de entrenamiento.
- Benchmark de juegos de informacion imperfecta: permite comparar politicas base y post-entrenadas contra oponentes heuristicos y aleatorios con tareas fijas y evaluacion pareada.
- Auditoria de transferencia entre oponentes: el adaptador ejemplifica como detectar transferencia negativa cuando la mejora contra un oponente no se traslada a un checkpoint mas fuerte (MARVEL).
- Docencia y divulgacion de RL: util para explicar el ciclo entorno-politica-recompensa con un modelo de 4B y un coste de entrenamiento inferior a 0,2 USD.
- Prueba de contratos de salida estrictos: sirve para validar pipelines que exigen respuestas parseables y medir tasas de accion valida en produccion.
- Reproduccion de resultados de papers: el adaptador y el Space asociado permiten replicar las cifras reportadas en la tabla 7 del paper 2605.19235 para LiDi 2D5F.
- Base para experimentos de self-play: puede extenderse a otros juegos o configuraciones de oponentes dentro del mismo entorno OpenEnv.

## Benchmarks y rendimiento

Evaluacion independiente con tareas fijas, tres rollouts estocasticos por tarea, temperatura 1.0 y checkpoint final del sampler. Cada celda son 60 episodios.

| Oponente held-out | Recompensa media base | Recompensa media entrenada | Delta pareado | IC bootstrap 95% del delta | Win rate base | Win rate entrenada | Tasa accion valida |
|---|---:|---:|---:|---:|---:|---:|---:|
| Heuristico | -0,3333 | 0,1667 | +0,5000 | [+0,2000, +0,8000] | 33,3% | 58,3% | 98,3% / 98,3% |
| Aleatorio | 0,6000 | 0,6333 | +0,0333 | [-0,2667, +0,3333] | 80,0% | 81,7% | 95,0% / 95,0% |

Curva de entrenamiento de Tinker:

| Paso | Recompensa train | Recompensa held-out | Tasa accion valida |
|---:|---:|---:|---:|
| 0 | -0,2500 | -0,3000 | train 94,5%, held-out 96,3% |
| 5 | 0,4375 | 0,3000 | 100% / 100% |
| 7 | 0,5000 | — | 100% train |
| Evaluacion final (paso 8) | — | 0,2000 | 100% held-out |

Cifras de referencia del paper (no de este adaptador): tabla 7 LiDi 2D5F reporta VRPO 0,092 ± 0,002 frente a IPPO 0,111 ± 0,002; la reproduccion de tres semillas midio 0,0926 ± 0,0034 frente a 0,1132 ± 0,0026.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,2 GB; el modelo base Qwen3.5-4B requiere aproximadamente 8 GB en FP16 y entre 2,5 y 3 GB en cuantizacion de 4 bits, aunque estas cifras no estan confirmadas en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del base, cabria esperar RTX 4090, A100 o H100, pero no se confirma.
- Cabe en GPU de consumo: probablemente si, dado el tamano del base (4B), pero no confirmado.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el base con librerias compatibles (transformers + peft); vLLM, llama.cpp, Ollama o TGI no estan confirmados para este adaptador.
- Latencia y throughput: no disponibles. El entrenamiento midio 182,73 s para 8 pasos, pero no se reportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liarsdice-OpenEnv-Qwen35-LoRA | LoRA sobre Qwen3.5-4B | no disponible | +0,5 de recompensa vs heuristico; sin mejora significativa vs aleatorio | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | -0,3333 vs heuristico; 0,6000 vs aleatorio | no disponible | Hugging Face |
| Checkpoint MARVEL (paper 2605.19235) | no disponible | no disponible | VRPO 0,092 ± 0,002; IPPO 0,111 ± 0,002 (exploitability) | no disponible | no disponible |

No se dispone de otros adaptadores comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora contra el oponente heuristico no se transfiere al checkpoint MARVEL de los autores; el propio autor califica la afirmacion de generalizacion fuerte como falsificada por la auditoria de transferencia.
- Contra el oponente aleatorio la mejora no es estadisticamente significativa (IC del delta incluye cero).
- Los episodios son muy cortos (1,4 a 2,5 turnos de media), por lo que el benchmark es compacto y no demuestra competencia general en Liar's Dice.
- No es un modelo de proposito general: no soporta tool calling, agentes ni razonamiento multi-paso fuera del contrato de accion.
- Riesgo de alucinacion fuera del contrato: el modelo esta entrenado para emitir solo dos formatos de accion; usos fuera de ese contrato no estan validados.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles; el contrato de salida es en ingles tecnico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- El coste total de la sesion de evaluacion no esta cerrado en la model card; debe consultarse la documentacion del hackathon.
- El adaptador fusiona de forma block-diagonal las proyecciones q/k/v de atencion lineal; la compatibilidad con herramientas de inferencia generica no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Papajams/liarsdice-openenv-qwen35-lora
- Dataset del entorno: https://huggingface.co/datasets/Papajams/liarsdice-openenv
- Servidor OpenEnv en vivo: https://10e63038-5db9-418f-8aca-d498033ced9b.mtm.sh/
- Space de reproduccion: https://huggingface.co/spaces/Papajams/repro-2605.19235-vrpo
- Paper de referencia: arXiv 2605.19235, *GAE Falls Short in Imperfect-Information Self-Play Reinforcement Learning*
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
