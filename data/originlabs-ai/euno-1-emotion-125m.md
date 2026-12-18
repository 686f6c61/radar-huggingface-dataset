# originlabs-ai/euno-1-emotion-125m

## Resumen

euno-1-emotion-125m es un clasificador multi-etiqueta de emociones en texto, desarrollado por originlabs-ai. Se trata de un fine-tuning de RoBERTa-base (124,7 millones de parámetros) sobre el conjunto de datos GoEmotions de Google Research, que cubre 28 etiquetas emocionales. El modelo resuelve el problema de detectar simultáneamente varias emociones en un mismo fragmento de texto en inglés, con calibración de temperatura para que las probabilidades de salida sean fiables.

Su relevancia radica en que combina un backbone estándar y bien conocido (RoBERTa-base, licencia MIT) con una cabeza de clasificación multi-etiqueta calibrada (ECE de 0,004 tras calibración) y umbral de decisión ajustado (0,30), lo que lo hace directamente utilizable en pipelines de análisis de sentimiento y moderación sin necesidad de recalibrar. El repositorio ocupa 0,5 GB en formato safetensors y se distribuye bajo licencia Apache 2.0.

Al estar basado en RoBERTa-base, hereda una longitud de contexto de 512 tokens y un vocabulario orientado al inglés. No es un modelo generativo: su única tarea es la clasificación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder) con cabeza de clasificación multi-etiqueta |
| Parametros totales | 124.667.164 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de RoBERTa-base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/roberta-base, un transformer encoder de 12 capas con 124,7 millones de parámetros, y le añade una cabeza de clasificación multi-etiqueta para 28 emociones. El entrenamiento es un fine-tuning supervisado sobre google-research-datasets/go_emotions, un corpus de comentarios de Reddit etiquetados por anotadores humanos con 27 emociones más una categoría neutra. No se indica en la información disponible si hubo entrenamiento adicional con RLHF, DPO u otras técnicas de alineación, ni el número exacto de tokens o épocas empleados.

La innovación técnica destacable es la calibración de temperatura: el modelo incluye un archivo `euno_meta.json` con la temperatura de calibración y el umbral de decisión (0,30) usados por el código de Euno. Esta calibración reduce el error de calibración esperado (ECE) hasta 0,004, lo que permite interpretar las probabilidades de salida como confianzas relativamente fiables, algo poco habitual en clasificadores multi-etiqueta fine-tuned.

## Capacidades

- Clasificación multi-etiqueta de texto en inglés con 28 etiquetas emocionales de GoEmotions (admiración, diversión, enfado, molestia, aprobación, curiosidad, deseo, decepción, desaprobación, asco, vergüenza, entusiasmo, miedo, gratitud, pena, alegría, amor, nerviosismo, optimismo, orgullo, realización, alivio, remordimiento, tristeza, sorpresa, neutral, etc.).
- Salida de probabilidades calibradas por etiqueta, con umbral de decisión ajustado a 0,30 para maximizar macro-F1.
- Evaluación también en el esquema de 7 clases de Ekman (macro-F1 de 0,640), lo que permite mapear las 28 etiquetas a emociones básicas.
- Procesamiento de textos de hasta 512 tokens, adecuado para comentarios, reseñas y mensajes cortos.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un clasificador.
- Capacidad multilingüe limitada al inglés; no se declara soporte para otros idiomas.

## Casos de uso

- Moderación de comunidades online: clasificar comentarios de foros o redes en las 28 emociones para detectar toxicidad, enfado o frustración y priorizar revisiones humanas. El umbral ajustado a 0,30 favorece la recuperación de etiquetas minoritarias.
- Análisis de satisfacción de clientes: procesar reseñas y tickets en inglés para extraer emociones coexistentes (por ejemplo, gratitud y decepción en la misma frase) y agregar métricas por producto o periodo.
- Monitorización de reputación de marca: analizar menciones en redes sociales y foros en inglés, agrupando por emoción dominante y detectando picos de enfado o miedo asociados a incidentes.
- Enrutamiento de tickets de soporte: usar las emociones detectadas (enfado, frustración, nerviosismo) para asignar prioridad o escalar a agentes especializados antes de que el cliente abandone.
- Investigación en ciencias sociales y psicología computacional: etiquetar corpus de comentarios de Reddit con las 28 emociones de GoEmotions para estudios de dinámica emocional, manteniendo la comparabilidad con la literatura existente.
- Filtrado previo en pipelines de datos: como etapa de clasificación barata (124M parámetros) antes de pasar textos a modelos generativos o de razonamiento, reduciendo coste computacional al descartar o priorizar según la emoción detectada.
- Detección de crisis en foros de apoyo: aunque el modelo declara explícitamente no estar destinado a soporte de salud mental ni manejo de crisis, puede usarse como señal auxiliar de tristeza o remordimiento en sistemas con supervisión humana.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de GoEmotions:

