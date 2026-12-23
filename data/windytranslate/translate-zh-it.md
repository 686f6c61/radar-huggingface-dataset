# WindyTranslate/translate-zh-it

## Resumen

translate-zh-it es un modelo de traducción automática neuronal para el par de idiomas chino (zh) a italiano (it), publicado por Windstorm Labs dentro de su catálogo WindyTranslate. Se trata de un fine-tune completo del modelo Helsinki-NLP/opus-mt-zh-it, que a su vez deriva de la familia OPUS-MT de la Universidad de Helsinki, basada en la arquitectura Marian (transformer encoder-decoder para seq2seq). El modelo cuenta con 77,5 millones de parámetros y un tamaño de repositorio de 0,3 GB en formato safetensors.

El modelo resuelve la tarea de traducción unidireccional de textos en chino a italiano. Su relevancia radica en que ofrece una alternativa ligera y de licencia permisiva (Apache 2.0) para integrar traducción zh-it en pipelines de producción sin depender de APIs externas. Según la model card, se aplicó un fine-tune completo sobre datos del corpus paralelo OPUS-100, modificando 253 de los 254 tensores del modelo original, con una delta máxima absoluta de pesos de 1,569e-02.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parámetros totales | 77.484.009 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en el repositorio (la model card menciona que existen builds CTranslate2 INT8 fuera de este repo) |
| Idiomas soportados | chino (zh) como origen, italiano (it) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder diseñado específicamente para traducción automática neuronal, heredado de Helsinki-NLP/opus-mt-zh-it. El entrenamiento original de la familia OPUS-MT se basa en el corpus paralelo OPUS, y este fine-tune concreto se realizó sobre datos del corpus OPUS-100 según indica la model card.

El proceso de ajuste se describe como "deep-finetune", con 253 de 254 tensores modificados respecto al modelo original y una delta máxima absoluta de pesos de 1,569e-02. La verificación se realizó tensor a tensor frente al original el 26 de julio de 2026. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de técnicas de RLHF o DPO.

## Capacidades

- Traducción automática unidireccional de chino a italiano.
- Generación de texto seq2seq mediante la API de transformers (AutoModelForSeq2SeqLM).
- Procesamiento por lotes (batch) con padding.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada estrictamente al par zh-it.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales o fichas de producto escritos en chino al italiano en pipelines batch, aprovechando su tamaño reducido (77,5 M de parámetros) para procesar grandes volúmenes con recursos modestos.
- Localización de sitios web y aplicaciones: integrado mediante la librería transformers, permite traducir cadenas de interfaz o contenido editorial del chino al italiano de forma automatizada dentro de un flujo de CI/CD de localización.
- Atención al cliente en comercio electrónico: para comercios con proveedores chinos que necesiten atender a clientes italianos, el modelo puede traducir consultas o respuestas como paso intermedio en un sistema de mensajería.
- Traducción de reseñas y contenido generado por usuarios: útil para plataformas que reciben opiniones en chino y desean mostrarlas en italiano, con procesamiento por lotes para gestionar volumen alto.
- Subtitulado y transcripción: combinado con un sistema ASR que transcriba audio en chino, el modelo puede traducir los segmentos al italiano para generar subtítulos.
- Investigación en traducción automática: como modelo pequeño y de licencia permisiva, sirve como línea base reproducible para experimentos de fine-tuning o comparación de técnicas de cuantización (por ejemplo, CTranslate2 INT8).
- Traducción de correos y comunicaciones internas: en organizaciones con equipos en China e Italia, puede integrarse en clientes de correo o herramientas internas para traducción asistida.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (chino → italiano) | 34,81 | 10,60 | Usable |

La model card indica que la medición se realizó el 4 de agosto de 2026 y que se trata de una puntuación de cribado (screening), no de un resultado de publicación. Las bandas definidas por el autor son: Excellent ≥60, Good 45–60, Usable 30–45, Limited 15–30, Not recommended <15 (chrF++). No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 310 MB para los pesos (77,5 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB en total.
- VRAM estimada en fp16: aproximadamente 155 MB para los pesos.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, así como en CPU.
- GPU recomendadas para alto throughput: A100, H100 o T4 para despliegues por lotes a gran escala; para uso individual, cualquier GPU consumer es suficiente.
- Opciones de despliegue: transformers (nativo, según la model card), y según la propia model card existen builds CTranslate2 INT8 fuera de este repositorio; también es compatible con endpoints de Hugging Face. No se menciona soporte explícito de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WindyTranslate/translate-zh-it | 77,5 M | no disponible | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-zh-it (modelo base) | 77,5 M | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos OPUS-MT zh-it de la familia Helsinki-NLP | no disponible | no disponible | Apache 2.0 | Hugging Face |

El modelo es un fine-tune del propio Helsinki-NLP/opus-mt-zh-it, por lo que la comparación directa más relevante es con su modelo base. No se dispone de datos de benchmarks del modelo base en la información proporcionada para establecer una comparación cuantitativa. No se conocen otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- El modelo solo cubre una dirección de traducción: chino a italiano. No traduce en sentido inverso.
- La evaluación se basa en una puntuación de cribado de 48 frases (FLORES-200 dev), no en un resultado de publicación; la fiabilidad estadística es limitada.
- La banda de calidad asignada es "Usable" (chrF++ 34,81), lo que indica calidad aceptable pero no excelente; puede requerir revisión humana en contextos sensibles.
- Riesgo de alucinación y errores de traducción inherente a los modelos seq2seq pequeños; no se han documentado sesgos específicos en la información disponible.
- La model card advierte de que la calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tuning aplicado.
- La licencia Apache 2.0 permite uso comercial, pero exige mantener la atribución a Helsinki-NLP/opus-mt-zh-it y a Windstorm Labs.
- Los pesos han sido modificados respecto al original; la verificación de procedencia es tensor a tensor, no a nivel de fichero.
- No se incluyen en este repositorio otros builds como CTranslate2 INT8, lo que puede limitar el despliegue en entornos que requieran esos formatos.
- No hay información sobre la longitud máxima de contexto soportada, lo que supone un caveat para textos largos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-zh-it
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zh-it
- Catálogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-zh-it
- Aplicación Windy Traveler: https://windytraveler.com
