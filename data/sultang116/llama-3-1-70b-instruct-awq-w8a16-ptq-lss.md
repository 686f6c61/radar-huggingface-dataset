# Sultang116/Llama-3.1-70B-Instruct-AWQ-W8A16-PTQ-LSS

## Resumen

Este repositorio contiene una cuantización AWQ weight-only (W8A16) del modelo meta-llama/Llama-3.1-70B-Instruct, publicada por el usuario Sultang116. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint derivado cuyo propósito explícito es servir de material de estudio para medir cómo la cuantización post-entrenamiento (PTQ) afecta al comportamiento de los LLM en tareas de simulación social, como la predicción de respuestas a encuestas y de efectos de tratamiento. El autor lo describe como un checkpoint de investigación, no ajustado ni evaluado para otros usos.

La relevancia de esta ficha es doble: por un lado, documenta una receta de cuantización reproducible (AWQ con grupo de 128, simétrica, observer memoryless_minmax, calibración sobre C4 en inglés) con métricas de integridad verificables; por otro, advierte de que el modelo hereda todas las capacidades y limitaciones de Llama 3.1 70B Instruct, pero su validación se restringe al escenario de estudio del autor. El repositorio incluye huellas SHA-256 por fichero y un fingerprint del checkpoint, lo que facilita la auditoría de la conversión.

Conviene señalar una discrepancia técnica relevante: el nombre del repositorio indica "70B", pero el recuento real de parámetros en safetensors es de 19.750.200.416 (unos 19,75 mil millones), coherente con un modelo de la familia 20B y no con los 70B del modelo base declarado. Esta inconsistencia debe tenerse en cuenta antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1), pesos cuantizados con compressed-tensors |
| Parametros totales | 19.750.200.416 segun safetensors (el nombre del repo indica 70B; discrepancia no resuelta) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no verificada aqui) |
| Tipos de cuantizacion | AWQ weight-only W8A16: pesos int8, grupo de 128, simetrico, observer memoryless_minmax; activaciones en bfloat16; lm_head excluido en bfloat16 |
| Idiomas soportados | no disponible (calibracion solo en ingles C4) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con compressed-tensors en formato pack-quantized |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Llama 3.1 en su variante Instruct. Sobre él se aplica una cuantización post-entrenamiento AWQ de solo pesos a 8 bits (W8A16): los pesos se almacenan como enteros de 8 bits con cuantización por grupo de tamaño 128, simétrica, usando un observer memoryless_minmax. Las activaciones permanecen en bfloat16 y la capa lm_head se mantiene en bfloat16. La receta AWQ emplea duo_scaling activado y n_grid de 20, con los mapeos de suavizado por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up y up_proj hacia down_proj).

La calibración se realizó sobre el corpus C4 en inglés (allenai/c4, fichero en/c4-train.00000-of-01024.json.gz), con 128 secuencias de 2048 tokens en ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. El proceso se llevó a cabo con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y se verificó la carga y generación con vLLM 0.25.0 usando el kernel Marlin. La model card documenta un cambio solo en memoria durante la calibración (AWQModifier._run_samples conserva únicamente output[0]) registrado en agent30_build.json. No se especifican datos de entrenamiento adicionales, RLHF ni DPO más allá de los del modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.1 70B Instruct, sujetos a la validación limitada del autor.
- Capacidad de instrucciones y formato de chat del modelo base (no se documentan plantillas propias en este repo).
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no evaluado en este checkpoint.
- Capacidades multilingües: no disponibles; la calibración se hizo solo en inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Inferencia eficiente en memoria gracias a pesos int8, con kernel Marlin en vLLM.

## Casos de uso

- Estudio de cuantización post-entrenamiento: usar este checkpoint como referencia W8A16 para comparar con variantes RTN, GPTQ y AWQ a 8 y 4 bits en tareas de simulación social, tal como plantea el autor.
- Predicción de respuestas a encuestas: replicar el escenario del estudio ejecutando el modelo sobre cuestionarios sintéticos y midiendo la desviación frente al modelo base en bfloat16.
- Estimación de efectos de tratamiento: emplear el modelo para generar respuestas contrafactuales en experimentos simulados, aprovechando la paridad de perplejidad reportada frente al base.
- Despliegue con vLLM en clústeres modestos: servir el checkpoint con vllm serve y paralelismo de pipeline (PP=2 con Ray) en dos nodos, como hizo el autor en máquinas NVIDIA GB10.
- Auditoría de integridad de checkpoints: usar SHA256SUMS y el fingerprint ckpt_sha para verificar que los pesos descargados coinciden con los publicados.
- Docencia y formación en cuantización: ilustrar una receta AWQ completa y reproducible (recipe.yaml, agent30_build.json) en cursos o talleres sobre compresión de modelos.
- Baseline de evaluación de perplejidad: medir PPL en WikiText-2 con ventanas de 2048 tokens para comparar métodos de cuantización en igualdad de condiciones.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2 raw, ventanas 2048) | Incremento de PPL |
|---|---|---|
| Llama-3.1-70B-Instruct (bf16) | 3.778 | — |
| Este modelo (AWQ W8A16) | 3.778 | +0.01% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: con pesos int8 y ~19,75 mil millones de parámetros, el peso ronda los 20 GB; sumando activaciones en bfloat16 y caché KV, se recomienda al menos 24-32 GB por GPU para inferencia.
- GPU recomendadas: A100 40/80 GB, H100, L40S; el autor empleó dos máquinas NVIDIA GB10 con pipeline parallelism PP=2 y Ray.
- GPU de consumo: podría caber en RTX 4090 (24 GB) en configuraciones ajustadas, aunque no está verificado en la información disponible.
- Opciones de despliegue: vLLM 0.25.0 con kernel Marlin (verificado); otras opciones como llama.cpp, Ollama o TGI no están confirmadas para este formato compressed-tensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (AWQ W8A16) | 19,75 B (segun safetensors) | no disponible | AWQ W8A16 int8 | Llama 3.1 Community | Hugging Face |
| meta-llama/Llama-3.1-70B-Instruct (bf16) | 70 B | 128 K (modelo base) | bf16 | Llama 3.1 Community | Hugging Face |
| Otras cuantizaciones AWQ/GPTQ de Llama 3.1 | no disponible | no disponible | 4/8 bits | Llama 3.1 Community | Hugging Face |

No se dispone de datos de rendimiento comparativo más allá de la perplejidad reportada.

## Limitaciones y advertencias

- Discrepancia entre el nombre del repositorio (70B) y el recuento real de parámetros en safetensors (~19,75 B); verificar antes de desplegar.
- Checkpoint de investigación: no está ajustado ni evaluado para usos distintos de la simulación social; el autor lo advierte explícitamente.
- Calibración solo en inglés (C4), lo que puede degradar el comportamiento en otros idiomas respecto al modelo base.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- Sesgos heredados de Llama 3.1 70B Instruct; no se documentan evaluaciones de sesgo específicas.
- Licencia Llama 3.1 Community: uso comercial sujeto a la Acceptable Use Policy y a los términos de Meta; revisar LICENSE, USE_POLICY.md y NOTICE.
- Paridad de perplejidad reportada (+0,01%) pero sin evaluación en tareas downstream, por lo que el impacto real en calidad no está cuantificado.
- Dependencia de vLLM 0.25.0 y compressed-tensors 0.19.0; otras versiones pueden no cargar el formato pack-quantized correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-70B-Instruct-AWQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-70B-Instruct
- Código del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Política de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
- Dataset de calibración: https://huggingface.co/datasets/allenai/c4
