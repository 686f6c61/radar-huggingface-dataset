# patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.500.5660

## Resumen

`patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.500.5660` no es un modelo terminado, sino un checkpoint intermedio de entrenamiento reanudable. Corresponde al paso 500 de un calendario de 5.660 pasos de un ajuste fino supervisado (SFT) sobre `meta-llama/Llama-3.2-3B-Instruct`, realizado con LlamaFactory dentro del proyecto `imagined-experience` del mismo autor. El repositorio incluye, además de los pesos en safetensors, el estado completo del entrenador (optimizador, planificador, estados RNG y `trainer_state.json`), lo que permite reanudar el entrenamiento sin pérdida.

El modelo se enmarca en la línea de trabajo "cookingworld", orientada a experiencias tempranas e imaginadas sobre un dataset de experto de 45.278 filas (`twx_expert.jsonl`). Su relevancia es fundamentalmente metodológica y de reproducibilidad: sirve para auditar el estado de un entrenamiento en curso, comparar ramas (la rama `repro/baseline`, brazo `C_IL`) y reanudar experimentos, no para inferencia en producción.

Al tratarse de un checkpoint a mitad de entrenamiento, sus capacidades no están consolidadas ni evaluadas. Cualquier uso debe considerar que los pesos reflejan un estado parcial del ajuste y que el modelo base subyacente es Llama 3.2 3B Instruct, con arquitectura transformer densa y licencia Llama 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2), ajuste fino supervisado sobre Llama-3.2-3B-Instruct |
| Parametros totales | 3.212.749.824 (3,21 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se incluyen GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (`model.safetensors`) mas estado del entrenador (`optimizer.pt`, `scheduler.pt`, `rng_state.pth`, `trainer_state.json`, `training_args.bin`) |
| Tamano del repositorio | 21,7 GB |
| Paso de entrenamiento | 500 de 5.660 |
| Dataset de entrenamiento | `data/lf/twx/twx_expert.jsonl`, 45.278 filas, sha256 `5cd54ad0c92c9bea8ae2368e5d8aa5f39ae0667a315c1af47c41c8bc78d5ca49` |
| Commit del codigo | `e94cc6bd10d9a8f8c7520ed3ea79eb7569b5e8a6` |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Llama 3.2 3B Instruct: un transformer denso con atención por grupos (GQA) y tokenizador propio de Llama 3.2. Sobre él se aplica un ajuste fino supervisado mediante LlamaFactory, configurado en el fichero `resume/train_config.yaml` del repositorio, con un calendario total de 5.660 pasos y tamaño de lote 16 (según la convención de nombres `bs16`). El checkpoint corresponde al paso 500, es decir, aproximadamente el 8,8 % del entrenamiento planificado.

El dataset de la etapa es `twx_expert.jsonl`, con 45.278 filas y un sha256 documentado, registrado en el repositorio de datos `patrickamadeus/cookingworld-expert-sft`. No se documentan en la información disponible detalles sobre composición del corpus, número de tokens, uso de RLHF/DPO ni innovaciones técnicas adicionales. La particularidad principal es la inclusión del estado completo del entrenador (optimizador, planificador, RNG y metadatos de reanudación), lo que convierte al repositorio en un artefacto de reproducibilidad más que en un modelo desplegable. La restauración se realiza con `python -I src/run.py hf_restore <repo>` usando el mismo `NR_RUN` y posteriormente se reejecuta la etapa.

## Capacidades

- No se han evaluado capacidades específicas de este checkpoint; al ser un estado intermedio, su comportamiento puede diferir del modelo base.
- Hereda potencialmente las capacidades del modelo base Llama 3.2 3B Instruct: generación de texto, razonamiento, código y matemáticas básicas.
- Soporte de tool calling / function calling: no verificado en este checkpoint (el modelo base lo soporta, pero el ajuste parcial puede alterarlo).
- Soporte de agentes y razonamiento multi-paso: no verificado.
- Capacidades multilingües: no disponibles.
- Capacidad especial: no disponible; no se documenta modo thinking, visión ni audio.
- Capacidad de reanudación de entrenamiento: sí, incluye estado del optimizador, planificador y RNG para continuar el entrenamiento sin pérdida.

## Casos de uso

- Reproducción de experimentos: restaurar el checkpoint con `hf_restore` y continuar el entrenamiento desde el paso 500, útil para auditar la rama `repro/baseline` y el brazo `C_IL`.
- Investigación en experiencias imaginadas: servir como punto de partida para estudiar cómo evoluciona el ajuste sobre el dataset `twx_expert` a lo largo del calendario de 5.660 pasos.
- Comparación de ramas de entrenamiento: al conservar el estado completo, permite bifurcar el entrenamiento y comparar configuraciones de LlamaFactory de forma controlada.
- Auditoría de reproducibilidad: el repositorio incluye sha256 del dataset, commit de código y versiones de paquetes, lo que facilita verificar la integridad del experimento.
- Docencia y formación: ejemplo práctico de checkpoint reanudable con estado de optimizador y planificador para explicar pipelines de SFT.
- Desarrollo de infraestructura de entrenamiento: útil para probar herramientas de reanudación, gestión de checkpoints y orquestación de jobs de larga duración.
- No recomendado para inferencia en producción: al no ser un modelo finalizado, no debería usarse en aplicaciones de cara al usuario sin una evaluación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,4 GB solo para pesos (3,21 mil millones de parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,2-4 GB; en 4 bits, alrededor de 2-2,5 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas para entrenamiento reanudado: A100 40/80 GB o H100, dado que el repositorio incluye estado del optimizador (Adam) que multiplica el uso de memoria.
- GPU de consumo: cabe en RTX 4090 (24 GB) para inferencia en FP16 y para reanudar entrenamiento con precisión mixta y lote pequeño; en GPUs de 8-12 GB requeriría cuantización o técnicas de ahorro de memoria.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para inferencia (previa conversión a GGUF), y LlamaFactory con el script `src/run.py` para reanudar el entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`cookingworld_Llama-3.2-3B_IL_bs16_IL.500.5660`) | 3,21 mil millones | no disponible | llama3.2 | Checkpoint intermedio (paso 500/5.660) | Hugging Face, 19 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,21 mil millones | 128k tokens (según model card oficial) | llama3.2 | Modelo finalizado | Hugging Face |
| `meta-llama/Llama-3.2-1B-Instruct` | 1,24 mil millones | 128k tokens (según model card oficial) | llama3.2 | Modelo finalizado | Hugging Face |
| `Qwen/Qwen2.5-3B-Instruct` | 3,09 mil millones | 32k tokens (según model card oficial) | Apache 2.0 | Modelo finalizado | Hugging Face |

La comparación directa con alternativas finalizadas no es equitativa: este repositorio es un artefacto de entrenamiento, no un modelo listo para uso. Frente al modelo base, la diferencia principal es el estado parcial de ajuste y la inclusión del estado del entrenador.

## Limitaciones y advertencias

- No es un modelo finalizado: los pesos corresponden al paso 500 de 5.660, por lo que su calidad y coherencia no están garantizadas.
- Riesgo elevado de alucinación y de comportamiento inestable al no haber completado el ajuste.
- No se han publicado evaluaciones de sesgos, seguridad ni rendimiento para este checkpoint.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe consistente.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia Llama 3.2 de Meta, que impone restricciones y obligaciones de atribución.
- El repositorio incluye estado del optimizador y del planificador, lo que incrementa el tamaño (21,7 GB) y requiere gestionar la reanudación con la misma configuración (`NR_RUN`) para evitar inconsistencias.
- No se proporcionan cuantizaciones ni formatos GGUF; su uso en herramientas ligeras requeriría conversión previa.
- No apto para producción sin una evaluación exhaustiva y, preferiblemente, sin completar el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.500.5660
- Dataset de la etapa: https://huggingface.co/datasets/patrickamadeus/cookingworld-expert-sft
- Repositorio de código: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
