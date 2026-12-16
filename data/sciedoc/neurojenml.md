# sciedoc/neurojenml

## Resumen

NeuroJenML es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario sciedoc sobre el modelo base google/medgemma-4b-it, un modelo multimodal médico de Google de aproximadamente 4.000 millones de parámetros. El adaptador está diseñado específicamente para predecir patología central (cerebral) a partir de hallazgos periféricos de la enfermedad de Alzheimer, según indica la propia model card del autor.

El repositorio tiene un tamaño de 1,8 GB, está etiquetado con las categorías alzheimers, systemic-ad, medgemma, lora y adapter, y se distribuye en formato PEFT con pesos safetensors. Se trata de un ajuste supervisado (SFT) realizado durante 2 épocas sobre 2.553 ejemplos, con una pérdida de entrenamiento de 0,1391 y una pérdida de validación de aproximadamente 0,1310.

Su relevancia radica en que ejemplifica el patrón habitual de especialización de modelos médicos abiertos mediante adaptadores de bajo rango: permite reutilizar un modelo base de 4B parámetros con capacidades médicas y añadir una tarea clínica concreta sin necesidad de reentrenar el modelo completo, reduciendo el coste computacional y el almacenamiento. No obstante, la información pública disponible es muy limitada (sin licencia declarada, sin idiomas declarados, sin benchmarks y sin pipeline especificado), por lo que debe evaluarse con cautela antes de cualquier uso clínico o en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (base: google/medgemma-4b-it) |
| Parametros totales | No disponible para el adaptador; el modelo base MedGemma-4B-it tiene aproximadamente 4.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no declarada en la ficha) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT / LoRA) |
| Configuracion LoRA | r=16, alpha=32, scaling=2.0x |
| Modelo base | google/medgemma-4b-it |
| Tamano del repositorio | 1,8 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

NeuroJenML no es un modelo completo, sino un adaptador LoRA de rango 16 y alpha 32 (factor de escalado 2,0x) acoplado a google/medgemma-4b-it. El modelo base MedGemma-4B-it es un transformer multimodal de aproximadamente 4.000 millones de parámetros orientado a tareas médicas, desarrollado por Google. El adaptador modifica un subconjunto de pesos del modelo base mediante matrices de bajo rango, lo que permite especializarlo en una tarea clínica concreta manteniendo intacta la mayor parte de las capacidades del modelo original.

El entrenamiento fue un ajuste supervisado (SFT) de 2 épocas sobre 2.553 ejemplos, con una pérdida de entrenamiento final de 0,1391 y una pérdida de validación de 0,130963534116745. La tarea declarada es predecir patología central a partir de hallazgos periféricos de Alzheimer (etiquetas alzheimers y systemic-ad). No se dispone de información sobre la composición del dataset, el origen de los datos, si hubo técnicas de alineación como RLHF o DPO, ni sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal. Tampoco se especifica si el adaptador afecta a las capas de visión del modelo base o únicamente a las capas de lenguaje.

## Capacidades

- Predicción de patología central (cerebral) a partir de hallazgos periféricos de la enfermedad de Alzheimer, según la tarea declarada por el autor.
- Hereda las capacidades del modelo base google/medgemma-4b-it, orientado a aplicaciones médicas y multimodalidad (texto e imagen), aunque la ficha no detalla qué capacidades concretas del base se conservan tras el ajuste.
- Generación de texto en el dominio médico, sujeto a la evaluación del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles; el modelo base es multimodal, pero el adaptador no documenta qué modalidades utiliza.

## Casos de uso

