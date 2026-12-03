# wew571/elan-mt-bt-ja-en

## Resumen

ElanMT-BT ja→en es un modelo de traducción automática japonés-inglés desarrollado por ELAN MITSUA Project / Abstract Engine, y este repositorio concreto (`wew571/elan-mt-bt-ja-en`) es una conversión a formato CTranslate2 con pesos en float16 del checkpoint original `Mitsua/elan-mt-bt-ja-en` en la revisión `539f80e`. La conversión no incluye fine-tuning adicional: solo cambia el formato de los pesos para permitir inferencia eficiente en CPU y GPU mediante CTranslate2, y es el modelo que la aplicación Live Trans descarga durante su configuración Flash.

El modelo original es un transformer encoder-decoder de 6 capas basado en la arquitectura Marian MT, con tokenizador SentencePiece. Se entrenó desde cero sobre corpus exclusivamente de licencia abierta (CC0, CC BY, CC BY-SA) y se afinó con datos de retro-traducción generados por ElanMT-base-en-ja, sin recurrir a corpus rastreados de la web ni a traducciones automáticas de terceros. A pesar del volumen relativamente bajo de datos, el uso de retro-traducción y de un corpus paralelo CC0 de 1,5 millones de líneas construido específicamente para el proyecto permite alcanzar un rendimiento comparable al de otros modelos abiertos de traducción disponibles.

La relevancia de esta ficha radica en su formato: al estar convertido a CTranslate2 float16, el repositorio ocupa solo 0,2 GB y puede ejecutarse en CPU sin GPU dedicada, lo que lo hace adecuado para aplicaciones de traducción en tiempo real o en dispositivos con recursos limitados. La licencia CC BY-SA 4.0 impone obligaciones de atribución y compartir-igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian MT, 6 capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (CTranslate2); el repo upstream en PyTorch admite otras conversiones |
| Idiomas soportados | japonés (ja) como origen, inglés (en) como destino |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), tokenizadores SentencePiece (`source.spm`, `target.spm`), `shared_vocabulary.json`, `vocab.json` |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-decoder de tipo Marian MT con 6 capas, tokenizador SentencePiece y vocabulario compartido entre origen y destino. El modelo base `ElanMT-base-ja-en` se entrenó desde cero exclusivamente con corpus de licencia abierta: KFTT (CC BY-SA 3.0), Tatoeba (CC BY 2.0 FR / CC0 1.0), títulos interlingüísticos de Wikipedia (MIT / CC BY-SA 4.0), WikiMatrix (CC BY-SA 4.0), MDN Web Docs (MIT / CC0 1.0 / CC BY-SA 2.5), el volcado de contenttranslation de Wikimedia (CC BY-SA 4.0) y un corpus paralelo CC0 de 1,5 millones de líneas construido por el propio proyecto a partir de descripciones de Wikidata. El checkpoint BT (back-translation) que aquí se distribuye es un afinamiento de ese modelo base entrenado con datos de retro-traducción generados por `ElanMT-base-en-ja`, además de datos abiertos y Wikipedia.

No se emplearon corpus rastreados de la web ni traducciones automáticas de terceros en ninguna fase del entrenamiento. El autor declara que, aunque un dataset tenga licencia CC, se descartó el contenido interno si este no cumplía las condiciones de licencia. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición porcentual del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en traducción automática supervisada). La innovación técnica destacable es el uso de retro-traducción con un modelo inverso entrenado desde cero y la construcción de un corpus paralelo CC0 específico para mejorar la cobertura de vocabulario a nivel de palabra.

## Capacidades

- Traducción de texto japonés a inglés, tanto en frases sueltas como en párrafos segmentados.
- Segmentación de oraciones recomendada mediante pySBD para entradas de múltiples frases.
- Inferencia en CPU y GPU mediante CTranslate2, con pesos float16.
- Tokenización SentencePiece independiente para origen y destino, con vocabulario compartido.
- Integración con la aplicación Live Trans para traducción en tiempo real.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada exclusivamente al par ja→en.
- No es un modelo generativo de propósito general: solo produce traducciones.

## Casos de uso

