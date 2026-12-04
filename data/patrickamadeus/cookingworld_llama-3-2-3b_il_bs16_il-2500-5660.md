# patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.2500.5660

## Resumen

`cookingworld_Llama-3.2-3B_IL_bs16_IL.2500.5660` es un checkpoint intermedio de entrenamiento publicado por el usuario patrickamadeus, no un modelo final listo para uso en produccion. Se trata del paso 2.500 de un schedule de 5.660 pasos de un fine-tuning supervisado (SFT) sobre `meta-llama/Llama-3.2-3B-Instruct`, dentro de un proyecto de investigacion denominado "imagined-experience" que estudia el aprendizaje a partir de experiencia temprana e imaginada en entornos tipo CookingWorld.

El repositorio incluye tanto los pesos en safetensors como el estado completo del entrenador (optimizador, scheduler, estados de RNG, `trainer_state.json` y la configuracion exacta de LlamaFactory), de modo que el entrenamiento puede reanudarse sin perdida. El propio autor advierte explicitamente de que "no es un modelo terminado", por lo que su interes es fundamentalmente de reproducibilidad e investigacion, no de despliegue.

Por su naturaleza de checkpoint, no hay model card con resultados, idiomas declarados ni benchmarks. La unica informacion tecnica solida procede de los metadatos del repo y de los ficheros de estado incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero el autor no lo declara) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (+ optimizer.pt, scheduler.pt, rng_state.pth, trainer_state.json, training_args.bin) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3,2 mil millones de parametros, y se ha sometido a un fine-tuning supervisado con LlamaFactory. El checkpoint corresponde al paso 2.500 de un total de 5.660, con tamano de batch 16 (segun la nomenclatura `bs16`), en la rama `repro/baseline` del repositorio `github.com/patrickamadeus/imagined-experience`, bajo el brazo experimental `C_IL` y el identificador de ejecucion `NR_RUN=twx`.

El dataset de entrenamiento es `data/lf/twx/twx_expert.jsonl`, con 45.278 filas y sha256 `5cd54ad0c92c9bea8ae2368e5d8aa5f39ae0667a315c1af47c41c8bc78d5ca49`, alojado en el repo de datasets `patrickamadeus/cookingworld-expert-sft`. El commit de codigo asociado es `e94cc6bd10d9a8f8c7520ed3ea79eb7569b5e8a6`. No se documentan en la informacion disponible detalles sobre composicion del dataset, uso de RLHF/DPO ni innovaciones de atencion o decodificacion; el enfasis del proyecto esta en la metodologia de "experiencia imaginada" y en la capacidad de reanudar el entrenamiento de forma exacta.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Llama 3.2 3B Instruct, aunque degradados o parcialmente ajustados por el entrenamiento en curso.
- Fine-tuning orientado a tareas del dominio CookingWorld (entorno de simulacion de cocina), segun la nomenclatura del proyecto.
- Soporte de tool calling / function calling: no disponible de forma verificada en este checkpoint; el modelo base lo soporta, pero no hay confirmacion de que se conserve tras el SFT parcial.
- Capacidades de agente y razonamiento multi-paso: no verificadas en este checkpoint.
- Capacidades multilingues: no declaradas por el autor.
- Capacidad especial: reanudacion exacta del entrenamiento (pesos + estado del optimizador y scheduler + RNG), pensada para reproducibilidad experimental.

## Casos de uso

- Reproduccion de experimentos de investigacion: cargar el checkpoint con `python -I src/run.py hf_restore <repo>` usando el mismo `NR_RUN` y continuar el entrenamiento desde el paso 2.500 sin desviaciones de loss, gracias a la conservacion de estados de RNG y optimizador.
- Estudio de dinamicas de aprendizaje: comparar el comportamiento del modelo en el paso 2.500 frente a checkpoints posteriores para analizar como evoluciona la calidad de generacion durante el SFT.
- Analisis de "experiencia imaginada": usar los pesos intermedios para inspeccionar si el modelo ya ha incorporado patrones del dataset `twx_expert.jsonl` antes de finalizar el schedule.
- Auditoria de datasets de dominio: evaluar cualitativamente las respuestas del checkpoint sobre tareas de CookingWorld para validar la calidad del dataset de 45.278 filas antes de completar el entrenamiento.
- Base para fine-tuning posterior: partir de este checkpoint (en lugar del modelo original) en experimentos que requieran un punto de partida ya expuesto al dominio, aceptando el riesgo de que el entrenamiento este incompleto.
- Docencia y divulgacion: ilustrar el formato de un checkpoint reanudable completo (pesos + estado del trainer + configuracion LlamaFactory) como ejemplo practico de buenas practicas de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,5-7 GB solo para pesos; con overhead de activaciones y cache KV, en torno a 8-10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: unos 3,5-4 GB; en 4 bits, unos 2-2,5 GB (estimaciones para el tamano de 3,2B; no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para reanudar el entrenamiento con el estado completo; RTX 4090, RTX 3090 o RTX 4080 para inferencia comoda en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion, y en 12-16 GB en precision completa.
- Opciones de despliegue: llama.cpp, Ollama y vLLM o TGI para el modelo base; para reanudar el entrenamiento es necesario el stack del proyecto (LlamaFactory + `src/run.py`) y los ficheros de estado incluidos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (paso 2.500/5.660) | 3,21B | no disponible | Intermedio, no final | llama3.2 | Hugging Face (20 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128k tokens | Final, listo para uso | llama3.2 | Hugging Face (oficial) |
| Qwen2.5-3B-Instruct | 3,09B | 32k tokens | Final, listo para uso | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128k tokens | Final, listo para uso | MIT | Hugging Face |

La comparacion relevante es con el propio modelo base: este checkpoint es un estado parcial del mismo, con el mismo tamano pero sin garantias de calidad final. Frente a alternativas como Qwen2.5-3B o Phi-3.5-mini, la diferencia clave es el estado de finalizacion y la licencia mas permisiva de estas ultimas.

## Limitaciones y advertencias

- No es un modelo terminado: el autor lo declara explicitamente; su uso en produccion no esta recomendado.
- Sesgos conocidos: no documentados; hereda los del modelo base Llama 3.2 3B Instruct.
- Riesgo de alucinacion: elevado e incierto, al tratarse de un checkpoint intermedio sin evaluacion publicada.
- Limitaciones de contexto e idioma: no declaradas; el autor no especifica idiomas ni longitud de contexto efectiva tras el SFT.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones para uso comercial (incluida la clausula de "construido con Llama" y restricciones para entidades con mas de 700 millones de usuarios mensuales); debe revisarse antes de cualquier uso comercial.
- Caveat de produccion: el repositorio incluye ficheros de estado del entrenador (`optimizer.pt`, `scheduler.pt`, `rng_state.pth`) que incrementan el tamano a 21,7 GB y no son necesarios para inferencia; conviene descargar solo los pesos si el objetivo es evaluar el modelo.
- Reproducibilidad: requiere el commit exacto `e94cc6bd...` del repositorio y la configuracion `resume/train_config.yaml`; pequenas desviaciones pueden invalidar la reanudacion sin perdida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.2500.5660
- Dataset de entrenamiento: https://huggingface.co/datasets/patrickamadeus/cookingworld-expert-sft
- Repositorio de codigo: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
