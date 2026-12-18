# RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsick

## Resumen

NexteraBERTv2-JaEn-extratiny-jsick es un modelo encoder de clasificación de texto para japonés e inglés, desarrollado por el investigador independiente RikkaBotan. Se trata de un ajuste fino (fine-tuning) del encoder NexteraBERT v2 en su variante extratiny (31,5 millones de parámetros) sobre el conjunto de datos JSICK, perteneciente al benchmark JGLUE, una tarea de inferencia de relación semántica entre pares de frases.

El modelo resuelve la clasificación de relaciones textuales (inferencia, contradicción o neutralidad) entre dos oraciones, con una longitud máxima de 128 tokens durante el ajuste. Su relevancia radica en que ofrece un encoder muy compacto (31,5 M de parámetros, repositorio de 0,1 GB) con un rendimiento reportado de 88,80 de accuracy y 79,47 de MCC en el split de test, lo que lo hace adecuado para despliegues con recursos muy limitados, incluida la inferencia en CPU mediante kernels opcionales y conversión a GGUF.

La arquitectura es un transformer encoder con un mixer denominado BGM2S, implementado con código personalizado (`custom_code`) que requiere `trust_remote_code=True` en `transformers`. Los pesos se publican bajo licencia CC BY-SA 4.0, mientras que el código del modelo es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (NexteraBERT v2, mixer BGM2S) |
| Parametros totales | 31.469.841 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima usada en el ajuste) |
| Tipos de cuantizacion | GGUF (repositorio separado `NexteraBERTv2-JaEn-extratiny-jsick-gguf`); niveles concretos no disponibles |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | CC BY-SA 4.0 (pesos); MIT (código del modelo y encoder preentrenado) |
| Formato de pesos | safetensors; GGUF disponible en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte del encoder preentrenado NexteraBERTv2-JaEn-extratiny (31,5 M de parámetros), una arquitectura transformer encoder con un componente de mezcla denominado BGM2S, cuyo kernel opcional para CPU se incluye en el repositorio (`bgm_kernels.py`). El modelo se carga mediante clases de `transformers` incluidas en el propio repositorio (`modeling_nexterabert_v2_hf.py`, `modeling_nexterabert_v2.py` y `configuration_nexterabert_v2.py`), por lo que es necesario `trust_remote_code=True`.

El ajuste fino se realizó sobre JSICK (JGLUE), con 4.500 ejemplos de entrenamiento. La receta emplea learning rate 3e-5, 5 épocas, batch size 32, weight decay 0,01, optimizador AdamW con β = (0,9, 0,98), schedule de decaimiento lineal con 5 % de warm-up, longitud máxima de 128 tokens y semilla 19. La selección de hiperparámetros (learning rate y épocas) se hizo por mejor puntuación media de validación, conservando la última época. No se dispone de información sobre el número de tokens de preentrenamiento ni sobre la composición del dataset de preentrenamiento del encoder base.

## Capacidades

- Clasificación de pares de frases para inferencia de relación semántica (tarea JSICK de JGLUE), con etiquetas accesibles vía `model.config.id2label`.
- Procesamiento bilingüe japonés-inglés, tanto en pares intraidioma como potencialmente cruzados.
- Clasificación de texto en general mediante `AutoModelForSequenceClassification`, con cabeza de clasificación ajustada.
- Inferencia en CPU gracias al kernel opcional BGM2S incluido en el repositorio.
- Exportación y conversión a GGUF mediante el proyecto NexteraBERTv2.cpp.
- No dispone de generación de texto, tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Inferencia de relación semántica en japonés: dado un par de frases, el modelo devuelve la relación (implicación, contradicción o neutralidad), útil en sistemas de búsqueda semántica y detección de duplicados en corpus japoneses.
- Filtrado de pares de preguntas y respuestas en FAQs: el modelo permite descartar pares inconsistentes antes de indexarlos en un sistema de atención al cliente, con un coste computacional muy bajo al tener 31,5 M de parámetros.
- Detección de contradicciones en bases de conocimiento: en pipelines de curación de datos, el modelo puede marcar afirmaciones incompatibles entre documentos en japonés e inglés.
- Clasificación de titulares y resúmenes en medios: al comparar un titular con el cuerpo de la noticia, el modelo puede señalar si el titular implica, contradice o es neutral respecto al contenido.
- Evaluación de sistemas de traducción o parafraseo: comparando la frase original con la generada, el modelo sirve como métrica de consistencia semántica en japonés e inglés.
- Despliegue en entornos con recursos limitados: con 0,1 GB de repositorio y soporte GGUF más kernel de CPU, puede ejecutarse en servidores sin GPU o en dispositivos periféricos para tareas de clasificación por lotes.
- Moderación y verificación de afirmaciones en foros: el modelo puede comprobar si una respuesta contradice una premisa dada, integrándose en un pipeline de revisión previa a la publicación.

## Benchmarks y rendimiento

| Split | Métrica | Puntuación |
|---|---|---:|
| test | accuracy | 88,80 |
| test | MCC | 79,47 |

La model card del encoder base NexteraBERTv2-JaEn-extratiny reporta 88,73 de accuracy media en JSICK (media de cinco semillas); este repositorio corresponde a la misma configuración entrenada una vez más sobre los 4.500 ejemplos de entrenamiento completos. No se han publicado resultados de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (31,5 M de parámetros, aproximadamente 126 MB en fp32), y del orden de decenas de MB en cuantizaciones GGUF de 4 u 8 bits.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090. Funciona en GPUs de gama baja y en CPU.
- Cabe en cualquier GPU consumer, incluidas integradas, y en CPU mediante el kernel opcional BGM2S.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; GGUF mediante el proyecto NexteraBERTv2.cpp basado en ggml (compatible con el ecosistema llama.cpp); no se mencionan soportes específicos de vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-extratiny-jsick | 31,5 M | 128 tokens | Clasificación JSICK | CC BY-SA 4.0 (pesos), MIT (código) | Hugging Face y GGUF |
| NexteraBERTv2-JaEn-extratiny (base) | 31,5 M | No disponible | Encoder preentrenado | MIT (código) | Hugging Face |
| Otros modelos JSICK de JGLUE | No disponible | No disponible | Clasificación JSICK | No disponible | No disponible |

La información disponible no incluye comparativas con otros modelos de la misma categoría (por ejemplo, encoders japoneses ajustados en JSICK como variantes de BERT o DeBERTa). Los únicos datos comparables son los del propio encoder base, que reporta 88,73 de accuracy media frente a los 88,80 de este ajuste.

## Limitaciones y advertencias

- Longitud máxima de 128 tokens: las frases más largas se truncan, lo que puede degradar la clasificación en pares extensos.
- Solo cubre japonés e inglés; no se ha validado su comportamiento en otros idiomas.
- Es un modelo de clasificación, no de generación: no puede producir texto ni mantener conversaciones.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del repositorio; conviene auditar los archivos antes de usarlo en producción.
- La licencia CC BY-SA 4.0 de los pesos obliga a compartir las obras derivadas bajo la misma licencia y a atribuir al autor; el uso comercial es posible, pero con esas condiciones de compartición.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en pares ambiguos o con negaciones complejas; el MCC de 79,47 indica un margen de error apreciable.
- El modelo se entrenó con una única semilla (19) y una única ejecución sobre el conjunto completo; no se reporta varianza entre semillas para este repositorio concreto.
- No se dispone de información sobre sesgos específicos del dataset JSICK ni sobre su composición demográfica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsick
- Encoder base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny
- Versión GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsick-gguf
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
