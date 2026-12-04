# patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.4000.5660

## Resumen

`cookingworld_Llama-3.2-3B_IL_bs16_IL.4000.5660` es un checkpoint intermedio de entrenamiento, no un modelo finalizado, publicado por el usuario patrickamadeus sobre la base de `meta-llama/Llama-3.2-3B-Instruct`. Corresponde al paso 4.000 de un programa de 5.660 pasos de ajuste supervisado (SFT) realizado con LlamaFactory dentro del proyecto de investigación `imagined-experience`, en la rama `repro/baseline` y el brazo experimental `C_IL` (run `NR_RUN=twx`). El repositorio incluye tanto los pesos en el paso indicado como el estado completo del entrenador (optimizador, planificador, estados RNG, `trainer_state.json`), lo que permite reanudar el entrenamiento sin pérdida de progreso.

El modelo hereda la arquitectura y el tokenizador de Llama 3.2 3B Instruct, con 3.212.749.824 parámetros reales según los safetensors publicados, y se ha ajustado sobre el dataset `cookingworld-expert-sft` (45.278 filas, sha256 `5cd54ad0c92c...`). Su relevancia es fundamentalmente metodológica: sirve para reproducir experimentos de "experiencia imaginada" (imagined experience) en entornos tipo CookingWorld y para auditar el estado exacto de un entrenamiento en curso.

No debe tratarse como un modelo listo para producción: es un artefacto de investigación con licencia Llama 3.2, sin model card orientada a uso final, sin benchmarks publicados y con una huella en disco de 21,7 GB (pesos más estado del entrenador). Cualquier evaluación de capacidades debe hacerse sobre el checkpoint restaurado y completado, no sobre este paso intermedio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), heredada de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, dato no verificado en este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en el repo) |
| Idiomas soportados | no disponible (heredados del modelo base, sin declaracion explicita) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (`model.safetensors`), mas estado del entrenador en `optimizer.pt`, `scheduler.pt`, `rng_state.pth` |
| Paso de entrenamiento | 4.000 de 5.660 |
| Dataset de ajuste | `cookingworld-expert-sft`, 45.278 filas, sha256 `5cd54ad0c92c9bea8ae2368e5d8aa5f39ae0667a315c1af47c41c8bc78d5ca49` |
| Configuracion de entrenamiento | LlamaFactory, batch size 16, brazo `C_IL`, run `NR_RUN=twx` |
| Commit de codigo | `e94cc6bd10d9a8f8c7520ed3ea79eb7569b5e8a6` (repo `imagined-experience`) |
| Tamano del repo | 21,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con 3.212.749.824 parametros, tokenizador BPE de Llama 3 y atención por grupos (GQA) en el modelo base. Este checkpoint no introduce cambios arquitectonicos propios; su interes esta en el proceso de ajuste. El entrenamiento se ha realizado mediante SFT con LlamaFactory sobre el dataset `cookingworld-expert-sft` (45.278 ejemplos), en la rama `repro/baseline` del repositorio `imagined-experience`, con batch size 16 y el brazo experimental `C_IL`. El paso 4.000 de 5.660 corresponde aproximadamente al 70,7 % del programa de entrenamiento.