- Investigación en biomarcadores de Alzheimer: el adaptador puede emplearse para explorar la relación entre hallazgos periféricos (por ejemplo, marcadores en sangre o en otras regiones) y patología central, como apoyo a estudios retrospectivos sobre datos anonimizados.
- Apoyo a la estratificación de pacientes en estudios clínicos: permite generar predicciones preliminares sobre patología central a partir de datos periféricos para priorizar qué sujetos requieren confirmación con técnicas de imagen o biomarcadores invasivos.
- Prototipado de asistentes de investigación médica: al estar construido sobre MedGemma-4B-it, puede integrarse en pipelines de análisis de literatura y datos clínicos con un coste de despliegue reducido gracias a sus 4B parámetros.
- Evaluación comparativa de adaptadores LoRA en dominio médico: sirve como caso de estudio reproducible (configuración r=16, alpha=32, 2.553 ejemplos, 2 épocas) para investigar el efecto del ajuste de bajo rango en tareas de predicción clínica.
- Experimentación académica con modelos médicos abiertos: investigadores pueden cargar el adaptador sobre el modelo base con la librería PEFT para reproducir o ampliar el ajuste con nuevos datos.
- Generación de hipótesis en neurociencia traslacional: el modelo puede ayudar a formular hipótesis sobre mecanismos sistémicos de la enfermedad de Alzheimer a partir de patrones en los datos de entrenamiento, siempre con supervisión experta.
- Despliegue en entornos con recursos limitados: al ser un adaptador de 1,8 GB sobre un modelo de 4B, puede servirse en una única GPU consumer con cuantización del modelo base, facilitando pruebas de concepto en laboratorios sin infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la pérdida de entrenamiento (0,1391) y la pérdida de validación (aproximadamente 0,1310), que no son comparables con métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, el modelo base de 4B parámetros en precisión completa (fp16/bf16) requiere aproximadamente 8-10 GB de VRAM, y en cuantización de 4 bits alrededor de 3-4 GB, más el overhead del adaptador LoRA (1,8 GB en disco).
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo base, cabría en GPUs consumer como RTX 4090 (24 GB) o RTX 3090 (24 GB) en fp16, y en GPUs de menor VRAM (RTX 4060 Ti 16 GB, RTX 4070 12 GB) con cuantización.
- Cabe en GPU consumer: sí, previsiblemente, con cuantización del modelo base; no confirmado por el autor.
- Opciones de despliegue: la librería declarada es PEFT, por lo que el flujo natural es cargar el adaptador sobre google/medgemma-4b-it con transformers + peft. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; la integración con llama.cpp requeriría convertir el adaptador a GGUF, lo cual no está documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del adaptador que permitan una comparativa cuantitativa. A continuación se comparan características estructurales con alternativas de la misma categoría (adaptadores LoRA sobre modelos médicos de tamaño similar):

| Modelo | Parametros base | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sciedoc/neurojenml | ~4B (MedGemma-4B-it) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (62 descargas) |
| google/medgemma-4b-it (modelo base) | ~4B | No disponible en esta ficha | Benchmarks publicados por Google (no incluidos aquí) | No disponible en esta ficha | Hugging Face |
| Adaptadores LoRA médicos genéricos sobre Llama/Mistral 7B | ~7B | Variable según base | Variable, sin benchmarks en esta ficha | Variable | Hugging Face |

La comparativa cuantitativa con alternativas concretas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del adaptador ni las restricciones de uso comercial; debe consultarse la licencia del modelo base google/medgemma-4b-it antes de cualquier uso.
- Ausencia de benchmarks: no hay métricas de evaluación clínica ni de rendimiento general, por lo que no es posible verificar la calidad de las predicciones.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar predicciones o explicaciones plausibles pero incorrectas; en un contexto médico esto es especialmente crítico.
- Tarea clínica sensible: el modelo predice patología central a partir de hallazgos periféricos de Alzheimer; no debe usarse como herramienta diagnóstica sin validación clínica prospectiva y supervisión médica.
- Dataset de entrenamiento no documentado: se desconocen la procedencia, el tamaño real de la cohorte, la composición demográfica y los posibles sesgos de los 2.553 ejemplos utilizados.
- Idiomas no declarados: no se garantiza el rendimiento en castellano ni en otros idiomas distintos del inglés.
- Contexto no documentado: la longitud de contexto efectiva depende del modelo base y no se detalla en la ficha.
- Uso responsable: al tratarse de un adaptador de investigación con 62 descargas y 0 likes, no hay evidencia de validación por parte de la comunidad; debe considerarse experimental.
- Posible sobreajuste: la pérdida de entrenamiento (0,1391) y la de validación (0,1310) son muy cercanas, lo que sugiere un ajuste razonable, pero con solo 2 épocas y sin métricas clínicas no puede descartarse un rendimiento limitado en datos fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/sciedoc/neurojenml
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Librería PEFT: https://huggingface.co/docs/peft
