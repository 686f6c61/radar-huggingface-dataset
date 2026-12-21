# OrangeJuicy/mind-eeg

## Resumen

MIND-EEG es un modelo fundacional de electroencefalografía (EEG) desarrollado por OrangeJuicy, orientado a la extracción de representaciones (feature extraction) a partir de señales EEG. Se ha preentrenado con aproximadamente 800.000 horas de registros procedentes de 353 conjuntos de datos heterogéneos, lo que lo convierte en uno de los modelos de EEG a mayor escala publicados hasta la fecha.

La arquitectura es un transformer con encoder, atención de pooling y decoder, disponible en cuatro variantes (Tiny, Small, Base y Large) que van de 384 a 640 dimensiones ocultas y de 10 a 22 capas. El modelo representa los electrodos en un sistema de coordenadas craneal compartido y codifica el tiempo de los parches en segundos, lo que facilita el entrenamiento y la inferencia sobre montajes de canales muy distintos, tanto unipolares como bipolares.

Es relevante ahora porque los modelos fundacionales en neurociencia están empezando a estandarizar tareas de decodificación y clasificación sobre EEG, y MIND-EEG ofrece pesos preentrenados listos para usar como backbone en investigación académica, con licencia CC BY-NC 4.0 y código MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con encoder, atención de pooling y decoder (representación de electrodos en coordenadas craneales compartidas y parches temporales en segundos) |
| Parámetros totales | No disponible (no se publica el número de parámetros; el repo ocupa 1,2 GB con los cuatro checkpoints) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo usa ventanas de 4 s a 200 Hz) |
| Tipos de cuantización | No disponible (los checkpoints se distribuyen en safetensors; no se mencionan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de señales EEG, no de texto) |
| Licencia | CC BY-NC 4.0 para los pesos; MIT para el código fuente |
| Formato de pesos | safetensors (un archivo por variante: mind-tiny, mind-small, mind-base, mind-large) |

Variantes publicadas:

| Variante | Hidden size | Cabezas de atención | Capas |
|---|---:|---:|---:|
| Tiny | 384 | 6 | 10 |
| Small | 384 | 6 | 22 |
| Base | 512 | 8 | 22 |
| Large | 640 | 10 | 22 |

## Arquitectura y entrenamiento

MIND-EEG es un transformer de tipo encoder-decoder diseñado específicamente para EEG. El encoder proyecta los electrodos a un sistema de coordenadas craneal compartido, de modo que el modelo puede ingerir montajes con nombres de canal distintos y tanto configuraciones unipolares como bipolares. La componente temporal se codifica en segundos (no en índices de muestra), lo que desacopla la representación de la frecuencia de muestreo. El modelo incluye además una consulta de atención para pooling, un decoder y un token de máscara, lo que sugiere un objetivo de entrenamiento de tipo enmascarado o auto-supervisado sobre parches de señal.

El preentrenamiento se llevó a cabo sobre aproximadamente 800.000 horas de registros EEG procedentes de 353 conjuntos de datos heterogéneos. No se ha publicado información sobre el número exacto de tokens, la composición detallada del dataset ni si se aplicaron fases de RLHF, DPO o ajuste supervisado adicional. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Extracción de características (feature extraction) a partir de ventanas de EEG: devuelve un vector por ventana (por ejemplo, `[1, 512]` para la variante Base) y tokens por parche (por ejemplo, `[1, 12, 512]`).
- Manejo de nombres de canal unipolares y bipolares, con representación de electrodos en coordenadas craneales compartidas.
- Codificación temporal en segundos, independiente de la frecuencia de muestreo (el ejemplo usa 200 Hz con ventanas de 4 s).
- Aprendizaje de representaciones para tareas posteriores: el modelo no realiza clasificación por sí mismo; requiere una cabeza de predicción específica de la tarea.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, ni razonamiento multi-paso, ni capacidades multilingües en el sentido habitual.

## Casos de uso

