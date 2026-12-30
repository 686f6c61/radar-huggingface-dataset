# rubenfb23/bretema-v23-minigolfo-s101

## Resumen

Bretema v2.3 · Minigolfo · semilla 101 es un transformer causal de 97.743.874 parámetros entrenado desde cero por el usuario rubenfb23. El modelo se distribuye bajo la librería `transformers` con código propio (`custom_code`) y está orientado a la predicción de texto en cuatro lenguas peninsulares: castellano, catalán, gallego y euskera.

El modelo emplea un esquema de memoria de entrada poco convencional: cada pareja de tokens se representa mediante dos índices, uno por tabla, y la recuperación incorpora contexto anterior. El entrenamiento, según la model card, se realizó con 500 millones de predicciones sobre el conjunto `rubenfb23/parametro-golfo-train`, con ponderación progresiva de las fuentes y un único corte final (`ck_100`) que usa la media móvil de pesos.

Es relevante porque documenta una receta de entrenamiento reproducible (enlaces a repositorio de implementación y datos) y porque cubre las cuatro lenguas oficiales peninsulares en un mismo checkpoint. No obstante, no dispone de ajuste conversacional, no tiene licencia declarada y su evaluación se limita a lm-eval 0.4.13 con ventana de 1.000 tokens.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con memoria de entrada por dos tablas de índices (cada pareja de tokens se representa con dos índices) |
| Parámetros totales | 97.743.874 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; la evaluación usa ventana de 1.000 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | no disponible |
| Formato de pesos | safetensors, con código de inferencia y tokenizador propios (`custom_code`) |

## Arquitectura y entrenamiento

Se trata de un transformer causal de 97.743.874 parámetros entrenado desde cero. La innovación principal reside en la mecánica de memoria de entrada: cada pareja de tokens se indexa mediante dos índices, uno por tabla, y la fase de recuperación incorpora el contexto anterior. Esto implica un código de inferencia propio (`custom_code`) que debe ejecutarse con `trust_remote_code=True` una vez revisada la revisión elegida.

El entrenamiento se realizó sobre el dataset `rubenfb23/parametro-golfo-train` con 500 millones de predicciones y ponderación progresiva de las fuentes. La ejecución usa una sola semilla y produce cinco cortes que aplican la media móvil de pesos; el corte publicado como modelo final es `ck_100`. No se documentan fases de RLHF, DPO ni SFT. La evaluación se realizó con lm-eval 0.4.13 sobre Transformers 4.57.6, ventana de 1.000 tokens y prefijo 1.

## Capacidades

- Predicción causal de texto (language modelling): sirve para puntuar secuencias causales sin relleno o con relleno a la derecha.
- Cobertura multilingüe en castellano, catalán, gallego y euskera.
- Model scoring en evaluación con lm-eval.
- No dispone de ajuste conversacional, según la propia model card.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio, matemáticas ni generación de código específica.

## Casos de uso

- Evaluación lingüística peninsular: usar el modelo para calcular perplejidad o log-likelihood de frases en es, ca, gl y eu en estudios comparativos de coverage o calidad de corpus.
- Detección de anomalías en texto generado: como modelo de scoring, puntuar secuencias para señalar fragmentos con baja probabilidad en pipelines de control de calidad de datos.
- Filtrado de datasets: clasificar muestras de un corpus multilingüe según su probabilidad bajo el modelo, descartando las que queden por debajo de un umbral.
- Investigación en arquitecturas con memoria indexada: utiliza la implementación de doble tabla de índices y recuperación con contexto como punto de partida para experimentos de reproducibilidad y ablaciones.
- Demos de autocompletado con ventana corta (hasta 1.000 tokens): el modelo permite construir prototipos de predicción secuencial en entornos controlados.
- Benchmarking de alternativas en lenguas minorizadas: sirve como línea base de 97,7 M de parámetros frente a modelos más grandes en catalán, gallego y euskera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica la configuración de evaluación (lm-eval 0.4.13, Transformers 4.57.6, ventana de 1.000 tokens y prefijo 1), sin cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 97,7 M de parámetros, el peso en fp16 ronda los 0,2 GB y en fp32 los 0,4 GB, a lo que hay que sumar el overhead de activaciones y del código `custom_code`.
- El repositorio ocupa 2,0 GB en su totalidad (pesos y ficheros auxiliares de los cortes), pero el checkpoint individual es mucho menor.
- GPU recomendadas: cualquier GPU con al menos ~1-2 GB de VRAM libre debería bastar para inferencia en fp16/fp32; no se documentan recomendaciones del autor.
- Cabe en GPU de consumo (RTX 3060, RTX 4090, etc.) y en CPU, dada la escala de parámetros.
- Opciones de despliegue: la model card indica `transformers` con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. Los tags incluyen `endpoints_compatible`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye cifras de rendimiento ni menciones a modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- El propio autor advierte que el modelo está destinado a investigación sobre predicción de texto y carece de ajuste conversacional.
- No se declara licencia en el repositorio; antes de cualquier uso comercial es imprescindible consultar el README del proyecto de datos y atribuciones enlazado.
- Es necesario revisar el código de la revisión elegida antes de activar `trust_remote_code=True` y ejecutarlo en un entorno aislado sin red.
- La evaluación se realizó con una única semilla y sin benchmarks publicados, por lo que el rendimiento real no está acreditado.
- La ventana de evaluación es de 1.000 tokens; no hay información sobre contexto más largo.
- No se documentan sesgos ni tasas de alucinación; el modelo únicamente realiza puntuación causal.
- Riesgo de alucinación no aplicable al uso principal (scoring), pero relevante si se usa para generación libre sin ajuste.
- Cobertura idiomática limitada a es, ca, gl y eu; no se documenta comportamiento en otras lenguas.

## Enlaces

- Hugging Face: https://huggingface.co/rubenfb23/bretema-v23-minigolfo-s101
- Dataset: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- Implementación y receta: https://github.com/cervanteslabs/parametro-golfo/tree/80f83e5567becef4fee8634db95c97c8fe7edfe6/bretema
- Datos y atribuciones (licencia y contribuciones): https://github.com/cervanteslabs/parametro-golfo/blob/80f83e5567becef4fee8634db95c97c8fe7edfe6/README.md#licencia-y-contribuciones
