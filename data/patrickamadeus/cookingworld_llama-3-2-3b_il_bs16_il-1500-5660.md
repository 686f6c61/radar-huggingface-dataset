# patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.1500.5660

## Resumen

`cookingworld_Llama-3.2-3B_IL_bs16_IL.1500.5660` es un checkpoint intermedio de entrenamiento, no un modelo finalizado. Lo publica el usuario patrickamadeus como parte del proyecto de investigacion `imagined-experience`, un trabajo sobre "experiencia temprana" e "imaginada" aplicada a modelos de lenguaje. El checkpoint corresponde al paso 1.500 de un plan de 5.660 pasos, dentro de la rama `repro/baseline` y el brazo `C_IL` de la ejecucion `NR_RUN=twx`.

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se ha afinado con un dataset SFT propio de 45.278 filas (`twx_expert.jsonl`, del repositorio `patrickamadeus/cookingworld-expert-sft`). El resultado conserva la arquitectura original de Llama 3.2 3B, con 3.212.749.824 parametros, pero su proposito principal es servir como punto de reanudacion reproducible: el repositorio incluye pesos, estado del optimizador, del scheduler, estados RNG y `trainer_state.json`.

Por tanto, su relevancia es metodologica mas que de uso directo en produccion. No es un modelo listo para inferencia: es material de investigacion para reproducir y continuar un entrenamiento concreto. Cualquier evaluacion de capacidades debe entenderse como provisional, correspondiente a un 26,5 % del plan de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (mas estado del entrenador en `optimizer.pt`, `scheduler.pt`, `rng_state.pth`, `trainer_state.json`, `training_args.bin`) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base: un transformer decoder-only de Llama 3.2 con 3B parametros, sin modificaciones estructurales documentadas. No se trata de un modelo MoE ni hibrido; no hay innovaciones de atencion ni decodificacion especulativa descritas en la model card.

El entrenamiento es un SFT (supervised fine-tuning) gestionado con LlamaFactory, segun el archivo `resume/train_config.yaml`. El dataset tiene 45.278 filas con sha256 `5cd54ad0c92c9bea8ae2368e5d8aa5f39ae0667a315c1af47c41c8bc78d5ca49`. No se documentan el numero total de tokens vistos, la composicion detallada del dataset ni si hubo fases de RLHF o DPO. La model card indica explicitamente que es un checkpoint reanudable del paso 1.500 de 5.660, con estado completo del entrenador para continuar sin perdida. El codigo asociado esta en el commit `e94cc6bd10d9a8f8c7520ed3ea79eb7569b5e8a6` del repositorio `patrickamadeus/imagined-experience`.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados del modelo base Llama 3.2 3B Instruct, aunque en un estado de entrenamiento parcial.
- Capacidad de seguir instrucciones (modelo base ya afinado para ello), modulada por el SFT adicional del proyecto.
- Soporte de tool calling y function calling: no documentado en la model card; debe asumirse el del modelo base, sin garantia en este checkpoint.
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingues: no documentadas en la model card; dependen del modelo base.
- Modo "thinking" o etiquetas think: no documentado.
- Vision o audio: no soportado (el modelo base es solo texto).
- Reanudacion reproducible de entrenamiento: capacidad operativa destacada del artefacto, con estado del optimizador, scheduler y RNG incluidos.

## Casos de uso

- Reproduccion de experimentos: cargar el checkpoint con `python -I src/run.py hf_restore <repo>` usando el mismo `NR_RUN` y reanudar el entrenamiento desde el paso 1.500, lo que permite validar resultados de la rama `repro/baseline`.
- Investigacion sobre "imagined experience": usar este checkpoint como referencia intermedia para comparar curvas de aprendizaje frente a otros brazos del proyecto (por ejemplo, el brazo `C_IL` frente a alternativas).
- Analisis de dinamica de entrenamiento: inspeccionar `trainer_state.json` y los estados del optimizador para estudiar la evolucion de la perdida y de los hiperparametros en la primera cuarta parte del plan.
- Punto de partida para ablaciones: continuar el entrenamiento con variaciones del dataset o de hiperparametros y contrastar con este baseline reproducible.
- Docencia y formacion: ejemplo practico de publicacion de checkpoints reanudables con trazabilidad de dataset (sha256, filas, commit de codigo y versiones de paquetes).
- Evaluacion cualitativa temprana: generar respuestas con el modelo para detectar comportamientos emergentes a mitad de entrenamiento, siempre con la cautela de que no es un modelo final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,5-7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 8-10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: en torno a 3,5-4 GB de pesos; en 4 bits, en torno a 2-2,5 GB. No obstante, no se publican cuantizaciones oficiales de este checkpoint.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y reanudacion (el repositorio incluye estado del optimizador, que incrementa notablemente la memoria necesaria); RTX 4090, RTX 3090 o RTX A6000 para inferencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas con 4-6 GB si se cuantiza, siempre que se generen los pesos cuantizados a partir de los safetensors.
- Opciones de despliegue: llama.cpp, Ollama o vLLM para inferencia tras convertir los pesos; para reanudar el entrenamiento, el flujo propio del proyecto (`src/run.py hf_restore`) con LlamaFactory.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cookingworld_Llama-3.2-3B_IL_bs16_IL.1500.5660 | 3.212.749.824 | no disponible | Checkpoint intermedio (paso 1.500 de 5.660) | llama3.2 | Hugging Face, 18 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | no disponible en la informacion proporcionada | Modelo finalizado | llama3.2 | Hugging Face, amplia adopcion |
| Modelos SFT de 3B de la comunidad | variable | variable | Variable | variable | Variable |

La comparacion directa con alternativas resulta limitada porque este artefacto no es un modelo final. Frente al modelo base, la diferencia principal es el SFT parcial sobre el dataset `cookingworld-expert-sft`; no hay datos de rendimiento que permitan afirmar mejoras o degradaciones.

## Limitaciones y advertencias

- No es un modelo terminado: corresponde al 26,5 % del plan de entrenamiento (paso 1.500 de 5.660), por lo que su calidad puede ser inferior a la del modelo base en tareas generales.
- Sesgos conocidos: no documentados; hereda los del modelo base Llama 3.2, no evaluados en este checkpoint.
- Riesgo de alucinacion: no evaluado; presumiblemente similar o superior al del modelo base al estar a medio entrenar.
- Limitaciones de contexto e idioma: no documentadas; dependen del modelo base y no se han validado en este estado.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso (incluida la politica de uso aceptable de Meta) y requisitos de atribucion; debe revisarse antes de cualquier uso comercial.
- Caveat de produccion: no debe desplegarse en produccion sin una evaluacion exhaustiva y, preferiblemente, sin completar el entrenamiento o usar el modelo base finalizado.
- El repositorio incluye estado del entrenador (optimizador, scheduler, RNG), lo que aumenta el tamano (21,7 GB) y no es util para inferencia.
- Trazabilidad: el dataset y el codigo estan referenciados con sha256 y commit, pero no se detalla la composicion del dataset ni los hiperparametros mas alla del archivo de configuracion incluido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.1500.5660
- Dataset: https://huggingface.co/datasets/patrickamadeus/cookingworld-expert-sft
- Codigo del proyecto: https://github.com/patrickamadeus/imagined-experience
- Convencion de nombres y campos: `HF_UPLOAD.md` en el repositorio anterior
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
