# pbarw/swedish-grammaticality-bert

## Resumen

Swedish grammaticality BERT es un modelo de clasificación de texto derivado de KB/bert-base-swedish-cased (124,7 millones de parámetros) y ajustado por el usuario pbarw para puntuar la gramaticalidad de oraciones en sueco. Devuelve una única logit por texto que, tras aplicar la función sigmoide, se interpreta como una probabilidad entre 0 (agramatical) y 1 (correcta). No genera texto ni razona: es un clasificador binario de calidad gramatical.

El modelo se entrena en dos fases. Primero se preajusta con 5.930 textos sintéticos con errores gramaticales introducidos por reglas, y después se ajusta con 478 textos anotados de la tarea, divididos en 85 % entrenamiento y 15 % validación. En validación cruzada de 5 particiones y 3 semillas alcanza un coeficiente de Spearman de 0,846 ± 0,001 y un ROC-AUC de 0,970, lo que lo sitúa como una herramienta útil para filtrado de corpus, control de calidad de traducciones y detección de errores en sueco.

Es relevante porque los recursos de evaluación gramatical para lenguas distintas del inglés son escasos. Este modelo ofrece un scorer ligero (0,5 GB de repositorio, 124,7 M de parámetros) que se puede ejecutar en CPU o en GPU de consumo, y publica tanto el dataset sintético como el código de reproducción completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), cabeza de clasificación con una sola logit |
| Parametros totales | 124.691.713 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length de entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de PyTorch, no documentada por el autor) |
| Idiomas soportados | sueco (sv) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de KB/bert-base-swedish-cased, un encoder BERT-base con vocabulario y tokenizador específicos para sueco, y sustituye la cabeza de enmascaramiento por una cabeza de clasificación con una única salida escalar. La puntuación final es `sigmoid(logit)`. El entrenamiento se realiza en dos etapas con pérdida de entropía cruzada binaria contra la etiqueta suave más una pérdida de ranking por pares sobre todas las parejas del lote.

La primera etapa ejecuta 3 épocas sobre 5.930 textos sintéticos con errores gramaticales generados por reglas (configuración `half` del dataset pbarw/swedish-grammar-error-chains). La segunda etapa entrena hasta 4 épocas sobre los 478 textos anotados de la tarea, con partición 85/15 por grupo, conservando la época con mejor Spearman de validación. Se usa tamaño de lote 16, AdamW con weight decay 0,01, tasas de aprendizaje de 3e-5 y después 2e-5, calentamiento lineal del 10 %, longitud máxima 256 y semilla 0. El código y las instrucciones de reproducción están en el repositorio de GitHub del autor.

## Capacidades

- Puntuación de gramaticalidad en sueco: devuelve un valor continuo entre 0 y 1 por oración.
- Clasificación binaria de texto con una sola etiqueta (correcto frente a incorrecto).
- Detección de errores sintácticos y morfológicos cubiertos por las reglas del dataset sintético.
- Ordenación relativa de oraciones por calidad gramatical gracias a la pérdida de ranking por pares.
- Procesamiento por lotes con padding y truncado a 256 tokens.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento.
- Capacidad multilingüe limitada al sueco; no se ha entrenado ni evaluado en otras lenguas.

## Casos de uso

- Filtrado de corpus suecos: puntuar cada oración de un corpus web o de subtítulos y descartar las que caigan por debajo de un umbral, usando el scorer como filtro previo a un modelo generativo de mayor tamaño.
- Control de calidad en traducción automática: comparar la puntuación gramatical de la hipótesis frente a la referencia para detectar salidas con errores de concordancia o de orden de palabras en sueco.
- Evaluación de modelos generativos en sueco: usar la media de puntuaciones sobre un conjunto de pruebas como métrica automática complementaria a BLEU o chrF.
- Corrección de textos asistida: integrar el scorer en un editor para resaltar oraciones con baja probabilidad y priorizar la revisión humana.
- Generación de datos sintéticos: filtrar pares generados por modelos grandes antes de incorporarlos a un dataset de entrenamiento, reduciendo el ruido gramatical.
- Detección de errores en aprendices de sueco: puntuar redacciones de estudiantes y señalar las oraciones problemáticas para su revisión por un docente.
- Investigación lingüística: analizar la distribución de puntuaciones sobre variantes dialectales o registros informales para estudiar qué construcciones el modelo considera agramaticales.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Spearman (validación cruzada 5 particiones, 3 semillas, set sintético completo de 12k) | 0,846 ± 0,001 |
| ROC-AUC (misma configuración) | 0,970 |
| Spearman (set sintético de 6k, el usado en este modelo) | 0,841 ± 0,007 |
| Spearman (solo ajuste sobre textos anotados) | 0,789 |
| ROC-AUC (solo ajuste sobre textos anotados) | 0,953 |

No se han publicado comparaciones con otros modelos de gramaticalidad en sueco en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB; en fp16: aproximadamente 0,25 GB.
- Cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1650, RTX 3060, RTX 4090, así como en CPU para lotes pequeños.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir por lotes grandes; para uso interactivo basta una GPU de gama media.
- Opciones de despliegue: transformers con PyTorch, Text Embeddings Inference (TEI) y ONNX Runtime; no se documenta soporte específico para vLLM, llama.cpp ni Ollama, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pbarw/swedish-grammaticality-bert | 124,7 M | 256 tokens | Puntuación de gramaticalidad en sueco | no disponible | Hugging Face |
| KB/bert-base-swedish-cased | 124,7 M | 512 tokens | Modelo base de lenguaje enmascarado en sueco | no disponible | Hugging Face |
| Modelos de gramaticalidad para inglés (p. ej. variantes de BERT fine-tuned) | ~110-125 M | 128-512 tokens | Puntuación de gramaticalidad en inglés | variable | Hugging Face |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Los errores sintéticos de entrenamiento proceden de texto enciclopédico de Wikipedia y sus puntuaciones siguen reglas inferidas de un conjunto anotado pequeño; el rendimiento en texto informal o en tipos de error no cubiertos puede ser menor.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación: una oración correcta puede recibir una puntuación baja si su registro se aleja del corpus de entrenamiento.
- La ventana de contexto está limitada a 256 tokens; oraciones o párrafos más largos se truncan y pierden información.
- Solo se ha entrenado y evaluado en sueco; no se garantiza su comportamiento en otras lenguas ni en variantes dialectales.
- La licencia no está declarada, por lo que el uso comercial queda sin autorización explícita hasta que el autor la concrete.
- El conjunto anotado de la tarea es reducido (478 textos), lo que limita la robustez estadística de las métricas reportadas.
- No es un modelo generativo: no corrige texto ni explica el error, solo asigna una puntuación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pbarw/swedish-grammaticality-bert
- Modelo base: https://huggingface.co/KB/bert-base-swedish-cased
- Dataset de errores gramaticales: https://huggingface.co/datasets/pbarw/swedish-grammar-error-chains
- Repositorio de código y reproducción: https://github.com/PawanBarwary/swedish-grammar-scorer
