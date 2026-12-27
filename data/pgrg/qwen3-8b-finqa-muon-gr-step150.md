# PGRG/Qwen3-8B-FinQA-Muon-Gr-step150

## Resumen

Qwen3-8B-FinQA-Muon-Gr-step150 es un checkpoint de investigación en BF16 publicado por el usuario PGRG (Hugging Face), obtenido mediante fine-tuning con GRPO durante 150 pasos sobre el modelo base Qwen3-8B de Alibaba. El entrenamiento emplea 7.528 preguntas financieras del conjunto de entrenamiento MMOPD Finance, dejando FinQA como conjunto de evaluación held-out de razonamiento financiero. Cada paso utiliza 32 preguntas con 8 respuestas por pregunta y semilla 42.

El interés técnico del checkpoint radica en su configuración de optimización: las 252 matrices de proyección de atención y MLP se actualizan con Muon en FP32 a nivel de matriz completa (learning rate 4e-06, momento de Nesterov 0,95, cinco iteraciones de Newton–Schulz y escala 0,2 veces la raíz cuadrada de la dimensión mayor de la matriz), mientras que embeddings, cabeza de salida y normalizaciones usan AdamW a 1e-6. El recorte global de gradiente es 1,0 y el weight decay 0,01.

Es relevante como artefacto de investigación para estudiar el efecto del optimizador Muon en RL aplicado a razonamiento financiero sobre una arquitectura Qwen3 de 8.190.735.360 parámetros, con licencia Apache 2.0. No obstante, no dispone de descargas ni valoraciones y carece de resultados de evaluación publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Qwen3-8B; detalles internos no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Tamaño del repositorio | 16,4 GB |
| Modelo base | Qwen/Qwen3-8B |
| Pipeline | text-generation |
| Etiquetas | conversational, text-generation-inference, endpoints_compatible |

## Arquitectura y entrenamiento

Arquitectura de tipo transformer derivada de Qwen3-8B, con 8.190.735.360 parámetros y 252 matrices de proyección de atención y MLP identificadas explícitamente en la configuración de entrenamiento. No se detallan en la información disponible el número de capas, cabezas de atención, dimensiones ocultas ni la longitud de contexto nativa del modelo base.

Entrenamiento de aprendizaje por refuerzo con GRPO durante 150 pasos sobre 7.528 preguntas financieras del conjunto MMOPD Finance, con 32 preguntas por paso y 8 respuestas muestreadas por pregunta, semilla 42. FinQA actúa como conjunto de evaluación held-out. Detalles del optimizador: posiciones de gradiente para parámetros compartidos limitadas a la respuesta, mientras que los gradientes de entrada se propagan por toda la red; Muon FP32 a nivel de matriz completa con learning rate 4e-06, Nesterov 0,95, cinco iteraciones de Newton–Schulz y escala 0,2·sqrt(dimensión mayor) en las 252 matrices de proyección; AdamW a 1e-6 para embeddings, cabeza de salida y normalizaciones; recorte global de gradiente 1,0 y weight decay 0,01. No se mencionan RLHF, DPO ni datos de preentrenamiento adicionales.

## Capacidades

- Generación de texto y razonamiento financiero orientado por GRPO (preguntas cuantitativas tipo FinQA).
- Generación conversacional (etiqueta `conversational`).
- Capacidad de razonamiento sobre tablas y estados financieros en preguntas de tipo pregunta-respuesta numérica (FinQA), inferida por el conjunto de entrenamiento y evaluación declarado.
- Compatibilidad con text-generation-inference y endpoints compatibles según etiquetas del Hub.
- Capacidades multiturno, tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de investigación sobre FinQA: el checkpoint está diseñado como punto de control intermedio (paso 150) para medir cómo evoluciona el razonamiento financiero con GRPO + Muon frente a variantes con AdamW.
- Análisis de preguntas financieras sobre informes: dado el ajuste sobre preguntas del dominio MMOPD Finance, puede usarse para responder preguntas numéricas sobre estados contables en pipelines de extracción.
- Estudio de optimizadores en RL: las 252 matrices actualizadas con Muon permiten comparar dinámica de entrenamiento, escalado y estabilidad frente a configuraciones alternativas.
- Base para ablaciones con semillas: con semilla 42 documentada, sirve de referencia para reproducir y replicar experimentos.
- Prototipado de asistentes de finanzas internos: en entornos de laboratorio, como base para construir asistentes de consulta sobre documentación contable, previa validación con datos propios.
- Integración vía endpoints compatibles y TGI: la etiqueta `endpoints_compatible` permite desplegarlo en serving estándar para pruebas de latencia y calidad sobre consultas de finanzas.
- Fine-tuning adicional: al publicarse en safetensors y BF16 con licencia Apache 2.0, puede emplearse como checkpoint inicial para tareas downstream de análisis financiero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona FinQA como conjunto de evaluación held-out, pero no se reportan métricas ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16,4 GB solo de pesos (2 bytes por parámetro para 8.190.735.360 parámetros), más memoria para activaciones y KV cache; en la práctica se recomienda al menos 24 GB para inferencia con contexto moderado.
- Cuantización: no se indican cuantizaciones publicadas; es posible generar versiones GGUF/AWQ/GPTQ a partir de los pesos safetensors, aunque no se reportan en el repositorio.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 ajustado; para cuantización 8/4 bits podrían ser suficientes GPU consumer de 16 GB, sin datos confirmados en la información.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference`) y endpoints compatibles; compatibilidad con vLLM, llama.cpp u Ollama no está declarada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-8B-FinQA-Muon-Gr-step150 | 8.190.735.360 | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-8B (base) | 8B (según nombre del modelo base) | no disponible | no disponible en esta ficha | Hugging Face |
| Otros checkpoints financieros de tamaño 8B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Checkpoint de investigación con 0 descargas y 0 likes: no existe validación comunitaria ni resultados publicados que respalden su calidad.
- Es un punto de control intermedio (paso 150) de un entrenamiento GRPO; no se garantiza convergencia ni rendimiento final.
- Sesgos: no disponibles en la documentación; al estar especializado en finanzas y entrenado sobre conjuntos financieros, puede presentar sesgos de dominio y degradar en tareas generales.
- Riesgo de alucinación: alto en preguntas numéricas financieras sin verificación; no hay evaluaciones publicadas en FinQA.
- Longitud de contexto e idiomas soportados no documentados; no debe asumirse soporte multilingüe.
- Licencia Apache 2.0 permite uso comercial con atribución y avisos correspondientes, pero el modelo base Qwen3-8B tiene sus propios términos que conviene revisar antes de producción.
- No apto para uso productivo sin evaluación propia: no hay datos de latencia, cuantización validada ni comportamiento en producción.
- Repositorio de 16,4 GB: requiere almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-FinQA-Muon-Gr-step150
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Paper de FinQA, Muon y GRPO: no disponibles en la búsqueda proporcionada.
- Repositorios, demos y blogs adicionales: no disponibles en la búsqueda proporcionada.
