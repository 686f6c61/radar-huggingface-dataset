# patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.3000.5660

## Resumen

`cookingworld_Llama-3.2-3B_IL_bs16_IL.3000.5660` es un checkpoint intermedio de entrenamiento, no un modelo finalizado. Lo publica el usuario patrickamadeus como parte de un proyecto de investigación sobre "experiencia imaginada" (imagined-experience) aplicada al dominio culinario (cookingworld). Se trata del paso 3.000 de un plan de 5.660 pasos, correspondiente a la ejecución `NR_RUN=twx`, brazo `C_IL`, rama `repro/baseline` del repositorio github.com/patrickamadeus/imagined-experience.

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se ha afinado mediante SFT con LlamaFactory sobre un dataset de 45.278 filas (`twx_expert.jsonl`). El repositorio incluye tanto los pesos en ese paso como el estado completo del entrenador (optimizador, scheduler, estados RNG y `trainer_state.json`), lo que permite reanudar el entrenamiento sin pérdida.

Su relevancia es fundamentalmente metodológica: sirve para reproducir y auditar un experimento de fine-tuning, no para uso directo en producción. Con 24 descargas y 0 likes, es un artefacto de investigación de nicho, sin benchmarks publicados ni model card orientada a capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, según modelo base) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B soporta 128k tokens) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precisión completa) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (más estado del entrenador en `.pt`, `.pth` y `.bin`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA) y tokenizador Llama 3. El checkpoint no modifica la arquitectura; solo contiene pesos afinados en el paso 3.000 de un schedule de 5.660 pasos, con batch size 16 (indicado en el nombre `bs16`).

El entrenamiento se realizó con LlamaFactory bajo la configuración `resume/train_config.yaml`, sobre un dataset SFT de 45.278 filas (`data/lf/twx/twx_expert.jsonl`, sha256 `5cd54ad0c92c9bea8ae2368e5d8aa5f39ae0667a315c1af47c41c8bc78d5ca49`), alojado en el repositorio de datasets `patrickamadeus/cookingworld-expert-sft`. El código corresponde al commit `e94cc6bd10d9a8f8c7520ed3ea79eb7569b5e8a6`. El repositorio incluye `optimizer.pt`, `scheduler.pt`, `rng_state.pth`, `trainer_state.json` y `training_args.bin`, lo que permite reanudar el entrenamiento exactamente desde este punto mediante `python -I src/run.py hf_restore <repo>` con el mismo `NR_RUN`. No se documentan detalles sobre composición del dataset, número de tokens vistos, ni si hubo RLHF o DPO posteriores.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama 3.2 3B Instruct, en el estado parcial del paso 3.000.
- Ajuste específico al dominio culinario (cookingworld) mediante SFT sobre 45.278 ejemplos, aunque no se detalla el contenido exacto del dataset.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (el modelo base lo soporta, pero no se confirma que se conserve tras este SFT parcial).
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles (el modelo base soporta 8 idiomas oficiales, pero no se confirma su preservación).
- Modo thinking, visión o audio: no disponibles.
- Reanudación de entrenamiento: capacidad operativa principal del artefacto, gracias al estado completo del entrenador incluido.

## Casos de uso

- Reproducción de experimentos de fine-tuning: restaurar el checkpoint con `hf_restore` y continuar el entrenamiento desde el paso 3.000 hasta el 5.660 para validar resultados del paper o la rama `repro/baseline`.
- Auditoría de metodología: inspeccionar `trainer_state.json`, `training_args.bin` y `resume/train_config.yaml` para verificar hiperparámetros, curvas de pérdida y configuración exacta del stage.
- Investigación sobre "experiencia imaginada": usar este checkpoint como punto de comparación frente a otros brazos del experimento (por ejemplo, el brazo `C_IL` frente a otros) en el estudio del repositorio imagined-experience.
- Análisis de dominio culinario: evaluar cualitativamente qué ha aprendido el modelo sobre recetas y tareas de cocina tras 3.000 pasos de SFT, sin esperar un modelo pulido.
- Docencia y formación: ilustrar en un curso el ciclo completo de un fine-tuning con LlamaFactory, incluyendo checkpoints intermedios y estado reanudable.
- Desarrollo de pipelines de entrenamiento distribuido: probar mecanismos de restauración exacta (optimizador, scheduler, RNG) en infraestructura propia antes de escalar a modelos mayores.
- Base para fine-tuning posterior: partir de estos pesos si interesa un modelo de dominio culinario, aunque sería más sensato partir del Llama 3.2 3B Instruct original o esperar al checkpoint final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6,5 GB solo para pesos (3,21B parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, unos 8-10 GB para contexto moderado.
- VRAM estimada en cuantización 4-bit (si se generara un GGUF a partir de los safetensors): en torno a 2-3 GB, aunque el repo no incluye cuantizaciones.
- GPU recomendadas: A100 40 GB u H100 para reanudar el entrenamiento con el estado del optimizador incluido (el repo pesa 21,7 GB, lo que sugiere estado Adam en fp32); RTX 4090 (24 GB) o RTX 3090 para inferencia en fp16.
- Cabe en GPU de consumo: sí para inferencia en fp16 en RTX 4090/3090; para entrenamiento completo con estado del optimizador se necesita al menos 24 GB y probablemente más según batch y precisión.
- Opciones de despliegue: vLLM, TGI y llama.cpp (prevía conversión a GGUF); Ollama requeriría conversión manual. El formato nativo es safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| cookingworld_Llama-3.2-3B_IL_bs16_IL.3000.5660 | 3,21B | no disponible (base: 128k) | llama3.2 | Checkpoint intermedio (paso 3.000/5.660) | Hugging Face, 24 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128k | llama3.2 | Modelo finalizado | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,09B | 32k | Apache 2.0 | Modelo finalizado | Hugging Face |
| Gemma-2-2B-it | 2,61B | 8k | Gemma | Modelo finalizado | Hugging Face |

La comparación relevante es frente al modelo base: este checkpoint es un estado parcial de entrenamiento, sin garantías de calidad conversacional ni de seguir instrucciones de forma fiable. Frente a alternativas finalizadas de tamaño similar, carece de benchmarks y de model card orientada a uso.

## Limitaciones y advertencias

- No es un modelo finalizado: es el paso 3.000 de 5.660, por lo que su calidad puede ser inferior a la del modelo base y no se ha validado su comportamiento.
- Sin benchmarks ni evaluación publicada: no hay datos de MMLU, HumanEval, GSM8K ni similares.
- Sesgos conocidos: no documentados; hereda los del modelo base Llama 3.2 y los del dataset culinario, sin análisis.
- Riesgo de alucinación: elevado y no cuantificado, especialmente en un checkpoint intermedio.
- Limitaciones de contexto e idioma: no documentadas; el modelo base soporta 128k tokens y 8 idiomas, pero no se confirma que el SFT haya preservado estas capacidades.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso (política de uso aceptable de Meta, obligaciones de atribución y restricciones para ciertos usos). Revisar el texto completo antes de cualquier uso comercial.
- Tamaño del repo de 21,7 GB: incluye estado del optimizador, lo que complica su descarga y despliegue en entornos con almacenamiento limitado.
- No apto para producción sin evaluación previa: al ser un artefacto de investigación, no debería desplegarse en aplicaciones reales sin un fine-tuning adicional y una validación exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.3000.5660
- Dataset de SFT: https://huggingface.co/datasets/patrickamadeus/cookingworld-expert-sft
- Repositorio de código: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Documentación de LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
