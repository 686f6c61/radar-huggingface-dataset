# REasad/small100-zh-en-km-v18-ct2-int8

## Resumen
`REasad/small100-zh-en-km-v18-ct2-int8` es una version cuantizada a int8 y convertida a CTranslate2 del modelo de traduccion automatica `alirezamsh/small100`, afinada especificamente para traducir de chino y de ingles al jemer (camboyano). El modelo esta pensado para doblaje y traduccion de series y peliculas, con vocabulario podado a 20.000 tokens y solo 222,03 millones de parametros en un directorio de 219,82 MB, lo que lo hace apto para inferencia en CPU.

La relevancia principal es su enfoque en la eficiencia: con solo dos hilos de CPU alcanza unos 40,7 lineas por segundo, y con una RTX 3060 en fp16 llega a 947,6 lineas por segundo. Incorpora reglas linguisticas orientadas al jemer estandar de Chuon Nath y particulas de genero del hablante mediante tokens de control, lo cual es poco frecuente en traductores convencionales.

La arquitectura subyacente es un transformer encoder-decoder de traduccion del tipo Small100, con vocabulario compartido BPE SentencePiece y tokens de control de idioma, genero y registro. La licencia es MIT y es compatible con los modelos base del ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (base `alirezamsh/small100`) |
| Parametros totales | 222,03 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; `max_decoding_length` configurado a 64 tokens en los ejemplos |
| Tipos de cuantizacion | int8 (CTranslate2 `int8`); fp16 disponible en GPU segun la model card |
| Idiomas soportados | zh (chino), en (ingles) → km (jemer / camboyano) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`) y SentencePiece (`sentencepiece.bpe.model`); vocabulario en `shared_vocabulary.json` y `pruned_vocab.json` |
| Tamano del directorio | 219,82 MB (0,2 GB en el repositorio) |
| Vocabulario | 20.000 tokens (podado) |

## Arquitectura y entrenamiento
Se trata de un transformer seq2seq de traduccion con encoder y decoder, derivado de `alirezamsh/small100`. El modelo original admite multiples idiomas y esta basado en una arquitectura Marian/NLLB-like; en esta ficha el autor indica que se trabajo con un vocabulario podado a 20.000 tokens que filtra solo los pares `zh→km` y `en→km`. El vocabulario podado se incluye en `pruned_vocab.json`, y la tokenizacion usa SentencePiece con modelo BPE independiente.

El entrenamiento se hizo en dos fases segun la model card:

- Fase 1: 887.734 filas limpias (64,54% zh y 35,46% en), 6 epocas, `lr=5e-5`, `--max-vocab 20000`.
- Fase 2: 65.823 filas de pulido "pure-Gold" (59,11% zh y 40,89% en), 2 epocas ligeras con `lr=5e-6` y `label_smoothing=0.05`.

La model card declara la exclusion de determinadas fuentes contaminadas (`soyvitou_en_km_mit`, `SeyhaLite/Translate-English-Khmer-All` y `KrorngAI/ParaCrawl-English-Khmer-v2`) y una verificacion de cero solapamiento contra los conjuntos de evaluacion y holdout. No se especifican datos sobre el proceso base de entrenamiento del original (`small100`) ni detalles sobre tokens totales vistos mas alla del numero de filas por epoca.

## Capacidades
- Traduccion automatica `zh→km` y `en→km` (direccional, no bidireccional).
- Traduccion orientada a doblaje de series y peliculas, con generos predefinidos: `modern`, `ceo`, `ancient`, `xianxia`, `general`.
- Token de genero del hablante (`<female>`, `<male>`) para controlar particulas de genero en jemer: `ចាស`/`ចា៎` para femenino y `បាទ` para masculino.
- Reglas linguisticas impuestas: ortografia estandar Chuon Nath (`ឱ្យ` en lugar de la variante `ឲ្យ`, con 0 apariciones en evaluacion), voz activa natural y evitacion de la pasiva literal `ត្រូវបាន`.
- Tratamiento de genero en pronombres concretos: `朕` se traduce como `យើង`.
- Despliegue en CPU con `ctranslate2` (`device="cpu"`, `compute_type="int8"`) y en GPU con fp16.
- No se menciona soporte de tool calling, agentes, vision, audio ni modo razonamiento en la informacion disponible.

## Casos de uso
- Doblaje de series y peliculas chinas y anglosajonas al jemer: el modelo incluye tokens de genero (`modern`, `ceo`, `ancient`, `xianxia`) y particulas de genero del hablante (`<female>`, `<male>`), lo cual permite ajustar el registro de cada frase con un prefijo de control muy simple sin reentrenar.
- Localizacion de subtitulos en produccion: con 40,7 lineas por segundo en 2 hilos de CPU y 947,6 lineas por segundo en RTX 3060 fp16, una temporada completa de miles de lineas se traduce en minutos en una sola maquina commodity.
- Traduccion en dispositivos sin GPU: el tamano de 219,82 MB en int8 permite empotrar el traductor en entornos de CPU o dispositivos de bajo consumo para aplicaciones de traduccion de chat o noticias en jemer.
- Sistemas de atencion al cliente en jemer: al estar basado en un modelo Small100 multilingue y con 200 millones de parametros puede ejecutarse dentro de pipelines de traduccion que atienden consultas zh o en hacia km, con coste por consulta muy bajo.
- Traduccion de videos y plataformas UGC: los tokens de genero y el control de voz activa evitan la rigidez de la pasiva literal (`ត្រូវបាន`), mejorando la naturalidad del idioma hablado en doblaje.
- Evaluacion de traduccion en entornos academicos: la model card reporta chrF++ y resultados por genero (`ancient`, `ceo`, `modern`, `xianxia`) y compara contra los modelos `v16_s2` y `v18_s2`, lo que lo hace util como referencia reproducible para lineas de base en pares de bajo recurso.
- Traduccion en tiempo real dentro de un servidor web: la integracion con `ctranslate2.Translator` en modo `intra_threads=2, inter_threads=1` y un ratio de 40,7 lineas por segundo permite encajar un motor de traduccion jemer en un contenedor con CPU dedicada sin GPU.

## Benchmarks y rendimiento
Los datos de la model card son mediciones internas con `beam_size=1`, `max_decoding_length=64`, `repetition_penalty=1.15` y `no_repeat_ngram_size=5`.

| Metrica | Resultado |
|---|---:|
| `zh_test` chrF++ (4.581 filas) | 37,04 |
| `zh_test` por genero — `ancient` | 40,34 |
| `zh_test` por genero — `ceo` | 42,63 |
| `zh_test` por genero — `modern` | 40,64 |
| `zh_test` por genero — `xianxia` | 34,00 |
| `en_test` chrF++ (80 filas) | 45,43 |
| `gen_zh120` chrF++ CPU / GPU | 44,75 / 44,30 |
| `gen_en80` chrF++ CPU / GPU | 45,77 / 45,76 |
| `best_val_loss` | 0,9686 (Fase 1: 0,94398) |
| Velocidad `ht800` en CPU de 2 nucleos | 40,7 l/s (19,65 s para 800 lineas) |
| Velocidad `ht800` en RTX 3060 fp16 | 947,6 l/s (0,84 s para 800 lineas) |
| Errores de genero `F` / `M` | 0 / 0 |
| Apariciones de `ឲ្យ` no estandar | 0 |

Progresion frente a `v16_s2`: `zh_test` pasa de 36,59 a 37,04 (+0,45), `en_test` de 44,86 a 45,43 (+0,57), `gen_zh120` en CPU de 43,53 a 44,75 (+1,22) y `gen_en80` en CPU de 45,06 a 45,77 (+0,71). La velocidad en CPU de 2 nucleos sube de 32,9–40,8 l/s a 40,7 l/s. No se reportan MMLU, HumanEval, GSM8K ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el directorio int8 ocupa 219,82 MB, por lo que la inferencia en GPU puede hacerse por debajo de 1 GB de VRAM incluyendo buffers de decodificacion con `max_decoding_length=64`.
- GPU recomendadas: la model card reporta resultados con RTX 3060 en fp16 (947,6 l/s). Cualquier GPU con al menos 1 GB de VRAM es suficiente por tamano; no se han publicado mediciones en A100, H100, RTX 4090 ni similares.
- Cabe en GPUs de consumo: si, con RTX 3060 (verificado), y por tamano deberia caber en cualquier GPU consumer reciente, aunque no hay mediciones publicadas.
- Opciones de despliegue: `ctranslate2` (probado por el autor), `sentencepiece`, y en general cualquier herramienta compatible con CTranslate2. No se mencionan `llama.cpp`, Ollama ni TGI.
- Latencia y throughput: 40,7 lineas por segundo con 2 hilos de CPU y 19,65 s para 800 lineas; 947,6 l/s en RTX 3060 fp16 (0,84 s para 800 lineas). La configuracion de `Translator` usada en el ejemplo es `intra_threads=2`, `inter_threads=1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| `REasad/small100-zh-en-km-v18-ct2-int8` | 222,03 M (int8) | no disponible | zh, en → km | MIT | Disponible; 0 descargas reportadas en la busqueda |
| `alirezamsh/small100` | no disponible en la informacion | no disponible | multipllingue (100 idiomas) | no disponible en la informacion | Modelo base referenciado |
| `REasad` (`v16_s2`, version anterior) | no disponible | no disponible | zh, en → km | no disponible | Publicada; la v18 la supera en chrF++ y velocidad |
| `SeyhaLite/Translate-English-Khmer-All` | no disponible | no disponible | en → km | no disponible | Excluido por el autor como fuente "envenenada" |

