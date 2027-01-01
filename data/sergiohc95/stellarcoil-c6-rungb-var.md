# SergioHC95/stellarcoil-c6-rungb-var

## Resumen

SergioHC95/stellarcoil-c6-rungb-var es un artefacto ONNX publicado en Hugging Face por el usuario SergioHC95, orientado a la librería o conjunto de datos `coilstellaration` y al diseño de bobinas de stellarators (dispositivos de confinamiento magnético para fusión). Según la model card, se trata de una variante concreta ("C6 Rung-B", formato "pure FP32 variable-shape single-pass") de una familia de modelos que predicen o generan configuraciones de bobinas con geometría variable.

El modelo declara soportar las pistas `fixed_shape` y `variable_shape`, y reporta métricas "verbatim DESC VAR" de 0.7400 en modo estricto y 0.9098 de media (Tight 0.5076), con un tiempo de proyección en Hugging Face de 0.265 ms. La model card destaca también una declaración de cumplimiento "clean-room" (`no_eval_training: true`), afirmando que no hubo exposición a los límites del split `eval` de `proxima-fusion/coilstellaration` durante entrenamiento, generación del profesor, calibración o selección.

Es relevante ahora porque la optimización de bobinas de stellarators es un problema computacionalmente costoso y de alto interés en fusión por confinamiento magnético; un artefacto ONNX ligero y de forma variable permite integrar la inferencia en bucles de optimización o diseño asistido por IA sin reentrenar. No obstante, la información pública disponible es muy escasa: el repositorio pesa 0.0 GB y no se detallan arquitectura, parámetros ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto ONNX; la model card no especifica arquitectura de red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el modelo trabaja sobre formas fijas o variables, no texto) |
| Tipos de cuantizacion | FP32 puro (0 INT8, segun la model card) |
| Idiomas soportados | no disponibles (modelo no lingüistico) |
| Licencia | no disponible |
| Formato de pesos | ONNX, con formas fijas y variables (`fixed_shape`, `variable_shape`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna (tipo de red, número de capas, canales o parámetros). Los únicos datos técnicos explícitos son que se exporta a ONNX en FP32 puro, sin cuantización INT8, en modo "single-pass", con una forma de entrada de referencia 512x960x4 y una opción `--accum-cells 4`. El nombre "C6 Rung-B" sugiere una variante de una configuración C6 (posible simetría hexagonal de las bobinas) y un nivel de "rung" o escalón dentro de una familia de checkpoints.

Respecto al entrenamiento, la model card únicamente declara que no hubo exposición a los límites del split `eval` de `proxima-fusion/coilstellaration` durante el entrenamiento, la generación del profesor, la calibración o la selección (`no_eval_training: true`). No se informa del número de tokens o ejemplos, la composición del dataset, ni si se empleó RLHF, DPO u otra técnica de ajuste. Tampoco se detalla ninguna innovación técnica más allá de la inferencia de forma variable en una sola pasada.

## Capacidades

- Predicción o generación de configuraciones de bobinas de stellarators en el dominio `coilstellaration`.
- Soporte de dos pistas de inferencia: forma fija (`fixed_shape`) y forma variable (`variable_shape`).
- Inferencia single-pass con acumulación de celdas configurable (`--accum-cells 4`).
- Ejecución en FP32 sin cuantización, orientada a máxima fidelidad numérica.
- Tiempo de proyección declarado de 0.265 ms en el entorno de Hugging Face.
- No se documentan capacidades de generación de texto, razonamiento lingüistico, código, visión, tool calling ni agentes; el artefacto es específico de dominio.
- No se documentan capacidades multilingües.

## Casos de uso

- Optimización de bobinas en bucles de diseño: el modelo puede evaluar o proponer configuraciones de bobinas en una sola pasada con 0.265 ms de proyección, lo que permite integrarlo en optimizadores iterativos donde se evalúan miles de candidatos.
- Diseño con geometría variable: la pista `variable_shape` permite trabajar con configuraciones de distinto número de celdas o resolución sin reexportar el modelo, útil para exploración de diseños C6 con parámetros cambiantes.
- Filtrado rápido de candidatos en pipelines de búsqueda: usar el modo `fixed_shape` como evaluador preliminar en FP32 para descartar configuraciones antes de simulaciones físicas costosas.
- Validación de reproducibilidad numérica: al ser FP32 puro sin INT8, sirve como referencia de alta fidelidad frente a versiones cuantizadas de la misma familia de checkpoints.
- Integración en servicios de inferencia ONNX: el formato ONNX permite desplegar el artefacto en runtimes como ONNX Runtime, Triton o servicios compatibles sin dependencias de frameworks de entrenamiento.
- Investigación sobre generalización en `coilstellaration`: la declaración `no_eval_training: true` facilita su uso como baseline en experimentos que requieran separación estricta entre entrenamiento y evaluación.

## Benchmarks y rendimiento

La model card reporta métricas específicas del dominio (no benchmarks estándar como MMLU o HumanEval):

| Metrica | Valor |
|---|---|
| DESC VAR estricto | 0.7400 |
| DESC VAR medio | 0.9098 |
| Tight | 0.5076 |
| Proyeccion en HF | 0.265 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y no se especifica el tamaño del grafo ONNX ni de los tensores.
- GPU recomendadas: no disponibles; al ser un artefacto ONNX FP32 de dominio específico, es probable que funcione en CPU y en GPU consumer, pero no hay datos que lo confirmen.
- Cabe en GPU consumer: no confirmado por falta de datos de tamaño.
- Opciones de despliegue: ONNX Runtime (formato nativo), Triton Inference Server y otros runtimes compatibles con ONNX; no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de artefacto.
- Latencia y throughput: único dato declarado, 0.265 ms de proyección en Hugging Face; throughput no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La familia de checkpoints de SergioHC95 (variantes C6 Rung-B) podría ser el único término de comparación conocido, pero no se detallan sus métricas ni características en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SergioHC95/stellarcoil-c6-rungb-var | no disponible | no disponible | DESC VAR 0.7400 estricto / 0.9098 medio | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Información pública muy escasa: la model card no documenta arquitectura, parámetros, dataset de entrenamiento ni proceso de ajuste.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Métricas de dominio poco interpretables fuera de `coilstellaration`; no hay benchmarks estándar que permitan comparar con otros modelos.
- Repositorio con tamaño de 0.0 GB y cero descargas: no hay evidencia pública de uso o validación por terceros.
- El valor Tight de 0.5076 es notablemente inferior al resto de métricas, lo que sugiere comportamiento desigual en configuraciones ajustadas; conviene validar en el caso de uso concreto.
- Riesgo de sobreajuste al split de evaluación no descartable pese a la declaración `no_eval_training: true`, ya que no se aporta evidencia verificable.
- Modelo de dominio específico (bobinas de stellarators): no debe esperarse capacidad de propósito general.
- No se documentan sesgos, pero al ser un modelo físico-numérico, los errores se manifestarían como configuraciones inválidas o subóptimas, no como sesgos lingüisticos.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-c6-rungb-var
- Referencia al dataset/colección citada en la model card: `proxima-fusion/coilstellaration` (ruta mencionada, sin URL completa en la información disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
