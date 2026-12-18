# RikkaBotan/NexteraBERTv2-JaEn-extratiny-toxicity

## Resumen

NexteraBERTv2-JaEn-extratiny-toxicity es un modelo encoder de clasificación de texto desarrollado por RikkaBotan, un investigador independiente japones, obtenido por ajuste fino del encoder NexteraBERTv2-JaEn-extratiny sobre la tarea de detección de toxicidad del benchmark JGLUE. Con 31,5 millones de parámetros, es un modelo compacto orientado a clasificación binaria de toxicidad en japones e ingles, con una ventana de contexto de 512 tokens.

El modelo resuelve la tarea de moderación de contenido: dado un texto (o un par de textos), devuelve una etiqueta de clasificación indicando si es tóxico. Su relevancia radica en que ofrece un clasificador especializado y ligero (0,1 GB de repositorio, pesos en safetensors) que puede ejecutarse en CPU o en GPU de gama baja, con una precisión de test del 89,89 % y MCC de 79,29 en el conjunto de evaluación de JGLUE Toxicity.

La arquitectura es un encoder tipo transformer con un mixer propio denominado BGM2S, distribuido con código personalizado que requiere `trust_remote_code=True`. El modelo se publica bajo licencia MIT y dispone de conversión a GGUF mediante el proyecto NexteraBERTv2.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer con mixer BGM2S (NexteraBERT v2) |
| Parametros totales | 31.469.584 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | GGUF (repositorio separado con archivos cuantizados); no se detallan los niveles concretos |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo principal); GGUF (repo cuantizado) |

## Arquitectura y entrenamiento

El modelo parte del encoder preentrenado NexteraBERTv2-JaEn-extratiny, de arquitectura tipo transformer con un componente propio llamado BGM2S mixer, que cuenta con un kernel opcional de CPU en el repositorio (`bgm_kernels.py`). El modelo base fue preentrenado con datos en japones e ingles y evaluado en el benchmark JGLUE, según indica la model card del modelo base.

El ajuste fino se realizó sobre la tarea Toxicity de JGLUE con 1.598 ejemplos de entrenamiento. La receta emplea tasa de aprendizaje 5e-5, 2 épocas, tamaño de lote 64, weight decay 0,01, optimizador AdamW con β = (0,9, 0,98), decaimiento lineal con 5 % de warm-up, longitud máxima de 512 tokens y semilla 19. La selección de hiperparámetros se hizo por mejor puntuación media de validación, conservando la última época. No se menciona uso de RLHF ni DPO, algo coherente con un modelo de clasificación.

## Capacidades

- Clasificación de texto (pipeline `text-classification`) para detección de toxicidad, con soporte de pares de frases (entrada de dos segmentos).
- Clasificación binaria de contenido tóxico en japones e ingles.
- Manejo de entradas de hasta 512 tokens.
- Ejecución en CPU gracias al kernel opcional BGM2S y a la disponibilidad de archivos GGUF.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es exclusivamente un encoder de clasificación.

## Casos de uso

- Moderación de comentarios en foros y redes sociales: el modelo clasifica cada mensaje como tóxico o no tóxico en una sola pasada, con 512 tokens de contexto suficientes para comentarios y publicaciones habituales, y un coste de inferencia muy bajo al tener 31,5 M de parámetros.
- Filtrado previo en pipelines de datos de entrenamiento: se puede usar para eliminar ejemplos tóxicos de corpus en japones e ingles antes de entrenar modelos generativos, ejecutando el clasificador en CPU en lotes grandes.
- Clasificación de pares de frases en sistemas de revisión: al aceptar dos segmentos de entrada, permite evaluar la relación entre una consulta y una respuesta (por ejemplo, detectar respuestas tóxicas a una pregunta concreta).
- Moderación en tiempo real en aplicaciones de chat: al caber en CPU y existir versión GGUF, se puede integrar en servicios con requisitos de latencia estrictos sin necesidad de GPU.
- Análisis de toxicidad en investigación en PLN: sirve como línea base reproducible (receta de ajuste fino publicada, semilla fija) para comparar métodos de moderación en japones.
- Despliegue en entornos con recursos limitados: el repositorio ocupa 0,1 GB, por lo que puede empaquetarse en contenedores pequeños o dispositivos periféricos para filtrado local de contenido.

## Benchmarks y rendimiento

| Split | Metrica | Puntuacion |
|---|---|---:|
| test | accuracy | 89,89 |
| test | MCC | 79,29 |

La model card del modelo base reporta 86,97 de accuracy media en Toxicity para los cinco modelos de la validación cruzada de 5 particiones; este repositorio contiene la misma configuración entrenada una vez más sobre los 1.598 ejemplos de entrenamiento completos. No se han publicado resultados de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,13 GB en FP32 (31,5 M de parámetros × 4 bytes) y alrededor de 0,06 GB en FP16; con cuantización GGUF, por debajo de 0,05 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se requiere A100 ni H100. Funciona en RTX 4090, RTX 3060, GTX 1650 y similares.
- Cabe en GPU de consumo y también en CPU, donde es plenamente viable gracias a su tamaño y al kernel opcional BGM2S.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; GGUF mediante NexteraBERTv2.cpp (basado en ggml), lo que permite integración con runtimes compatibles con GGUF para clasificación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-extratiny-toxicity | 31,5 M | 512 tokens | Clasificación de toxicidad (ja/en) | MIT | Hugging Face + GGUF |
| NexteraBERTv2-JaEn-extratiny | 31,5 M | 512 tokens | Encoder base (JGLUE) | MIT | Hugging Face |
| Otros clasificadores de toxicidad en japones | no disponible | no disponible | Clasificación de toxicidad | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa con ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse sobre el LLM-jp Toxicity Dataset, puede heredar los sesgos de ese corpus.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, con un MCC de 79,29 que indica margen de error apreciable.
- Limitaciones de contexto e idioma: ventana máxima de 512 tokens; solo japones e ingles; textos más largos deben truncarse o dividirse.
- Restricciones de licencia: el modelo es MIT, pero el LLM-jp Toxicity Dataset es CC BY 4.0, cuyos términos no cambian por la licencia del modelo.
- Caveats para producción: requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio y debe revisarse antes de desplegar; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria; la puntuación de 89,89 corresponde a un único entrenamiento sobre todos los datos de entrenamiento y no a la media de la validación cruzada (86,97).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-toxicity
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny
- Versión GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-toxicity-gguf
- Repositorio GitHub (NexteraBERTv2.cpp): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