La innovacion metodologica del proyecto es el uso de "experiencia imaginada" (imagined experience) como señal de entrenamiento en entornos tipo CookingWorld, un dominio de planificacion y razonamiento multi-paso. El repositorio conserva el estado completo del entrenador (optimizador, planificador, estados RNG, `trainer_state.json`, `training_args.bin`) y los metadatos de reanudacion (`resume/train_config.yaml`, `resume/dataset_info.json`, `resume/meta.json`), lo que permite continuar el entrenamiento de forma determinista con `python -I src/run.py hf_restore <repo>` usando el mismo `NR_RUN`. No se documentan en la informacion disponible detalles sobre volumen total de tokens vistos, composicion exacta del dataset ni si hubo etapas de RLHF o DPO posteriores.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Llama 3.2 3B Instruct, aunque el ajuste en curso puede haber alterado el equilibrio original.
- Razonamiento multi-paso orientado a tareas de planificacion en el dominio CookingWorld (el objetivo declarado del proyecto).
- Capacidad potencial de seguir instrucciones y mantener conversaciones multi-turno, sujeta a validacion tras completar el entrenamiento.
- Soporte de tool calling y function calling: no documentado en este checkpoint; el modelo base lo soporta, pero no se ha verificado aqui.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este paso intermedio.
- Capacidades multilingues: no documentadas; dependen del modelo base.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Reproduccion de experimentos de investigacion: restaurar el checkpoint con `hf_restore` y continuar el entrenamiento hasta el paso 5.660 para replicar el baseline del proyecto `imagined-experience`. Es el uso principal y para el que fue disenado.
- Auditoria de estados intermedios de entrenamiento: comparar los pesos del paso 4.000 con los de pasos anteriores o posteriores para estudiar la evolucion de la funcion de perdida y el comportamiento del modelo durante el SFT.
- Estudio de "experiencia imaginada": analizar como el ajuste sobre el dataset `cookingworld-expert-sft` modifica las trayectorias de planificacion del modelo base en tareas de CookingWorld.
- Desarrollo de pipelines de reanudacion determinista: usar los ficheros `optimizer.pt`, `scheduler.pt` y `rng_state.pth` como referencia para validar herramientas de checkpointing y reanudacion en LlamaFactory.
- Base para ablaciones controladas: partir de este paso y aplicar variaciones (distintos brazos experimentales, subconjuntos del dataset) para medir el efecto de cada decision de entrenamiento.
- Docencia y formacion tecnica: ilustrar el ciclo de vida completo de un SFT, desde la configuracion de LlamaFactory hasta la publicacion de checkpoints reanudables en Hugging Face.
- Evaluacion comparativa de checkpoints: generar respuestas con este paso y con el modelo base para cuantificar la deriva de comportamiento introducida por el ajuste en curso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de tareas especificas de CookingWorld, y al tratarse de un checkpoint intermedio (paso 4.000 de 5.660) cualquier metrica seria provisional.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantizacion 8 bits: alrededor de 3,5-4 GB; en 4 bits: alrededor de 2-2,5 GB (estimaciones teoricas, no verificadas con este checkpoint).
- GPU recomendadas para inferencia: NVIDIA RTX 4090, A100 40 GB, H100, L40S; cualquier GPU con al menos 8-10 GB de VRAM en precision completa.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 en BF16 o cuantizado.
- Para reanudar el entrenamiento se necesita ademas el estado del optimizador (`optimizer.pt`), lo que eleva los requisitos de memoria y disco muy por encima de la inferencia; el repo completo ocupa 21,7 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers estandar, siempre que se conviertan los pesos a los formatos correspondientes (el repo solo publica safetensors).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| Este checkpoint (`cookingworld_Llama-3.2-3B_IL_bs16_IL.4000.5660`) | 3.212.749.824 | no disponible | llama3.2 | Checkpoint intermedio (paso 4.000/5.660) | Incluye estado del entrenador; no es modelo final |
| `meta-llama/Llama-3.2-3B-Instruct` | 3.210.000.000 aprox. | 128k tokens (segun model card oficial) | llama3.2 | Modelo finalizado | Base de este checkpoint; sin ajuste en CookingWorld |
| `meta-llama/Llama-3.2-1B-Instruct` | 1.240.000.000 aprox. | 128k tokens (segun model card oficial) | llama3.2 | Modelo finalizado | Alternativa mas ligera de la misma familia |
| `Qwen/Qwen2.5-3B-Instruct` | 3.090.000.000 aprox. | 32k tokens (segun model card oficial) | Apache 2.0 | Modelo finalizado | Alternativa de tamano similar con licencia permisiva |

La comparacion con modelos finalizados no es del todo justa: este artefacto es un estado intermedio de entrenamiento y su rendimiento no puede medirse de forma aislada sin completar el programa de 5.660 pasos.

## Limitaciones y advertencias

- No es un modelo finalizado: corresponde al paso 4.000 de 5.660, por lo que su calidad esta por debajo del objetivo del proyecto y no debe evaluarse como producto terminado.
- Sesgos conocidos: no documentados; hereda los del modelo base Llama 3.2 3B Instruct, sin que el autor haya publicado analisis de sesgo.
- Riesgo de alucinacion: no cuantificado; el ajuste en curso sobre un dataset de dominio especifico puede aumentar la confianza en dominios poco representados.
- Limitaciones de contexto e idioma: no documentadas en este checkpoint; el modelo base soporta 128k tokens y multilingue, pero no se ha verificado su conservacion tras el SFT.
- Restricciones de licencia: licencia Llama 3.2, con las obligaciones de atribucion, restricciones de uso (incluida la politica de uso aceptable de Meta) y requisitos de nombrado de la marca "Built with Llama".
- Estado del entrenador en el repo: los ficheros `optimizer.pt`, `scheduler.pt` y `rng_state.pth` anaden peso y no son necesarios para inferencia; deben excluirse si solo se quieren los pesos.
- Reproducibilidad: la reanudacion exige el mismo `NR_RUN` (`twx`) y las versiones de paquetes registradas en `resume/meta.json`; cambios de entorno pueden romper la continuidad del entrenamiento.
- Uso en produccion desaconsejado: sin benchmarks, sin model card de uso final y con pipeline no definido, no es adecuado para despliegues reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.4000.5660
- Dataset de ajuste: https://huggingface.co/datasets/patrickamadeus/cookingworld-expert-sft
- Repositorio de codigo del proyecto: https://github.com/patrickamadeus/imagined-experience (commit `e94cc6bd10d9a8f8c7520ed3ea79eb7569b5e8a6`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Documentacion de LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
