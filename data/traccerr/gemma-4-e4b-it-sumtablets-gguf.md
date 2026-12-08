# TRACCERR/Gemma-4-E4B-IT-Sumtablets-GGUF

## Resumen

Gemma-4-E4B-IT-Sumtablets es un ajuste fino (fine-tuning) del modelo google/gemma-4-E4B-it de Google, especializado en la transliteración y traducción de tablillas cuneiformes sumerias. Lo desarrolla el usuario TRACCERR y se distribuye en formato GGUF, lo que facilita su despliegue en entornos con llama.cpp y herramientas compatibles. El modelo parte de una base instructiva multimodal de aproximadamente 7.500 millones de parámetros y se entrena sobre el dataset colesimmons/SumTablets, orientado a la transcripción de signos cuneiformes y su conversión a texto.

La relevancia de este modelo radica en su nicho: la traducción de sumerio cuneiforme es una tarea con escasez de datos y alta especialización, tradicionalmente abordada por asiriólogos. Un modelo de lenguaje ajustado para transliterar signos y traducir tablillas puede acelerar el trabajo de catalogación y estudio de colecciones epigráficas. El modelo declara soporte para sumerio (su) e inglés (en), y su pipeline en Hugging Face es de traducción.

El acceso al repositorio está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia es propietaria (traccerr-tful-1.1), lo que condiciona su uso comercial. El tamaño del repositorio es de 6,3 GB, coherente con una cuantización GGUF de un modelo de ~7.5B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: google/gemma-4-E4B-it); detalles específicos de la arquitectura base no disponibles en la información proporcionada |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio contiene pesos en formato GGUF; niveles de cuantización concretos no disponibles) |
| Idiomas soportados | su (sumerio), en (inglés) |
| Licencia | traccerr-tful-1.1 (licencia propietaria del autor) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint instructivo google/gemma-4-E4B-it. La arquitectura subyacente corresponde a la familia Gemma 4 de Google, de la que no se detallan en la información disponible los pormenores estructurales (número de capas, tipo de atención, dimensiones ocultas). El ajuste se realiza sobre el dataset colesimmons/SumTablets, orientado a la transliteración de signos cuneiformes sumerios y su traducción. El autor declara un punto de parada óptimo (optimal stopping point) con una pérdida de entrenamiento de 0,3.

No se especifica en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO adicionales sobre el ajuste supervisado. El pipeline declarado es de traducción, y el modelo se distribuye únicamente en formato GGUF, lo que sugiere un flujo de trabajo orientado a inferencia local mediante llama.cpp u otros runners compatibles con GGUF. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Transliteración de signos cuneiformes sumerios a texto latino, según el pipeline de traducción declarado.
- Traducción de contenido sumerio a inglés (idiomas su y en declarados).
- Generación de texto conversacional, heredada del modelo base instructivo google/gemma-4-E4B-it.
- Capacidad multilingüe limitada a los idiomas declarados (sumerio e inglés); no se documentan otros idiomas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Etiquetas think: no se mencionan en la información disponible.

## Casos de uso

- Catalogación de colecciones epigráficas: el modelo puede transliterar tablillas cuneiformes sumerias a texto legible, facilitando la indexación y búsqueda en bases de datos de museos y universidades. Es adecuado por su ajuste específico sobre el dataset SumTablets.
- Asistencia a investigadores en asiriología: permite obtener una primera transliteración automática que el especialista revisa y corrige, reduciendo el tiempo de transcripción manual de tablillas.
- Traducción preliminar de textos sumerios a inglés: útil para generar borradores de traducción que sirvan como punto de partida en la edición de textos cuneiformes.
- Digitalización de archivos de tablillas: integrado en un pipeline de OCR especializado, el modelo puede convertir secuencias de signos en transliteraciones normalizadas para su publicación en repositorios abiertos.
- Docencia y divulgación: permite generar transliteraciones y traducciones de ejemplo para materiales educativos sobre escritura cuneiforme, con revisión humana posterior.
- Investigación comparada de corpus: al convertir tablillas a texto, facilita el análisis estadístico y la búsqueda de patrones léxicos en corpus sumerios de forma automatizada.
- Despliegue local en entornos con recursos limitados: al distribuirse en GGUF, puede ejecutarse en estaciones de trabajo sin GPU dedicada mediante llama.cpp, lo que encaja en proyectos de humanidades digitales con presupuestos ajustados.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Sumerian Cuneiform Transliteration | colesimmons/SumTablets (split test) | Train Loss (optimal stopping point) | 0,3 |
| Sumerian Cuneiform Transliteration | colesimmons/SumTablets (split test) | Character-Level Accuracy | 36,2 |

No se han publicado en la información disponible resultados comparativos con otros modelos en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los valores anteriores son los únicos declarados y no están verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de ~7.5B parámetros en GGUF, las estimaciones orientativas serían aproximadamente 4-5 GB en cuantización Q4, 6-7 GB en Q5/Q6 y 8-9 GB en Q8, si bien los niveles concretos de cuantización del repositorio no se detallan.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar funcionamiento en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 3060 de 12 GB en adelante) y en GPUs de datacenter (A100, H100) para mayor throughput.
- ¿Cabe en GPU de consumo? Probablemente sí en cuantizaciones bajas, dado el tamaño de ~7.5B parámetros y el repositorio de 6,3 GB; no confirmado por el autor en la información disponible.
- Opciones de despliegue: llama.cpp y runners compatibles con GGUF (Ollama, LM Studio, etc.); compatibilidad con vLLM o TGI no disponible en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables especializados en transliteración de sumerio cuneiforme. Como referencia de categoría, se compara con el modelo base del que deriva y con alternativas genéricas de tamaño similar, si bien no se han publicado métricas comparativas en la tarea específica.

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-E4B-IT-Sumtablets | ~7,5B | no disponible | Sumerio cuneiforme (transliteración y traducción) | traccerr-tful-1.1 | GGUF |
| google/gemma-4-E4B-it | ~7,5B (base) | no disponible | Propósito general, instructivo | Licencia de Google (no detallada aquí) | safetensors y otros |
| Alternativas especializadas en lenguas antiguas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar el modelo.
- Licencia propietaria traccerr-tful-1.1: las condiciones de uso comercial no están detalladas en la información disponible; debe revisarse antes de cualquier despliegue en producción.
- Rendimiento limitado en la tarea principal: la precisión a nivel de carácter declarada es del 36,2 %, lo que implica que una parte sustancial de la transliteración requiere corrección humana.
- Riesgo de alucinación: como modelo generativo ajustado sobre un corpus especializado y limitado, puede producir transliteraciones o traducciones plausibles pero incorrectas, especialmente en tablillas dañadas o con signos poco frecuentes.
- Cobertura lingüística restringida a sumerio e inglés; no se documenta soporte para otras lenguas antiguas ni para variantes dialectales.
- Longitud de contexto no documentada: no puede garantizarse el manejo de tablillas extensas o corpus largos sin truncamiento.
- Benchmarks no verificados: los resultados declarados por el autor no han sido validados de forma independiente.
- Especialización estrecha: no debe esperarse un rendimiento de propósito general comparable al del modelo base en tareas ajenas a la epigrafía sumeria.
- Datos de entrenamiento limitados a un único dataset (colesimmons/SumTablets); posibles sesgos derivados de la composición y procedencia de ese corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TRACCERR/Gemma-4-E4B-IT-Sumtablets-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/colesimmons/SumTablets
