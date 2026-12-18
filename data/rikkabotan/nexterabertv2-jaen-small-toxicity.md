# RikkaBotan/NexteraBERTv2-JaEn-small-toxicity

## Resumen

NexteraBERTv2-JaEn-small-toxicity es un modelo de clasificación de texto (encoder) desarrollado por RikkaBotan, un investigador independiente japones, obtenido mediante fine-tuning del encoder NexteraBERTv2-JaEn-small sobre la tarea de detección de toxicidad del benchmark JGLUE. Resuelve la tarea de clasificar pares de frases o frases individuales en categorías de toxicidad, con soporte bilingüe japones-ingles.

El modelo cuenta con 85,8 millones de parámetros, una ventana máxima de 512 tokens y se distribuye bajo licencia MIT en formato safetensors, con una versión GGUF cuantizada disponible en un repositorio separado. Es relevante porque ofrece un clasificador de toxicidad ligero y bilingüe con métricas publicadas (91,57 de accuracy y 82,76 de MCC en test) y código incluido en el repositorio para su uso con `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERT v2 (encoder, clase `nexterabert_v2`, con mixer BGM2S) |
| Parametros totales | 85.824.530 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | GGUF (repositorio separado `NexteraBERTv2-JaEn-small-toxicity-gguf`) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (principal), GGUF (cuantizado) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo BERT de la familia NexteraBERT v2, con 85,8 millones de parámetros y un componente denominado mixer BGM2S (se incluye un kernel opcional de CPU en `bgm_kernels.py`). Se inicializa desde el encoder preentrenado NexteraBERTv2-JaEn-small y se ajusta para clasificación de secuencias con una cabeza de tarea.

El fine-tuning se realizó sobre el conjunto de toxicidad de JGLUE (1.598 ejemplos de entrenamiento) con los siguientes hiperparámetros: learning rate 5e-5, 2 épocas, batch size 64, weight decay 0,01, optimizador AdamW con β = (0,9, 0,98), schedule de decaimiento lineal con 5% de warm-up, longitud máxima de 512 tokens y semilla 19. La selección de modelo se hizo por mejor puntuación media de validación, conservando la última época. La model card indica que la tabla JGLUE del modelo base reporta 91,01 para Toxicidad (media de accuracy en test de los cinco modelos de una validación cruzada de 5 folds), mientras que este repositorio contiene la misma configuración entrenada una vez más sobre los 1.598 ejemplos completos.

## Capacidades

- Clasificación de texto para detección de toxicidad en pares de frases o frases individuales (pipeline `text-classification`).
- Soporte bilingüe japones-ingles.
- Entrada de hasta 512 tokens.
- Uso mediante `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`.
- Conversión y cuantización a GGUF mediante el proyecto NexteraBERTv2.cpp (basado en ggml).
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Moderación de comentarios en plataformas japonesas e inglesas: el modelo clasifica pares de frases o frases sueltas en categorías de toxicidad con 512 tokens de contexto, adecuado para filtrar comentarios antes de publicación.
- Filtrado previo de datasets de entrenamiento: puede puntuar pares de frases de un corpus bilingüe para eliminar contenido tóxico antes de usarlo en el entrenamiento de otros modelos.
- Moderación en foros y comunidades bilingües: al soportar ja y en, un único modelo cubre ambos idiomas sin necesidad de dos clasificadores separados.
- Detección de toxicidad en sistemas de atención al cliente: integrado como paso de preprocesado en un pipeline que marque conversaciones potencialmente abusivas para revisión humana.
- Evaluación de calidad en plataformas de anotación: el clasificador puede usarse como referencia automática para contrastar las etiquetas de toxicidad asignadas por anotadores.
- Despliegue en entornos con recursos limitados: con 85,8 millones de parámetros y versión GGUF, puede ejecutarse en CPU o en GPUs de gama baja para tareas de moderación en tiempo real.
- Investigación en NLP japones: punto de partida para experimentos de fine-tuning sobre JGLUE u otras tareas de clasificación con el encoder NexteraBERT v2.

## Benchmarks y rendimiento

| Split | Metrica | Puntuacion |
|---|---|---:|
| test | accuracy | 91,57 |
| test | MCC | 82,76 |

Las puntuaciones están multiplicadas por 100 según la model card. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB para los pesos (85,8 M de parámetros); en fp16/bf16 alrededor de 0,17 GB. Con cuantización GGUF el consumo es aún menor.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe en GPUs consumer como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer sin problemas gracias a su tamaño reducido.
- Opciones de despliegue: `transformers` (con `trust_remote_code=True`), llama.cpp/ggml mediante NexteraBERTv2.cpp y los ficheros GGUF del repositorio `NexteraBERTv2-JaEn-small-toxicity-gguf`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el propio modelo base NexteraBERTv2-JaEn-small (mismo encoder, sin fine-tuning de toxicidad) reporta 91,01 de accuracy media en la tarea de Toxicidad de JGLUE según la model card, frente a 91,57 de este modelo fine-tuned.

## Limitaciones y advertencias

- Entrenado con solo 1.598 ejemplos de entrenamiento, lo que limita la cobertura de patrones de toxicidad y puede provocar falsos positivos o negativos en dominios distintos al de JGLUE.
- Riesgo de alucinación no aplica directamente (es un clasificador), pero sí existe riesgo de clasificaciones erróneas en textos ambiguos o sarcásticos.
- Limitado a japones e ingles; no soporta otros idiomas.
- Ventana máxima de 512 tokens, insuficiente para documentos largos sin fragmentación previa.
- La licencia MIT del modelo no modifica los términos del LLM-jp Toxicity Dataset (CC BY 4.0) utilizado para el entrenamiento.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene revisar los ficheros `modeling_nexterabert_v2.py` y `configuration_nexterabert_v2.py` antes de usarlo en producción.
- No se han publicado análisis de sesgos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-toxicity
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small
- Versión GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-toxicity-gguf
- Repositorio GitHub (NexteraBERTv2.cpp): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
