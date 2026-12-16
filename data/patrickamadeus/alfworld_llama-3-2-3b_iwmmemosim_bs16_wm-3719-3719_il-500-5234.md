# patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.500.5234

## Resumen

`alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.500.5234` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus`, orientado a tareas de agente en el entorno ALFWorld (TextWorld, tareas domésticas en texto). No es un modelo de propósito general: es un checkpoint de investigación de un experimento de "experiencia imaginada" (IWM, *imagined world model*) que combina una etapa de entrenamiento como modelo del mundo con una etapa de imitación de trayectorias expertas.

El checkpoint corresponde al paso 500 de una segunda etapa de 5.234 pasos, inicializada tras completar una primera etapa de 3.719 pasos sobre 59.495 filas de modelo del mundo. Según la model card, obtiene un 79,7 % de éxito en 128 episodios del split *seen* de ALFWorld, evaluado con 50 pasos, temperatura 0,4 y el protocolo de validación de verl-agent (semillas 1000+). Su relevancia es acotada: sirve como referencia reproducible de un pipeline de entrenamiento en dos fases para agentes textuales, más que como modelo desplegable en producción.

El modelo tiene 3.606.752.256 parámetros y un tamaño de repositorio de 7,2 GB. La model card no documenta idiomas soportados ni detalles de la arquitectura interna más allá de ser un transformer Llama 3.2 de 3B con ventana de entrenamiento de 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, ajuste fino completo) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; no se documenta la ventana nativa de inferencia) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF ni AWQ/GPTQ en el repo) |
| Idiomas soportados | no disponible en la model card (heredados del modelo base, no documentados) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Etapas de entrenamiento | 2: WM (3.719/3.719 pasos) + IL (500/5.234 pasos) |
| Batch efectivo | 16 filas por paso |
| Descargas / likes | 30 / 0 |
| Fecha de creacion | 2026-12-13 |

## Arquitectura y entrenamiento

La arquitectura es la de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con 3.606.752.256 parámetros, sin modificaciones estructurales documentadas. El entrenamiento se realizó con LlamaFactory en modo SFT de ajuste fino completo, con learning rate 1e-5, scheduler coseno con 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El pipeline tiene dos etapas encadenadas. La etapa 1 (`WM.3719.3719`) entrena al modelo como modelo del mundo: pares (estado, acción) → siguiente observación, con 59.495 filas que mezclan transiciones expertas con la observación real siguiente y alternativas generadas por `Llama-3.2-3B-Instruct` mediante MemoSim r2 (descrito como Qwen3.8-27B-FP8 con memoria completa). Esa etapa se completó (3.719 de 3.719 pasos, 1,00 épocas). La etapa 2 (`IL.500.5234`) es imitación de trayectorias expertas sobre 21.335 filas del conjunto `osunlp/early-experience` (`alfworld/expert_sft.jsonl`); el checkpoint publicado es una instantánea en el paso 500 de un schedule de 5.234 pasos (0,37 épocas). No se documenta uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto en el dominio de ALFWorld: el modelo está entrenado para emitir acciones de agente en tareas domésticas textuales a partir de observaciones.
- Modelado del mundo: la etapa 1 lo entrena explícitamente para predecir la siguiente observación dado un estado y una acción.
- Razonamiento multi-paso dentro de episodios de hasta 50 pasos, según el protocolo de evaluación descrito.
- No hay evidencia documentada de soporte de tool calling, function calling, agentes genéricos fuera de ALFWorld, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la model card; las heredadas del modelo base no se han evaluado en este checkpoint.
- No se documenta ningún modo *thinking* ni etiquetas think en la información disponible.

## Casos de uso

- Investigación en agentes textuales: reproducir el experimento de dos fases (modelo del mundo + imitación) sobre ALFWorld usando el checkpoint como punto de partida o referencia de comparación, dado que el pipeline y los hashes están documentados en el repositorio `imagined-experience`.
- Evaluación de técnicas de "experiencia imaginada": medir el efecto de añadir filas sintéticas de transiciones (generadas por MemoSim r2) frente a entrenar solo con trayectorias expertas, usando el 79,7 % de éxito como línea base.
- Ablaciones controladas de checkpoints intermedios: al ser una instantánea en el paso 500 de 5.234, permite estudiar la curva de aprendizaje de la etapa de imitación comparando con checkpoints posteriores del mismo run.
- Generación de datos sintéticos de transiciones: usar el modelo en su rol de world model para proponer observaciones siguientes en entornos TextWorld, siempre que se valide la calidad de las salidas.
- Benchmarking de agentes en entornos domésticos textuales: integrar el modelo en el arnés de evaluación de verl-agent (128 episodios, semillas 1000+, 50 pasos, temperatura 0,4) para comparar con otros ajustes de Llama 3.2 3B.
- Estudio de coste/rendimiento de ajustes finos completos en modelos de 3B: el repo de 7,2 GB y la configuración de entrenamiento documentada permiten replicar el coste computacional de un SFT completo con LlamaFactory.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld (split *seen*) | Tasa de éxito | 79,7 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, checkpoint en el paso 500 de 5.234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Tampoco se proporcionan resultados de la etapa 1 ni de checkpoints finales del schedule.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo de pesos, más caché KV y overhead; en la práctica, entre 8 y 10 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no se publican pesos cuantizados en el repo, habría que generarlos).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue con throughput alto; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantización 4/8 bits, en GPUs de 8-12 GB como RTX 3060 Ti o RTX 4070.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (estos dos requiriendo conversión previa a GGUF, no incluida en el repo), además de transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.500.5234`) | 3,6 B | 4.096 (entrenamiento) | 79,7 % éxito (128 episodios, seen) | llama3.2 | Hugging Face, 30 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3,6 B | 128.000 (nativo) | no disponible en esta información | llama3.2 | Hugging Face, ampliamente disponible |
| `osunlp/early-experience` (datos y recetas de referencia) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros ajustes de Llama 3.2 3B para ALFWorld | no disponible | no disponible | no disponible | llama3.2 | no disponible |

No se dispone de datos comparativos de otros modelos de la misma categoría en la información proporcionada; la única comparación directa posible es con el modelo base, cuyo rendimiento en ALFWorld no se documenta aquí.

## Limitaciones y advertencias

- Checkpoint intermedio: es una instantánea en el paso 500 de 5.234 de la segunda etapa, por lo que su rendimiento no representa el del modelo final del schedule.
- Dominio muy restringido: entrenado exclusivamente para ALFWorld y modelado del mundo en TextWorld; no debe esperarse un comportamiento fiable fuera de ese dominio.
- Riesgo de alucinación en tareas abiertas: al ser un ajuste fino de un modelo de 3B sobre datos sintéticos generados por otro modelo (MemoSim r2 con Qwen3.8-27B-FP8), las transiciones aprendidas pueden contener errores del generador.
- Sesgos: no documentados; hereda los del modelo base, no evaluados en este checkpoint.
- Idiomas: no documentados; el entrenamiento se realizó sobre datos en inglés de ALFWorld.
- Restricciones de licencia: Llama 3.2 Community License, con las obligaciones habituales (atribución "Built with Llama", política de uso aceptable y umbral de 700 millones de usuarios mensuales para licencia comercial adicional). Verificar el cumplimiento antes de cualquier uso comercial.
- Repositorio sin pesos cuantizados ni pipeline declarado: no hay GGUF, AWQ ni GPTQ publicados, y el campo `pipeline` figura como no disponible.
- Trazabilidad: el estado del optimizador no se publica; solo se conservan los pesos y la configuración en `resume/`. Las métricas de la etapa 1 no se reportan.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
