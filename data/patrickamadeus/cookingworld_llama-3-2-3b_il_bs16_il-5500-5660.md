# patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.5500.5660

## Resumen

`cookingworld_Llama-3.2-3B_IL_bs16_IL.5500.5660` es un checkpoint intermedio de entrenamiento, no un modelo final. Lo publica el usuario patrickamadeus como parte de su proyecto `imagined-experience`, un repositorio de investigación sobre aprendizaje por experiencia imaginada aplicado al dominio de la cocina (CookingWorld). Se trata del paso 5.500 de un schedule de 5.660 pasos de un fine-tuning supervisado (SFT) sobre `meta-llama/Llama-3.2-3B-Instruct`.

El artefacto incluye tanto los pesos en safetensors como el estado completo del entrenador (optimizador, scheduler, estados de RNG y `trainer_state.json`), lo que permite reanudar el entrenamiento exactamente donde se dejó. El autor lo etiqueta explícitamente como "resumable training checkpoint" y advierte que "no es un modelo terminado".

Su relevancia es por tanto de carácter metodológico y de reproducibilidad: sirve para auditar o continuar un experimento de investigación, no para despliegue en producción. El modelo base subyacente es Llama-3.2-3B-Instruct, un transformer denso de 3.212.749.824 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (repo solo contiene safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (mas optimizer.pt, scheduler.pt, rng_state.pth y trainer_state.json para reanudacion) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama-3.2-3B-Instruct, un transformer decoder-only denso con 3.212.749.824 parametros. Sobre esa base se ha aplicado un fine-tuning supervisado (SFT) con LlamaFactory, segun la configuracion `resume/train_config.yaml`. El checkpoint corresponde al paso 5.500 de un schedule de 5.660 pasos, con batch size 16 (segun el sufijo `bs16` del nombre) y la variante de run `C_IL` (imagined experience) de la rama `repro/baseline`.

El dataset de entrenamiento es `data/lf/twx/twx_expert.jsonl`, con 45.278 filas y sha256 `5cd54ad0c92c9bea8ae2368e5d8aa5f39ae0667a315c1af47c41c8bc78d5ca49`, alojado en el repositorio `patrickamadeus/cookingworld-expert-sft`. El codigo asociado esta en el commit `e94cc6bd10d9a8f8c7520ed3ea79eb7569b5e8a6` de `github.com/patrickamadeus/imagined-experience`. No se documentan en la informacion disponible detalles sobre volumen de tokens, composicion del dataset ni uso de RLHF o DPO. La innovacion principal no es arquitectonica sino de infraestructura: el checkpoint es reanudable sin perdida de estado, incluyendo RNG y scheduler.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Llama-3.2-3B-Instruct, potencialmente especializados en el dominio CookingWorld (tareas culinarias) tras el SFT.
- Capacidad de reanudar entrenamiento de forma exacta: el repo contiene `optimizer.pt`, `scheduler.pt`, `rng_state.pth`, `trainer_state.json` y `training_args.bin`.
- Reproducibilidad del experimento: incluye `resume/train_config.yaml`, `resume/dataset_info.json` y `resume/meta.json` con sha256, filas, commit de git y versiones de paquetes.
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el modelo base lo soporta, pero el SFT puede haber alterado el comportamiento.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Reanudacion de experimentos de investigacion: cargar el checkpoint con `python -I src/run.py hf_restore <repo>` usando el mismo `NR_RUN` y continuar los 160 pasos restantes del schedule sin perdida de estado. Es el caso de uso principal y el unico garantizado por el autor.
- Auditoria de reproducibilidad: verificar que el dataset, la configuracion de LlamaFactory y las versiones de paquetes coinciden con las registradas en `resume/meta.json` antes de replicar resultados.
- Analisis de la evolucion del entrenamiento: comparar este paso 5.500 con checkpoints anteriores del mismo run para estudiar la curva de aprendizaje en tareas CookingWorld.
- Estudio de aprendizaje por experiencia imaginada: usar el checkpoint como punto de partida para ablaciones sobre la variante `C_IL` frente a la rama baseline.
- Generacion de datos sinteticos en el dominio culinario: si el SFT ha especializado el modelo, podria emplearse para producir trayectorias o dialogos de cocina, siempre tras validacion cualitativa.
- Docencia y formacion en ingenieria de ML: sirve como ejemplo didactico de checkpoint reanudable con estado completo del entrenador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 21,7 GB porque incluye estados del optimizador; los pesos en safetensors de un modelo de 3,2B en bf16 ocupan aproximadamente 6,4 GB. La inferencia en bf16 requeriria del orden de 7-8 GB de VRAM, y en cuantizacion de 4 bits unos 2-3 GB (estimaciones a partir del tamano, no publicadas por el autor).
- GPU recomendadas para inferencia: RTX 4090, A100, H100 o cualquier GPU con al menos 8 GB de VRAM en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 4-6 GB si se cuantiza.
- Para reanudar el entrenamiento se necesita ademas el estado del optimizador, lo que eleva el requisito de memoria muy por encima de la inferencia (varios multiplicadores del tamano de los pesos).
- Opciones de despliegue: llama.cpp, Ollama, vLLM o TGI tras convertir los pesos a GGUF o al formato esperado; el autor no documenta ninguna.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| cookingworld_Llama-3.2-3B_IL_bs16_IL.5500.5660 | 3.212.749.824 | no disponible | llama3.2 | Checkpoint intermedio de investigacion |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128k (segun model card oficial) | llama3.2 | Modelo final listo para uso |
| Qwen2.5-3B-Instruct | ~3.090 millones | 32k (128k con RoPE scaling) | Apache 2.0 | Modelo final listo para uso |

La comparacion relevante es con el propio modelo base: este checkpoint no esta pensado para sustituirlo en produccion, sino para continuar un experimento de investigacion. Frente a alternativas finales como Qwen2.5-3B-Instruct, carece de garantias de calidad y de una model card con evaluaciones.

## Limitaciones y advertencias

- No es un modelo terminado: el autor lo declara explicitamente como checkpoint intermedio del paso 5.500 de 5.660.
- No se han publicado evaluaciones de calidad, benchmarks ni analisis de sesgos.
- El SFT sobre un dataset de dominio especifico (CookingWorld) puede degradar capacidades generales del modelo base, incluyendo tool calling e instrucciones generales.
- Riesgo de alucinacion no evaluado; al ser un checkpoint de investigacion, no hay garantias de calibracion.
- Idiomas soportados no documentados; se desconoce si el SFT ha reducido el multilingüismo del modelo base.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos de Meta antes de cualquier uso fuera de investigacion.
- El repositorio incluye estados del entrenador (optimizador, RNG) que no deben cargarse en pipelines de inferencia estandar; hacerlo puede provocar errores o consumo innecesario de memoria.
- Fecha de creacion del repo (2026-11-30) posterior a la fecha actual: conviene verificar la integridad y procedencia del artefacto antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.5500.5660
- Dataset: https://huggingface.co/datasets/patrickamadeus/cookingworld-expert-sft
- Codigo: https://github.com/patrickamadeus/imagined-experience (commit `e94cc6bd10d9a8f8c7520ed3ea79eb7569b5e8a6`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Convenciones de nombrado y campos: `HF_UPLOAD.md` en el repositorio de GitHub
