# REasad/small100-zh-en-km-v16-ct2-int8

## Resumen

`small100-zh-en-km-v16-ct2-int8` es un modelo de traducción automática neuronal especializado en la dirección chino e inglés hacia jemer (camboyano), desarrollado por el usuario REasad como ajuste fino del modelo base `alirezamsh/small100`. Está convertido y cuantizado a int8 para CTranslate2, lo que reduce el peso a unos 225,5 MB (el repositorio completo ocupa 0,2 GB) y permite inferencia rápida en CPU de 2 a 4 núcleos con menos de 500 MB de RAM, con soporte opcional de GPU en fp16.

El modelo deriva de la arquitectura M2M100 de Meta, con 12 capas de encoder y 3 de decoder, y 219,98 millones de parámetros tras podar el vocabulario de 128.112 a 18.000 tokens activos. Incorpora tokens de control discretos en el lado del encoder que permiten dirigir el idioma de origen (zh o en), el registro o género textual (modern, ceo, ancient, xianxia, general) y el género gramatical de las partículas de cortesía en jemer (female, male), una característica poco común pensada para doblaje y subtitulado.

Es relevante ahora porque ofrece una alternativa compacta y desplegable en CPU para el par zh/en→km, un par con poca cobertura en modelos comerciales y con datos paralelos limitados. Su licencia MIT, coherente con el modelo base, facilita su integración en productos de subtitulado, doblaje o traducción editorial sin dependencias de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (M2M100 de Meta; 12 capas de encoder, 3 de decoder) |
| Parametros totales | 219,98 millones (tras podar el vocabulario a 18.000 tokens) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (evaluado con `max_decoding_length=64`) |
| Tipos de cuantizacion | int8 (motor principal en CPU); fp16 disponible en GPU |
| Idiomas soportados | Chino (zh), ingles (en), jemer (km); traduccion zh→km y en→km |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`), con `pruned_vocab.json`, `shared_vocabulary.json` y `sentencepiece.bpe.model` |

## Arquitectura y entrenamiento

La red sigue la arquitectura Transformer encoder-decoder de la familia M2M100, con 12 capas de encoder y 3 de decoder, y 219,98 millones de parámetros tras reducir el vocabulario a 18.000 tokens activos a partir de los 128.112 originales. El modelo base es `alirezamsh/small100`, que ya incorpora el tokenizador `M2M100ScaledWordEmbedding`, conservado en este ajuste fino. Sobre el lado del encoder se anteponen tokens de control que dirigen el idioma de origen, el registro o género textual y el género gramatical de las partículas de jemer.

El entrenamiento se realizó en dos fases. La primera procesó 667.601 filas (482.826 zh y 184.775 en, un 27,68 % de inglés) durante 6 épocas en bf16, con `lr=5e-5`, `label_smoothing=0.1` y `gender_dropout` y `genre_dropout` del 10 %. La segunda fase añadió 52.759 filas de pulido de alta calidad (32.350 zh, 20.409 en, un 38,68 % de inglés) durante 3 épocas, con `lr=1.5e-5` y `label_smoothing=0.05`. Se incluyeron datos paralelos inglés-jemer (Darayut/khmer-english-pairs-raw, Darayut/khmer-english-parallel con subconjunto ALT y alto COMET, lyfeyvutha/nllb-en-km-316K y yezhengli9/wmt20-en-km), además de datos de drama y traducción general curados. El ajuste impone ortografía jemer estándar con `ឱ្យ` (cero apariciones de `ឲ្យ`, U+17B2, en los conjuntos de evaluación).

## Capacidades

- Generación de traducción automática en la dirección chino→jemer e inglés→jemer; no se documenta la dirección inversa.
- Tokens de control en el encoder para seleccionar el idioma de origen (zh, en), el registro o género textual (modern, ceo, ancient, xianxia, general) y el género gramatical (female, male, o ninguno).
- Partículas de cortesía jemer específicas de género: `ចាស`/`ចា៎` para femenino, `បាទ` para masculino; sin partículas cuando el género es nulo; `យើង` para el emperador `朕`.
- Coherencia ortográfica jemer: uso consistente de `ឱ្យ` en ortografía Chuon Nath y ausencia de la variante no estándar `ឲ្យ` (U+17B2).
- Fraseo coloquial activo en géneros de diálogo, adecuado para doblaje y subtitulado.
- Inferencia rápida en CPU en int8 o en GPU en fp16 mediante CTranslate2.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Subtitulado automático de vídeo: el modelo traduce líneas de diálogo chino e inglés a jemer a 28,4–33,0 líneas por segundo en CPU de portátil y hasta 96,27 líneas por segundo en CPU cloud de 2 núcleos, con tokens de género que ajustan las partículas de cortesía según el personaje.
- Doblaje de series y dramas: los tokens de registro (modern, ceo, ancient, xianxia, general) permiten adaptar el tono a cada género y mantener la coherencia terminológica en producciones de época o modernas.
- Traducción editorial de documentos chinos e ingleses al jemer: la ortografía estandarizada con `ឱ្យ` y la limpieza de datos paralelos de alta calidad reducen la corrección posterior.
- Localización de contenidos en dispositivos con recursos limitados: el repo de 0,2 GB y ejecución con menos de 500 MB de RAM permiten desplegar en portátiles y servidores de 2 núcleos sin GPU, con el modo int8 de CTranslate2.
- Procesamiento por lotes en pipelines de traducción: `translate_batch` de CTranslate2 procesa lotes con `beam_size=1` y penalizaciones de repetición ajustadas para mantener throughput estable en CPU cloud.
- Integración en sistemas de gestión de contenido: como modelo MIT, puede incrustarse en plataformas de traducción comunitaria o editorial que necesiten traducir grandes volúmenes de texto hacia jemer sin coste por API.
- Prototipado de investigación sobre traducción de bajo recurso: sirve como referencia de partida para experimentar con tokens de control de género y registro en pares con datos paralelos escasos.

## Benchmarks y rendimiento

Evaluación medida con decodificación greedy (`beam_size=1`, `max_decoding_length=64`, `repetition_penalty=1.15`, `no_repeat_ngram_size=5`):

| Benchmark | Resultado |
| --- | ---: |
| `zh_test` (4.581 líneas) chrF++ | 36,59 |
| `en_test` (80 líneas) chrF++ | 44,86 |
| `gen_zh120` holdout chrF++ (CPU / GPU) | 43,53 / 43,46 |
| `gen_en80` holdout chrF++ (CPU / GPU) | 45,06 / 45,15 |
| `best_val_loss` | 1,02419 |
| `ឲ្យ` no estándar (U+17B2) en ht800, zh_test, en_test | 0 |
| Partículas incorrectas F (`បាទ`) / M (`ចាស`) en ht800, zh_test, en_test | 0 / 0 |
| `zhen_wrong` (zh_test) | 3 |
| Throughput CPU cloud 2 núcleos (zh_test) | 96,27 líneas/s |
| Throughput CPU local 2 núcleos (ht800) | 28,4 líneas/s (28,15 s) |
| Throughput RTX 3060 fp16 local (ht800) | 208,8 líneas/s (3,83 s) |

No se han publicado resultados de benchmarks en la información disponible más allá de los datos anteriores; no hay comparaciones con modelos similares.

## Requisitos de hardware

- VRAM/ RAM estimada: en CPU, menos de 500 MB de RAM con `model.bin` de 225,5 MB en int8; en GPU, fp16 soportado sin cifra de VRAM publicada (por el tamaño, cabría en cualquier GPU consumer con ≥ 1 GB).
- GPU recomendadas: RTX 3060 (medido: 208,8 líneas/s en fp16); por tamaño, cualquier GPU consumer NVIDIA con soporte CUDA es suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de VRAM.
- Opciones de despliegue: CTranslate2 (Python), modo CPU int8 con 2–4 hilos o GPU fp16; requiere `sentencepiece` y `huggingface_hub` para descargar el modelo. No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI al ser un modelo de traducción seq2seq, no un LLM.
- Latencia y throughput: 96,27 líneas/s en CPU cloud de 2 núcleos, 28,4 líneas/s en portátil de 2 núcleos y 208,8 líneas/s en RTX 3060 con fp16.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `small100-zh-en-km-v16-ct2-int8` | 219,98 M | zh, en, km (zh/en→km) | No disponible | chrF++ 36,59 (zh_test) / 44,86 (en_test) en int8 | MIT | Hugging Face (repo 0,2 GB) |
| `alirezamsh/small100` (base) | ~300 M (sin p burning documentado) | 100 idiomas | No disponible | No disponible en esta ficha | MIT | Hugging Face |
| Alternativas dedicadas zh/en→km | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada; las métricas chrF++ del modelo base y de alternativas no se han publicado en este contexto.

## Limitaciones y advertencias

- Sesgos conocidos: aunque se entrenó con control de género y se midieron cero partículas incorrectas en los conjuntos de evaluación, el género depende de que el llamador elija correctamente `female`/`male` o `null` en el token de control.
- Riesgo de alucinación: como todo modelo seq2seq de traducción, puede producir fragmentos no presentes en la fuente; se han documentado 3 casos `zhen_wrong` en `zh_test`.
- Limitaciones de contexto o idioma: solo traduce hacia jemer desde chino e inglés; no se documentan direcciones inversas ni otros pares. El diccionario activo de 18.000 tokens implica `<unk>` para palabras fuera del vocabulario y afecta a nombres propios o neologismos.
- Restricciones de licencia: MIT, pero el usuario debe respetar las licencias de los conjuntos de datos de origen empleados en el entrenamiento.
- Caveats para producción: el modelo requiere anteponer tokens de control y aplicar los parámetros de decodificación documentados (greedy, `repetition_penalty=1.15`, `no_repeat_ngram_size=5`); no usar `target_prefix`, pues el decoder debe emitir jemer directamente. No hay garantías de rendimiento más allá de los conjuntos evaluados y el repo no incluye scripts de despliegue completos fuera de los fragmentos de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/REasad/small100-zh-en-km-v16-ct2-int8
- Modelo base: https://huggingface.co/alirezamsh/small100
- Conjuntos de datos citados en el entrenamiento:
  - https://huggingface.co/datasets/Darayut/khmer-english-pairs-raw
  - https://huggingface.co/datasets/Darayut/khmer-english-parallel
  - https://huggingface.co/datasets/lyfeyvutha/nllb-en-km-316K
  - https://huggingface.co/datasets/yezhengli9/wmt20-en-km
- No se encontraron enlaces adicionales (papers, blogs, repos o demos) en la información proporcionada.
