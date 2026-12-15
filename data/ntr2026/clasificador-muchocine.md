# ntr2026/clasificador-muchocine

## Resumen

`clasificador-muchocine` es un modelo de clasificación de texto en español obtenido mediante ajuste fino (fine-tuning) de `mrm8488/electricidad-base-discriminator`, un discriminador basado en la arquitectura ELECTRA. Lo publica el usuario `ntr2026` en Hugging Face y su nombre sugiere que está orientado a clasificar reseñas o textos relacionados con cine (posiblemente análisis de sentimiento o categorización de críticas), aunque la model card no lo documenta explícitamente.

El modelo cuenta con aproximadamente 109,8 millones de parámetros en pesos completos y se distribuye en formato safetensors dentro de un repositorio de 1,3 GB. Es un modelo exclusivamente de clasificación (pipeline `text-classification`), no generativo, por lo que su uso se limita a etiquetar secuencias de texto.

Su relevancia es limitada pero práctica: ofrece un clasificador ligero, entrenado con `Trainer` de Transformers y con métricas de validación muy altas (accuracy 0,998 y loss 0,0138 tras 3 épocas), adecuado para tareas de etiquetado binario o multiclase sobre textos en español cuando se dispone de un conjunto de datos propio bien definido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (discriminador transformer, `electricidad-base-discriminator`) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible vía herramientas externas) |
| Idiomas soportados | no disponibles (el modelo base está orientado a español) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en ELECTRA, un enfoque de preentrenamiento que entrena un discriminador para distinguir tokens reales de tokens sustituidos por un generador, lo que resulta más eficiente en cómputo que el enmascaramiento clásico de BERT. El modelo base `mrm8488/electricidad-base-discriminator` es un ELECTRA en español de aproximadamente 110 millones de parámetros, y sobre él se ha realizado un ajuste fino supervisado para clasificación de texto.

El entrenamiento se llevó a cabo con la librería `Trainer` de Transformers (versión 5.27.1), PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3. Los hiperparámetros fueron: learning rate 5e-05, batch size de entrenamiento y evaluación de 64, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y 3 épocas. No se especifica el conjunto de datos de entrenamiento (la model card indica "None dataset") ni si hubo técnicas de regularización o aumento de datos.

## Capacidades

- Clasificación de texto en español mediante el pipeline `text-classification` de Transformers.
- Etiquetado de secuencias completas (una etiqueta por texto), no etiquetado token a token.
- Compatible con `endpoints_compatible` del Hub de Hugging Face, lo que permite desplegarlo como endpoint de inferencia.
- No dispone de capacidades generativas, de razonamiento multi-paso, tool calling ni agentes.
- No se documentan capacidades multilingües más allá del español del modelo base.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Clasificación de reseñas cinematográficas: el modelo puede asignar una etiqueta (por ejemplo, positiva/negativa o género) a críticas de películas en español, aprovechando el ajuste fino sobre un corpus de cine.
- Moderación de comentarios en plataformas de cine: filtrar o etiquetar opiniones de usuarios en foros o webs de reseñas según categorías predefinidas.
- Enrutamiento de tickets o consultas: clasificar mensajes entrantes de usuarios en un servicio de atención al cliente relacionado con cine (quejas, sugerencias, consultas) antes de pasarlos a un agente humano.
- Análisis de opinión en redes sociales: procesar menciones o tuits sobre estrenos y clasificarlos automáticamente para estudios de mercado o seguimiento de marca.
- Etiquetado de catálogos editoriales: clasificar sinopsis o descripciones de películas por temática o género para organizar bases de datos.
- Pipeline de análisis de encuestas: categorizar respuestas abiertas de encuestas de satisfacción sobre salas de cine o plataformas de streaming.
- Filtrado previo en un sistema de recomendación: etiquetar reseñas para alimentar un motor de recomendación basado en contenido.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los declarados por el autor en la model card (conjunto de evaluación no especificado):

| Epoca | Step | Validation loss | Accuracy |
|---|---|---|---|
| 1.0 | 654 | 0.1090 | 0.9701 |
| 2.0 | 1308 | 0.0188 | 0.9966 |
| 3.0 | 1962 | 0.0138 | 0.9980 |

El bloque `model-index` del modelo no incluye resultados adicionales (`results: []`). No hay comparación con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5-1 GB en fp32 para un modelo de ~110 M de parámetros (los pesos ocupan ~440 MB en fp32, ~220 MB en fp16).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; funciona en CPU para cargas moderadas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1060, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), endpoints de Hugging Face, ONNX Runtime, y en general cualquier runtime compatible con modelos transformer de clasificación. No se ha publicado conversión a GGUF ni soporte verificado en llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera baja latencia en GPU y throughput alto con batch grande, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ntr2026/clasificador-muchocine` | ~110 M | no disponible | Clasificación de texto (cine, español) | no disponible | Hugging Face |
| `mrm8488/electricidad-base-discriminator` | ~110 M | no disponible | Modelo base ELECTRA (español) | no disponible | Hugging Face |
| BETO (`dccuchile/bert-base-spanish-wwm-cased`) | ~110 M | 512 tokens | Modelo base BERT (español) | no disponible | Hugging Face |
| RoBERTa-BNE (`PlanTL-GOB-ES/roberta-base-bne`) | ~125 M | 512 tokens | Modelo base RoBERTa (español) | no disponible | Hugging Face |

La comparativa se limita a modelos base de tamaño similar en español; no se dispone de datos de rendimiento comparativo del clasificador frente a alternativas ajustadas para la misma tarea.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el conjunto de datos de entrenamiento, las etiquetas del clasificador ni el dominio exacto, lo que dificulta evaluar su generalización.
- La accuracy de 0,998 en validación puede indicar sobreajuste o un conjunto de evaluación poco representativo; no hay métricas en un conjunto de test independiente.
- No se especifica la licencia, por lo que no se puede garantizar el uso comercial sin consultar al autor.
- Riesgo de alucinación no aplica en sentido generativo, pero sí hay riesgo de clasificaciones erróneas fuera del dominio de entrenamiento.
- El modelo no es multilingüe documentado; su uso fuera del español no está garantizado.
- No se documentan sesgos conocidos ni limitaciones de contexto; al heredar el modelo base, está sujeto a los sesgos de los datos de preentrenamiento de ELECTRA en español.
- El nombre sugiere un dominio concreto (cine), pero no se detalla el esquema de etiquetas, por lo que su reutilización en otras tareas requiere reentrenamiento o verificación previa.

## Enlaces

- Hugging Face: https://huggingface.co/ntr2026/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
