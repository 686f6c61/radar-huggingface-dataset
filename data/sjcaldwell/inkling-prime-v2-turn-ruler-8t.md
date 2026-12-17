# SJCaldwell/inkling-prime-v2-turn-ruler-8t

## Resumen

Inkling-Prime v2 (8-Turn Turn-Level Agentic RULER Ablation) es un adaptador LoRA de tipo attention-only publicado por SJCaldwell sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El adaptador se entrenó con RLVR (reinforcement learning with verifiable rewards) usando un juez con presupuesto de 8 turnos (`judge_max_turns=8`) y asignación de crédito a nivel de turno (`turn_credit_weight=0.25`), partiendo del checkpoint intermedio `SJCaldwell/inkling-prime-v2-rlvr`.

El propósito de este checkpoint no es ser el modelo de referencia, sino servir como ablación controlada frente a la variante `20t` (`SJCaldwell/inkling-prime-v2`), permitiendo comparar directamente el efecto de escalar el presupuesto de turnos del juez agéntico desde el mismo punto de partida `v2-rlvr`. El adaptador tiene rango `r=32`, `alpha=32` y 288 tensores remapeados a `base_model.model.model.llm.*` para servir de forma nativa con `vllm --enable-lora`.

El modelo está orientado a tareas de agente de código y razonamiento multi-paso con llamadas a herramientas, con un contexto máximo configurado de 131 072 tokens en el ejemplo de despliegue con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA attention-only sobre transformer (modelo base `thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | No disponible (adaptador LoRA: rango `r=32`, `alpha=32`, 288 tensores) |
| Parametros activos | No disponible |
| Longitud de contexto | 131 072 tokens (configurado en el ejemplo de vLLM con `--max-model-len 131072`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA attention-only con `r=32` y `alpha=32` aplicado sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Los 288 tensores del adaptador están remapeados a `base_model.model.model.llm.*` para permitir su carga nativa en vLLM mediante `--enable-lora` y `--max-lora-rank 32`.

El entrenamiento se realizó con RLVR y un esquema de asignación de crédito a nivel de turno (`turn-level-credit-assignment`), partiendo del warm-start `SJCaldwell/inkling-prime-v2-rlvr`. La configuración de la ablación fue: 25 pasos × 8×4 = 32 episodios por paso, `turn_credit_weight=0.25`, `judge_max_turns=8`, con un coste reportado de 31,92 USD en Tinker. La innovación técnica destacable es el uso de un juez agéntico con presupuesto de turnos limitado (RULER a nivel de turno) para asignar recompensa dentro de episodios multi-paso.

## Capacidades

- Generación de texto condicionada por el modelo base `Inkling-2-Mini`.
- Razonamiento multi-paso y comportamiento de agente de código (`coding-agent`), entrenado con RLVR sobre trayectorias con uso de herramientas.
- Soporte de tool calling y function calling (el ejemplo de servicio con vLLM activa `--enable-auto-tool-choice` con `--tool-call-parser inkling`).
- Modo de razonamiento explícito (el ejemplo de servicio activa `--reasoning-parser inkling`; la model card no detalla etiquetas think concretas).
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Agentes de código en pipelines de CI/CD: el adaptador puede integrarse en un servidor vLLM con `--enable-lora` para servir el modelo base y este adaptador en paralelo, permitiendo comparar el comportamiento del agente con presupuesto de 8 turnos frente al de 20 turnos en tareas de parcheo y resolución de issues.
- Evaluación de ablaciones de escalado de jueces: investigadores pueden reproducir la comparación `8t` vs `20t` desde el mismo checkpoint `v2-rlvr` para medir el impacto del presupuesto de turnos del juez en la calidad del agente.
- Búsqueda y recuperación multi-paso (`BrowseComp-Plus`): el adaptador alcanza 90,0 % en esta tarea con 35,1 s de latencia media, lo que lo hace útil en flujos de búsqueda web agéntica donde se prioriza precisión sobre latencia.
- Preguntas sobre código (`CodeQA`): con 80,0 % de acierto y 9,5 turnos de media, puede emplearse en asistentes de documentación técnica y respuesta sobre repositorios.
- Tareas de razonamiento sobre contexto largo (`OOLONG-Pairs`): con 68,04 % de acierto en ventanas de contexto extensas, es adecuado para resúmenes y preguntas sobre documentos largos donde el coste por consulta debe mantenerse bajo.
- Servicio multi-adaptador con vLLM: al ser un LoRA de 0,1 GB, puede cargarse junto al modelo base en un mismo despliegue y conmutarse por petición, útil para A/B testing en producción entre variantes de presupuesto de juez.

## Benchmarks y rendimiento

| Metrica | `v2-turn-ruler-8t` (este modelo) | `inkling-prime-v2` (`20t`) |
|---|---:|---:|
| Veredictos del juez `ok` | 166 / 200 (83,0 %) | 199 / 200 (99,5 %) |
| Cobertura `rlm_mapreduce_pairs` / `scale800` | 52,0 % / 56,0 % | 100,0 % / 100,0 % |
| Dev `pass@1` en 17 tareas held-out | 67,65 % | 85,29 % (+17,64 pts) |
| `BrowseComp-Plus` (N=10) | 90,0 % (35,1 s) | 90,0 % (29,7 s) |
| `CodeQA` (N=10) | 80,0 % (9,5 t) | 90,0 % (9,1 t) |
| `OOLONG` 131K (N=10) | 0,0 % | 10,0 % (199,3 s) |
| `OOLONG-Pairs` (N=10) | 68,04 % (237,0 s) | 74,28 % (214,2 s) |
| Media de 4 benchmarks | 59,51 % | 66,07 % (+6,56 pts) |
| Llamadas a herramientas totales (40 tareas) | 493 (la más baja de las 8 ejecuciones) | 550 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma aislada; depende del modelo base `Inkling-2-Mini` (no se especifica su tamaño en la información proporcionada). El adaptador LoRA ocupa 0,1 GB en disco.
- GPU recomendadas: no disponibles; el ejemplo de despliegue usa vLLM con `--max-model-len 131072`, lo que requiere GPU con memoria suficiente para el modelo base y la caché KV a 131K de contexto.
- Cabe en GPU de consumo: no disponible (no se especifica el tamaño del modelo base).
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules ... --enable-auto-tool-choice --tool-call-parser inkling --reasoning-parser inkling --max-model-len 131072`. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles de forma agregada; en benchmarks individuales se reportan latencias medias de 35,1 s (`BrowseComp-Plus`), 9,5 turnos (`CodeQA`) y 237,0 s (`OOLONG-Pairs`).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SJCaldwell/inkling-prime-v2-turn-ruler-8t` (este) | LoRA sobre `Inkling-2-Mini` | 131 072 | Media 4-bench 59,51 %; Dev pass@1 67,65 % | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `SJCaldwell/inkling-prime-v2` (`20t`) | LoRA sobre `Inkling-2-Mini` | 131 072 | Media 4-bench 66,07 %; Dev pass@1 85,29 % | Apache 2.0 | Hugging Face |
| `SJCaldwell/inkling-prime-v2-rlvr` | LoRA warm-start parent | no disponible | no disponible | no disponible | Hugging Face |
| `SJCaldwell/inkling-prime-v2-ruler` | LoRA episode-level RULER | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es una ablación de investigación, no el modelo de referencia; la propia model card recomienda usar `SJCaldwell/inkling-prime-v2` (`20t`) para uso general, con +6,56 puntos de media en 4 benchmarks.
- Rendimiento degradado frente a `20t` en tareas exigentes: 0,0 % en `OOLONG` 131K frente a 10,0 %, y 52,0 % / 56,0 % de cobertura en `rlm_mapreduce_pairs` / `scale800` frente a 100,0 % / 100,0 %.
- Depende del modelo base `thinkingmachines/Inkling-2-Mini`; no es un modelo autónomo y hereda las limitaciones y sesgos del base.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Riesgo de alucinación no cuantificado en la información disponible; el entrenamiento con RLVR y juez puede sesgar hacia trayectorias que agradan al juez de 8 turnos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse por separado antes de producción.
- El adaptador solo modifica capas de atención (attention-only LoRA); no se ajustan capas MLP ni embeddings, lo que limita la magnitud del cambio de comportamiento.
- El checkpoint se publicó el 17 de diciembre de 2026 con 0 descargas y 0 likes; no hay evidencia de uso en producción ni de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/SJCaldwell/inkling-prime-v2-turn-ruler-8t
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo de referencia (`20t`): https://huggingface.co/SJCaldwell/inkling-prime-v2
- Warm-start parent (`v2-rlvr`): https://huggingface.co/SJCaldwell/inkling-prime-v2-rlvr
- Hermano episode-level RULER (`v2-ruler`): https://huggingface.co/SJCaldwell/inkling-prime-v2-ruler
- Código de entrenamiento y evaluación: https://github.com/SJCaldwell/inkling-prime-rl
