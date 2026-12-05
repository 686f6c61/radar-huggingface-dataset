# Urdatorn/KainoBERT

## Resumen

KainoBERT es un modelo de lenguaje enmascarado (masked language model) especializado en griego antiguo, desarrollado por Albin Thörn Cleland en la Universidad de Lund. Se construye sobre la arquitectura ModernBERT y se entrena desde inicialización aleatoria, sin partir de pesos de un modelo preexistente, con un vocabulario BPE a nivel de byte de 32.768 tokens adaptado al griego antiguo. Cuenta con 136.120.832 parámetros, 22 capas, dimensión oculta de 768, 12 cabezas de atención y una ventana de contexto de 1.024 tokens.

El modelo resuelve la tarea de fill-mask sobre textos griegos antiguos, incluyendo material politónico, y está pensado como herramienta de investigación filológica: permite evaluar autoría, reconstruir pasajes lagunosos y servir de base para tareas posteriores de procesamiento del griego clásico. Su relevancia radica en que la mayoría de los modelos multilingües no cubren bien el griego antiguo y en que este se entrena con un vocabulario y una superficie de texto diseñados específicamente para ese dominio.

La versión publicada en este repositorio es la cuarta iteración de un proceso de continuación sobre el material que el corpus de preentrenamiento original había excluido deliberadamente (obras de los benchmarks de autoría Sphragis y Sphragis-Metre). El modelo base es `Urdatorn/KainoBERT-sphragis`, y esta revisión incorpora cuatro tramos adicionales de entrenamiento sobre ese material retenido.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, masked language modeling) |
| Parametros totales | 136.120.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | griego antiguo (código `grc`) |
| Licencia | other (compilación de corpus con licencias mixtas; consultar campo `license` de cada registro fuente) |
| Formato de pesos | safetensors |
| Capas | 22 |
| Dimension oculta | 768 |
| Cabezas de atencion | 12 |
| Vocabulario | 32.768 tokens, BPE a nivel de byte |
| Tamano del repo | 2,2 GB |
| Modelo base | Urdatorn/KainoBERT-sphragis |
| Pipeline | fill-mask |

## Arquitectura y entrenamiento

La arquitectura es ModernBERT, un transformer encoder con atención bidireccional, adaptado aquí a la tarea de modelado de lenguaje enmascarado. El modelo se entrena desde cero con un vocabulario BPE a nivel de byte de 32.768 tokens, lo que evita la fragmentación excesiva que sufren los tokenizadores multilingües genéricos al procesar griego politónico. La superficie de entrada recomendada es texto en minúsculas, sin puntuación y con marcas politónicas conservadas (80 % politónico, 20 % letras simples durante el entrenamiento); el tokenizador añade `[CLS]` y `[SEP]`.

El entrenamiento consta de tres fases, todas con enmascaramiento dinámico al 30 %, AdamW fusionado, bf16, batch efectivo de 512 secuencias de 1.024 tokens y dos GPU GH200. La fase 1 (preentrenamiento) usa el corpus `Urdatorn/AncientGreek-no-sphragis`, del que se han eliminado todas las obras de los benchmarks de autoría, sus ediciones y comentarios, y las ventanas de benchmark: 323.225 bloques (331M tokens), learning rate pico 3e-4, schedule coseno, cuatro épocas. La fase 2 continúa desde 3e-5 con optimizador nuevo y parada temprana tras seis evaluaciones sin mejora de 0,002 en pérdida de validación (época 18,2, pérdida 2,380), dando lugar a `KainoBERT-sphragis`. La fase 3, que corresponde a esta revisión, continúa sobre el material eliminado: 313.840 registros descartados íntegros (750M caracteres) más 4.092 líneas eliminadas de registros conservados, empaquetados en 161.745 bloques (166M tokens) con 0,2 % reservado para validación. Se ejecuta en tramos de 30 épocas, cada uno reiniciando el schedule coseno desde 3e-5 con optimizador nuevo, con regla de parada temprana 6 × 0,002. La pérdida de validación sobre el material retenido evoluciona de 2,614 (modelo de fase 2, texto no visto) a 1,977, 1,806, 1,706 y 1,639 tras los tramos 1 a 4, con ganancias por tramo de 0,637, 0,171, 0,100 y 0,067.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask) sobre griego antiguo, con soporte de texto politónico y de texto en letras simples.
- Predicción de tokens enmascarados en pasajes con lagunas, útil para reconstrucción textual y crítica filológica.
- Evaluación de autoría y atribución de textos griegos antiguos mediante probabilidades de tokens enmascarados (el modelo se ha entrenado explícitamente sobre los benchmarks Sphragis y Sphragis-Metre).
- Representaciones contextuales del griego antiguo utilizables como base para fine-tuning en tareas posteriores (POS tagging, lematización, NER, análisis morfológico).
- No soporta tool calling ni function calling: es un encoder bidireccional de fill-mask, no un modelo generativo o conversacional.
- No soporta razonamiento multi-paso ni modo de pensamiento; no hay etiquetas think ni capacidades de agente.
- Capacidades multilingües limitadas al griego antiguo (`grc`); no se ha entrenado para otras lenguas.
- Sin capacidades de visión, audio ni generación de texto libre.