- Traducción en tiempo real de subtítulos y transcripciones: Live Trans descarga este repositorio durante su configuración Flash y lo ejecuta con CTranslate2, lo que permite traducir flujos de audio transcritos en japonés a inglés con baja latencia sobre CPU.
- Traducción de documentación técnica y artículos: el modelo se entrenó con MDN Web Docs y contenido de Wikimedia, por lo que es adecuado para traducir documentación de desarrollo y páginas enciclopédicas del japonés al inglés.
- Procesamiento por lotes de corpus japoneses: al ocupar solo 0,2 GB y ejecutarse en CPU, se puede desplegar en servidores sin GPU para traducir grandes volúmenes de texto de forma económica.
- Traducción de contenido de Wikidata y Wikipedia: el corpus CC0 de descripciones paralelas de Wikidata forma parte del entrenamiento, lo que favorece la traducción de descripciones cortas y títulos de entidades.
- Aplicaciones móviles o de escritorio con recursos limitados: la conversión float16 y el soporte de CTranslate2 en CPU permiten integrar el modelo en aplicaciones locales sin depender de servicios en la nube.
- Preprocesamiento para pipelines de NLP: traducir texto japonés a inglés antes de aplicar modelos de análisis de sentimiento, clasificación o extracción de información entrenados principalmente en inglés.
- Traducción de correspondencia y textos cotidianos: el corpus Tatoeba aporta ejemplos conversacionales que cubren frases de uso diario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card original indica que el modelo alcanza un rendimiento comparable a otros modelos abiertos de traducción disponibles, pero no proporciona cifras concretas de BLEU, COMET ni otros métricas, ni comparaciones numéricas con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo Marian de 6 capas con pesos float16 y un repositorio de 0,2 GB, la huella en memoria es muy reducida; no se dispone de una cifra exacta de VRAM publicada.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el modelo puede ejecutarse en GPU consumer de gama baja y en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad completa.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: CTranslate2 (soporte nativo de este repositorio, con `device="cpu"` o `device="cuda"`), y el repositorio upstream `Mitsua/elan-mt-bt-ja-en` mediante Transformers con `pipeline('translation')` y SentencePiece.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el tamaño reducido y el formato float16 sugieren latencia baja en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| wew571/elan-mt-bt-ja-en (este) | no disponible (Marian 6 capas) | no disponible | CC BY-SA 4.0 | CTranslate2 float16 | Conversión del checkpoint BT de ElanMT |
| Mitsua/elan-mt-bt-ja-en | no disponible (Marian 6 capas) | no disponible | CC BY-SA 4.0 | PyTorch/Transformers | Modelo upstream original |
| staka/fugumt-ja-en | no disponible | no disponible | no disponible en la información | Transformers | Referencia citada por el autor para la segmentación con pySBD |
| Mitsua/elan-mt-base-ja-en | no disponible (Marian 6 capas) | no disponible | CC BY-SA 4.0 | PyTorch/Transformers | Modelo base sin retro-traducción |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con corpus de Wikipedia, Wikidata, MDN y Tatoeba, puede reflejar los sesgos de esas fuentes.
- Riesgo de alucinación: en traducción automática el riesgo se manifiesta como omisiones, adiciones o traducciones incorrectas, especialmente en textos técnicos o dominios poco representados en el corpus.
- Limitaciones de contexto o idioma: solo cubre el par ja→en; no traduce en sentido inverso ni otros idiomas. No se especifica la longitud máxima de contexto.
- Restricciones de licencia: CC BY-SA 4.0 obliga a atribuir la autoría, indicar los cambios y distribuir las obras derivadas bajo la misma licencia; esto puede ser incompatible con productos propietarios que no quieran compartir-igual.
- Caveat para producción: la conversión no incluye los archivos PyTorch/Transformers originales; para usarlos hay que acudir al repositorio upstream. Live Trans fija un commit concreto y verifica checksums SHA-256 antes de instalar, lo que indica que la reproducibilidad depende de ese pin.
- El aviso legal de la model card original se aplica también a esta conversión.
- No se han publicado métricas de calidad ni evaluaciones independientes en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wew571/elan-mt-bt-ja-en
- Modelo upstream: https://huggingface.co/Mitsua/elan-mt-bt-ja-en
- Revisión concreta del upstream: https://huggingface.co/Mitsua/elan-mt-bt-ja-en/tree/539f80eb05306e27a166b45e4264c7fa2eb4de97
- Modelo base ja→en: https://huggingface.co/Mitsua/elan-mt-base-ja-en
- Modelo base en→ja: https://huggingface.co/Mitsua/elan-mt-base-en-ja
- Proyecto ELAN MITSUA: https://elanmitsua.com/en/
- Aplicación Live Trans: https://github.com/wew571/Live-Trans
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Corpus CC0 de Wikidata: https://huggingface.co/datasets/Mitsua/wikidata-parallel-descriptions-en-ja
- KFTT: https://www.phontron.com/kftt/
- Tatoeba: https://tatoeba.org/en/downloads
- Wikipedia interlanguage titles: https://github.com/bhaddow/wikipedia-interlanguage-titles
- WikiMatrix: https://github.com/facebookresearch/LASER/tree/main/tasks/WikiMatrix
- MDN translated content: https://github.com/mdn/translated-content
- Wikimedia contenttranslation: https://dumps.wikimedia.org/other/contenttranslation/
- pySBD: https://github.com/nipunsadvilkar/pySBD
- FuguMT: https://huggingface.co/staka/fugumt-ja-en
- Blog de referencia sobre recolección de datos: https://staka.jp/wordpress/?p=413
- Marian NMT: https://marian-nmt.github.io/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
