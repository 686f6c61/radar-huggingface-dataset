# RikkaBotan/NexteraBERTv2-JaEn-tiny-jcola

## Resumen

NexteraBERTv2-JaEn-tiny-jcola es un modelo encoder de clasificación de texto en japonés e inglés, desarrollado por el investigador independiente RikkaBotan. Se trata de un ajuste fino (fine-tuning) del encoder preentrenado NexteraBERTv2-JaEn-tiny sobre la tarea JCoLA del benchmark JGLUE, orientada a la evaluación de aceptabilidad gramatical en japonés. El modelo cuenta con 52,1 millones de parámetros y está diseñado para clasificación de pares de frases (aceptabilidad lingüística).

La relevancia de esta ficha radica en que documenta un modelo pequeño y ligero (repo de 0,2 GB) que puede ejecutarse en CPU o GPU de gama baja, con soporte para cuantización GGUF mediante el proyecto NexteraBERTv2.cpp. Es un ejemplo de modelo de investigación con licencia CC BY-SA 4.0 en los pesos y MIT en el código, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERT v2 (encoder, con mixer BGM2S) |
| Parametros totales | 52.057.872 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con longitud máxima de 64 tokens) |
| Tipos de cuantizacion | GGUF (disponible en repo separado) |
| Idiomas soportados | ja, en |
| Licencia | cc-by-sa-4.0 (pesos); MIT (código del modelo y encoder preentrenado) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en el encoder NexteraBERT v2 en su variante tiny, que incorpora un mixer denominado BGM2S (con kernel opcional para CPU en `bgm_kernels.py`). El código del modelo es personalizado y requiere `trust_remote_code=True` para cargarse con transformers. El ajuste fino se realizó sobre JCoLA (JGLUE), una tarea de clasificación de aceptabilidad gramatical en japonés.

Los hiperparámetros de fine-tuning documentados son: learning rate 2e-5, 5 épocas, batch size 64, weight decay 0,01, optimizador AdamW con β = (0,9, 0,98), schedule de decaimiento lineal con 5% de warm-up, longitud máxima de 64 tokens y semilla 19. El repositorio almacena la configuración entrenada una vez sobre los 6.919 ejemplos de entrenamiento completos, mientras que la model card del modelo base reporta una precisión media de test de 80,61 para JCoLA obtenida mediante validación cruzada de 5 folds con cinco modelos.

## Capacidades

- Clasificación de texto (pipeline `text-classification`), específicamente clasificación de pares de frases para aceptabilidad gramatical.
- Procesamiento bilingüe japonés-inglés.
- Soporte de inferencia con `AutoModelForSequenceClassification` y `trust_remote_code=True`.
- Conversión y cuantización a GGUF mediante NexteraBERTv2.cpp (basado en ggml).
- No dispone de generación de texto, tool calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Evaluación de aceptabilidad gramatical en japonés: el modelo clasifica pares de frases para determinar si una oración es gramaticalmente aceptable, lo que resulta útil en pipelines de control de calidad de corpus o en sistemas de corrección lingüística.
- Filtrado de datos de entrenamiento: puede emplearse para descartar oraciones mal formadas en la construcción de datasets en japonés antes de entrenar modelos generativos.
- Investigación en lingüística computacional: sirve como baseline ligero para experimentos sobre fenómenos gramaticales del japonés (JCoLA) con un coste computacional mínimo.
- Clasificación de pares de frases en entornos con recursos limitados: al tener 52,1M de parámetros y versiones GGUF, puede desplegarse en CPU para tareas de clasificación por lotes.
- Componente en pipelines de moderación o validación de texto: como clasificador auxiliar en sistemas que necesitan verificar la corrección de frases generadas por otros modelos.
- Experimentación educativa: modelo pequeño y con código incluido en el repositorio, adecuado para estudiar fine-tuning de encoders y cuantización GGUF en un entorno reproducible.

## Benchmarks y rendimiento

La tabla de resultados de la model card no incluye puntuaciones propias del repositorio (la fila de métricas está vacía). El único dato disponible es la precisión media de test de 80,61 para JCoLA reportada en la model card del modelo base NexteraBERTv2-JaEn-tiny, correspondiente a la media de cinco modelos de validación cruzada de 5 folds. Este repositorio contiene la misma configuración entrenada una vez sobre los 6.919 ejemplos de entrenamiento completos.

| Split | Metric | Score |
|---|---|---|
| no disponible | no disponible | no disponible (el modelo base reporta 80,61 en JCoLA) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (52,1M de parámetros, aproximadamente 208 MB de pesos), y aún menor en GGUF cuantizado.
- GPU recomendadas: cualquier GPU consumer moderna; el modelo cabe en GPUs de gama baja e incluso en CPU.
- Cabe en consumer GPU: sí, en cualquier GPU con más de 1 GB de VRAM (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: transformers con `trust_remote_code=True`; GGUF mediante NexteraBERTv2.cpp (basado en ggml); el kernel CPU opcional `bgm_kernels.py` permite ejecución en CPU.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-jcola | 52,1M | no disponible (64 tokens en entrenamiento) | Clasificación JCoLA | CC BY-SA 4.0 (pesos) | Hugging Face + GGUF |
| NexteraBERTv2-JaEn-tiny | no disponible | no disponible | Encoder base | MIT | Hugging Face |
| Otros modelos JCoLA de JGLUE | no disponible | no disponible | Clasificación JCoLA | no disponible | no disponible |

No se dispone de datos comparativos detallados con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación no aplica directamente (es un clasificador), pero la precisión en JCoLA es limitada (80,61 en el modelo base), por lo que puede cometer errores en casos ambiguos.
- La longitud máxima de entrenamiento es de 64 tokens, lo que restringe el uso a frases cortas.
- Licencia CC BY-SA 4.0 en los pesos: impone obligaciones de atribución y compartir igual, lo que puede condicionar el uso comercial y la redistribución de modelos derivados.
- El código del modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene revisarlo antes de usarlo en producción.
- Solo soporta japonés e inglés; no hay evidencia de rendimiento en otros idiomas.
- Es un modelo de investigación con 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria extensa.
- La model card no publica métricas propias del repositorio, solo remite a las del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jcola
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny
- Versión GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jcola-gguf
- GitHub (NexteraBERTv2.cpp): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