## Casos de uso

- Reconstrucción de pasajes corruptos en ediciones críticas: dado un texto con lagunas o letras ilegibles, el modelo predice los tokens enmascarados y ofrece candidatos ordenados por probabilidad, que el filólogo contrasta con la tradición manuscrita.
- Atribución de autoría en textos griegos: se enmascaran tokens del texto a evaluar y se comparan las probabilidades asignadas por el modelo con las de los corpora de referencia de cada autor, siguiendo el protocolo de los benchmarks Sphragis y Sphragis-Metre.
- Análisis estilométrico y de métrica: el modelo ha visto material del benchmark Sphragis-Metre, lo que permite usarlo para discriminar patrones métricos y de estilo entre obras de autoría discutida.
- Preentrenamiento base para tareas de PLN del griego clásico: sus representaciones contextuales sirven para fine-tuning en lematización, etiquetado morfológico y reconocimiento de entidades nombradas en corpus clásicos.
- Normalización y limpieza de corpus: al haberse entrenado con una superficie controlada (minúsculas, sin puntuación, politónico), puede usarse para validar y armonizar pipelines de preparación de textos griegos antes de otras tareas.
- Docencia e investigación filológica asistida: permite generar ejercicios de completado de texto, comprobar hipótesis de lectura y explorar distribuciones léxicas en pasajes concretos con contexto de hasta 1.024 tokens.
- Evaluación comparativa de modelos de griego antiguo: sirve como referencia de dominio para medir la calidad de tokenizadores y modelos multilingües en `grc`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta pérdidas de validación sobre el material retenido (2,614 para el modelo de fase 2 y 1,639 tras el cuarto tramo de la fase 3), sin tablas comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (bf16/fp16): aproximadamente 0,3 GB para los pesos (136M parámetros), más overhead de activaciones y del tokenizador; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna sirve; para evaluación por lotes de corpus grandes se recomiendan A100, H100 o GH200 (el autor entrenó en dos GH200). Para uso individual, RTX 3060, RTX 4090 o superiores son más que suficientes.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo con al menos 2-4 GB de VRAM, incluidas GTX 1650, RTX 3050 y similares.
- Opciones de despliegue: `transformers` con `AutoModelForMaskedLM` (vía principal), y servidores de inferencia compatibles con modelos encoder, como TGI o vLLM en modo encoder. No hay pesos GGUF publicados, por lo que llama.cpp y Ollama no están disponibles de forma directa sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño (136M parámetros) y el contexto corto (1.024 tokens), se espera un throughput alto en GPU, pero no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KainoBERT | 136M | 1.024 | griego antiguo | other (mixta) | Hugging Face |
| KainoBERT-sphragis | 136M | 1.024 | griego antiguo | other (mixta) | Hugging Face (modelo base de esta revisión) |
| ModernBERT-base | 149M | 8.192 | inglés principalmente | Apache 2.0 | Hugging Face |

La comparación con modelos de griego antiguo de propósito general no está disponible en la información proporcionada; no se han encontrado en la búsqueda datos de benchmarks que permitan contrastar KainoBERT con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ventana de contexto de solo 1.024 tokens, insuficiente para obras completas o pasajes extensos; requiere segmentación previa.
- Modelo exclusivamente de fill-mask: no genera texto libre, no mantiene conversaciones y no soporta tool calling ni agentes.
- Entrenado únicamente en griego antiguo; su uso con griego moderno, latín u otras lenguas producirá resultados no fiables.
- La superficie de entrada importa: el rendimiento óptimo requiere minúsculas, sin puntuación y con marcas politónicas conservadas; desviarse de esa normalización puede degradar las predicciones.
- Riesgo de alucinación en el sentido de predicciones plausibles pero filológicamente incorrectas; las salidas deben tratarse como candidatos, no como lecturas definitivas.
- Sesgos de corpus: el entrenamiento depende de las ediciones digitales disponibles en `Ericu950/AncientGreek` y sus derivados, con posibles desequilibrios de autores, géneros y periodos.
- La licencia es "other" y el corpus es una compilación de licencias mixtas; antes de cualquier uso comercial o redistribución deben consultarse los campos `license` de cada registro fuente y las fichas de los datasets originales.
- El modelo se ha entrenado sobre los benchmarks de autoría Sphragis y Sphragis-Metre; los resultados en esos benchmarks no son una evaluación limpia de generalización, ya que el material ha sido visto durante la fase 3.
- No hay resultados de benchmarks publicados ni pesos cuantizados; el despliegue en producción requiere validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Urdatorn/KainoBERT
- Modelo base: https://huggingface.co/Urdatorn/KainoBERT-sphragis
- Dataset de preentrenamiento: https://huggingface.co/datasets/Urdatorn/AncientGreek-no-sphragis
- Dataset fuente: https://huggingface.co/datasets/Ericu950/AncientGreek
- Repositorio del pipeline: https://github.com/Urdatorn/sphragis_models
- ORCID del autor: https://orcid.org/0009-0003-3731-4038
