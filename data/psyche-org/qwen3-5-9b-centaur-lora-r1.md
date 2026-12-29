# psyche-org/qwen3.5-9b-centaur-lora-r1

## Resumen

`qwen3.5-9b-centaur-lora-r1` es un adaptador LoRA publicado por `psyche-org` sobre el modelo base `Qwen/Qwen3.5-9B-Base` (revisión `68c46c4b3498877f3ef123c856ecfde50c39f404`). Su objetivo no es la generación de texto genérica, sino predecir respuestas humanas en experimentos de conducta: se ha entrenado durante una época sobre el conjunto `psyche-org/centaur-psych-101-matched`, compuesto por 60.077 transcripciones en las que la respuesta del participante se marca con el literal `<<response>>` y la pérdida se calcula únicamente sobre esos tokens de respuesta.

El adaptador forma parte de una curva de escala: la misma receta se aplica a conjuntos de entrenamiento anidados (R1, R2 y R3) y a varios tamaños de modelo. El entrenamiento consumió 521.968.856 tokens en total, de los cuales 24.192.613 corresponden a tokens de respuesta y 10.662.688 a respuestas individuales, lo que da una media de unos 2,27 tokens por respuesta, coherente con respuestas cortas de laboratorio.

Es relevante ahora porque publica no solo los pesos finales, sino siete instantáneas intermedias por umbral de tokens (de 5M a 500M) junto con el manifiesto de entrenamiento y una auditoría del run, lo que permite estudiar el escalado de la adaptación con mucha granularidad y reproducir el proceso paso a paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer causal Qwen3.5-9B-Base; rango 64, alpha 64, rsLoRA activado, dropout 0, 10 tipos de modulo objetivo |
| Parametros totales | No disponible de forma explícita; el modelo base es de 9B y el adaptador LoRA se almacena aparte (repo de 5,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 131.072 tokens por transcripción durante el entrenamiento; la ventana de inferencia depende del modelo base |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); también incluye tokenizer |
| Modelo base | Qwen/Qwen3.5-9B-Base (revision 68c46c4b3498877f3ef123c856ecfde50c39f404) |
| Conjunto de datos | psyche-org/centaur-psych-101-matched (revision acad8238816cbdb20ec70aa5b88f0389e51622b0), 60.077 transcripciones |
| Optimizador | 1.878 pasos, acumulación de gradiente 32, micro-batch 1, lr 5e-05 con schedule lineal y 94 pasos de warm-up, semilla 3407 |
| Tokens de entrenamiento | 521.968.856 totales (24.192.613 de respuesta, 10.662.688 respuestas) |
| Normalización de loss | Por paso (step) |
| Instantáneas | tokens-5M, 10M, 20M, 50M, 100M, 200M y 500M (subcarpetas en `snapshots/`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 64 añadido a 10 tipos de módulo del modelo base Qwen3.5-9B-Base. La configuración activa rsLoRA, fija alpha igual a rango (64) y desactiva el dropout. El adaptador se entrenó durante una época completa con una tasa de aprendizaje de 5e-05, programación lineal y 94 pasos de calentamiento, con acumulación de gradiente de 32 y micro-batch de 1, lo que da un total de 1.878 pasos de optimizador con semilla 3407.

El dato distintivo del entrenamiento es el enmascarado de la pérdida: en cada transcripción se marca la respuesta humana con el literal `<<response>>` y solo se computa la pérdida sobre los tokens que siguen a esa marca. El contexto admitido llega hasta 131.072 tokens por transcripción, aunque el volumen medio de respuesta es muy reducido (unos 2,3 tokens). No se documenta RLHF ni DPO, ni innovaciones de decodificación como decodificación especulativa o atención lineal; el manifiesto completo se encuentra en `training-manifest.json` y la auditoría en `train-audit.json`.

## Capacidades

- Generación de texto condicionada a transcripciones experimentales largas (hasta 131.072 tokens de contexto en entrenamiento).
- Predicción de respuestas humanas en experimentos de conducta, con el formato de salida marcado por `<<response>>`.
- Ajuste fino de bajo coste sobre Qwen3.5-9B-Base, aplicable mediante PEFT sin recargar el modelo base completo.
- Capacidad de recuperación intermedia: siete instantáneas que permiten evaluar el rendimiento en función de los tokens consumidos (de 5M a 500M).
- Hereda las capacidades del modelo base Qwen3.5-9B-Base (generación autoregresiva), aunque no se documentan explícitamente tool calling, agentes, capacidades multilingües ni modos de razonamiento específicos para este adaptador.
- Reproducibilidad completa gracias al manifiesto de entrenamiento y la auditoría del run.

## Casos de uso

- Investigación en psicología computacional: usar el adaptador para predecir la respuesta de un participante hipotético dada una transcripción de experimento, permitiendo comparar predicciones del modelo con datos humanos reales del conjunto `centaur-psych-101-matched`.
- Ajuste de hipótesis conductuales: integrar el adaptador en pipelines de análisis para generar respuestas sintéticas ante estímulos experimentales y contrastarlas con las observaciones reales de 60.077 transcripciones.
- Estudio de escalado (scaling laws): emplear las instantáneas `tokens-5M`, `100M` y `500M` para analizar cómo mejora la capacidad predictiva con más datos, dado el diseño de curva de escala con conjuntos anidados R1, R2 y R3.
- Simulación de entornos experimentales: construir un agente que responda ante transcripciones largas (hasta 131.072 tokens) en lugar de participantes humanos, útil para prevalidar diseños de experimento antes de reclutar sujetos.
- Análisis de sesgo y sensibilidad a estímulos: al entrenar solo sobre tokens de respuesta, el adaptador puede usarse para medir cómo varía la predicción ante cambios mínimos en el contexto de la transcripción.
- Reproducibilidad y auditoría de experimentos: reentrenar con el mismo manifiesto (`training-manifest.json`) y semilla 3407 para verificar resultados en estudios con requisitos de replicación estricta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el modelo base: el adaptador LoRA añade muy poca memoria sobre los 9B del modelo base; en precisión bf16 se estima una huella de peso en torno a 18 GB, y en cuantización de 4 bits en torno a 5-6 GB (estimación orientativa, no publicada por el autor).
- El adaptador en sí ocupa parte del repositorio de 5,2 GB, pero se carga como pesos adicionales sobre el base; la memoria dominante es la del modelo Qwen3.5-9B-Base.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en bf16 y contextos largos; RTX 4090 (24 GB) como opción consumer viable en bf16 con margen ajustado; cuantización para tarjetas de 16 GB y superiores.
- Opciones de despliegue: requiere PEFT sobre `Qwen3_5ForCausalLM` con Transformers; también es compatible con vLLM y TGI mediante carga de adaptadores LoRA si la integración del base lo permite; la conversión a GGUF no está documentada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | qwen3.5-9b-centaur-lora-r1 | Qwen/Qwen3.5-9B-Base | Otros adaptadores LoRA de psyche-org (R2, R3, otros tamaños) |
|---|---|---|---|
| Tipo | Adaptador LoRA sobre base | Modelo base | Adaptadores LoRA equivalentes |
| Parámetros base | 9B (heredados) | 9B | Varios tamaños (no detallados) |
| Contexto | Hasta 131.072 tokens en entrenamiento | Depende del modelo base | Depende del modelo base |
| Licencia | No disponible | No disponible en la ficha | No disponible |
| Uso previsto | Predicción de respuestas humanas | Generación general | Mismos conjuntos anidados R2/R3 |

La información disponible no permite comparar con modelos de la misma categoría fuera de la familia psyche-org; no hay datos de benchmarks ni de licencia de los componentes para una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo base Qwen3.5-9B-Base puede arrastrar sus propios sesgos y el adaptador los hereda.
- Riesgo de alucinación: siendo un modelo de 9B de propósito general adaptado a respuestas cortas, puede generar respuestas plausibles pero incorrectas si se solicita contenido fuera del dominio conductual.
- El formato de salida depende de la marca `<<response>>`; fuera de ese protocolo de entrenamiento el comportamiento no está garantizado.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el contexto depende enteramente del modelo base y no hay verificación publicada de generalización a contextos más allá de 131.072 tokens.
- Restricciones de licencia: la licencia no está disponible, lo que impide asumir uso comercial sin consultar al autor y al modelo base.
- El repositorio tiene 0 descargas y 0 likes, y solo un commit de creación; es un artefacto muy reciente y sin validación externa.
- Las instantáneas intermedias pueden no estar evaluadas y su calidad varía según los tokens consumidos; no se debe asumir que la instantánea final sea la mejor para todas las métricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psyche-org/qwen3.5-9b-centaur-lora-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Conjunto de datos: https://huggingface.co/datasets/psyche-org/centaur-psych-101-matched
- Organización: https://huggingface.co/psyche-org
