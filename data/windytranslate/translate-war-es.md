# WindyTranslate/translate-war-es

## Resumen

`translate-war-es` es un modelo de traducción automática neuronal para el par de idiomas waray-waray (war) a español (es), publicado por Windstorm Labs dentro de su catálogo abierto WindyTranslate. Se trata de un fine-tune mediante LoRA del modelo `Helsinki-NLP/opus-mt-war-es`, que a su vez deriva de la familia Marian de Helsinki-NLP, una arquitectura transformer encoder-decoder especializada en traducción. El modelo cuenta con 74.894.898 parámetros y se distribuye en formato safetensors con licencia Apache 2.0.

El problema que resuelve es la traducción de una lengua de Filipinas con recursos muy limitados (waray-waray) hacia español, un par poco cubierto por los sistemas comerciales. Su relevancia radica en que ofrece una alternativa abierta y ligera (0,3 GB de repositorio) para integrar en pipelines de traducción, aunque su calidad medida es limitada: chrF++ de 28,17 y BLEU de 7,30 en FLORES-200 dev.

El modelo modifica 36 de 254 tensores respecto al original, con un delta máximo absoluto de 6,921e-05, lo que indica un ajuste muy conservador sobre los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | 74.894.898 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio (la model card menciona que existen builds CTranslate2 INT8 fuera de este repo) |
| Idiomas soportados | waray-waray (war) como origen, español (es) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Marian, un transformer encoder-decoder estándar para traducción automática neuronal, heredada de `Helsinki-NLP/opus-mt-war-es`. El ajuste se realizó mediante LoRA (método denominado `windy-hallmark` en la model card) sobre datos de corpus paralelo, y los pesos resultantes se fusionaron en los pesos base. Se modificaron 36 de los 254 tensores, con un delta máximo absoluto de 6,921e-05, verificado tensor a tensor contra el original el 2026-07-26.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset paralelo utilizado ni si hubo técnicas de alineación adicionales. Tampoco se documentan innovaciones técnicas destacables más allá del propio procedimiento de fine-tune con LoRA y su fusión posterior.

## Capacidades

- Traducción de texto de waray-waray a español en una única dirección.
- Generación de texto secuencia a secuencia mediante la API estándar de transformers (`AutoModelForSeq2SeqLM`).
- Procesamiento por lotes con tokenizador y padding (`batch_decode`).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües más allá del par war→es.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Traducción de documentación administrativa o sanitaria para comunidades waray-waray en España: el modelo puede procesar textos en waray y devolver español para facilitar la atención de servicios públicos, aunque la calidad limitada exige revisión humana.
- Integración en pipelines de subtitulado o traducción de contenido audiovisual: al ser un modelo ligero (0,3 GB), puede desplegarse en servidores modestos para traducir transcripciones en waray a español en tiempo casi real.
- Preprocesamiento en proyectos de preservación lingüística: investigadores pueden usar el modelo para generar traducciones preliminares de corpus en waray y acelerar la anotación manual.
- Traducción de contenido web o redes sociales en tiempo real: su tamaño reducido permite ejecutarlo en CPU o GPU de gama baja para traducir publicaciones en waray a español en aplicaciones de monitoreo.
- Base para fine-tuning adicional: al estar bajo Apache 2.0 y en formato transformers, sirve como punto de partida para ajustes con datos propios de dominios específicos.
- Evaluación comparativa de sistemas de traducción de lenguas de bajos recursos: útil como línea base en estudios académicos sobre traducción automática para idiomas filipinos.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (waray → español) | 28,17 | 7,30 | Limited |

La model card indica que la medición se realizó el 2026-08-04 y que se trata de una puntuación de cribado, no de un resultado de publicación. Las bandas definidas por el autor son: Excelente ≥60, Buena 45–60, Usable 30–45, Limitada 15–30, No recomendada <15 (chrF++). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3–0,6 GB en fp32 para los 74,9 M de parámetros; menos de 0,2 GB en int8.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU es suficiente; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer y en equipos sin GPU dedicada.
- Opciones de despliegue: transformers (safetensors), y según la model card existen builds CTranslate2 INT8 fuera de este repositorio; no se documentan integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ (FLORES-200 dev, war→es) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-war-es | 74,9 M | no disponible | 28,17 | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-war-es | 74,9 M (aprox.) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos Marian de Helsinki-NLP para pares filipinos | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible más allá del dato del propio modelo.

## Limitaciones y advertencias

- Una única dirección de traducción: war → es; no traduce español a waray.
- La evaluación es una puntuación de cribado sobre 48 frases, no un resultado de publicación; la calidad real puede variar.
- La banda de calidad es "Limited" (chrF++ 28,17), lo que indica que las traducciones requieren revisión humana en producción.
- El delta de pesos respecto al original es muy pequeño (6,921e-05), por lo que las mejoras sobre el modelo base pueden ser marginales.
- La model card advierte de que la calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tuning aplicado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero inherentes a modelos de traducción de bajos recursos.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo deriva de `Helsinki-NLP/opus-mt-war-es`, cuyos términos deben respetarse.
- No se incluyen builds CTranslate2 INT8 en este repositorio, lo que puede limitar el despliegue optimizado sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-war-es
- Catálogo y puntuaciones: https://windytranslate.com/models/translate-war-es
- Aplicación web Windy Traveler: https://windytraveler.com
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-war-es
