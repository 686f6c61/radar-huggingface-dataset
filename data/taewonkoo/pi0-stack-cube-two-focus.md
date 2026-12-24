# taewonkoo/PI0-Stack-Cube-Two-Focus

## Resumen

PI0-Stack-Cube-Two-Focus es un repositorio archivado de tres checkpoints del modelo de robotica π0 (pi0), desarrollado originalmente por Physical Intelligence y adaptado al ecosistema LeRobot de Hugging Face. El modelo base, `lerobot/pi0_base`, es una politica de vision-lenguaje-accion (VLA) orientada a manipulacion robotica mediante aprendizaje por imitacion. Este archivo, publicado por el usuario taewonkoo, preserva tres ajustes finos realizados por ImKyungjin sobre el modelo base, cada uno correspondiente a una condicion de ruido distinta (60 %, 70 % y 80 %) en un conjunto de datos denominado Two Focus para la tarea de apilamiento de cubos (stack cube).

Cada checkpoint fue entrenado durante 30.000 pasos sobre un dataset de 40 episodios, con una pezana de prediccion de 50 acciones por chunk. Los porcentajes de ruido identifican condiciones de entrenamiento y no tasas de exito. El repositorio ocupa 21 GB en formato safetensors y se distribuye bajo una licencia combinada Gemma + Apache 2.0 derivada del modelo base.

