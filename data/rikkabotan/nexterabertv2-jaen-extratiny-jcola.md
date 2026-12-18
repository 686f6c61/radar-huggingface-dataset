# RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcola

## Resumen

NexteraBERTv2-JaEn-extratiny-jcola es un modelo de clasificación de texto en japonés e inglés obtenido al ajustar (fine-tuning) el encoder NexteraBERT v2 extratiny sobre la tarea JCoLA del benchmark JGLUE (evaluación de aceptabilidad lingüística de pares de frases en japonés). Lo desarrolla RikkaBotan, un investigador independiente japonés, y se publica en Hugging Face bajo la librería transformers con código propio que requiere `trust_remote_code=True`.

El modelo cuenta con 31,5 millones de parámetros (31.469.584 según los metadatos del Hub) y un tamaño de repositorio de 0,1 GB, lo que lo sitúa en la categoría de encoders muy ligeros orientados a inferencia en CPU o GPU de gama baja. Se entrenó con una longitud máxima de 64 tokens, 5 épocas, batch size 64 y learning rate 3e-5, y se libera con licencia CC BY-SA 4.0 en los pesos (por herencia de la licencia de JCoLA) y MIT en el código.

Su relevancia radica en ofrecer una alternativa compacta y reproducible para tareas de clasificación de pares de frases en japonés, con receta de ajuste documentada y soporte de cuantización GGUF mediante el proyecto NexteraBERTv2.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder NexteraBERT v2 (familia `nexterabert_v2`, con mezclador BGM2S) |
| Parametros totales | 31.469.584 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens (longitud máxima usada en el ajuste) |
| Tipos de cuantizacion | GGUF (disponible en el repositorio `NexteraBERTv2-JaEn-extratiny-jcola-gguf`); niveles concretos no disponibles |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | CC BY-SA 4.0 (pesos); MIT (código del modelo y encoder preentrenado) |
| Formato de pesos | safetensors (con código Python incluido y archivos GGUF aparte) |

## Arquitectura y entrenamiento

El modelo parte del encoder preentrenado NexteraBERTv2-JaEn-extratiny, una arquitectura `nexterabert_v2` de tipo encoder con un componente denominado BGM2S mixer (el repositorio incluye `bgm_kernels.py`, un kernel opcional de CPU para dicho mezclador). Sobre ese encoder se añade una cabeza de clasificación de secuencias (`AutoModelForSequenceClassification`) para la tarea JCoLA, que evalúa la aceptabilidad gramatical de pares de frases en japonés.

El ajuste se realizó sobre los 6.919 ejemplos de entrenamiento de JCoLA con la siguiente receta: inicialización desde el encoder preentrenado, learning rate 3e-5, 5 épocas, batch size 64, weight decay 0,01, optimizador AdamW con β = (0,9, 0,98), scheduler de decaimiento lineal con 5 % de warm-up, longitud máxima de 64 tokens y semilla 19. La selección de hiperparámetros se hizo por mejor puntuación media de validación, conservando la última época. No se documenta en la información disponible el número de tokens de preentrenamiento del encoder base ni si hubo fases de RLHF o DPO (no aplicables en un encoder de clasificación).

## Capacidades

- Clasificación de pares de frases en japonés (tarea JCoLA: juicio de aceptabilidad lingüística).
- Clasificación de texto en general mediante la cabeza de secuencia (`text-classification`).
- Procesamiento bilingüe japonés-inglés según los metadatos del modelo.
- Entrada de una o dos frases (el tokenizador acepta `text` y `text_pair`).
- Ejecución con código propio del repositorio (`trust_remote_code=True`).
- Conversión y cuantización a GGUF mediante NexteraBERTv2.cpp para despliegue en CPU.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso (es un encoder de clasificación).

## Casos de uso

