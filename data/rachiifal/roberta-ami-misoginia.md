# Rachiifal/roBERTa-AMI-misoginia

## Resumen

roBERTa-AMI-misoginia es un modelo de clasificación de texto obtenido mediante ajuste fino de xlm-roberta-base, publicado por el usuario Rachiifal en Hugging Face. El nombre sugiere un clasificador orientado a la detección de misoginia en el marco del proyecto AMI, aunque la model card no documenta explícitamente la tarea ni el conjunto de datos utilizado. El modelo cuenta con 278.045.186 parámetros y se distribuye en formato safetensors bajo licencia MIT.

Se trata de un encoder transformer multilingüe (XLM-RoBERTa) reentrenado durante 3 épocas con un learning rate de 2e-05, batch size de 16 y optimizador AdamW fused. En el conjunto de evaluación alcanza una accuracy de 0.8911 y un F1 de 0.8839, con una pérdida de validación de 0.3416. Su relevancia radica en ofrecer un clasificador ligero y desplegable mediante la infraestructura estándar de transformers y text-embeddings-inference para tareas de moderación de contenido.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño total del repo es de 3.4 GB, lo que incluye los pesos y artefactos del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 278.045.186 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (valor típico de xlm-roberta-base: 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base XLM-RoBERTa es multilingüe) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de xlm-roberta-base, un encoder transformer multilingüe preentrenado con enmascaramiento de tokens sobre corpus en más de 100 idiomas. Sobre esa base se realizó un ajuste fino supervisado para clasificación de texto (pipeline text-classification), generado con la librería Trainer de transformers.

Los hiperparámetros documentados son: learning rate 2e-05, train_batch_size 16, eval_batch_size 32, semilla 42, optimizador AdamW fused con betas (0.9, 0.999) y epsilon 1e-08, scheduler linear con 69 pasos de warmup y 3 épocas de entrenamiento. El conjunto de datos de entrenamiento aparece como "None" en la model card, por lo que no se dispone de información sobre su composición, tamaño ni proceso de anotación. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

La evolución del entrenamiento muestra una mejora sostenida: en la época 1 la accuracy fue 0.8654 y el F1 0.8624; en la época 2, 0.8880 y 0.8779; y en la época 3, 0.8911 y 0.8839, con una pérdida de validación que pasó de 0.3093 a 0.3416, lo que sugiere un ligero sobreajuste en la última época.

## Capacidades

- Clasificación de texto binaria o multiclase mediante la cabeza de clasificación ajustada (pipeline text-classification).
- Detección de contenido potencialmente misógino, según se desprende del nombre del modelo (no confirmado en la model card).
- Procesamiento multilingüe heredado de xlm-roberta-base, aunque no se documentan los idiomas evaluados.
- Integración con la librería transformers y con text-embeddings-inference para despliegue como endpoint.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, visión ni audio.

## Casos de uso

- Moderación de comentarios en plataformas sociales: el modelo puede clasificar publicaciones o comentarios como misóginos o no misóginos, integrándose en un pipeline de moderación previa a la publicación con un umbral de confianza ajustable.
- Filtrado de reseñas y foros: aplicable a la revisión automática de reseñas de productos o hilos de foros para detectar lenguaje discriminatorio antes de mostrarlos a otros usuarios.
- Análisis de contenido en investigación social: permite etiquetar grandes volúmenes de texto procedentes de redes sociales para estudios sobre discurso de odio y misoginia, con métricas de accuracy y F1 cercanas al 0.89.
- Clasificación por lotes en pipelines de datos: al ser un encoder de 278 millones de parámetros, puede procesar lotes grandes en GPU consumer o en CPU con cuantización, adecuado para tareas offline de etiquetado masivo.
- Endpoint de inferencia gestionado: el tag endpoints_compatible y text-embeddings-inference permiten desplegarlo como servicio HTTP en infraestructura de Hugging Face o propia.
- Sistemas de alerta temprana en comunidades online: combinado con reglas de negocio, puede priorizar mensajes para revisión humana cuando la probabilidad de misoginia supera un umbral definido.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los declarados por el autor en la model card, correspondientes al conjunto de evaluación del ajuste fino. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | Epoca 1 | Epoca 2 | Epoca 3 (final) |
|---|---|---|---|
| Validation loss | 0.3093 | 0.3281 | 0.3416 |
| Accuracy | 0.8654 | 0.8880 | 0.8911 |
| F1 | 0.8624 | 0.8779 | 0.8839 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB para los pesos (278 M parámetros × 4 bytes), más overhead de activaciones y tokenizador; en fp16/bf16 se reduce a unos 560 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con 2 GB o más de VRAM; también es viable en CPU para inferencia por lotes.
- Opciones de despliegue: transformers (pipeline text-classification), text-embeddings-inference, endpoints de Hugging Face; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la comparativa se limita a características estructurales.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| roBERTa-AMI-misoginia | 278 M | no disponible (base: 512) | MIT | Hugging Face |
| xlm-roberta-base | 278 M | 512 | MIT | Hugging Face |
| Modelos de clasificación de toxicidad comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta el conjunto de datos de entrenamiento ni su composición, lo que impide evaluar sesgos y cobertura lingüística.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación, dado que no se publican matrices de confusión ni métricas por clase.
- La pérdida de validación aumenta en la época 3 respecto a la época 1, lo que indica posible sobreajuste al conjunto de entrenamiento.
- No se especifican los idiomas soportados ni el rendimiento por idioma; el modelo base es multilingüe, pero el ajuste fino puede haber degradado el rendimiento en idiomas no representados en los datos de entrenamiento.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución, sin restricciones adicionales documentadas.
- El repositorio tiene 0 descargas y 0 likes, y la model card contiene secciones sin completar ("More information needed"), lo que reduce la trazabilidad y la confianza para uso en producción.
- No se documenta el umbral de decisión recomendado ni la calibración de probabilidades, aspectos críticos en sistemas de moderación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rachiifal/roBERTa-AMI-misoginia
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
