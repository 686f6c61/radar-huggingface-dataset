# Screener2/act_AllWhiteRobot_Sim

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y facilita el entrenamiento con datos de teleoperación. Este checkpoint concreto, `Screener2/act_AllWhiteRobot_Sim`, es una política entrenada con LeRobot sobre el dataset `Screener2/AllWhiteRobot_Sim`, orientada a un robot tipo `so_follower` (SO-100/SO-101 de bajo coste) con una única cámara cenital.

El modelo resuelve una tarea concreta de manipulación en simulación, identificada con la etiqueta "0", y se distribuye como pesos safetensors de 51,6 millones de parámetros (unos 0,2 GB). Es relevante como ejemplo reproducible de un pipeline completo de imitación robótica: grabación de datos, entrenamiento con `lerobot-train` y despliegue con `lerobot-rollout`.

No es un modelo de lenguaje: no procesa texto ni genera lenguaje natural. Su entrada es el estado del robot (6 dimensiones) y una imagen RGB de 480x640, y su salida es un vector de acción de 6 dimensiones. Cualquier evaluación debe hacerse en el dominio robótico para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; ventana de observación por chunk, no especificada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo robótico, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT combina un backbone visual (codificador de imágenes) con un transformer que procesa la observación (estado + imagen) y genera un chunk de acciones de longitud fija. La innovación clave del método es predecir varios pasos de acción de una vez, lo que mitiga el problema de compounding error típico de las políticas paso a paso y permite entrenar con relativamente pocos episodios. La implementación usada aquí es la de LeRobot 0.5.2.

El entrenamiento se realizó sobre 15 episodios y 8459 frames a 30 FPS del dataset `Screener2/AllWhiteRobot_Sim`, con 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. La tarea es única ("0") y el robot es un `so_follower` con una cámara cenital. No se documenta el uso de RLHF, DPO ni datos adicionales; es aprendizaje por imitación supervisado puro.

## Capacidades

- Predicción de chunks de acción de 6 dimensiones para un robot `so_follower`.
- Percepción visual a partir de una cámara cenital (480x640, RGB).
- Condicionamiento por estado del robot (6 dimensiones).
- Ejecución de una única tarea de manipulación etiquetada como "0".
- Integración con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Reproducción de un pipeline de imitación: sirve como referencia para validar la instalación de LeRobot y el flujo `lerobot-rollout` con un robot SO-100/SO-101 antes de entrenar políticas propias.
- Automatización de una tarea de pick-and-place en simulación: la política ejecuta la tarea "0" con una cámara cenital, útil para pruebas de integración de hardware y calibración.
- Base para fine-tuning: al ser un checkpoint ACT de 51,6 M de parámetros, se puede reentrenar con `lerobot-train` sobre un dataset propio y comparar curvas de aprendizaje.
- Docencia y divulgación: ejemplo mínimo (15 episodios, 8459 frames) para explicar action chunking y el efecto de la longitud del chunk en la estabilidad.
- Benchmark interno de bajo coste: comparar éxito de una política ACT frente a otras (Diffusion Policy, VQ-BeT) sobre el mismo robot y dataset.
- Pruebas de robustez visual: evaluar cómo afectan cambios de iluminación o posición de cámara a una política entrenada con una sola vista cenital.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para los 51,6 M de parámetros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3050, RTX 4090); para entrenamiento se recomienda CUDA y al menos 8 GB.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Despliegue: `lerobot-rollout` (inferencia en robot), `lerobot-train` (entrenamiento). No aplica vLLM, llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. Depende del hardware del robot, la cámara y el ciclo de control a 30 FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Screener2/act_AllWhiteRobot_Sim | 51,6 M | ACT (imitación) | no aplica | apache-2.0 | Hugging Face |
| Diffusion Policy (referencia) | variable | imitación por difusión | no aplica | MIT (implementación original) | repo público |
| VQ-BeT (referencia) | variable | imitación con cuantización | no aplica | MIT (implementación) | repo público |

No se dispone de datos de rendimiento comparativo para este checkpoint concreto; la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado con solo 15 episodios y una única tarea ("0"); la generalización es muy limitada.
- Una sola cámara cenital: sensible a cambios de iluminación, oclusiones y posición de la cámara.
- Sin resultados de evaluación publicados; el éxito real en robot no está verificado.
- Depende del robot `so_follower` y de la configuración exacta de observaciones; no es portable a otros robots sin reentrenar.
- Riesgo de sobreajuste al dataset de simulación; no se documenta sim-to-real.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de evaluación hace recomendable validar antes de producción.
- No es un modelo de lenguaje: no debe usarse para tareas de texto, código o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Screener2/act_AllWhiteRobot_Sim
- Dataset: https://huggingface.co/datasets/Screener2/AllWhiteRobot_Sim
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Screener2/AllWhiteRobot_Sim