Su relevancia es de tipo documental y de reproducibilidad: fija revisiones concretas, checksums y manifiestos de los datasets empleados, lo que permite auditar resultados de investigacion en manipulacion robotica con VLA. No incluye datos publicados de rendimiento en entornos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) pi0, transformador multimodal con experto de acciones; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el entrenamiento usa bfloat16 |
| Idiomas soportados | no disponibles |
| Licencia | other (gemma-and-apache-2.0) |
| Formato de pesos | safetensors (repositorio de 21 GB) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi0_base`, una politica VLA de Physical Intelligence integrada en LeRobot que combina observaciones visuales y de estado con prediccion de acciones roboticas. No se dispone de detalles internos de capas, atencion o parametros del checkpoint base en la informacion proporcionada.

Los tres ajustes finos se realizaron con configuraciones identicas salvo la condicion de ruido del dataset: tamano de lote 8, semilla 1000, bfloat16, optimizador AdamW, tasa de aprendizaje maxima de 2.5e-5 con 1.000 pasos de calentamiento y decaimiento coseno hasta 2.5e-6. Cada politica predice un chunk de 50 acciones. El congelado de vision, el entrenamiento solo de experto y PEFT estan desactivados. Los datos de entrenamiento corresponden a tres datasets de 40 episodios con niveles de ruido del 60 %, 70 % y 80 %, respectivamente. No se informa del numero de tokens ni de una fase de RLHF o DPO.

## Capacidades

- Manipulacion robotica mediante imitacion: apilamiento de cubos en un entorno de dos enfoques visuales ("Two Focus").
- Generacion de trayectorias de accion por chunks de 50 pasos, adecuada para control de robots manipuladores.
- Entrada multimodal visual y de estado (segun la definicion de politica VLA de LeRobot).
- Inferencia integrada en el ecosistema LeRobot con preprocesador y posprocesador.
- Detalles sobre tool calling, capacidades de agente, razonamiento multi-paso o multilingue: no disponibles.

## Casos de uso

- Reproduccion de experimentos: permite volver a evaluar exactamente los tres checkpoints con revisiones fijadas y checksums, relevante para auditoria de resultados de investigacion.
- Referencia de condicion de ruido: util para comparar el efecto de entrenar con 60 %, 70 % u 80 % de ruido en un dataset de 40 episodios.
- Base para ajuste fino: los checkpoints pueden servir de punto de partida en tareas de apilamiento con nuevos datasets, siempre que se actualice el repositorio de salida antes de reentrenar.
- Integracion en pipelines LeRobot: el formato de politica es compatible con entornos LeRobot, lo que facilita pruebas en simulacion y en bancos de manipulacion.
- Estudio de chunking de acciones: el chunk de 50 acciones permite analizar la estabilidad temporal de las politicas en tareas de precision.
- Documentacion de protocolos de entrenamiento: las configuraciones (AdamW, lr, warmup, semilla) son replicables para nuevos experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se informa de parametros del modelo base ni de sus capas).
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible; el repositorio de 21 GB sugiere pesos en bfloat16, pero no se confirma el tamaño en memoria en inferencia.
- Opciones de despliegue: entrenamiento e inferencia via LeRobot; no se mencionan vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PI0-Stack-Cube-Two-Focus | lerobot/pi0_base | no disponible | no disponible | Gemma + Apache 2.0 | Hugging Face, repo 21 GB |
| lerobot/pi0_base | pi0 original | no disponible | no disponible | no disponible | Hugging Face |
| ImKyungjin pi0-stackcube-two-focus (60/70/80 %) | lerobot/pi0_base | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de modelos comparables con datos suficientes para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Uso restringido: la licencia remite a la seccion 3.2 de los Gemma Terms y a la Prohibited Use Policy, con obligacion de propagar terminos y aviso a usuarios posteriores.
- Los porcentajes (60 %, 70 %, 80 %) denotan condiciones de ruido de entrenamiento, no tasas de exito.
- Entrenamiento solo con 40 episodios por condicion; no se aportan evaluaciones en mundo real.
- El repositorio contiene multiples politicas bajo el mismo ID; es necesario seleccionar la subcarpeta `models/noise_XXpct_step_30000`.
- Antes de reentrenar, hay que configurar un nuevo repositorio de salida porque la configuracion apunta a la publicacion original.
- No incluye datos sobre sesgos, alucinacion, idiomas ni limitaciones de contexto.
- La configuracion del robot, calibracion y limites del espacio de trabajo deben verificarse antes de cualquier despliegue fisico.
- El estudio complementario de 17 condiciones citado en la model card es privado y sus puntuaciones no deben atribuirse a estos checkpoints.

## Enlaces

- Repositorio: https://huggingface.co/taewonkoo/PI0-Stack-Cube-Two-Focus
- Licencia: https://huggingface.co/taewonkoo/PI0-Stack-Cube-Two-Focus/blob/main/LICENSE
- Gemma Terms: https://huggingface.co/taewonkoo/PI0-Stack-Cube-Two-Focus/blob/main/GEMMA-TERMS.md
- Gemma Prohibited Use: https://huggingface.co/taewonkoo/PI0-Stack-Cube-Two-Focus/blob/main/GEMMA-PROHIBITED-USE.md
- Notice: https://huggingface.co/taewonkoo/PI0-Stack-Cube-Two-Focus/blob/main/Notice.txt
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Checkpoint 60 %: https://huggingface.co/ImKyungjin/pi0-stackcube-two-focus-noise-60pct-40ep/tree/6f1ecdbf0e7c99a9e8bde476e92ed0275cd3a5d9
- Checkpoint 70 %: https://huggingface.co/ImKyungjin/pi0-stackcube-two-focus-noise-70pct-40ep/tree/5d7bd543998f25d3a2d030a1a192d83c54b6f685
- Checkpoint 80 %: https://huggingface.co/ImKyungjin/pi0-stackcube-two-focus-noise-80pct-40ep/tree/cff148b0b634cf70c4554916c91bd772ddb8852a
- Dataset 60 %: https://huggingface.co/datasets/taewonkoo/stack_cube_two_focus_noise_60pct_40ep
- Dataset 70 %: https://huggingface.co/datasets/taewonkoo/stack_cube_two_focus_noise_70pct_40ep
- Dataset 80 %: https://huggingface.co/datasets/taewonkoo/stack_cube_two_focus_noise_80pct_40ep
- Manifiesto de modelos: https://huggingface.co/taewonkoo/PI0-Stack-Cube-Two-Focus/blob/main/references/original_models.csv
- Manifiesto de datasets: https://huggingface.co/taewonkoo/PI0-Stack-Cube-Two-Focus/blob/main/references/training_datasets.csv
- Archivo de investigacion complementario (privado): https://github.com/TaewonKoo/BMIL_personal_repo/tree/korea-ai-2026-suboptimal-v1/projects/realworld_vla/experiments/korea_ai_2026_suboptimal