- Clasificación de estados mentales o cognitivos: extraer características con MIND-EEG sobre ventanas de EEG y entrenar una cabeza de clasificación (por ejemplo, regresión logística o una MLP ligera) para distinguir estados de atención, relajación o carga cognitiva.
- Detección de eventos neurológicos: usar los tokens por parche como entrada a un modelo secuencial para detectar crisis epilépticas o artefactos en registros continuos, aprovechando la ventana de contexto del transformer.
- Decodificación de interfaces cerebro-máquina (BCI): emplear las representaciones del encoder como backbone congelado y ajustar una cabeza específica para tareas de imaginación motora o control de dispositivos.
- Estandarización de pipelines heterogéneos: al soportar nombres de canal unipolares y bipolares y codificar el tiempo en segundos, el modelo permite procesar registros de distintos laboratorios y frecuencias de muestreo sin reentrenar el encoder.
- Investigación en neurociencia computacional: obtener embeddings de EEG para análisis de similitud entre sujetos, agrupamiento de registros o estudios de transferencia entre datasets.
- Preentrenamiento y fine-tuning de modelos downstream: utilizar los cuatro checkpoints (Tiny a Large) como inicialización para tareas con pocos datos etiquetados, seleccionando la variante según el presupuesto de cómputo.
- Evaluación de calidad de señal: las representaciones pueden alimentar detectores de artefactos o de canales corruptos en pipelines de preprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio completo ocupa 1,2 GB con los cuatro checkpoints; cada variante individual es sustancialmente menor. La variante Base (hidden size 512, 22 capas) es la usada en el ejemplo oficial.
- GPU recomendadas: no se especifican. Por el tamaño de los checkpoints, caben en GPUs de consumo (por ejemplo, RTX 3090 o RTX 4090) y en GPUs de datacenter (A100, H100) sin problema; no se han publicado requisitos concretos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con varios GB de VRAM, dado el tamaño del repo (1,2 GB para los cuatro checkpoints).
- Opciones de despliegue: el ejemplo oficial usa PyTorch (`torch.inference_mode()`) con la clase `MIND` del directorio fuente y pesos safetensors descargados con la CLI de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de EEG).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, MIND-EEG se posiciona como modelo fundacional de EEG preentrenado a gran escala (800.000 horas, 353 datasets), pero no se dispone de cifras de parámetros, contexto ni rendimiento de alternativas para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: los pesos preentrenados solo pueden usarse para investigación académica y fines no comerciales. El uso comercial requiere contactar con el equipo de investigación para obtener una licencia separada. El código fuente es MIT.
- El modelo no realiza clasificación por sí mismo: produce características y tokens; es necesario añadir una cabeza de predicción específica de la tarea.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa pública del rendimiento en tareas downstream.
- No se documenta el número exacto de parámetros ni la composición detallada del dataset de entrenamiento, lo que dificulta evaluar sesgos y cobertura.
- Al entrenarse sobre 353 datasets heterogéneos, pueden existir sesgos asociados a la sobrerrepresentación de ciertos montajes, poblaciones o protocolos de registro; no se detallan análisis de sesgo.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de representaciones poco fiables en señales fuera de la distribución de entrenamiento (frecuencias de muestreo, montajes o artefactos no vistos).
- No se especifican limitaciones de longitud de contexto ni de idioma (no es un modelo de texto).
- La información sobre cuantización y despliegue en producción es escasa; no hay guías publicadas para servir el modelo a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrangeJuicy/mind-eeg
- Paper: https://arxiv.org/abs/2612.24072
- Página del proyecto: https://mind.eeg.fm/
- Checkpoint Tiny: https://huggingface.co/OrangeJuicy/mind-eeg/resolve/main/mind-tiny.safetensors
- Checkpoint Small: https://huggingface.co/OrangeJuicy/mind-eeg/resolve/main/mind-small.safetensors
- Checkpoint Base: https://huggingface.co/OrangeJuicy/mind-eeg/resolve/main/mind-base.safetensors
- Checkpoint Large: https://huggingface.co/OrangeJuicy/mind-eeg/resolve/main/mind-large.safetensors
- Configuración: https://huggingface.co/OrangeJuicy/mind-eeg/blob/main/config.json
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Licencia MIT: https://opensource.org/license/mit
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