- Filtrado de corpus japoneses: usar el modelo para puntuar pares de frases y descartar ejemplos gramaticalmente inaceptables antes de entrenar modelos generativos, aprovechando su bajo coste computacional (31,5 M de parámetros).
- Evaluación de calidad de traducción automática: comparar frase fuente y traducción como par de entrada y usar la probabilidad de aceptabilidad como señal auxiliar de calidad en pipelines de MT japonés-inglés.
- Detección de errores gramaticales en textos cortos: integrar el clasificador en correctores o linters para frases de hasta 64 tokens, con inferencia en CPU gracias a los archivos GGUF.
- Anotación asistida en investigación lingüística: preetiquetar pares de frases en estudios de aceptabilidad para reducir el trabajo manual de anotadores humanos.
- Componente en sistemas de moderación o filtrado de contenido en japonés: clasificar pares de frases candidatas en un pipeline de revisión previa, dado su tamaño reducido y su licencia abierta.
- Banco de pruebas para comparativas de encoders pequeños: servir como línea base reproducible (receta y semilla documentadas) frente a otros encoders ligeros en tareas JGLUE.

## Benchmarks y rendimiento

La model card de este repositorio no incluye tabla de resultados propia (la tabla aparece vacía). El dato disponible es el reportado en la model card del encoder base NexteraBERTv2-JaEn-extratiny: 79,57 en JCoLA, correspondiente a la precisión media de test de los cinco modelos de una validación cruzada de 5 folds. Este repositorio contiene la misma configuración entrenada una vez más sobre los 6.919 ejemplos de entrenamiento completos, pero no se publica su puntuación en la información disponible.

| Tarea | Metrica | Resultado | Fuente |
|---|---|---|---|
| JCoLA (JGLUE) | Precision media de test (5-fold CV) | 79,57 | Model card del encoder base |
| JCoLA (este checkpoint) | No disponible | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,13 GB solo de pesos (31,5 M × 4 bytes), más activaciones mínimas; en fp16/bf16 alrededor de 0,06 GB.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, incluso iGPU) y en CPU sin problemas.
- Con cuantización GGUF (disponible en `NexteraBERTv2-JaEn-extratiny-jcola-gguf`) el consumo de memoria es aún menor, adecuado para entornos embebidos.
- Opciones de despliegue: transformers con `trust_remote_code=True`; inferencia en CPU mediante NexteraBERTv2.cpp (basado en ggml) con los archivos GGUF; no se documenta soporte específico de vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (31,5 M de parámetros y secuencias de hasta 64 tokens) se espera inferencia de milisegundos en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa se limita a características estructurales.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-extratiny-jcola | 31,5 M | 64 tokens (ajuste) | Clasificacion JCoLA (ja/en) | CC BY-SA 4.0 (pesos), MIT (codigo) | Hugging Face + GGUF |
| NexteraBERTv2-JaEn-extratiny (base) | 31,5 M | No disponible | Encoder preentrenado | MIT (codigo), licencia de pesos no disponible | Hugging Face |
| Otros encoders ligeros para JGLUE | No disponible | No disponible | Clasificacion japonesa | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al entrenarse sobre JCoLA (datos en japonés), el comportamiento en inglés puede ser limitado pese a figurar como idioma soportado.
- Riesgo de alucinación: no aplica en sentido generativo, pero la clasificación puede producir falsos positivos y negativos en pares de frases fuera de la distribución de JCoLA.
- Limitación de contexto: el ajuste usa una longitud máxima de 64 tokens, por lo que frases más largas se truncarán y la precisión puede degradarse.
- Restricción de licencia: los pesos son CC BY-SA 4.0 (obligación de compartir bajo la misma licencia y de atribuir), lo que afecta a su uso comercial en productos derivados; el código es MIT.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar código Python del repositorio; conviene auditar `modeling_nexterabert_v2_hf.py` antes de usarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad ni reportes de uso en producción.
- No se publica la puntuación de este checkpoint concreto en JCoLA; el 79,57 corresponde a la media de 5 folds del encoder base, no a este modelo entrenado con todos los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcola
- Encoder base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny
- Archivos GGUF cuantizados: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcola-gguf
- Repositorio NexteraBERTv2.cpp (conversión GGUF y cuantización): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
