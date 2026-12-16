# r0mario/xlmr-large-uk-persuasion-techniques-parlamint-llm

## Resumen

`r0mario/xlmr-large-uk-persuasion-techniques-parlamint-llm` es un modelo de clasificación de texto basado en la arquitectura XLM-RoBERTa large, publicado en Hugging Face por el usuario r0mario. Por el identificador se deduce que está orientado a la detección de técnicas de persuasión en textos en ucraniano, probablemente entrenado sobre el corpus Parlamint (registros parlamentarios). El modelo cuenta con 559.916.057 parámetros y un repositorio de 2,3 GB en formato safetensors.

El modelo se distribuye como un checkpoint de `transformers` para la tarea `text-classification`, con soporte para `text-embeddings-inference` y endpoints compatibles. La model card es la plantilla autogenerada por Hugging Face sin rellenar, por lo que no hay información sobre datos de entrenamiento, hiperparámetros, métricas ni licencia. Su relevancia es limitada: se trata de un fine-tuning de nicho, sin descargas ni likes, y sin documentación que permita evaluar su calidad o reproducibilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa large (transformer encoder) |
| Parámetros totales | 559.916.057 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa large admite hasta 512 tokens, no confirmado en la ficha) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización a cargo del usuario) |
| Idiomas soportados | no disponible (el identificador sugiere ucraniano) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa large, un transformer encoder con 24 capas, 1.024 dimensiones ocultas y 16 cabezas de atención (559,9 millones de parámetros). Sobre esa base se ha realizado un fine-tuning para clasificación de texto, presumiblemente con una cabeza de clasificación multietiqueta o multiclase orientada a técnicas de persuasión. El identificador menciona "parlamint" y "uk", lo que apunta a un corpus parlamentario en ucraniano como fuente de entrenamiento.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de ajuste (RLHF, DPO, etc.), la función de pérdida ni los hiperparámetros. La model card no contiene ninguna sección cumplimentada más allá de la plantilla por defecto.

## Capacidades

- Clasificación de texto: etiquetado de fragmentos según técnicas de persuasión (según el identificador del modelo).
- Procesamiento de texto en ucraniano (inferido del identificador; no confirmado).
- Codificación de representaciones contextuales propias de XLM-RoBERTa, aprovechables para tareas derivadas.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: XLM-RoBERTa base es multilingüe, pero el fine-tuning probablemente restringe el rendimiento útil al ucraniano.

## Casos de uso

- Análisis de discurso parlamentario: clasificar intervenciones en actas de Parlamint para detectar técnicas persuasivas y estudiar patrones retóricos por partido o periodo.
- Investigación en ciencias políticas: etiquetar automáticamente grandes volúmenes de transcripciones y construir series temporales de uso de técnicas persuasivas.
- Moderación de contenido: filtrar o marcar textos que emplean técnicas de manipulación en foros o comentarios en ucraniano.
- Análisis de medios: procesar artículos de prensa en ucraniano para identificar encuadres persuasivos en cobertura informativa.
- Sistemas de alerta temprana en desinformación: señalar fragmentos con patrones retóricos asociados a propaganda como paso previo a revisión humana.
- Enriquecimiento de corpus para entrenamiento: generar etiquetas automáticas que sirvan como datos débilmente supervisados para otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo para pesos, más activaciones; en fp16/bf16 alrededor de 1,1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en fp16 para lotes pequeños; A100, H100 o RTX 4090 sobran para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores con cuantización o fp16.
- Opciones de despliegue: `transformers`, `text-embeddings-inference`, endpoints compatibles de Hugging Face; también es posible exportar a ONNX o cuantizar con herramientas estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| r0mario/xlmr-large-uk-persuasion-techniques-parlamint-llm | 559,9 M | no disponible | Clasificación de técnicas de persuasión (ucraniano) | no disponible | Hugging Face |
| xlm-roberta-large (base) | 559,9 M | 512 tokens | Representaciones multilingües | MIT | Hugging Face |
| ukr-roberta-base / variantes ucranianas | ~125 M | 512 tokens | Representaciones en ucraniano | variable | Hugging Face |

La comparación con modelos específicos de detección de persuasión en ucraniano no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La model card está vacía: no hay información sobre datos de entrenamiento, métricas, sesgos ni evaluación, lo que impide validar su calidad.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí de etiquetas erróneas sin métricas publicadas que las respalden.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- El rendimiento fuera del dominio parlamentario en ucraniano es desconocido.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni de validación externa.
- La ventana de contexto de XLM-RoBERTa limita el análisis a fragmentos de hasta 512 tokens, por lo que documentos largos requieren troceado.
- No se recomienda su uso en producción sin una evaluación propia previa.

## Enlaces

- Hugging Face: https://huggingface.co/r0mario/xlmr-large-uk-persuasion-techniques-parlamint-llm
- Paper de referencia de XLM-RoBERTa (citado en los tags): https://arxiv.org/abs/1910.09700