| Metrica | Valor |
|---|---|
| Macro-F1 (28 etiquetas, umbral 0,30) | 0,472 |
| Macro-F1 (28 etiquetas, umbral 0,50) | 0,437 |
| Micro-F1 (28 etiquetas) | 0,601 |
| Macro-F1 (7 clases Ekman) | 0,640 |
| ECE tras calibración | 0,004 |

La model card remite al archivo REPORT.md del repositorio de GitHub para la comparación completa contra líneas base. No se han incluido en la información disponible resultados de benchmarks comparativos con otros modelos en esa tabla.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (124,7M parámetros × 4 bytes), más overhead de activaciones; en fp16 alrededor de 0,25 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para cargas por lotes moderadas.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir grandes volúmenes por lotes; para uso interactivo, cualquier GPU con más de 2 GB de VRAM es suficiente.
- Opciones de despliegue: al ser un modelo de la familia RoBERTa en safetensors, es compatible con Hugging Face Transformers, Text Embeddings Inference (TEI), vLLM (soporte de modelos encoder), y exportación a ONNX para inferencia optimizada. No se dispone de versión GGUF oficial en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada. Con 124M parámetros y secuencias de hasta 512 tokens, se espera latencia de milisegundos por lote en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| euno-1-emotion-125m | 124,7M | 512 tokens | Clasificación multi-etiqueta 28 emociones (GoEmotions) | Apache 2.0 | Hugging Face |
| RoBERTa-base (base) | 124,7M | 512 tokens | Encoder genérico, sin cabeza de clasificación | MIT | Hugging Face |
| Modelos GoEmotions de referencia (p. ej. fine-tunes de RoBERTa-base) | ~125M | 512 tokens | Clasificación multi-etiqueta GoEmotions | variable | Hugging Face |

La comparativa se limita al backbone y a fine-tunes equivalentes sobre GoEmotions, ya que no se dispone de datos de benchmarks de alternativas concretas en la información proporcionada. La principal diferencia de euno-1-emotion-125m frente a un fine-tune estándar es la calibración de temperatura y el umbral ajustado, que mejoran la fiabilidad de las probabilidades (ECE de 0,004).

## Limitaciones y advertencias

- No destinado a soporte de salud mental, diagnóstico ni manejo de crisis, según declara explícitamente la model card.
- Los datos de entrenamiento son comentarios de Reddit etiquetados por anotadores en India; las etiquetas son ruidosas y culturalmente dependientes, lo que introduce sesgos en la percepción de emociones.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación, especialmente en etiquetas minoritarias con macro-F1 de 0,472.
- Solo soporta inglés; el rendimiento en otros idiomas no está evaluado y probablemente sea deficiente.
- Longitud máxima de 512 tokens: textos más largos deben truncarse o dividirse, lo que puede perder contexto emocional.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el modelo base RoBERTa es MIT y GoEmotions es Apache 2.0; conviene conservar las atribuciones.
- En producción, el umbral de decisión (0,30) debe aplicarse tal como indica `euno_meta.json` para reproducir los resultados publicados; usar 0,50 reduce el macro-F1 a 0,437.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un modelo reciente y con poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/originlabs-ai/euno-1-emotion-125m
- Demo (Space): https://huggingface.co/spaces/originlabs-ai/euno-1-demo
- Código: https://github.com/tarungupta11226/euno
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Paper GoEmotions (Demszky et al., 2020): https://arxiv.org/abs/2005.00547
- Paper RoBERTa (Liu et al.): https://arxiv.org/abs/1907.11692
