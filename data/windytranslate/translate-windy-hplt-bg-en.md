# WindyTranslate/translate-windy-hplt-bg-en

## Resumen

`translate-windy-hplt-bg-en` es un modelo de traducción automática neuronal bilingüe (búlgaro a inglés) desarrollado por WindyTranslate (Windstorm Labs) y publicado en Hugging Face. Se trata de una conversión a CTranslate2 en cuantización INT8 del modelo base `HPLT/translate-bg-en-v2.0-hplt_opus`, de arquitectura Marian (transformer encoder-decoder), sobre el que se ha aplicado un ajuste fino LoRA mínimo y fusionado en los pesos finales.

El modelo resuelve la traducción de texto de búlgaro a inglés en entornos de producción con requisitos de recursos reducidos: el repositorio ocupa 0,1 GB y la inferencia está pensada para ejecutarse en CPU con CTranslate2. Su relevancia radica en que el modelo original de HPLT se publica en formato Marian nativo (`.npz` + `.spm` + `.vocab`) marcado como `inference: false`, y una conversión previa a formato transformers corrompió los pesos; esta versión recupera el modelo mediante el conversor oficial de Marian.

La licencia CC-BY-4.0 permite uso comercial y modificación con obligación de atribución, lo que lo hace apto para integración en productos propietarios siempre que se mantenga el aviso de atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | búlgaro (bg) a inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), derivado de Marian `.npz` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder estándar para traducción automática neuronal, heredada del modelo base `HPLT/translate-bg-en-v2.0-hplt_opus` del proyecto HPLT. Sobre esos pesos se aplicó un ajuste fino LoRA deliberadamente mínimo, denominado "windy hallmark", con rango 8 y alpha 16, tasa de aprendizaje 2.5e-06, 50 pasos, módulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible) y un conjunto de entrenamiento de 2000 pares de frases de `opus100_bg-en`. El adaptador se fusionó en los pesos base: se modificaron 36 tensores con una delta máxima absoluta de 4.183e-05, lo que indica un ajuste muy conservador que apenas altera el comportamiento del modelo original.

La conversión a CTranslate2 se realizó con el conversor oficial de Marian a partir del `.npz` original, y la procedencia está verificada mediante hashes SHA-256 del `model.bin` tanto del modelo base (`d3132e6e...`) como del artefacto publicado (`9e15e2e9...`), comprobados sobre el artefacto cuantizado descargable y no solo sobre los pesos internos. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Traducción automática bilingüe de búlgaro a inglés, en un único par de idiomas.
- Inferencia optimizada mediante CTranslate2 con cuantización INT8, orientada a CPU.
- Decodificación con búsqueda por haz (beam search; la evaluación usa beam 4).
- Tokenización mediante SentencePiece (`.spm`) heredada del modelo Marian original.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No es un modelo multilingüe: solo cubre la dirección bg a en.

## Casos de uso

- Traducción de documentación técnica y artículos: el modelo puede traducir contenido de búlgaro a inglés en pipelines de publicación, con un coste de recursos mínimo gracias a su tamaño de 0,1 GB y su ejecución en CPU.
- Localización de contenidos web y e-commerce: integración en un servicio backend que traduzca fichas de producto, reseñas o descripciones de búlgaro a inglés de forma por lotes con CTranslate2.
- Procesamiento de corpus para investigación: traducción masiva de textos búlgaros a inglés para construir datasets de entrenamiento o evaluación, aprovechando la licencia CC-BY-4.0 que permite uso académico y comercial.
- Traducción de noticias y prensa: el modelo está evaluado sobre FLORES-200, un corpus de prosa periodística y enciclopédica, por lo que es adecuado para este registro concreto.
- Integración en aplicaciones de escritorio o embebidas: al ejecutarse en CPU con CTranslate2 INT8, puede desplegarse en entornos sin GPU, como aplicaciones locales de traducción.
- Atención al cliente con traducción previa: como paso de preprocesado que traduzca mensajes de usuarios búlgaros a inglés antes de pasarlos a un LLM o sistema de gestión de tickets.
- Traducción de documentación legal o administrativa búlgara a inglés: con la advertencia de que no hubo evaluación humana y se recomienda revisión posterior en contextos de alta criticidad.

## Benchmarks y rendimiento

Evaluación sobre FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Métricas: spBLEU (tokenizador `flores200`) y chrF (`word_order=0`).

| Modelo | spBLEU | chrF |
|---|---:|---:|
| translate-windy-hplt-bg-en | 35.96 | 61.87 |
| Upstream (pre-fog) | 35.69 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecutarse en CPU y el repositorio ocupa 0,1 GB en INT8.
- GPU recomendadas: no se especifican; CTranslate2 puede ejecutarse en CPU o GPU, pero no hay datos de rendimiento en GPU.
- Cabe en cualquier GPU consumer e incluso en CPU, dado el tamaño del artefacto (0,1 GB).
- Opciones de despliegue: CTranslate2 (librería nativa), con bindings en Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la evaluación se realizó en CPU con beam 4 sobre 200 frases, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-bg-en | no disponible | no disponible | spBLEU 35.96 en FLORES-200 | CC-BY-4.0 | Hugging Face (CTranslate2) |
| HPLT/translate-bg-en-v2.0-hplt_opus (base) | no disponible | no disponible | spBLEU 35.69 en FLORES-200 | CC-BY-4.0 | Hugging Face (Marian nativo, `inference: false`) |
| Otros modelos bg-en de HPLT v2.0 | no disponible | no disponible | no disponible | CC-BY-4.0 | Hugging Face |

No se dispone de datos sobre otros modelos comparables (por ejemplo, NLLB o M2M-100) en la información proporcionada.

## Limitaciones y advertencias

- Un solo par de idiomas: únicamente búlgaro a inglés; no traduce en dirección inversa ni a otros idiomas.
- La evaluación se realizó solo sobre FLORES-200 (prosa periodística y enciclopédica), por lo que el rendimiento en registros conversacionales o coloquiales no está caracterizado.
- No se realizó evaluación humana; las métricas automáticas (spBLEU, chrF) pueden no reflejar la calidad percibida.
- Riesgo de alucinación y errores de traducción en textos fuera de dominio; se recomienda revisión en contextos críticos.
- La licencia CC-BY-4.0 permite uso comercial y modificación, pero exige atribución; es necesario mantener el aviso de atribución al proyecto HPLT y a Windstorm Labs.
- El modelo base no fue entrenado por Windstorm Labs; el ajuste LoRA aplicado es mínimo (delta máxima 4.183e-05), por lo que el comportamiento es prácticamente el del modelo HPLT original.
- No dispone de soporte de tool calling, agentes ni capacidades multimodales.
- No se publican datos sobre sesgos conocidos ni sobre el conjunto de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-bg-en
- Modelo base: https://huggingface.co/HPLT/translate-bg-en-v2.0-hplt_opus
- Catálogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-windy-hplt-bg-en
- Aplicación web Windy Traveler: https://windytraveler.com
