# Neurips-2026-MLIntern-Repro/sdflow-energy

## Resumen

SDFlow Energy es un checkpoint de generación de series temporales multivariantes entrenado desde cero como parte de una reproducción independiente de la Tabla 2 del artículo SDFlow (Similarity-Driven Flow Matching for Time Series Generation). Lo publica el colectivo Neurips-2026-MLIntern-Repro y no proviene de los autores originales del paper: son pesos nuevos, entrenados con la implementación de referencia fijada en un commit concreto. El modelo genera secuencias sintéticas incondicionales de 256 pasos temporales y 28 canales, correspondientes al conjunto de datos Energy (Appliances Energy Prediction, UCI), en el espacio normalizado min-max del entrenamiento.

Técnicamente no es un transformer autoregresivo ni un modelo de lenguaje: es un prior de flow matching (SDFlow) que opera sobre un banco latente aprendido y se acopla a un tokenizador VQ-VAE congelado de 512 entradas de codebook. El sampler parte de una estimación KDE sobre el banco latente y realiza 20 pasos de integración antes de seleccionar códigos y decodificarlos a la serie final. No acepta prompts, no tiene ventana de contexto ni serie de condicionamiento, y no es un `AutoModel` de Transformers.

Su relevancia es fundamentalmente metodológica: sirve para inspeccionar o repetir la pata de generación del experimento Energy, estudiar secuencias multivariantes sintéticas del mismo dominio y verificar la reproducibilidad de los resultados publicados. El repositorio ocupa 0,7 GB y contiene dos ficheros de pesos (`flow.pth` y `tokenizer.pth`) que deben usarse conjuntamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SDFlow (similarity-driven flow matching) sobre latentes discretos de un VQ-VAE |
| Parametros totales | no disponible (el prior usa vocabulario de 19480, d_model 1024, 3 capas, 16 cabezas, rank 1024) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; genera secuencias fijas de 256 pasos x 28 canales |
| Tipos de cuantizacion | no disponible (pesos en fp32 PyTorch, sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | no aplica (modelo numerico de series temporales) |
| Licencia | no declarada para los pesos; datos de origen CC BY 4.0 |
| Formato de pesos | PyTorch state dict (`.pth`): `flow.pth` y `tokenizer.pth` |

## Arquitectura y entrenamiento

El modelo combina dos componentes. Por un lado, un VQ-VAE con cuantizador `ema_reset_sim` y codebook de 512 entradas que comprime cada ventana de 256x28 en una secuencia de 64 códigos latentes. Por otro, un prior SDFlow que modela la distribución de esos códigos mediante flow matching guiado por similitud, con un banco latente aprendido (`flow.U`) que el sampler utiliza como base para una estimación KDE con `bandwidth_factor=0.001`. La generación parte de esa KDE, integra 20 pasos con temperatura 0,9, selecciona códigos y los decodifica con el VQ-VAE emparejado.

El entrenamiento se realizó desde cero con la implementación de los autores en el commit `04796a0cc37257731e7a630142fec014bf71afda`, sobre una NVIDIA A100 de 40 GB por worker en Modal. El VQ-VAE usó semilla 123 y 101.000 actualizaciones; el prior SDFlow usó semilla 42 (primera semilla prefijada, no seleccionada por puntuación) y 100.000 actualizaciones. Los datos provienen del CSV Energy de Candanedo (2017) alojado en el Space de reproducción: 19.480 ventanas solapadas, escalado min-max por canal ajustado sobre la totalidad de la entrada, sin columna de fecha y con algunos valores redondeados respecto al original de UCI.

## Capacidades

- Generación incondicional de series temporales multivariantes sintéticas con forma `[batch, 256, 28]`.
- Producción de secuencias en el espacio normalizado min-max del entrenamiento (no en unidades físicas).
- Muestreo estocástico controlable mediante temperatura y número de pasos de integración (20 en la receta publicada).
- Reproducción determinista con semilla fija (`torch.manual_seed(1042)` en el ejemplo de la model card).
- Inspección del banco latente aprendido y del prior KDE para análisis de la distribución generada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.
- No admite prompts, condicionamiento por serie histórica ni forecasting.

## Casos de uso

- Reproducción de experimentos: ejecutar la pata Energy de la reproducción de la Tabla 2 con los mismos pesos y semilla para verificar los números publicados en el Space asociado.
- Estudio de flow matching sobre latentes discretos: analizar cómo el prior SDFlow modela la distribución de códigos VQ-VAE y cómo afecta el KDE inicial a la diversidad de las muestras.
- Generación de datos sintéticos para aumento de datos: producir ventanas adicionales de 256x28 en el dominio Energy para entrenar o validar modelos secundarios, teniendo en cuenta que la salida está en escala normalizada.
- Análisis de privacidad diferencial empírica: comparar estadísticos de las series sintéticas con las reales para estimar cuánta información del dataset original retiene el generador.
- Docencia y divulgación: ilustrar pipelines completos de generación de series temporales (tokenizador + prior + sampler) con un caso reproducible y de tamaño manejable.
- Investigación en evaluación de generadores: usar el checkpoint como línea base en estudios comparativos de métricas (NTC, NCT, discriminadores TS2Vec) frente a otros métodos de generación.
- Verificación de infraestructura: probar recetas de despliegue en CUDA o CPU con un modelo pequeño y bien delimitado antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card menciona una evaluación comparativa contra una ejecución SDformer-ar emparejada, con 19.480 secuencias generadas por método, tokenizador congelado compartido y un evaluador TS2Vec ajustado sobre las ventanas reales para cada disposición (NTC primaria, NCT diagnóstica). Sin embargo, no se incluyen los valores numéricos de esas métricas en la información disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo pesa 0,7 GB en fp32, por lo que la inferencia cabe holgadamente en GPUs de 8 GB o menos.
- GPU recomendadas: cualquier GPU CUDA con al menos 4-8 GB; el entrenamiento se realizó en A100 40 GB, pero la inferencia es mucho más ligera.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; también se ejecutó un smoke test en CPU con el camino de 20 pasos.
- Opciones de despliegue: PyTorch nativo con la implementación upstream de SDFlow; no hay soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del hardware y del tamaño de batch. El smoke test en CPU generó una muestra finita con la forma documentada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDFlow Energy (este) | Flow matching + VQ-VAE | no disponible | 256x28 fijo | no declarada | Hugging Face |
| SDformer-ar (referencia del paper) | Transformer autorregresivo sobre latentes | no disponible | 256x28 fijo | no disponible | Implementación de los autores |
| TimeGAN | GAN recurrente | no disponible | series multivariantes | no disponible | Repositorios académicos |
| Diffusion-TS | Difusión | no disponible | series multivariantes | no disponible | Repositorios académicos |

La comparación cuantitativa con estas alternativas no está disponible en la información proporcionada; la model card solo reporta la comparación interna contra SDformer-ar sin cifras.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no acepta prompts y no tiene ventana de contexto.
- Genera exclusivamente series incondicionales de 256x28 en escala min-max; no sirve para forecasting ni para condicionar sobre historia observada.
- Las salidas no están garantizadas dentro de [0, 1] pese al escalado de entrenamiento, y no están en unidades físicas.
- Solo válido para el dominio Energy de UCI; no generaliza a otros datasets sin reentrenamiento.
- Los pesos no declaran licencia propia; la licencia CC BY 4.0 del CSV de origen no se extiende a los pesos ni al código upstream.
- Requiere cargar conjuntamente `flow.pth` y `tokenizer.pth`; mezclar con otro tokenizador cambia el codebook y el decodificador.
- El smoke test en CPU evitó la asignación CUDA-only del cuantizador upstream; la receta CUDA no fue validada en la release.
- Reproducir las puntuaciones del paper exige el protocolo de evaluación completo, no solo la generación.
- Riesgo de memorización parcial del dataset de entrenamiento al ser un generador entrenado sobre 19.480 ventanas; conviene auditar antes de usar las muestras como datos sintéticos publicables.
- No se han publicado análisis de sesgos ni de robustez fuera del dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/sdflow-energy
- Space de reproducción de la Tabla 2: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/sdflow-table2
- Dataset Energy usado: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/sdflow-table2/resolve/main/datasets/energy_data.csv
- Implementación upstream de SDFlow: https://github.com/William-Liwei/SDFlow/tree/04796a0cc37257731e7a630142fec014bf71afda
- Entorno fijado del worker: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/sdflow-table2/blob/main/uv.lock
- Dataset original UCI Appliances Energy Prediction: https://doi.org/10.24432/C5VC8G
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
- arXiv del paper SDFlow: https://arxiv.org/abs/2605.05736
