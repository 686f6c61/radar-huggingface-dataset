# robinwuzy/BAGEL-VLM-GRPO-LoRA-Sweep

## Resumen

BAGEL-VLM-GRPO-LoRA-Sweep es un repositorio de adaptadores LoRA publicados por el usuario robinwuzy sobre el modelo base ByteDance-Seed/BAGEL-7B-MoT, un modelo multimodal de 7.000 millones de parametros con arquitectura Mixture-of-Transformers (MoT). El repositorio no contiene un modelo nuevo, sino una coleccion de checkpoints resultantes de experimentos de ajuste fino con GRPO (Group Relative Policy Optimization) combinado con LoRA, orientados a mejorar el comportamiento de generacion de imagen condicionada en BAGEL mediante recompensas de similitud de parches calculadas con DINOv3 ViT-B/16.

La relevancia del repositorio es de caracter metodologico: documenta recetas reproducibles de refuerzo sobre un modelo multimodal, con hiperparametros concretos (rango LoRA 16, beta_kl de 2e-4, 312 pasos totales, acumulacion de gradiente de 48 pasos, 4 muestras de ruido por recompensa) y multiples variantes (`und` y `und_gen`) con y sin perdida de similitud (`alpha_sim_loss` 0.0 y 1.0). Los snapshots se publican en pasos intermedios (200, 250 y 312 final) para permitir analisis de trayectoria de entrenamiento.

Se trata de un repositorio experimental con 0 descargas y 0 likes en el momento de la consulta, con fecha de creacion en octubre de 2026 y actualizacion en diciembre de 2026. No incluye informacion sobre benchmarks estandar ni datos de evaluacion cuantitativa publicados en la model card disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) multimodal del modelo base BAGEL-7B-MoT; adaptadores LoRA sobre capas de atencion y MLP (`attn_mlp_und` / `attn_mlp_und_gen`) |
| Parametros totales | 7B en el modelo base; el repositorio contiene adaptadores LoRA (rango 16) y tensores de cabeza de imagen |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 9,2 GB) |

## Arquitectura y entrenamiento

El modelo base es BAGEL-7B-MoT, un modelo multimodal de ByteDance-Seed con arquitectura Mixture-of-Transformers que procesa conjuntamente entradas de texto e imagen. Sobre el se aplican adaptadores LoRA de rango 16 en las proyecciones de atencion y MLP (`attn_mlp_und` y `attn_mlp_und_gen`), entrenados con GRPO y una recompensa basada en similitud de parches extraidos con DINOv3 ViT-B/16. Segun la model card, la recompensa usa 4 muestras de ruido (`reward_num_noise=4`), una distribucion Beta(6.456, 1) para el muestreo de niveles de ruido (`t_beta=[6.456, 1.0]`) y un coeficiente de DINOv3 de 1.0 con `sim_coef=0.0`.

Los experimentos se ejecutaron en dos nodos con 16 GPU, con `beta_kl=2e-4`, `grad_accum_steps=48` y `total_steps=312`. Existen dos configuraciones: `und`, con `alpha_sim_loss=0.0` (392 tensores LoRA entrenados y 9 tensores de cabeza de imagen sin tocar, 401 en total), y `und_gen`, con `alpha_sim_loss=1.0` (784 tensores LoRA entrenados y 9 tensores de cabeza de imagen entrenados, 793 en total). Se publican snapshots en los pasos 200, 250 y 312 final, ademas de multiples directorios previos (`step4f_0453003`, `step4e_0a1d8e6`, `step4d_5927ce7`, `step4c_4deac22`, `step4_bfab210`) con recetas corregidas de Pass-2 (`pass2_bagel_forward=True`, `apply_top_p=True`, `score_stop=True`). La model card menciona evaluaciones en Geneval (`eval_results/geneval_steps50_5ff74fb/`), pero no se aportan cifras en el texto disponible.

## Capacidades

