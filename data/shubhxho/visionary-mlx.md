# shubhxho/visionary-mlx

## Resumen

Visionary MLX es un proyecto open source desarrollado por el usuario de Hugging Face shubhxho que implementa, sobre el framework MLX de Apple, un sistema completo de modelado del mundo para vídeo: un tokenizador de vídeo, un modelo de dinámica condicionado por acciones y un agente entrenado en el espacio imaginado del propio modelo. El paquete se distribuye como herramienta de línea de comandos (`visionary-mlx`) con subcomandos para entrenar, recolectar datos, generar "sueños" (rollouts imaginados) y evaluar sobre entornos sintéticos.

No se trata de un modelo de lenguaje ni de un modelo fundacional de propósito general, sino de una reproducción a pequeña escala de la línea de trabajo de world models aplicada a vídeo de 64 píxeles. La configuración publicada, denominada `champion`, es la de mayor capacidad incluida para la carga de trabajo sintética de vídeo a 64 px y el propio autor advierte explícitamente que no constituye una reivindicación de estado del arte.

El interés actual del proyecto es fundamentalmente metodológico y de infraestructura: muestra cómo entrenar un agente dentro de las predicciones de un modelo de dinámica (imagination training) usando MLX sobre Apple Silicon, con checkpointing periódico de los tres componentes (tokenizador, dinámica y agente) y evaluación determinista sobre conjuntos de validación separados. El repositorio ocupa 0,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el proyecto describe tres componentes: tokenizador de vídeo, modelo de dinámica condicionado por acciones y agente entrenado en imaginación; no se detalla la arquitectura interna de cada uno) |
| Parametros totales | no disponible (se publican tres ficheros safetensors separados: tokenizer, dynamics y agent) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los rollouts de ejemplo usan `--episode-len 32` y `--image-size 64`) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors, presumiblemente en precisión de entrenamiento) |
| Idiomas soportados | no disponible (el modelo opera sobre vídeo y acciones, no sobre texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tres ficheros: tokenizer, dynamics, agent) más `model_config.json` |

## Arquitectura y entrenamiento

El sistema se organiza en tres módulos acoplados. Primero, un tokenizador de vídeo que comprime fotogramas de 64 px en una representación latente discreta o continua. Segundo, un modelo de dinámica que, condicionado por la acción aplicada, predice la evolución de esos latentes en el tiempo. Tercero, un agente de aprendizaje por refuerzo que se entrena dentro del espacio latente imaginado por el modelo de dinámica, en lugar de interactuar únicamente con el entorno real. Esta separación en tokenizer, dynamics y agent es la que se refleja en los tres safetensors del release `v0.2.0`.

El entrenamiento se articula mediante el subcomando `pipeline`, que ejecuta el ciclo completo sobre un entorno (`arena`, `pong` o `balls`) y guarda checkpoints periódicos de los tres componentes. Los datos de evaluación se generan con `collect`, que produce episodios deterministas dado un `--seed` fijo (`--num-episodes 256`, `--episode-len 32`, `--image-size 64` en el ejemplo de la model card). La evaluación con `benchmark` escribe informes en JSON y Markdown a partir de un conjunto de rollouts held-out separado y determinista.

No se especifican en la información disponible el número de tokens o episodios de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco probables en este dominio). Tampoco se detalla si el tokenizador es VQ-VAE, un autoencoder continuo u otra variante, ni la naturaleza exacta del modelo de dinámica (transformer, SSM o red convolucional recurrente). La innovación destacable, en todo caso, es la integración del ciclo imaginación-entrenamiento dentro de MLX con gestión de almacenamiento tolerante a fallos: la generación de previews no es fatal si se agota el disco local.

## Capacidades

- Tokenización y reconstrucción de vídeo sintético a 64 px mediante el componente tokenizer.
- Predicción de dinámica condicionada por acciones: dado un estado latente y una acción, el modelo de dinámica genera el estado siguiente.
- Generación de "sueños": rollouts de vídeo imaginados a partir de un dataset de acciones y estados (`visionary-mlx dream`).
- Entrenamiento de agentes por refuerzo dentro del espacio imaginado del world model.
- Evaluación determinista con métricas de reconstrucción (PSNR, MAE) sobre conjuntos held-out separados.
- Soporte de tres entornos sintéticos incluidos: `arena`, `pong` y `balls`.
- Checkpointing periódico e independiente de tokenizer, dynamics y agent durante ejecuciones largas.
- Exportación de evidencia de benchmark en JSON y Markdown con checksums.
- No se documentan capacidades de lenguaje, tool calling, visión general, audio ni razonamiento multi-paso en texto.

## Casos de uso

