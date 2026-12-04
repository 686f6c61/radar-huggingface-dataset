# patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.5000.5660

## Resumen

`cookingworld_Llama-3.2-3B_IL_bs16_IL.5000.5660` es un checkpoint intermedio de entrenamiento, no un modelo terminado. Lo publica el usuario patrickamadeus como parte del proyecto de investigación `imagined-experience`, y contiene los pesos de un ajuste fino supervisado (SFT) sobre `meta-llama/Llama-3.2-3B-Instruct` en el paso 5.000 de un total de 5.660. El nombre codifica la configuración: run `twx`, brazo `C_IL`, rama `repro/baseline`, batch size 16 y estado `IL`.

El interés técnico del artefacto es su naturaleza reanudable: además de los pesos en safetensors, el repositorio incluye el estado completo del entrenador (optimizador, planificador, estados de RNG, `trainer_state.json`, `training_args.bin`) y la configuración exacta de LlamaFactory, de modo que el entrenamiento puede retomarse sin pérdida. El dataset empleado es `twx_expert.jsonl`, con 45.278 filas y hash sha256 documentado, alojado en `patrickamadeus/cookingworld-expert-sft`.

Al no ser un modelo final, no debe evaluarse como un asistente listo para producción: su función es la reproducibilidad de experimentos de ajuste fino sobre la familia Llama 3.2. La relevancia para desarrolladores e investigadores está en el patrón de publicación (pesos más estado del entrenador más metadatos de dataset y código) y en servir de punto de partida para continuar o auditar el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), heredada de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.212.749.824 (dato real del safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la del modelo base Llama 3.2 3B es 128.000 tokens, segun la documentacion de Meta) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (`model.safetensors`) mas estado del entrenador en `.pt`, `.pth` y `.bin` |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 5.000 de 5.660 |
| Dataset | `data/lf/twx/twx_expert.jsonl`, 45.278 filas, sha256 `5cd54ad0c92c9bea8ae2368e5d8aa5f39ae0667a315c1af47c41c8bc78d5ca49` |
| Tamano del repositorio | 21,7 GB |
| Descargas / likes | 26 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm, activaciones SwiGLU y codificación posicional RoPE. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con LlamaFactory, en un run identificado como `twx` y el brazo `C_IL` de la rama `repro/baseline` del repositorio `github.com/patrickamadeus/imagined-experience`. El dataset de entrenamiento tiene 45.278 filas y su integridad está verificada mediante hash sha256 y commit de código (`e94cc6bd10d9a8f8c7520ed3ea79eb7569b5e8a6`).

El checkpoint corresponde al paso 5.000 de un plan de 5.660, con batch size 16. La innovación metodológica no está en la arquitectura sino en el empaquetado: junto a los pesos se publican `optimizer.pt`, `scheduler.pt`, `rng_state.pth`, `trainer_state.json` y `training_args.bin`, además de `resume/train_config.yaml`, `resume/dataset_info.json` y `resume/meta.json` con versiones de paquetes y commit del dataset. La restauración se realiza con `python -I src/run.py hf_restore <repo>` usando el mismo `NR_RUN`, tras lo cual se puede reanudar la etapa. No se documentan detalles sobre composición del dataset, número de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct, en el estado parcial del paso 5.000.
- Ajuste fino sobre un dataset de dominio específico (`twx_expert`), cuyo contenido temático no se detalla en la información disponible.
- Reanudación exacta del entrenamiento: pesos, optimizador, planificador, estados de RNG y argumentos del entrenador están incluidos.
- Reproducibilidad: configuración de LlamaFactory, registro de dataset, hash sha256, commit de código y versiones de paquetes.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponible (no se documenta en la información proporcionada; el modelo base Llama 3.2 3B es solo texto).
- Capacidades multilingües: no disponibles como dato verificado para este checkpoint.

## Casos de uso

