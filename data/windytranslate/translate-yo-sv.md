# WindyTranslate/translate-yo-sv

## Resumen

`translate-yo-sv` es un modelo de traducción automática neuronal del par yoruba → sueco, publicado por WindyTranslate (Windstorm Labs) dentro de su catálogo abierto de modelos. Se trata de un fine-tune de `Helsinki-NLP/opus-mt-yo-sv`, un modelo Marian de tipo encoder-decoder para traducción, sobre el que se ha aplicado un ajuste LoRA entrenado con datos de corpus paralelos y posteriormente fusionado en los pesos base.

El modelo tiene 74.455.257 parámetros y se distribuye en formato safetensors dentro de un repositorio de 0,3 GB, cargable directamente con la librería `transformers` mediante `AutoModelForSeq2SeqLM`. Su relevancia es acotada pero concreta: cubre un par de idiomas de bajos recursos (yoruba, lengua africana de unos 45 millones de hablantes, hacia sueco) para el que existen muy pocas alternativas públicas, y lo hace bajo licencia Apache 2.0.

El alcance del ajuste es muy limitado: solo 36 de los 254 tensores fueron modificados, con una delta máxima absoluta de 8,311e-05, lo que indica una intervención mínima sobre el modelo original. La evaluación publicada es una criba de 48 frases de FLORES-200 dev con chrF++ de 17,42 y BLEU de 0,89, clasificada por el propio autor como "Limited".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 74.455.257 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No incluidos en el repositorio; el autor menciona builds externos en CTranslate2 INT8 no presentes aquí |
| Idiomas soportados | Yoruba (`yo`) como origen, sueco (`sv`) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (build único de `transformers`) |

## Arquitectura y entrenamiento

El modelo base es `Helsinki-NLP/opus-mt-yo-sv`, un Marian de la familia OPUS-MT de Helsinki-NLP, arquitectura transformer encoder-decoder orientada a traducción automática. No se dispone de datos sobre el número de tokens de entrenamiento del modelo original ni sobre la composición de su dataset.

Sobre esa base, WindyTranslate aplicó un ajuste LoRA entrenado con datos de corpus paralelos y lo fusionó en los pesos, mediante un método denominado `windy-hallmark`. El autor documenta que se modificaron 36 de 254 tensores, con una delta máxima absoluta de 8,311e-05, verificado tensor a tensor contra el original el 26 de julio de 2026. No se especifica el volumen del corpus paralelo, la configuración de LoRA (rango, alpha, épocas) ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Traducción automática unidireccional de yoruba a sueco.
- Generación de texto secuencial condicionada a la entrada (`text2text-generation`), con decodificación estándar de `generate()`.
- Compatible con el ecosistema `transformers` y con endpoints de inferencia (`endpoints_compatible` en los metadatos del Hub).
- No dispone de soporte de tool calling, function calling ni agentes.
- No dispone de modo de razonamiento ni etiquetas think.
- No dispone de capacidades de visión, audio ni multimodalidad.
- No se documenta soporte multilingüe más allá del par `yo` → `sv`.

## Casos de uso

- Traducción de documentación y materiales divulgativos del yoruba al sueco: el modelo permite procesar textos por lotes con `AutoTokenizer` y `AutoModelForSeq2SeqLM`, aunque la calidad medida (chrF++ 17,42) limita su uso a borradores que requieran revisión humana posterior.
- Preprocesado en pipelines de investigación sobre lenguas de bajos recursos: útil como línea base cuantificada para comparar con modelos entrenados desde cero o con modelos multilingües de mayor tamaño en el par yoruba-sueco.
- Prototipado de interfaces de traducción en aplicaciones web: el autor ofrece `Windy Traveler` como demo en navegador, y el modelo puede integrarse en un backend con `transformers` para pruebas de concepto.
- Enriquecimiento de corpus paralelos: generación de traducciones candidatas para alineamiento y posterior filtrado humano en la construcción de datasets `yo`-`sv`.
- Traducción de contenido breve de baja criticidad (titulares, etiquetas, metadatos) donde el coste de un error es bajo y se acepta revisión posterior.
- Evaluación comparativa de técnicas de ajuste ligero (LoRA fusionado) frente al modelo base, dado que el autor publica la delta de pesos y el número de tensores modificados.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (yoruba → sueco) | 17,42 | 0,89 | Limited |

El autor indica que la medición se realizó el 4 de agosto de 2026 y que se trata de una puntuación de criba, no de un resultado publicable. Las bandas definidas por el autor son: Excellent ≥ 60, Good 45-60, Usable 30-45, Limited 15-30, Not recommended < 15 (chrF++). No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 300 MB para los pesos (74,4 M de parámetros), más memoria de activaciones y del tokenizador; en la práctica, menos de 1 GB.
- VRAM estimada en cuantización INT8 (build CTranslate2 mencionado pero no incluido): del orden de 75-100 MB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, así como en A100 o H100, aunque estas últimas son sobredimensionadas para este tamaño.
- Cabe en GPU consumer y también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (safetensors, incluido en el repositorio); CTranslate2 INT8 mencionado por el autor como build externo no incluido; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-yo-sv | 74,4 M | No disponible | chrF++ 17,42 / BLEU 0,89 (FLORES-200 dev, 48 frases) | Apache 2.0 | Hugging Face, safetensors |
| Helsinki-NLP/opus-mt-yo-sv | 74,4 M (misma base) | No disponible | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Otros modelos `yo`-`sv` | No disponible | No disponible | No disponible | No disponible | No disponible |

La única alternativa identificable en la información disponible es el modelo base `Helsinki-NLP/opus-mt-yo-sv`, del que este repositorio deriva con 36 tensores modificados. No se dispone de datos comparativos con modelos multilingües de mayor tamaño (por ejemplo, familia NLLB o M2M-100) en el par yoruba-sueco.

## Limitaciones y advertencias

- Una sola dirección de traducción: `yo` → `sv`; no se documenta soporte para `sv` → `yo`.
- La evaluación es una criba de 48 frases, no un resultado publicable; la banda asignada por el autor es "Limited".
- El ajuste es mínimo (36 de 254 tensores, delta máxima 8,311e-05), por lo que la mejora respecto al modelo base es acotada y no cuantificada frente a él.
- El autor advierte de que la calidad no es monótona con el tamaño del modelo ni con la cantidad de ajuste aplicado.
- Riesgo de alucinación y de traducciones incorrectas en textos largos o dominios especializados no evaluados.
- No se documentan sesgos específicos, pero el modelo hereda los del corpus OPUS-MT subyacente.
- Licencia Apache 2.0: permite uso comercial con atribución; el autor incluye el aviso de atribución exigido a Helsinki-NLP.
- No se incluyen builds cuantizados en el repositorio; quien necesite CTranslate2 INT8 debe obtenerlos por separado.
- No se especifica la longitud máxima de contexto, lo que obliga a validar el truncamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-yo-sv
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-yo-sv
- Ficha del catálogo del autor: https://windytranslate.com/models/translate-yo-sv
- Demo en navegador: https://windytraveler.com
