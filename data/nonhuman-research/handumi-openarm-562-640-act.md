# NONHUMAN-RESEARCH/handumi-openarm-562-640-act

## Resumen

handumi-openarm-562-640-act es una política de imitación (policy) para robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705. El modelo lo desarrolla el usuario NONHUMAN-RESEARCH y está construido sobre la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es un controlador visomotor que recibe el estado de las articulaciones y dos cámaras (izquierda y derecha) y emite comandos de acción de 16 dimensiones para el robot OpenArm v1.

La tarea concreta para la que se ha entrenado es "Fold the yellow towel" (doblar la toalla amarilla), a partir del dataset murobotics/handumi-towel-openarm-562-640, compuesto por 562 episodios y 200.835 fotogramas grabados a 30 FPS. El modelo tiene 51.689.104 parámetros y un tamaño de repositorio de 0,4 GB, lo que lo sitúa en el rango de políticas de imitación ligeras que caben holgadamente en una GPU de consumo.

Su relevancia es práctica: demuestra el flujo completo de LeRobot para entrenar y desplegar políticas ACT sobre hardware OpenArm, con una configuración reproducible (3.749 pasos, batch 96, AdamW, learning rate 1e-5). Es un artefacto de investigación aplicada, no un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.689.104 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de horizonte de acción, no modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice trozos (chunks) de acciones en lugar de pasos individuales, lo que aporta consistencia temporal y reduce el error acumulado en tareas de manipulación. La arquitectura combina un codificador visual para las dos cámaras (imágenes de 3x480x640), la concatenación del estado de las articulaciones (vector de 16 dimensiones) y un transformer que genera la secuencia de acciones (también de 16 dimensiones). El paper original introduce además una técnica de "temporal ensembling" para suavizar las predicciones entre chunks consecutivos.

El entrenamiento se realizó sobre el dataset murobotics/handumi-towel-openarm-562-640: 562 episodios, 200.835 fotogramas a 30 FPS, con una única tarea ("Fold the yellow towel"). La configuración declarada es de 3.749 pasos, batch size 96, optimizador AdamW, learning rate 1e-5, semilla 1000 y LeRobot 0.6.2. No se documenta en la model card el uso de RLHF, DPO ni datos adicionales; se trata de imitación supervisada pura sobre teleoperación.

## Capacidades

- Control visomotor de un robot OpenArm v1 a partir de dos cámaras (izquierda y derecha) y del estado de 16 articulaciones.
- Predicción de chunks de acción de 16 dimensiones para ejecución en bucle cerrado.
- Ejecución de la tarea específica "Fold the yellow towel" sobre la toalla amarilla del dataset de entrenamiento.
- Aprendizaje por imitación a partir de demostraciones teleoperadas, sin recompensas explícitas.
- No soporta tool calling, function calling ni razonamiento multi-paso simbólico.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras modalidades fuera del pipeline robótico.

## Casos de uso

- Automatización de doblado de toallas en un entorno controlado: la política ejecuta la tarea sobre el robot OpenArm v1 con las dos cámaras configuradas, adecuada para demostrar un pipeline de imitación completo en laboratorio.
- Banco de pruebas de LeRobot: sirve como referencia reproducible para validar la instalación, el flujo `lerobot-rollout` y la integración con hardware OpenArm antes de entrenar políticas propias.
- Base para fine-tuning con nuevos datasets: al ser Apache 2.0 y estar en formato safetensors de LeRobot, se puede reentrenar con `lerobot-train` sobre datos adicionales de la misma tarea o de tareas similares de manipulación de tejidos.
- Investigación en aprendizaje por imitación: útil para comparar ACT frente a otros métodos (Diffusion Policy, VQ-BeT) en tareas de deformación de objetos, dado que el dataset y la configuración están publicados.
- Evaluación de robustez visomotora: permite estudiar cómo afectan cambios de iluminación, posición de la toalla o distracciones al rendimiento de una política ACT entrenada con 562 episodios.
- Demostración educativa de robótica de imitación: el modelo y su dataset sirven para ilustrar el ciclo completo de grabación, entrenamiento y despliegue en un curso o tutorial técnico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito en robot real ni de comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 millones de parámetros, los pesos en FP32 ocupan aproximadamente 0,2 GB y en FP16 alrededor de 0,1 GB, más el coste de las activaciones de las dos cámaras a 480x640.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se ha entrenado con `--policy.device=cuda`, por lo que se espera una GPU NVIDIA (RTX 3060, RTX 4090, A100, H100) para entrenamiento.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna de consumo (RTX 2060 o superior) e incluso en iGPU con suficiente memoria para inferencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path`), con soporte de PyTorch y CUDA; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. El control se ejecuta a 30 FPS según el dataset, pero no se publican mediciones de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| handumi-openarm-562-640-act (este) | 51,7 M | chunk de acciones, 16 dim | sin evaluar | Apache 2.0 | Hugging Face |
| Diffusion Policy (referencia metodológica) | variable, típicamente decenas de millones | chunk de acciones | no comparable sin datos | MIT (implementación original) | repos públicos |
| VQ-BeT (referencia metodológica) | variable | chunk de acciones | no comparable sin datos | MIT (implementación original) | repos públicos |

No se dispone de datos numéricos de rendimiento para establecer una comparación cuantitativa con alternativas. La comparación se limita a la categoría metodológica (políticas de imitación para manipulación) y a la licencia.

## Limitaciones y advertencias

- Entrenado para una única tarea ("Fold the yellow towel") y un único tipo de robot (OpenArm v1); no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Sin resultados de evaluación publicados: se desconoce la tasa de éxito real en robot, por lo que no debe asumirse robustez en producción.
- Depende de la configuración exacta de cámaras (nombres `left` y `right`, resolución 480x640, 30 FPS) y del estado de 16 articulaciones; cambios en el montaje o la calibración degradan el rendimiento.
- Riesgo de sobreajuste al dataset de 562 episodios y a las condiciones de iluminación y posición de la toalla presentes en la grabación.
- No es un modelo de lenguaje: no genera texto, no razona simbólicamente y no soporta tool calling; no debe evaluarse con benchmarks de NLP.
- Licencia Apache 2.0 permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; la responsabilidad de validación en producción recae en el integrador.
- El repositorio tiene 34 descargas y 0 likes, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NONHUMAN-RESEARCH/handumi-openarm-562-640-act
- Dataset de entrenamiento: https://huggingface.co/datasets/murobotics/handumi-towel-openarm-562-640
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=murobotics/handumi-towel-openarm-562-640
