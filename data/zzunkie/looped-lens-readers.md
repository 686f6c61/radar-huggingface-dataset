# zzunkie/looped-lens-readers

## Resumen

`zzunkie/looped-lens-readers` es un conjunto de pesos auxiliares publicados por el equipo zzunkie para la fase 2 del Looped Lens Challenge, un certamen de interpretabilidad mecanicista. No es un modelo de lenguaje generativo, sino dos lectores lineales de baja dimension que se aplican a estados ocultos del modelo base `thinkingmachines/Inkling-2-Mini` durante su ejecución en la infraestructura NDIF.

El archivo `readers-16.safetensors` contiene dos componentes: `patch.*`, que clasifica parches de imagen a partir de su embedding (colores, luz/oscuridad y palabras de objeto) mediante una pequeña red con activación GELU y conexión residual; y `verse.*`, que a partir del estado tras las primeras seis capas detecta finales de línea de pareados y predice la palabra final y sus rimas. Ambos se ajustaron con datos públicos y propios, sin usar preguntas del reto ni de WorkspaceBench.

Su relevancia es metodológica: ilustra cómo construir sondas interpretables y ligeras sobre un modelo multimodal congelado, con licencia Apache 2.0 y sin dependencias de texto o imágenes en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas lineales de baja dimensión sobre estados ocultos del modelo base (no es un transformer completo) |
| Parametros totales | No disponible (el repo ocupa 0.0 GB; pesos muy pequeños) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (depende del modelo base `thinkingmachines/Inkling-2-Mini`) |
| Tipos de cuantizacion | No disponible (safetensors en precisión de entrenamiento) |
| Idiomas soportados | No disponibles (los lectores operan sobre tokens del modelo base; el lector de versos usa inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`readers-16.safetensors`) |

## Arquitectura y entrenamiento

Los lectores son módulos de interpretabilidad, no modelos generativos. El lector de parches (`patch.*`) toma el embedding `e` del parche (primer estado reservado, normalizado a RMS unitaria) y calcula `s = patch.b · gelu(patch.a · e + patch.a0) + patch.b0 + patch.skip · e`, una red de una capa oculta con conexión residual que puntúa 11 colores, luz/oscuridad y palabras de objeto. La distinción entre parche de imagen y token de texto se hace por la norma del embedding (inferior a 30 frente a 39 o más para texto).

El lector de versos (`verse.*`) opera sobre el estado reservado tras las primeras seis capas en el salto de línea que cierra la primera línea de un pareado o en el marcador de respuesta de una petición de completar pareado. Una compuerta (`verse.gate`) separa estas lecturas de otras; un mapa de bajo rango identifica la palabra final, y las rimas se obtienen de una tabla derivada del CMU Pronouncing Dictionary (el lector no demuestra que el modelo haya elegido ya su siguiente rima).

Datos de ajuste: 5.000 fotografías de Visual Genome (CC BY 2.0) con cajas de Visual Genome (CC BY 4.0), 900 imágenes sintéticas propias (páginas de texto, pantallas, gráficos, formas) y 3.112 imágenes de PixMo-Cap (ODC-BY 1.0) solo para colores. Para versos: 48.000 líneas y 5.500 prompts propios para la compuerta, y 39.127 líneas con palabra final de un solo token para el mapa de palabras, procedentes de Gutenberg Poetry Corpus (CC0) y Tatoeba (CC BY 2.0).

## Capacidades

- Clasificación de parches de imagen: colores, tono claro/oscuro y palabras de objeto a partir del embedding del parche.
- Detección de finales de línea de pareados y marcadores de petición de completado.
- Predicción de la palabra final de una línea y listado de rimas candidatas ordenadas por frecuencia.
- Separación entre parches de imagen y tokens de texto mediante la norma del embedding.
- Compuerta para distinguir lecturas de pareado de otros contextos.
- No es un modelo de generación de texto, código, visión ni tool calling; no tiene capacidades de agente ni multilingües propias.

## Casos de uso

- Investigación en interpretabilidad mecanicista: aplicar `patch.*` a los estados de un modelo multimodal para auditar qué información visual (color, objeto) está codificada en cada parche y en qué capa aparece.
- Análisis de representaciones lingüísticas en poesía: usar `verse.*` para estudiar si el modelo base planifica la rima antes del salto de línea, comparando la predicción de la palabra final con la rima realmente generada.
- Evaluación de modelos multimodales en NDIF: integrar los lectores en pipelines de la infraestructura NDIF para inspeccionar estados reservados sin reentrenar el modelo base.
- Docencia y divulgación: demostrar con un ejemplo reproducible cómo una sonda lineal de pocos parámetros extrae atributos interpretables de estados ocultos.
- Auditoría de sesgos visuales: medir la distribución de colores y objetos detectados en un corpus de imágenes para detectar desequilibrios en las representaciones del modelo.
- Validación de pipelines de datos: comprobar que los embeddings de parches de imagen y de tokens de texto se separan correctamente por norma, como control de calidad en la preparación de entradas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los pesos de los lectores son muy pequeños (el repositorio ocupa 0.0 GB) y se ejecutan sobre estados del modelo base.
- GPU recomendadas: no disponible; la carga real depende de `thinkingmachines/Inkling-2-Mini` y de la infraestructura NDIF.
- Cabe en GPU de consumo: sí, los lectores por sí solos; el modelo base requiere hardware aparte no especificado.
- Opciones de despliegue: carga directa con `safetensors`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zzunkie/looped-lens-readers` | Sondas de interpretabilidad | No disponible (muy pequeños) | No aplica | Apache 2.0 | Hugging Face |
| `thinkingmachines/Inkling-2-Mini` | Modelo base multimodal | No disponible | No disponible | No disponible | Hugging Face |
| Sondas de equipos interpretune, Pranav B, prismane16, SabaPivot y David Vodopija | Sondas de interpretabilidad | No disponible | No aplica | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, imágenes ni respuestas; solo puntúa estados ocultos.
- El lector de versos no demuestra que el modelo base haya planificado la rima; la rima proviene de una tabla externa (CMU Pronouncing Dictionary).
- El lector de parches se ajustó con un conjunto limitado (5.000 fotos de Visual Genome, 900 imágenes sintéticas y 3.112 de PixMo-Cap solo para colores); puede generalizar mal fuera de esas distribuciones.
- La separación parche/texto por norma del embedding (30 frente a 39) es un umbral heurístico y puede fallar en modelos o tokenizadores distintos.
- Los lectores están acoplados a `thinkingmachines/Inkling-2-Mini` y a sus estados reservados; no son portables a otros modelos sin reajuste.
- El lector de versos está orientado al inglés (Gutenberg Poetry Corpus, Tatoeba y CMU Pronouncing Dictionary).
- No se incluyen datos de texto, imágenes ni estados capturados en el repositorio; su uso requiere acceso al modelo base y a NDIF.
- Licencia Apache 2.0 para los pesos, pero los datos de entrenamiento tienen licencias propias (CC BY 2.0, CC BY 4.0, ODC-BY 1.0, CC0) que deben respetarse en cualquier redistribución derivada.

## Enlaces

- Hugging Face: https://huggingface.co/zzunkie/looped-lens-readers
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Visual Genome (paper): https://arxiv.org/abs/1602.07332
- PixMo-Cap: https://huggingface.co/datasets/allenai/pixmo-cap
- Gutenberg Poetry Corpus: https://github.com/aparrish/gutenberg-poetry-corpus
- Tatoeba: https://tatoeba.org
- COCO: https://cocodataset.org
- Licencia CC BY 2.0: https://creativecommons.org/licenses/by/2.0/
