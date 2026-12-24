# turkishai/bert-offensive-lang-detection-tr

## Resumen

`turkishai/bert-offensive-lang-detection-tr` es un espejo comunitario del modelo original `TURKCELL/bert-offensive-lang-detection-tr`, un clasificador binario de texto fine-tuning para detectar lenguaje ofensivo en turco. Se basa en `dbmdz/bert-base-turkish-128k-uncased` (arquitectura BERT base) y se ha entrenado con el conjunto OffensEval 2020 en turco, compuesto por 31.756 tuits anotados.

El problema que resuelve es la moderación automatizada de contenido ofensivo en turco, un idioma con poca cobertura en herramientas de filtrado. La salida es una etiqueta 0 (no ofensivo) o 1 (ofensivo) obtenida mediante `AutoModelForSequenceClassification`. Es relevante porque el autor publica un pipeline de preprocesado reproducible (normalización de caracteres acentuados, desasciificación con `turkish-deasciifier`, eliminación de menciones, hashtags, URLs, emojis y puntuación) y analiza experimentalmente qué pasos afectan al rendimiento.

El repositorio tiene un tamaño de 0,7 GB y los metadatos del Hub registran 184.346.882 parámetros totales. El modelo se distribuye con licencia MIT en formato safetensors. Es un espejo de solo atribución: los pesos no se han modificado respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (base, encoder transformer bidireccional) con cabeza de clasificación de secuencias |
| Parametros totales | 184.346.882 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como máximo oficial; los ejemplos de uso truncan a `max_length=256` |
| Tipos de cuantizacion | no disponible (pesos en coma flotante estándar; admitiría cuantización genérica de BERT, pero no se documenta en la model card) |
| Idiomas soportados | turco (`tr`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un BERT base preentrenado en turco (`dbmdz/bert-base-turkish-128k-uncased`) al que se añadió una cabeza de clasificación de secuencias y se hizo fine-tuning supervisado sobre OffensEval 2020 en turco. El conjunto contiene 31.756 tuits etiquetados con dos clases: en entrenamiento, 25.625 no ofensivos y 6.131 ofensivos; en test, 2.812 no ofensivos y 716 ofensivos. La distribución evidencia un fuerte desbalance de clases (aproximadamente 4:1 a favor de la clase no ofensiva).

El preprocesado documentado es un aspecto diferencial del trabajo: transformación de caracteres acentuados a sus equivalentes sin acento, conversión a minúsculas con reglas específicas del turco (`I` → `ı`, `İ` → `i`), desasciificación con `turkish-deasciifier`, eliminación de `@usuario`, hashtags, URLs, puntuación, emojis textuales y patrones Unicode de emoji. El autor indica que el análisis por paso mostró que eliminar dígitos y conservar hashtags no tenía efecto. La model card no documenta el número de tokens de entrenamiento del preentrenamiento, hiperparámetros de fine-tuning ni el uso de RLHF/DPO (no aplica en un clasificador supervisado).

## Capacidades

- Clasificación binaria de texto: etiqueta 0 (no ofensivo) o 1 (ofensivo).
- Procesamiento de turco con pipeline de normalización específico documentado (desasciificación, minúsculas turcas, limpieza de ruido social).
- Entrada mediante `AutoTokenizer` y `AutoModelForSequenceClassification` de Transformers, con truncado configurable (los ejemplos usan 256 tokens).
- No soporta generación de texto, razonamiento multistep, tool calling ni function calling.
- No soporta vision, audio ni capacidades multimodales.
- Sin modo de razonamiento (thinking) ni decodificación especulativa.
- Monolingüe en turco; no se documenta cobertura multilingüe.

## Casos de uso

- Moderación de comentarios en redes sociales: el clasificador permite puntuar cada comentario o tuit con una probabilidad de ofensa y filtrar automáticamente por umbral. Está entrenado exactamente en tuits, así que el dominio de entrada coincide con el caso de uso.
- Moderación previa a la publicación en foros y plataformas de la comunidad: al ser un modelo BERT base de 184 M de parámetros, la inferencia es económica y puede aplicarse en tiempo real por cada envío de texto, con el pipeline de limpieza del autor aplicado antes de la clasificación.
- Filtrado de reseñas y formularios de soporte: clasificar las colas de tickets o formularios de contacto para priorizar los mensajes que contienen lenguaje ofensivo antes de que los lea un agente humano.
- Auditoría de bases de datos históricas: recorrer archivos de tuits o comentarios para marcar contenido ofensivo en lotes, utilizando la salida binaria como señal de revisión humana posterior.
- Investigación sobre discurso de odio en turco: el modelo sirve como línea base reproducible en experimentos comparativos de detección de ofensa, dado que el autor documenta su preprocesado y el dataset de referencia.
- Construcción de datasets y anotación asistida: usar la etiqueta del modelo como preanotador semiautomático en un flujo de etiquetado para reducir el coste de revisión manual.
- Filtrado de entrada en asistentes conversacionales en turco: colocar el clasificador delante de un sistema generativo para rechazar turnos ofensivos antes de procesarlos, dado su bajo coste de ejecución en CPU o GPU pequeña.

## Benchmarks y rendimiento

La model card declara que se midieron `accuracy`, `f1`, `precision` y `recall` sobre el par de entrenamiento/test descrito, pero no publica los valores numéricos. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

Tampoco hay datos de MMLU, HumanEval o GSM8K (no aplican a un clasificador de texto) ni comparativas numéricas con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: un BERT base en fp32 ocupa aproximadamente 0,7-0,8 GB de pesos, más activaciones y recuperación de memoria del tokenizador; en fp16 o cuantizado baja significativamente por debajo de 0,5 GB. La cifra exacta no está documentada en la model card.
- GPU compatibles: cualquier GPU moderna es suficiente; una RTX 4090 o una T4 sobran para inferencia en tiempo real. No se requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 2 GB o más de VRAM; también es viable en CPU para lotes pequeños, dado el tamaño de 184 M de parámetros.
- Opciones de despliegue: Transformers (`AutoModelForSequenceClassification`); se puede exportar a ONNX o TensorRT para reducir latencia. Es compatible con servidores de inferencia genéricos de modelos BERT (TGI, por ejemplo), aunque el autor no documenta ninguno.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `turkishai/bert-offensive-lang-detection-tr` (espejo de TURKCELL) | 184.346.882 | no disponible (ejemplos a 256 tokens) | Clasificación binaria de ofensa en turco | MIT | Repo Hugging Face, espejo comunitario |
| `TURKCELL/bert-offensive-lang-detection-tr` (original) | 184.346.882 (según este repo) | no disponible | Igual que el anterior | MIT | Repo Hugging Face original |
| `dbmdz/bert-base-turkish-128k-uncased` (base) | no disponible en la información | no disponible | Preentrenado generalista en turco | no disponible en la información | Repo Hugging Face |

La única diferencia documentada entre el espejo y el original es la nota de atribución y la documentación de licencia; los pesos son idénticos. No se dispone de otros clasificadores de ofensa en turco con datos suficientes en la información provided para una comparación numérica fiable.

## Limitaciones y advertencias

- Dominio de entrenamiento limitado a tuits: el rendimiento puede degradarse fuera de ese registro (texto formal, prensa, libros, conversaciones de asistente), ya que el dataset OffensEval 2020_TR son 31.756 tuits anotados.
- Desbalance de clases: el conjunto de test tiene 2.812 muestras no ofensivas frente a 716 ofensivas; sin métricas publicadas de precisión y recall por clase no es posible calibrar el umbral de decisión con datos del autor.
- Preprocesado obligatorio: el modelo fue entrenado sobre texto normalizado con desasciificación, minúsculas turcas y limpieza de menciones, hashtags, URLs y emojis. Usarlo sin replicar ese pipeline probablemente empeore las predicciones; la model card no aporta métricas comparativas con y sin preprocesado.
- Monolingüe: solo turco; no hay evidencia de funcionamiento en otros idiomas.
- Riesgo de falsos positivos y alucinación clasificatoria: un clasificador binario puede marcar como ofensivos mensajes legítimos (crítica, cita de discurso, sarcasmo o recuperación periodística) y viceversa; no existe una clase de "revisión humana" en la salida.
- Sesgos: no se documentan análisis de sesgo por género, religión, etnia o geografía, ni evaluación de subjetividad en las anotaciones del dataset.
- Espejo de terceros: los pesos son una copia de `TURKCELL/bert-offensive-lang-detection-tr`; para producción conviene verificar la integridad y preferir el repositorio original si está disponible.
- Licencia MIT en el espejo: permite uso comercial, pero la model card indica que se debe citar a los autores originales; la atribución es responsabilidad del usuario.

## Enlaces

- https://huggingface.co/turkishai/bert-offensive-lang-detection-tr
- https://huggingface.co/TURKCELL/bert-offensive-lang-detection-tr
- https://huggingface.co/TURKCELL/bert-offensive-lang-detection-tr/tree/9bf45aca47edac81a9f2c073bc4c13aac874fc72
- https://huggingface.co/dbmdz/bert-base-turkish-128k-uncased
- https://huggingface.co/datasets/offenseval2020_tr
- https://github.com/emres/turkish-deasciifier
- https://opensource.org/license/mit