- Generacion de imagen condicionada a texto y a imagen, heredada del modelo base BAGEL-7B-MoT, con mejora del proceso de generacion mediante ajuste con GRPO.
- Procesamiento multimodal conjunto de texto e imagen mediante la arquitectura Mixture-of-Transformers del modelo base.
- Ajuste fino especifico de las capas de atencion y MLP (`attn_mlp_und` y `attn_mlp_und_gen`) para modificar el comportamiento generativo.
- Muestreo con niveles de ruido distribuidos segun Beta(6.456, 1) durante la generacion ajustada.
- Cabeza de imagen entrenada en la variante `und_gen` (9 tensores de cabeza de imagen actualizados) frente a la variante `und` (cabeza de imagen congelada).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en aprendizaje por refuerzo multimodal: el repositorio sirve como referencia reproducible de una receta GRPO con LoRA sobre BAGEL, con hiperparametros y hashes documentados, para replicar o comparar experimentos de refinamiento de generacion de imagen.
- Evaluacion de trayectorias de entrenamiento: los snapshots en los pasos 200, 250 y 312 permiten analizar la evolucion de la calidad generativa a lo largo del ajuste y detectar puntos de saturacion o degradacion.
- Ablacion de funciones de recompensa: las variantes `und` y `und_gen` con `alpha_sim_loss` 0.0 y 1.0 permiten comparar el efecto de mantener o actualizar la cabeza de imagen sobre la recompensa basada en DINOv3.
- Ajuste de generacion de imagen condicionada en dominios especificos: partiendo de los adaptadores entrenados, se pueden continuar ajustes con LoRA de rango bajo en tareas de generacion de imagen con requisitos de fidelidad estructural medidos por similitud de parches.
- Integracion en pipelines de investigacion de vision-lenguaje: los adaptadores en safetensors se cargan sobre BAGEL-7B-MoT mediante la libreria `bagel` para experimentar con prompt-to-image y edicion de imagen en entornos de investigacion.
- Punto de partida para benchmarking de refuerzo en modelos de difusion multimodales: los manifest.json y W&B links permiten reconstruir la correlacion entre hiperparametros (`beta_kl`, `t_beta`, `reward_num_noise`) y resultados cualitativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un directorio de evaluacion Geneval (`eval_results/geneval_steps50_5ff74fb/`) y enlaces a W&B, pero no se incluyen cifras comparativas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los adaptadores LoRA; el modelo base BAGEL-7B-MoT de 7B parametros requiere, segun la precision, aproximadamente entre 14 y 28 GB en FP16/BF16 (estimacion orientativa, no documentada en el repositorio).
- GPU recomendadas: no disponible; los experimentos de entrenamiento se ejecutaron en 2 nodos con 16 GPU, lo que indica requisitos de entrenamiento de multiples GPU de gama profesional.
- Encaje en GPU de consumo: no disponible para los adaptadores; el modelo base de 7B probablemente no cabe en GPU de consumo en precision completa, aunque con cuantizacion de 4 bits podria ser viable en GPU de 24 GB (no documentado).
- Opciones de despliegue: la libreria indicada es `bagel`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAGEL-VLM-GRPO-LoRA-Sweep (este repo) | 7B (base) + LoRA rango 16 | no disponible | MoT multimodal + LoRA + GRPO | Apache-2.0 | Adaptadores LoRA sobre BAGEL-7B-MoT |
| ByteDance-Seed/BAGEL-7B-MoT | 7B | no disponible | Mixture-of-Transformers multimodal | no disponible en esta ficha | Modelo base publico |
| Alternativas similares de 7B multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de benchmarks ni de modelos alternativos concretos en la informacion proporcionada. La comparativa se limita al modelo base BAGEL-7B-MoT, sobre el que se aplican los adaptadores LoRA.

## Limitaciones y advertencias

- Repositorio experimental con 0 descargas y 0 likes, sin validacion por parte de la comunidad en el momento de la consulta.
- No se publican benchmarks cuantitativos ni resultados de evaluacion estandarizados en la model card; las afirmaciones sobre mejoras se apoyan en la receta de entrenamiento y en directorios de evaluacion referenciados, pero sin cifras en el texto.
- Sesgos conocidos: no disponibles; al heredar el modelo base BAGEL-7B-MoT, los sesgos del mismo pueden persistir.
- Riesgo de alucinacion en la generacion de imagen descrito de forma cualitativa en la Receta de Pass-2 (<...>): no se documenta un analisis cuantitativo de alucinacion.
- Restricciones de licencia: Apache-2.0 para el repositorio; el modelo base BAGEL-7B-MoT tiene su propia licencia, que debe verificarse antes de cualquier uso comercial.
- Numero elevado de directorios y snapshots con recetas corregidas (`bebf870`, `3af0bde`, `06a005b` y directorios previos), lo que puede dificultar la seleccion del checkpoint adecuado en produccion.
- Los adaptadores requieren la libreria `bagel` y el modelo base BAGEL-7B-MoT; no se documentan pasos de despliegue ligeros ni formatos cuantizados.
- No se documentan idiomas soportados ni el comportamiento en idiomas distintos del entrenamiento del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/robinwuzy/BAGEL-VLM-GRPO-LoRA-Sweep
- Modelo base: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Snapshots `finetune_dinov3_tbeta_06a005b` (variante `und`): https://huggingface.co/robinwuzy/BAGEL-VLM-GRPO-LoRA-Sweep/tree/main/finetune_dinov3_tbeta_06a005b/und
- Snapshots `finetune_dinov3_tbeta_06a005b` (variante `und_gen`): https://huggingface.co/robinwuzy/BAGEL-VLM-GRPO-LoRA-Sweep/tree/main/finetune_dinov3_tbeta_06a005b/und_gen
- Snapshots `finetune_tbeta_3af0bde`: https://huggingface.co/robinwuzy/BAGEL-VLM-GRPO-LoRA-Sweep/tree/main/finetune_tbeta_3af0bde
- Snapshots `finetune_bebf870`: https://huggingface.co/robinwuzy/BAGEL-VLM-GRPO-LoRA-Sweep/tree/main/finetune_bebf870
- Receta corregida de Pass-2: https://huggingface.co/robinwuzy/BAGEL-VLM-GRPO-LoRA-Sweep/blob/main/finetune_bebf870/README.md
- Manifest de los seis modelos: https://huggingface.co/robinwuzy/BAGEL-VLM-GRPO-LoRA-Sweep/blob/main/finetune_bebf870/manifest.json
