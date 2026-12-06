# YassineAmraoui/weights

## Resumen

`YassineAmraoui/weights` es un adaptador LoRA publicado en Hugging Face que se aplica sobre el modelo base `deepseek-ai/DeepSeek-Prover-V2-7B`, un modelo especializado en demostración formal de teoremas desarrollado por DeepSeek. El adaptador ha sido entrenado mediante supervisión fina (SFT) con la librería TRL de Hugging Face, según declara el autor en la model card. El repositorio contiene únicamente los pesos del adaptador (0,8 GB), no el modelo completo, por lo que su uso requiere descargar el modelo base y cargar el adaptador con PEFT.

El interés de esta publicación es limitado desde el punto de vista de evaluación técnica: se trata de un artefacto de entrenamiento personal sin model card sustantiva, sin datos sobre el dataset utilizado, sin métricas de evaluación y sin licencia declarada de forma explícita. La model card es prácticamente la plantilla autogenerada por TRL, con un ejemplo de uso que ni siquiera especifica el identificador del modelo. No hay información sobre idiomas soportados, composición del corpus de entrenamiento ni hiperparámetros.

Por tanto, esta ficha describe lo que se puede verificar a partir de los metadatos del repositorio y de las características conocidas del modelo base, e indica explícitamente "no disponible" en todos aquellos aspectos que el autor no documenta. No debe interpretarse como una evaluación de calidad del adaptador, que no ha sido publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (modelo base DeepSeek-Prover-V2-7B) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 7B (según su denominación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el adaptador; heredada del modelo base (no confirmada en la información proporcionada) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card incluye un campo `licence: license` sin contenido) |
| Formato de pesos | Safetensors (adaptador LoRA); requiere el modelo base en safetensors |
| Libreria | PEFT 0.21.1 |
| Framework de entrenamiento | TRL 1.15.0, Transformers 5.18.0, PyTorch 2.11.0+cu130 |
| Metodo de entrenamiento | SFT (supervised fine-tuning) |
| Tamano del repositorio | 0,8 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del transformer base y que se entrenan manteniendo congelados los pesos originales. El modelo base es `deepseek-ai/DeepSeek-Prover-V2-7B`, un modelo de la familia DeepSeek orientado a la demostración formal de teoremas en asistentes de prueba como Lean. La model card no especifica en qué módulos se aplica el adaptador (q_proj, k_proj, v_proj, etc.), ni el rango LoRA, ni el alpha, ni el dropout, datos que serían necesarios para reproducir el entrenamiento.

El entrenamiento se realizó con SFT mediante TRL. No se documenta el número de tokens de entrenamiento, la composición del dataset, si hubo etapas de RLHF o DPO, ni la duración o el hardware empleado. La model card incluye únicamente las versiones de framework (PEFT 0.21.1, TRL 1.15.0, Transformers 5.18.0, PyTorch 2.11.0+cu130, Datasets 4.8.5, Tokenizers 0.23.2), lo que permite reconstruir el entorno de software pero no el procedimiento experimental. No se declara ninguna innovación técnica propia del adaptador.

## Capacidades

- Generación de texto condicionada al comportamiento aprendido durante el SFT; el alcance concreto depende del dataset, que no se documenta.
- Herencia de las capacidades del modelo base DeepSeek-Prover-V2-7B, orientado a razonamiento matemático y demostración formal de teoremas.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada para el adaptador; el modelo base está orientado a razonamiento formal.
- Capacidades multilingües: no disponibles; el autor no declara idiomas.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Experimentación con fine-tuning de modelos de demostración formal: el adaptador sirve como ejemplo práctico de cómo aplicar LoRA con TRL sobre DeepSeek-Prover-V2-7B, útil para desarrolladores que quieran replicar el flujo de trabajo con PEFT.
- Investigación sobre adaptación de dominio en razonamiento matemático: si el dataset de SFT estuviera orientado a un subconjunto de problemas (por ejemplo, un asistente de pruebas concreto), el adaptador podría emplearse para estudiar la transferencia de estilo o de notación, aunque la falta de documentación impide confirmarlo.
- Pruebas de integración de adaptadores PEFT en pipelines de Transformers: el repositorio permite validar la carga de un adaptador LoRA con `PeftModel` y el pipeline de `text-generation` en un entorno con las versiones de framework declaradas.
- Docencia y formación: como caso de estudio de un artefacto de entrenamiento mínimo, útil para ilustrar qué información debería incluir una model card completa (licencia, dataset, métricas, hiperparámetros).
- Evaluación comparativa de adaptadores comunitarios: sirve como punto de partida para medir, con un conjunto de pruebas propio, si el SFT aporta mejoras sobre el modelo base en tareas de demostración formal.
- Reproducción de entornos: las versiones exactas de PEFT, TRL, Transformers y PyTorch permiten recrear el entorno de entrenamiento para depurar problemas de compatibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta métricas de evaluación (ni MMLU, ni HumanEval, ni GSM8K, ni métricas específicas de demostración formal como pass@k en Lean), ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; depende del modelo base. Un modelo de 7B en precisión completa (fp16/bf16) requiere aproximadamente 14-16 GB de VRAM para los pesos, más memoria para el contexto y el adaptador.
- GPU recomendadas: no disponibles en la información proporcionada. Para un modelo base de 7B, serían razonables GPUs con 16 GB o más (por ejemplo, RTX 4090, A100 40 GB, H100), pero el autor no lo especifica.
- ¿Cabe en GPU de consumo? No confirmado; dependería de la cuantización del modelo base, que no se documenta.
- Opciones de despliegue: carga mediante PEFT + Transformers (según la model card, con `pipeline`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el formato de adaptador LoRA dificulta su uso directo en algunos de estos motores sin fusión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YassineAmraoui/weights (este) | Adaptador sobre 7B | No disponible | LoRA + SFT | No disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-Prover-V2-7B (base) | 7B | No disponible en esta ficha | Modelo completo | No disponible en esta ficha | Hugging Face |
| Otros adaptadores LoRA sobre DeepSeek-Prover | Variable | No disponible | LoRA | Variable | Hugging Face |

No se dispone de datos de rendimiento del adaptador que permitan una comparación cuantitativa con alternativas. La comparación se limita a aspectos de disponibilidad y licencia.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento: no se puede saber qué sesgos, dominios o formatos ha aprendido el adaptador.
- Sin licencia declarada de forma efectiva: la model card incluye `licence: license` sin contenido, lo que impide determinar si el uso comercial está permitido. Además, la licencia del adaptador no puede ser más permisiva que la del modelo base, que debe consultarse por separado.
- Riesgo de alucinación: inherente a los modelos generativos; en el caso de demostración formal, el riesgo de producir pruebas incorrectas o no verificables es relevante y no ha sido evaluado.
- Sin métricas de evaluación: no hay evidencia publicada de que el adaptador mejore al modelo base en ninguna tarea.
- Idiomas no declarados: no se puede asumir un buen rendimiento en castellano ni en otros idiomas distintos del que se usara en el SFT.
- Contexto no documentado: la longitud de contexto efectiva del adaptador no se especifica y puede diferir de la del modelo base.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación por terceros.
- Ejemplo de código incompleto: la model card usa `model="None"` en el pipeline, por lo que el snippet no es ejecutable tal cual.
- Fecha de creación declarada en 2026: conviene verificar los metadatos del repositorio antes de confiar en ellos para trazabilidad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/YassineAmraoui/weights
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-Prover-V2-7B
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
- Transformers: https://github.com/huggingface/transformers