- Investigación en world models: el paquete permite reproducir de extremo a extremo el ciclo tokenizar–predecir–imaginar–entrenar agente sobre vídeo sintético, lo que sirve como banco de pruebas para variantes de arquitectura o de función de pérdida sin depender de infraestructura de GPU.
- Desarrollo y depuración en Apple Silicon: al estar implementado en MLX, permite iterar sobre el pipeline completo en un Mac con chip de la serie M, algo útil para prototipado rápido antes de escalar a otros frameworks.
- Enseñanza de aprendizaje por refuerzo basado en modelo: los entornos `pong` y `balls` son suficientemente simples para que un estudiante observe cómo el agente mejora al entrenarse sobre rollouts imaginados frente a interactuar con el entorno real.
- Evaluación comparativa de tokenizadores de vídeo: el subcomando `benchmark` produce PSNR y MAE de reconstrucción sobre un conjunto held-out determinista, lo que permite comparar distintas configuraciones de tokenizador con una métrica reproducible.
- Validación de técnicas de imaginación: permite medir la brecha entre el error de reconstrucción del tokenizador y el error de los sueños en bucle abierto (open-loop), útil para estudiar la acumulación de error en modelos de dinámica.
- Integración en pipelines de CI: el comando `python -m pytest` y la generación de informes JSON/Markdown con checksums facilitan incorporar pruebas de regresión del modelo a un flujo de integración continua.
- Prototipado de agentes para robótica o control: aunque los entornos son sintéticos, el esquema acción-condicionado es trasladable a dominios de control de bajo dimensionalidad donde se quiera entrenar un agente sin coste de interacción real.

## Benchmarks y rendimiento

Los únicos resultados publicados corresponden al conjunto de evaluación sintético `arena` del propio repositorio (32 lotes), y el autor advierte que no son comparables con benchmarks externos de visión o vídeo.

| Metrica | Tokenizador | Sueño en bucle abierto (open-loop) |
|---|---|---|
| PSNR | 18,611 | 18,610 |
| MAE | 0,02022 | 0,02023 |

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos de referencia del dominio.

## Requisitos de hardware

- Entorno de ejecución: MLX sobre Apple Silicon; el proyecto no documenta soporte para CUDA ni ROCm.
- VRAM/unified memory estimada: no disponible con precisión; el repositorio completo ocupa 0,2 GB, por lo que los pesos caben holgadamente en la memoria unificada de cualquier Mac moderno.
- GPU recomendadas: no se especifican modelos concretos; por el framework, se asume cualquier chip Apple de la serie M.
- Cabe en GPU de consumo: sí, en el sentido de que el proyecto está pensado para Apple Silicon de consumo; no hay indicación de que funcione en GPU discretas NVIDIA o AMD.
- Opciones de despliegue: la CLI `visionary-mlx` (instalable con `uv run`), más el paquete MLX. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card solo menciona que las ejecuciones largas hacen checkpointing periódico y que la generación de previews no aborta el proceso si se agota el almacenamiento.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los world models de vídeo de referencia en la literatura (por ejemplo, trabajos de predicción latente condicionada por acciones) no aparecen citados en la model card, y el propio autor indica que el proyecto no constituye una reivindicación de estado del arte. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Los resultados publicados (PSNR 18,611 / MAE 0,02022) corresponden exclusivamente a un conjunto sintético interno de 32 lotes del entorno `arena`; no son extrapolables a vídeo real ni a benchmarks externos.
- Los entornos incluidos (`arena`, `pong`, `balls`) son sintéticos y de 64 px, lo que limita severamente la generalización a dominios reales.
- El autor advierte explícitamente que la configuración `champion` no es una reivindicación de estado del arte y que debe publicarse primero un checkpoint entrenado con su informe held-out.
- No se especifica licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue productivo.
- No se documentan sesgos, pero al operar sobre vídeo sintético generado por el propio pipeline, cualquier sesgo procede de la distribución de los entornos incluidos.
- Riesgo de alucinación en el sentido de divergencia del modelo de dinámica: los sueños en bucle abierto acumulan error a medida que crece el horizonte, aunque en el conjunto evaluado la diferencia entre tokenizador y sueño es mínima (0,001 en PSNR).
- El proyecto no soporta idiomas ni texto; no es adecuado para tareas de NLP, tool calling o agentes basados en lenguaje.
- Dependencia exclusiva de MLX y Apple Silicon: no hay soporte documentado para CUDA, lo que restringe su uso en clústeres de GPU convencionales.
- El repositorio registra 0 descargas y 0 likes, sin historial de validación por parte de la comunidad.
- La fecha de creación (2026-09-06) y de actualización (2026-11-17) indican un proyecto muy reciente y con una única release publicada (`v0.2.0`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shubhxho/visionary-mlx
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