- Reanudación de experimentos de investigación: cargar el checkpoint con `hf_restore`, restaurar el estado del optimizador y el planificador, y continuar los 660 pasos restantes del plan sin pérdida de progreso. Es el uso principal para el que se publicó el artefacto.
- Auditoría de reproducibilidad: verificar que un nuevo entrenamiento con el mismo dataset (sha256 documentado), la misma configuración de LlamaFactory y el mismo commit de código reproduce las métricas del paso 5.000.
- Estudio de dinámica de entrenamiento: analizar la evolución de pesos y estados del optimizador en un punto intermedio, comparándolo con checkpoints de otros pasos del mismo run.
- Ajuste fino posterior sobre el mismo dominio: partir de estos pesos y aplicar un SFT adicional o una etapa de preferencias, siempre que se respete la licencia llama3.2.
- Evaluación comparativa de brazos experimentales: el nombre codifica el brazo `C_IL` dentro de la rama `repro/baseline`, lo que permite contrastar resultados con otras variantes del proyecto `imagined-experience`.
- Docencia y formación en ingeniería de entrenamiento: el repositorio sirve como ejemplo completo de qué metadatos y estados conviene publicar junto a un checkpoint para hacerlo reanudable.
- Generación de texto experimental: solo si se asume que el modelo no ha completado su plan de entrenamiento y sus salidas pueden ser inestables; no recomendado para uso en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,5 GB solo para pesos (3.212.749.824 parámetros), más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB según longitud de contexto.
- Cuantización a 8 bits: en torno a 3,5-4 GB de pesos; a 4 bits, en torno a 2 GB. No se publican GGUF ni cuantizaciones oficiales, por lo que habría que generarlas a partir del safetensors.
- GPU recomendadas: cualquier GPU consumer con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090) para inferencia en precisión reducida; A100 o H100 para reanudar el entrenamiento con el estado del optimizador completo.
- Entrenamiento: el repositorio ocupa 21,7 GB porque incluye pesos, optimizador y planificador; reanudar el SFT requiere VRAM muy superior a la inferencia (no cuantificada en la información disponible).
- Despliegue: vLLM, TGI o llama.cpp/Ollama tras convertir los pesos a GGUF; el formato publicado es safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Naturaleza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`cookingworld_Llama-3.2-3B_IL_bs16_IL.5000.5660`) | 3.212.749.824 | no disponible | Checkpoint intermedio de SFT (paso 5.000/5.660) | llama3.2 | Hugging Face, 26 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 tokens (según Meta) | Modelo final instruido | llama3.2 | Hugging Face, ampliamente distribuido |
| meta-llama/Llama-3.2-1B-Instruct | ~1.240 millones | 128.000 tokens (según Meta) | Modelo final instruido | llama3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | ~3.090 millones | 32.768 tokens (según Qwen) | Modelo final instruido | Apache 2.0 | Hugging Face |

La comparación relevante es con el modelo base: este checkpoint no aporta mejoras verificadas sobre Llama 3.2 3B Instruct y no debe tratarse como una alternativa final. Frente a Qwen2.5-3B-Instruct, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0) y el estado incompleto del entrenamiento.

## Limitaciones y advertencias

- No es un modelo terminado: corresponde al paso 5.000 de 5.660 y el autor lo declara explícitamente como checkpoint reanudable.
- No se han publicado evaluaciones de calidad, benchmarks ni pruebas de alineación para este estado intermedio.
- Riesgo elevado de alucinación y de respuestas incoherentes por el entrenamiento incompleto; no apto para producción sin una evaluación previa exhaustiva.
- Sesgos: no documentados; hereda los del modelo base Llama 3.2 3B Instruct, no auditados en esta ficha.
- Idiomas soportados: no disponibles; el dataset de ajuste (`twx_expert`) no está descrito en cuanto a composición lingüística.
- Licencia llama3.2: el uso comercial está sujeto a la Llama 3.2 Community License, con obligaciones de atribución ("Built with Llama") y restricciones de la política de uso aceptable de Meta.
- El repositorio incluye estado del entrenador (optimizador, planificador, RNG); su manipulación incorrecta puede invalidar la reproducibilidad.
- El tamaño del repositorio (21,7 GB) complica la descarga y el almacenamiento en entornos con recursos limitados.
- No se publican cuantizaciones GGUF ni versiones optimizadas para inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.5000.5660
- Dataset de entrenamiento: https://huggingface.co/datasets/patrickamadeus/cookingworld-expert-sft
- Repositorio de código del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