No se dispone en la informacion proporcionada de otros modelos comparables del mismo tamano y del par `zh/en → km` con datos de latencia y chrF++ publicados.

## Limitaciones y advertencias
- Es un modelo direccional: solo traduce a jemer desde chino o ingles; no soporta `km→zh` ni `km→en`.
- El rendimiento en chino (`zh_test` chrF++ 37,04) esta muy por debajo del obtenido en ingles (45,43), y el dominio `xianxia` cae a 34,00.
- El conjunto de evaluacion en ingles tiene solo 80 filas (`en_test`), por lo que la cifra de 45,43 tiene alta varianza muestral.
- La model card declara exclusion de varias fuentes ("envenenadas") y ausencia de solapamiento con sets de holdout; los datos de evaluacion y los informes estan excluidos del repositorio, por lo que las metricas no son verificables de forma independiente desde el mismo repo.
- La cuantizacion int8 puede introducir perdidas de calidad respecto al modelo original; la model card no publica comparativas fp16 vs int8 del resultado de traduccion.
- `max_decoding_length=64` limita las traducciones a segmentos cortos en la configuracion recomendada; para parrafos largos habria que trocear la entrada.
- El comportamiento depende de los tokens de control: si el token de genero o registro no esta presente en `pruned_vocab.json`, se omite el prefijo y se pierde el control.
- Uso comercial permitido por la licencia MIT del derivado; conviene verificar la licencia del modelo base `alirezamsh/small100`, que no se detalla en la informacion disponible.
- No se mencionan evaluaciones de sesgos etnicos o de contenido, ni filtros de seguridad adicionales.

## Enlaces
- Hugging Face: https://huggingface.co/REasad/small100-zh-en-km-v18-ct2-int8
- Modelo base `alirezamsh/small100`: https://huggingface.co/alirezamsh/small100
- Fuente excluida `SeyhaLite/Translate-English-Khmer-All` (referenciada en la model card): https://huggingface.co/SeyhaLite/Translate-English-Khmer-All
- Fuente excluida `KrorngAI/ParaCrawl-English-Khmer-v2` (referenciada en la model card): https://huggingface.co/KrorngAI/ParaCrawl-English-Khmer-v2
- Libreria CTranslate2 (documentacion): https://opennmt.net/CTranslate2/
