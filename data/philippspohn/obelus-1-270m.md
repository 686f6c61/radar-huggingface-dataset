# PhilippSpohn/obelus-1-270m

## Resumen

obelus-1-270m es un clasificador bidireccional de texto (BidirLM) de 268 millones de parámetros desarrollado por PhilippSpohn, diseñado específicamente para detectar texto generado por inteligencia artificial. El modelo se presenta en formato PyTorch BF16 (safetensors) y en tres variantes ONNX cuantizadas (FP16, INT8 y INT4), lo que permite desplegarlo desde entornos de servidor hasta dispositivos con recursos limitados. Su salida no es una única etiqueta, sino dos logits: uno que indica si el texto contiene IA y otro que estima la fracción de contenido generado por IA.

La relevancia de este modelo radica en su enfoque de clasificación binaria y de regresión simultánea con umbrales de operación calibrados para tasas de falsos positivos del 1,0 % y del 0,1 %, lo que lo hace útil en escenarios donde el coste de acusar falsamente a un texto humano es alto. Con un tamaño de repositorio de 1,6 GB y pesos de 536,2 MB en BF16, es un modelo pequeño y rápido de ejecutar, pensado para integrarse en pipelines de moderación, verificación de autoría o control de calidad editorial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BidirLM (transformer bidireccional, base BidirLM-270M-Base) |
| Parámetros totales | 268.103.298 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (PyTorch), FP16 (ONNX), INT8 (ONNX), INT4 block-32 (ONNX) |
| Idiomas soportados | multilingüe (la model card lo describe como multilingual; lista concreta no disponible) |
| Licencia | no disponible |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en BidirLM-270M-Base, una arquitectura transformer bidireccional de 268 millones de parámetros. A diferencia de los modelos generativos autorregresivos, un BidirLM procesa la secuencia completa en ambas direcciones, lo que resulta adecuado para tareas de clasificación y detección donde el contexto global del texto es relevante. La cabeza de clasificación produce dos logits por secuencia: `logits[:, 0]` corresponde al logit "Contains-AI" y `logits[:, 1]` al logit de fracción de IA.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Se indica que la arquitectura, el entrenamiento y los benchmarks completos se describen en el informe técnico Obelus-1 disponible en athetize.com. El modelo incluye código personalizado (`modeling_obelus.py`), lo que implica que la carga requiere `trust_remote_code` o la inclusión explícita de ese archivo en el entorno de inferencia.

## Capacidades

- Clasificación de texto para detección de contenido generado por IA.
- Estimación de la fracción de texto generado por IA mediante el segundo logit.
- Operación con umbrales calibrados para tasas de falsos positivos del 1,0 % y del 0,1 %.
- Soporte multilingüe según la model card (lista de idiomas no disponible).
- Inferencia en PyTorch (BF16) y en ONNX Runtime en FP16, INT8 e INT4.
- No dispone de generación de texto, tool calling ni capacidades de agente; es exclusivamente un modelo de clasificación.

## Casos de uso

- Moderación de contenido en plataformas editoriales: el modelo puede puntuar artículos o comentarios y aplicar el umbral de 1,0 % FPR para marcar posibles textos generados por IA sin penalizar en exceso a autores humanos.
- Verificación de autoría en entornos académicos: con el umbral de 0,1 % FPR se reduce el riesgo de falsos positivos en trabajos donde una acusación errónea tiene consecuencias graves.
- Control de calidad en pipelines de generación aumentada: integrado como filtro posterior a un LLM para detectar si la salida contiene texto no revisado procedente de IA.
- Detección de spam y granjas de contenido: la variante INT4 (232,6 MB) permite desplegar el clasificador en servidores de bajo coste o en el borde para filtrar grandes volúmenes de texto.
- Análisis de mezcla humano-IA: el logit de fracción de IA permite estimar qué proporción de un documento es sintética, útil en auditorías de contenido.
- Clasificación por lotes en ONNX Runtime: al disponer de variantes FP16, INT8 e INT4, se puede ejecutar en CPU con throughput alto para procesar corpus completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al informe técnico Obelus-1 para los detalles de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en BF16 (536,2 MB de pesos), 537,1 MB en ONNX FP16, 270,7 MB en ONNX INT8 y 232,6 MB en ONNX INT4, más el overhead de activaciones y runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: PyTorch con `transformers` y `trust_remote_code`, ONNX Runtime (FP16, INT8, INT4), y cualquier servidor compatible con modelos de clasificación de `transformers`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, los detectores de texto IA habituales (por ejemplo, clasificadores basados en RoBERTa o DeBERTa) suelen tener entre 100 y 400 millones de parámetros y se distribuyen en formatos similares; sin embargo, no se han aportado cifras que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La licencia no está especificada, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- La lista concreta de idiomas soportados no está disponible; el rendimiento multilingüe debe validarse empíricamente.
- La longitud de contexto no está documentada, lo que limita el diseño de pipelines para textos largos.
- Requiere código personalizado (`modeling_obelus.py`), lo que añade un paso de configuración y un riesgo de seguridad si no se audita.
- Como todo detector de IA, puede producir falsos positivos y falsos negativos; los umbrales calibrados mitigan pero no eliminan este riesgo.
- No se han publicado benchmarks en la información disponible, por lo que el rendimiento real frente a alternativas no está verificado.
- El modelo es exclusivamente de clasificación; no debe usarse para generación ni para tareas que requieran razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/PhilippSpohn/obelus-1-270m
- Informe técnico Obelus-1: https://athetize.com/#obelus-1
