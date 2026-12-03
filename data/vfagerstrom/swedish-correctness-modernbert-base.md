# vfagerstrom/swedish-correctness-modernbert-base

## Resumen

Swedish-correctness-modernbert-base es un modelo de deteccion de errores gramaticales en sueco desarrollado por Victor Fagerstrom. No es un modelo generativo, sino un sistema de puntuacion (scoring) que asigna a un texto sueco un valor continuo entre 0 y 1, donde los valores altos indican mayor correccion gramatical. Se construye sobre el encoder AI-Sweden-Models/ModernBERT-base, afinado por el autor para la tarea.

La arquitectura combina dos etapas: un encoder ModernBERT afinado con etiquetas binarias de correccion sobre el corpus DaLAJ-GED, seguido de un regresor de vectores de soporte (SVR) entrenado sobre los embeddings de frases de 382 ejemplos puntuados. El resultado se distribuye como pesos safetensors del encoder mas un fichero joblib con el SVR, y requiere ejecutar el codigo de prediccion del proyecto para obtener la puntuacion final.

Es relevante para tareas de evaluacion automatica de gramatica en sueco, filtrado de corpus y sistemas de correccion de texto, aunque su alcance es limitado: solo sueco, ventana de 256 tokens y un rendimiento moderado (Spearman 0,645, ROC-AUC 0,805 en la evaluacion publica de 120 ejemplos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base) + regresor SVR sobre embeddings |
| Parametros totales | 149.606.402 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens efectivos (el scorer trunca a los primeros 256 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16; no se documentan cuantizaciones) |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (encoder) + joblib (SVR) |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base de AI Sweden, un encoder transformer con atencion de contexto largo y optimizaciones de eficiencia. El autor lo afino durante una epoca sobre 35.523 frases de entrenamiento del corpus DaLAJ-GED con etiquetas binarias de correccion gramatical. Posteriormente congelo el encoder y ajusto un SVR sobre los embeddings de frase de 382 ejemplos puntuados proporcionados con la tarea; los otros 96 ejemplos se reservaron para validacion, manteniendo originales y variantes corruptas en el mismo split para evitar fuga de datos.

La innovacion principal es el enfoque en dos etapas: el encoder aporta una representacion semantica afinada a la deteccion de errores y el SVR mapea esa representacion a una puntuacion continua calibrada con ejemplos humanos. No hay RLHF ni DPO, al no ser un modelo generativo. El truncado a 256 tokens es una decision de diseno que limita el coste computacional pero tambien la cobertura de textos largos.

## Capacidades

- Puntuacion de correccion gramatical de texto sueco en escala continua 0-1.
- Deteccion implicita de errores gramaticales mediante puntuaciones bajas.
- Procesamiento por lotes de entradas JSONL con campos `id` y `text`.
- Salida estructurada que preserva el `id` y anade un campo `score`.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (vision, audio) ni de modo thinking.
- Monolingue: unicamente sueco.

## Casos de uso

- Evaluacion automatica de gramatica en ejercicios y examenes de sueco: el scorer asigna una puntuacion continua que permite ordenar respuestas de estudiantes y detectar las mas deficientes para revision humana.
- Filtrado de corpus web en sueco: procesar grandes volumenes de texto y descartar documentos con puntuaciones bajas antes de usarlos en entrenamiento de modelos mayores.
- Control de calidad en pipelines de traduccion automatica: puntuar las salidas en sueco para detectar traducciones con errores gramaticales y activar revision o reintento.
- Sistemas de correccion de texto en produccion: integrar el scorer como primera etapa de triaje que marca frases sospechosas para un corrector mas costoso o para revision humana.
- Investigacion linguistica: medir la calidad gramatical de corpus o de variantes generadas en estudios comparativos, con una metrica reproducible y barata de calcular.
- Deteccion de texto generado defectuoso: usar puntuaciones anormalmente bajas como senal de salidas de modelos de lenguaje con problemas gramaticales en sueco.
- Preprocesado de datasets para tareas downstream: limpiar pares de frases antes de entrenar modelos de traduccion o resumen en sueco.

## Benchmarks y rendimiento

Evaluacion publica sobre 120 ejemplos. Tiempos medidos en CPU de MacBook Air M2, incluyendo carga del modelo.

| Modelo | Spearman | ROC-AUC | Tiempo |
|---|---:|---:|---:|
| Baseline inicial | 0,528 | 0,783 | 11,3 s |
| ModernBERT-base afinado en DaLAJ + SVR | 0,645 | 0,805 | 6,0 s |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 149,6 M de parametros; el repo completo ocupa 0,6 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; el modelo cabe en CPU sin problema.
- Cabe en cualquier GPU consumer e incluso en CPU: los tiempos reportados (6,0 s para 120 ejemplos con carga incluida en un M2) confirman que la inferencia en CPU es viable.
- Opciones de despliegue: el proyecto proporciona `predict.py` con entrada/salida JSONL; al ser un encoder estandar, puede servirse con Transformers, Text Embeddings Inference (TEI) o exportarse a ONNX. No se documenta soporte nativo en vLLM, llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput: 6,0 s para 120 ejemplos en CPU M2 incluyendo carga; el coste marginal por ejemplo es muy bajo, adecuado para procesamiento por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Swedish-correctness-modernbert-base | 149,6 M | 256 tokens | Encoder + SVR, scoring 0-1 | Apache 2.0 |
| Baseline inicial (referencia de la evaluacion) | no disponible | no disponible | Scoring de referencia | no disponible |
| AI-Sweden-Models/ModernBERT-base | no disponible | no disponible | Encoder base sin afinar para GED | no disponible |

No se dispone de datos de otros modelos comparables de deteccion de errores gramaticales en sueco en la informacion proporcionada.

## Limitaciones y advertencias

- Solo procesa los primeros 256 tokens de cada entrada; los errores en la parte final de textos largos no se detectan.
- Puede asignar puntuaciones altas a texto con errores claros: el ejemplo documentado "Tåget har gick." obtiene 0,705 frente a una referencia publica de 0,35.
- Monolingue: no funciona con otros idiomas distintos del sueco.
- El rendimiento es moderado (Spearman 0,645), insuficiente para sustituir la revision humana en contextos de alta exigencia.
- Es un modelo de scoring, no generativo: no corrige texto ni explica los errores detectados.
- Requiere ejecutar el codigo del proyecto (`predict.py`) y cargar el fichero `graded-svr.joblib`; no basta con cargar los pesos safetensors del encoder.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantias de robustez en dominios distintos del corpus de entrenamiento.
- Riesgo de sesgo hacia el estilo y la variedad del corpus DaLAJ-GED, compuesto por ejercicios de aprendices de sueco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vfagerstrom/swedish-correctness-modernbert-base
- Modelo base: https://huggingface.co/AI-Sweden-Models/ModernBERT-base
- Dataset preparado: https://huggingface.co/datasets/vfagerstrom/dalaj-ged-swedish-correctness
- Release original de DaLAJ-GED: https://doi.org/10.23695/kxvz-tx42
- Codigo de prediccion y reproduccion: https://github.com/VictorFagerstrom/swedish_grammar_classifier
