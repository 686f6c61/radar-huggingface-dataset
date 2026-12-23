# WindyTranslate/translate-windy-hplt-tr-en

## Resumen

`translate-windy-hplt-tr-en` es un modelo de traducción automática neuronal bilingüe turco-inglés (tr → en), desarrollado por Windstorm Labs (cuyo catálogo se publica bajo el perfil WindyTranslate en Hugging Face) a partir del modelo Marian `HPLT/translate-tr-en-v2.0-hplt_opus` del proyecto HPLT. El modelo se distribuye ya convertido y cuantizado a INT8 en formato CTranslate2, pensado para inferencia rápida en CPU sin necesidad de GPU.

La relevancia práctica del modelo reside en su huella mínima (el repositorio ocupa unos 0,1 GB) y en su licencia permisiva CC-BY-4.0, que permite uso comercial con atribución. Está orientado a un único par de idiomas y a un caso de uso muy concreto: traducción de texto de turco a inglés en entornos con recursos limitados o en pipelines de alto volumen donde el coste por token en CPU es determinante.

El ajuste realizado por Windstorm Labs es ligero: un LoRA de rango 8 sobre 2.000 pares de frases de OPUS-100, fusionado en los pesos base antes de la cuantización. No se trata de un modelo de propósito general, sino de un artefacto especializado y de tamaño reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), arquitectura original de HPLT v2.0 |
| Parametros totales | No disponible (el repo ocupa 0,1 GB en INT8; el número exacto de parámetros no se publica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | Turco (tr) → Inglés (en), único par bilingüe |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), cuantizado INT8 |

## Arquitectura y entrenamiento

El modelo base es `HPLT/translate-tr-en-v2.0-hplt_opus`, un sistema de traducción neuronal de la familia Marian (transformer encoder-decoder) entrenado por el proyecto HPLT sobre datos paralelos de OPUS. Windstorm Labs realizó un ajuste fino con LoRA de rango 8 y alpha 16, con tasa de aprendizaje 2,5e-06 durante 50 pasos, aplicado a los módulos `q_proj` y `v_proj`, sobre un conjunto de 2.000 pares de frases de `opus100_tr-en`. La semilla empleada fue 42 y se modificaron 36 tensores.

Tras fusionar el adaptador LoRA en los pesos base, el modelo se convirtió al formato CTranslate2 y se cuantizó a INT8. El autor publica hashes SHA-256 del `model.bin` base y del artefacto resultante para verificar la procedencia. No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa; el entrenamiento es exclusivamente supervisado sobre datos paralelos.

## Capacidades

- Traducción automática bilingüe de turco a inglés, en un único sentido.
- Inferencia optimizada en CPU gracias a la cuantización INT8 y al runtime CTranslate2.
- Decodificación con búsqueda por haz (beam search); la evaluación publicada usa beam 4.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo de razonamiento ni de etiquetas think.
- No tiene capacidades multimodales (ni visión ni audio).
- No es un modelo de chat ni de instrucciones generales; su única tarea es la traducción.

## Casos de uso

- Traducción de documentación técnica turca a inglés en servidores sin GPU: el modelo cabe en 0,1 GB y se ejecuta con CTranslate2 en CPU, lo que permite desplegarlo en contenedores pequeños o entornos de bajo coste.
- Localización de catálogos de producto y fichas de comercio electrónico: al ser un par bilingüe especializado, se puede integrar en un pipeline por lotes que traduzca miles de descripciones cortas con latencia baja en CPU.
- Procesamiento de reseñas y comentarios de usuarios turcos para análisis de sentimiento en inglés: el modelo traduce el texto antes de pasarlo a un clasificador entrenado en inglés.
- Traducción de titulares y cuerpo de noticias: la evaluación se ha realizado sobre FLORES-200, que es prosa periodística y enciclopédica, por lo que el dominio de evaluación coincide con este uso.
- Preprocesamiento en pipelines de recuperación de información multilingüe: traducir consultas o documentos turcos a inglés para reutilizar índices y modelos de búsqueda ya existentes en inglés.
- Subtitulado y transcripción de contenido en turco: traducción de transcripciones o subtítulos a inglés en un flujo posterior a un sistema ASR, donde el coste computacional por minuto es crítico.
- Traducción en dispositivos periféricos o edge computing: la combinación de INT8 y CTranslate2 permite ejecutar el modelo en equipos sin acelerador dedicado.

## Benchmarks y rendimiento

Evaluación publicada por el autor sobre FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU:

| Metrica | Valor |
|---|---:|
| spBLEU | 35,31 |
| chrF | 58,38 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible. Tampoco se ha realizado evaluación humana.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está pensado para ejecución en CPU. El repositorio completo ocupa 0,1 GB en disco.
- GPU recomendadas: no se requieren. Cualquier GPU con soporte CUDA podría ejecutar CTranslate2, pero el modelo está optimizado para CPU.
- Cabe en cualquier GPU de consumo e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: CTranslate2 (runtime nativo, librería `ctranslate2`), con bindings en Python. No se distribuye en GGUF, por lo que no es directamente compatible con llama.cpp u Ollama sin conversión adicional.
- Latencia y throughput: no disponibles en la información proporcionada. La cuantización INT8 y el runtime CTranslate2 están orientados a maximizar el throughput en CPU, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-tr-en | No disponible (0,1 GB INT8) | No disponible | spBLEU 35,31 / chrF 58,38 en FLORES-200 | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-tr-en-v2.0-hplt_opus | No disponible | No disponible | No disponible en esta ficha | CC-BY-4.0 | Hugging Face (modelo base) |
| Otros sistemas Marian tr-en | No disponible | No disponible | No disponible | Variable | Variable |

La única comparación directa posible es con el modelo base del que deriva, `HPLT/translate-tr-en-v2.0-hplt_opus`, que comparte licencia y arquitectura. No se dispone de datos de rendimiento del base en la información proporcionada para cuantificar la mejora o el impacto de la cuantización INT8.

## Limitaciones y advertencias

- Modelo de un único par de idiomas y un único sentido (tr → en); no traduce de inglés a turco ni entre otros idiomas.
- Ajuste fino muy ligero (50 pasos, 2.000 pares de frases); la mejora sobre el modelo base puede ser marginal y no está cuantificada frente a él.
- La cuantización INT8 introduce una pérdida de precisión no medida en la información disponible; no se publica comparación con el modelo en precisión completa.
- FLORES-200 es prosa periodística y enciclopédica; el rendimiento en dominios como diálogo informal, jerga técnica o texto jurídico no está evaluado.
- No se ha realizado evaluación humana, por lo que la calidad percibida en producción es desconocida.
- Riesgo de alucinación y de traducciones incorrectas en frases ambiguas o con terminología especializada, inherente a los sistemas de traducción neuronal de tamaño reducido.
- Licencia CC-BY-4.0: permite uso comercial, pero exige atribución al proyecto HPLT y a Windstorm Labs. Debe conservarse la mención de obra derivada.
- El modelo no es un asistente conversacional; no debe usarse para generación libre de texto ni para tareas de razonamiento.
- El número de descargas registrado es muy bajo (3) y no hay likes, lo que indica que el modelo no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-tr-en
- Modelo base: https://huggingface.co/HPLT/translate-tr-en-v2.0-hplt_opus
- Ficha del modelo en Windstorm Labs: https://windytranslate.com/models/translate-windy-hplt-tr-en
- Aplicación web Windy Traveler: https://windytraveler.com
