# parkjo/Qwen2.5-Coder-1.5B-Instruct_grpo_baseline_rollout_8_ent_0.0_kl_True_0.001_20260619_094333

## Resumen

Este repositorio no contiene un modelo entrenado listo para usar, sino los checkpoints intermedios en bruto de un experimento de aprendizaje por refuerzo (RL) realizado con la librería verl sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct. El autor (parkjo) publica los estados del actor en formato FSDP (Fully Sharded Data Parallel) guardados en los pasos 50, 100, 150, 200, 250, 300 y 350 de un entrenamiento con GRPO (Group Relative Policy Optimization) sobre datos de código (prime_code).

El nombre del repositorio codifica la configuración del experimento: `rollout_8` (8 rollouts por prompt), `ent_0.0` (coeficiente de entropía 0.0), `kl_True_0.001` (regularización KL activada con coeficiente 0.001) y una marca temporal de 2026-06-19. Se trata, por tanto, de un artefacto de investigación reproducible más que de un modelo de producción: no incluye los pesos consolidados en safetensors ni el estado del optimizador, y requiere un paso de fusión (merge) con la herramienta de verl para obtener un modelo utilizable en Hugging Face.

La relevancia es acotada: sirve como referencia de línea base ("baseline") para comparar estrategias de RL sobre modelos de código pequeños, y como ejemplo práctico del formato de checkpoints que genera verl con backend FSDP. El modelo subyacente, Qwen2.5-Coder-1.5B-Instruct, es un transformer decoder-only de 1.500 millones de parámetros desarrollado por Alibaba Qwen, especializado en generación de código y con una ventana de contexto de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B-Instruct); el checkpoint se guarda en formato FSDP |
| Parametros totales | 1.500 millones (modelo base); los checkpoints del actor se guardan en fp32 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible en este repositorio; el modelo base admite cuantizaciones estándar (GGUF, AWQ, GPTQ) tras el merge |
| Idiomas soportados | No disponible en la model card; el modelo base Qwen2.5-Coder está orientado principalmente a inglés y código, con soporte multilingüe parcial |
| Licencia | No disponible |
| Formato de pesos | Checkpoints `.pt` de PyTorch en formato FSDP (`actor/model_world_size_1_rank_0.pt`); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only denso de 1.500 millones de parámetros con atención causal estándar y ventana de contexto de 32.768 tokens. Sobre él se aplica un entrenamiento de RL con GRPO mediante verl, usando el backend FSDP con world size 1 (una sola GPU o proceso). El dataset de entrenamiento es prime_code, orientado al dominio de código, y la configuración del experimento fija 8 rollouts por prompt, coeficiente de entropía 0.0 y regularización KL activada con coeficiente 0.001.

Los checkpoints publicados corresponden a los pasos 50, 100, 150, 200, 250, 300 y 350. Cada directorio `global_step_N/` contiene el state dict completo del actor en fp32 (`actor/model_world_size_1_rank_0.pt`), el estado del scheduler de learning rate y del RNG (`actor/extra_state_world_size_1_rank_0.pt`), la configuración y el tokenizador en `actor/huggingface/`, y el estado del dataloader (`data.pt`). El estado del optimizador no se guardó, lo que impide reanudar el entrenamiento desde estos checkpoints. Para obtener un modelo en formato Hugging Face hay que ejecutar el merger de verl: `python -m verl.model_merger merge --backend fsdp --local_dir global_step_N/actor --target_dir <out>`.

## Capacidades

