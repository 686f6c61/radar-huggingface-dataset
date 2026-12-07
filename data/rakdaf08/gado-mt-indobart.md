# rakdaf08/gado-mt-indobart

## Resumen

GADO-MT-IndoBART es un modelo de traducción automática especializado en lenguas regionales de Indonesia hacia el indonesio estándar. Lo desarrolla rakdaf08 (Muhammad Timur Kanigara) como parte del proyecto GADO (Guess language, Translate, Detect Opinion), un pipeline de tres etapas para el procesamiento de lenguas regionales indonesias. El modelo es un fine-tuning de IndoBART-v2 sobre el corpus NusaWrites y cubre tres direcciones de traducción en un único modelo multilingüe: javanés, sondanés y minangkabau hacia indonesio.

La relevancia del modelo radica en su enfoque de bajo recursos: un solo modelo multilingüe supera a tres modelos por idioma entrenados por separado, aprovechando el efecto de transferencia entre lenguas emparentadas. Además, establece una línea base realista al compararse contra el baseline de copiar la entrada sin cambios, que ya alcanza BLEU 25.5 debido al vocabulario compartido entre estas lenguas y el indonesio.

El modelo tiene aproximadamente 0.5 GB de pesos en formato safetensors, se distribuye bajo licencia Apache-2.0 y está pensado para integrarse en la etapa 2 del pipeline GADO, donde la traducción es el cuello de botella del sistema completo de análisis de sentimiento. Está entrenado y evaluado únicamente sobre oraciones individuales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (IndoBART-v2, variante BART) |
| Parámetros totales | no disponible (tamaño de repo 0.5 GB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | javanés (jav), sondanés (sun), minangkabau (min) → indonesio (ind) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en IndoBART-v2, un transformer encoder-decoder de tipo BART adaptado al indonesio por IndoBenchmark. El fine-tuning se realizó sobre el corpus NusaWrites, un conjunto de datos de lenguas regionales indonesias, entrenando simultáneamente las tres direcciones de traducción (javanés→indonesio, sondanés→indonesio, minangkabau→indonesio) en un único modelo multilingüe. El checkpoint distribuido (`indobart-multi/best/`) fue seleccionado por chrF++ sobre el conjunto de validación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable es metodológica: el entrenamiento conjunto de las tres direcciones supera a modelos separados por idioma, un efecto habitual de transferencia en escenarios de bajos recursos. La decodificación en evaluación se realizó con beam size 5.

## Capacidades

- Traducción de javanés a indonesio.
- Traducción de sondanés a indonesio.
- Traducción de minangkabau a indonesio.
- Manejo de oraciones con mezcla de código (code-mixing), según la motivación del proyecto GADO.
- Procesamiento de una sola oración por inferencia (entrenado y evaluado a nivel de oración).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada a las cuatro lenguas del proyecto (tres de origen y el indonesio como destino).

## Casos de uso

- Traducción de contenido regional a indonesio estándar: el modelo convierte titulares, mensajes o publicaciones en javanés, sondanés o minangkabau al indonesio, lo que permite que medios y plataformas publiquen versiones accesibles a audiencias nacionales.
- Análisis de sentimiento sobre redes sociales: integrado en la etapa 2 del pipeline GADO, traduce primero las opiniones en lenguas regionales y luego las clasifica; el sistema completo alcanza macro-F1 0.86 frente a 0.90 con traducciones humanas.
- Moderación de contenido en plataformas: permite detectar y clasificar mensajes en lenguas regionales traduciéndolos previamente al indonesio para aplicar los mismos filtros y políticas que en el idioma estándar.
- Atención al cliente en regiones con lenguas locales: un chatbot puede recibir consultas en javanés o sondanés, traducirlas al indonesio, procesarlas con el sistema principal y devolver la respuesta adaptada.
- Investigación lingüística y preservación: facilita la creación de corpus paralelos y el estudio comparativo de lenguas regionales indonesias mediante traducción automática de muestras.
- Generación de subtítulos y transcripciones: traducir diálogos en lenguas regionales al indonesio para subtitulado de vídeos, entrevistas o material educativo.
- Preprocesamiento para pipelines de NLP: como etapa previa de normalización lingüística antes de tareas de extracción de información, resumen o búsqueda sobre textos en lenguas regionales.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test reservado de NusaWrites con beam size 5:

| Dirección | BLEU | chrF++ |
|---|---|---|
| Javanés → indonesio | 30.6 | 53.0 |
| Sondanés → indonesio | 33.3 | 55.9 |
| Minangkabau → indonesio | 38.9 | 61.0 |
| Media | 34.3 | 56.6 |

Comparativa de líneas base sobre el mismo conjunto de test (BLEU medio):

| Sistema | BLEU medio |
|---|---|
| Copiar la entrada sin cambios | 25.5 |
| Sustitución por léxico | por debajo de copiar |
| NLLB-200-600M zero-shot | por debajo de copiar |
| IndoBART-v2 fine-tuned (este modelo) | 34.3 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con pesos de 0.5 GB en safetensors, la inferencia en fp32 requiere aproximadamente 1 GB de VRAM más el overhead del runtime, por lo que cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una RTX 3060, RTX 4060 o superior es más que suficiente. Para lotes grandes, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer con 4 GB o más de VRAM.
- Opciones de despliegue: transformers (librería nativa), con posibilidad de exportación a otros runtimes; vLLM, llama.cpp u Ollama no están documentados para este checkpoint concreto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GADO-MT-IndoBART | no disponible (0.5 GB) | no disponible | Fine-tuning IndoBART-v2 sobre NusaWrites, 3 direcciones | Apache-2.0 | Hugging Face |
| NLLB-200-600M | 600M | no disponible | Traducción multilingüe zero-shot | CC-BY-NC-4.0 | Hugging Face |
| IndoBART-v2 (base) | no disponible | no disponible | Modelo base BART para indonesio | Apache-2.0 | Hugging Face |

El modelo supera a NLLB-200-600M zero-shot en este dominio específico, donde el baseline de copiar la entrada ya es fuerte por el vocabulario compartido. Frente a IndoBART-v2 sin fine-tuning, la adaptación a las tres direcciones de traducción aporta la mejora medida en los benchmarks. No se dispone de comparación con otros modelos especializados en lenguas regionales indonesias.

## Limitaciones y advertencias

- La traducción es el cuello de botella del pipeline GADO: el sistema completo pierde 0.04 puntos de macro-F1 (0.86 frente a 0.90) casi enteramente por errores de traducción.
- Entrenado y evaluado únicamente sobre oraciones individuales; los párrafos largos no han sido probados y su comportamiento es incierto.
- El baseline de copiar la entrada sin cambios ya alcanza BLEU 25.5, lo que indica que parte de la puntuación se explica por vocabulario compartido y no necesariamente por traducción real.
- No se documentan sesgos específicos, pero al entrenarse sobre NusaWrites puede heredar los sesgos del corpus y de las lenguas representadas.
- Riesgo de alucinación no cuantificado; en traducción de bajos recursos es habitual la omisión o invención de contenido en oraciones ambiguas.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del corpus NusaWrites y del modelo base IndoBART-v2.
- No se documentan restricciones adicionales de uso ni avisos de seguridad.
- El modelo es un proyecto final de curso (IF5153, Institut Teknologi Bandung) y no cuenta con validación externa ni mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/rakdaf08/gado-mt-indobart
- Repositorio GitHub del proyecto GADO: https://github.com/rakdaf08/GADO
- Modelo base IndoBART-v2: https://huggingface.co/indobenchmark/indobart-v2
- Dataset NusaWrites: https://huggingface.co/datasets/indonlp/nusawrites