- Generación de código: el modelo base está especializado en síntesis, completado y explicación de código en múltiples lenguajes de programación.
- Razonamiento sobre código: resolución de problemas de programación, depuración y refactorización, reforzado por el entrenamiento con GRPO sobre datos prime_code.
- Generación de texto técnico: documentación, comentarios y explicaciones asociadas al código.
- Instrucciones conversacionales: el modelo base es la variante Instruct, por lo que acepta instrucciones en formato chat.
- Soporte de tool calling: no documentado en este repositorio; el modelo base Qwen2.5-Coder-Instruct incluye plantillas de function calling, pero no se verifica en estos checkpoints.
- Capacidades de agente y razonamiento multi-paso: no documentadas en este repositorio.
- Capacidades multilingües: no documentadas; el modelo base tiene soporte limitado fuera del inglés y el código.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en RL para código: usar los checkpoints como línea base (baseline) para comparar variantes de GRPO con distintas configuraciones de entropía, KL o número de rollouts sobre un modelo de 1,5B.
- Reproducción de experimentos: el formato de checkpoints y la configuración codificada en el nombre permiten replicar el pipeline de verl con FSDP y verificar la curva de aprendizaje en los pasos 50 a 350.
- Estudio del efecto de la regularización KL: comparar el checkpoint con `kl_True_0.001` frente a variantes sin KL para analizar deriva del policy respecto al modelo de referencia.
- Evaluación de estrategias de rollout: con 8 rollouts por prompt, sirve para medir la varianza del estimador de ventaja de GRPO en tareas de código.
- Punto de partida para fine-tuning posterior: tras el merge con verl, el checkpoint puede servir como inicialización para un SFT o un RL adicional en dominio de código.
- Docencia y formación: ejemplo didáctico de cómo verl estructura los checkpoints FSDP (actor, extra_state, dataloader) y de los pasos necesarios para consolidarlos en un modelo Hugging Face.
- Análisis de la dinámica de entrenamiento: comparar los siete checkpoints intermedios para trazar la evolución de la política y detectar sobreajuste o colapso de entropía.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia tras el merge: aproximadamente 3 GB en fp16 para los pesos del modelo de 1,5B, más la caché KV. Con contexto de 32.768 tokens la caché KV puede añadir varios GB según el batch.
- VRAM para el entrenamiento original: los checkpoints se guardan en fp32 (unos 6 GB solo para los pesos del actor), más estados de FSDP y activaciones; el experimento se ejecutó con world size 1, lo que sugiere una única GPU de gama alta.
- GPU recomendadas: para inferencia basta una RTX 3060 de 12 GB o superior; para reproducir el entrenamiento con FSDP conviene una A100, H100 o RTX 4090 con al menos 24 GB.
- Cabe en GPU de consumo: sí, tras el merge y en fp16 o cuantizado (GGUF Q4), en tarjetas con 6-8 GB o más.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI una vez fusionado el checkpoint a safetensors; el formato `.pt` FSDP no es directamente servible.
- Latencia y throughput: no disponibles; dependen del hardware y del backend de inferencia elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (checkpoints GRPO sobre Qwen2.5-Coder-1.5B-Instruct) | 1,5B | 32.768 | No disponible | `.pt` FSDP | Requiere merge con verl |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 (modelo base) | safetensors, GGUF | Listo para usar en HF |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7B | 32.768 | Apache 2.0 | safetensors, GGUF | Listo para usar en HF |
| Modelos de código de 1-2B de otras familias (p. ej. variantes pequeñas de CodeLlama o StarCoder2) | 1-3B | Variable | Variable | safetensors, GGUF | Listo para usar en HF |

La comparación relevante es con el propio modelo base: este repositorio no aporta un modelo nuevo, sino una versión entrenada con RL cuyas capacidades finales solo pueden evaluarse tras el merge y la evaluación empírica. Frente al Qwen2.5-Coder-1.5B-Instruct original, la diferencia es la política ajustada con GRPO; frente a modelos de mayor tamaño como el 7B, la ventaja es el coste de inferencia y la desventaja, la capacidad bruta.

## Limitaciones y advertencias

- No es un modelo listo para producción: los pesos están en formato FSDP y requieren el merger de verl para convertirse en un modelo Hugging Face.
- No se guardó el estado del optimizador, por lo que no es posible reanudar el entrenamiento desde estos checkpoints.
- La licencia no está declarada en el repositorio; el modelo base es Apache 2.0, pero la licencia de estos checkpoints derivados no se especifica, lo que genera incertidumbre para uso comercial.
- No hay benchmarks publicados: se desconoce si el RL mejora o degrada el rendimiento respecto al modelo base en tareas de código.
- Riesgo de alucinación inherente a los modelos de 1,5B, especialmente en problemas de código complejos o contextos largos.
- Sesgos del modelo base no evaluados en este repositorio; el entrenamiento con prime_code puede introducir sesgos hacia estilos de código o lenguajes concretos.
- Idiomas soportados no documentados; el uso fuera del inglés y el código no está verificado.
- El nombre del repositorio incluye una marca temporal de 2026, lo que puede dificultar la trazabilidad; conviene verificar la correspondencia entre el nombre y la configuración real del experimento.
- Sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/parkjo/Qwen2.5-Coder-1.5B-Instruct_grpo_baseline_rollout_8_ent_0.0_kl_True_0.001_20260619_094333
- Modelo base: https://hf.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Librería verl: https://github.com/volcengine/verl
- Informe técnico de Qwen2.5-Coder: enlace proporcionado en la búsqueda web (URL ofuscada, no verificable directamente)
