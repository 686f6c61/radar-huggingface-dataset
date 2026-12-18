# zhagaramlabs/ezhuthu-64k

## Resumen

Ezhuthu 64k es un tokenizador BPE de 64.000 tokens desarrollado por Zhagaram Labs, un laboratorio sin ánimo de lucro centrado en IA abierta para tamil. Su objetivo es resolver un problema concreto y muy extendido: la mayoria de los tokenizadores aprenden tamil a partir de puntos de codigo Unicode y fragmentan las letras, de modo que una unica letra tamil (un cluster de grafemas formado por una consonante y su signo vocal o pulli) acaba costando dos o mas tokens.

Ezhuthu aprende sus merges sobre letras completas en lugar de sobre puntos de codigo, de forma que ningun limite de token cae dentro de una letra tamil salvo en 4 letras raras (ஙெ, ஙௌ, ஞௌ, ழௌ). Ademas, durante el entrenamiento nunca unio el lexema de una palabra con su sufijo para las 366.584 formas verbales que descompone TamilMorph. En uso es un tokenizador BPE convencional, compatible con la libreria `transformers` sin codigo remoto.

Es relevante porque el tamil es un idioma con morfologia aglutinante y un sistema de escritura abugida, y los tokenizadores genericos multilingues penalizan gravemente su eficiencia: segun los datos del autor, Ezhuthu ocupa la cuarta posicion de 21 tokenizadores evaluados en tokens por palabra sobre texto web tamil no visto, por delante de alternativas como IndicBERTv2, MuRIL, Sarvam, XLM-RoBERTa o los tokenizadores de Llama 3.1 y Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE (Byte Pair Encoding) con merges sobre clusters de grafemas |
| Parametros totales | No aplica (tokenizador, no modelo de lenguaje) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (tokenizador) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Tamil (ta), ingles (en) y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` y ficheros de tokenizador de `transformers` (no disponible el detalle exacto de ficheros) |

## Arquitectura y entrenamiento

Ezhuthu es un tokenizador BPE con un vocabulario de 64.000 tokens compuesto por 256 tokens de byte, los puntos de codigo de las 4.000 letras mas frecuentes del texto de entrenamiento junto con merges fijos que ensamblan cada letra a partir de ellos, y merges aprendidos que solo unen letras completas. En total contiene 61.876 merges. La normalizacion aplicada es NFC y el pre-tokenizador sigue el patron de Qwen3.5, que mantiene los signos vocales junto a su letra y separa los digitos uno a uno. Dispone de byte fallback, por lo que no existe token desconocido y cualquier texto se decodifica de vuelta a si mismo en su forma NFC.

La innovacion principal es doble. Por un lado, los merges se aprenden sobre clusters de grafemas completos, lo que reduce la fragmentacion de letras al 0,003% en texto web no visto, frente al 17,1% de Agaram o el 24-99% de la mayoria de tokenizadores comparados. Por otro, durante el entrenamiento se impidio que los merges unieran el lexema de una palabra con su sufijo para las 366.584 formas verbales del dataset TamilMorph, de modo que el tokenizador respeta la segmentacion morfologica. Esta restriccion tiene un coste medible: entre un 6% y un 7% mas de tokens en texto web tamil respecto a la misma variante sin cortes de lexema, aunque segun el autor mejora los bits por byte en prosa tamil retenida tanto a 85M como a 350M parametros. El token `<|endoftext|>` ocupa el id 64.000 y esta configurado como `bos_token`, `eos_token` y `pad_token`; el tokenizador no lo anade automaticamente, por lo que debe anteponerse al entrenar. El autor verifico la carga y la identidad de ids con `transformers` 4.46.3, 4.57.1 y 5.22.1.

## Capacidades

- Tokenizacion y detokenizacion de texto tamil, ingles y codigo con BPE.
- Preservacion de la integridad de las letras tamil: ningun limite de token cae dentro de una letra salvo en 4 letras raras (ஙெ, ஙௌ, ஞௌ, ழௌ).
- Segmentacion morfologica respetada: no une lexema y sufijo en las formas verbales cubiertas por TamilMorph.
- Normalizacion NFC integrada.
- Byte fallback completo: cualquier caracter fuera del vocabulario se representa con tokens de byte UTF-8, sin token desconocido.
- Round trip del 100% en los conjuntos de evaluacion (ignorando espacios en blanco).
- Compatibilidad con `AutoTokenizer` de `transformers` sin codigo remoto.
- Token de relleno (`pad_token`) configurado de serie para usar `padding=True`.

## Casos de uso

- Entrenamiento de modelos de lenguaje en tamil: al reducir el numero de tokens por palabra en texto web tamil, Ezhuthu disminuye el coste computacional y aumenta la cantidad de contenido efectivo que cabe en una ventana de contexto fija, lo que resulta especialmente util en modelos pequenos y medianos (85M-350M) donde cada token cuenta.
- Modelado de lenguaje y evaluacion en corpus tamil: la integridad de las letras y el respeto a la morfologia facilitan tareas de analisis morfologico, etiquetado y generacion donde la segmentacion interna de las palabras afecta a la calidad.
- Procesamiento de texto de literatura tamil: el tokenizador mantiene un rendimiento competitivo en el conjunto de literatura de Project Madurai (1,968 tokens por palabra), adecuado para digitalizacion, indexacion y busqueda en corpus literarios.
- Sistemas de recuperacion de informacion y busqueda en tamil: un round trip del 100% y una baja fragmentacion de letras reducen los errores de coincidencia y mejoran la precision de indices invertidos y motores de busqueda sobre texto tamil.
- Pipelines de traduccion tamil-ingles: al soportar ambos idiomas con un vocabulario compartido de 64.000 tokens, sirve como tokenizador comun en modelos encoder-decoder o seq2seq bilingues.
- Procesamiento de codigo mezclado con tamil: el pre-tokenizador de Qwen3.5 y el byte fallback permiten manejar comentarios, identificadores y cadenas en tamil dentro de codigo fuente sin tokens desconocidos.
- Tokenizacion en produccion con `transformers`: al no requerir codigo remoto y estar validado en varias versiones de la libreria, se puede desplegar en servicios de inferencia existentes sin dependencias adicionales.

## Benchmarks y rendimiento

El autor publica una comparativa de tokens por palabra (menos es mejor) sobre tres conjuntos de evaluacion: `fresh.web` (split de test de FineWeb-2 en tamil, filtrado para eliminar pasajes con 8 palabras seguidas en comun con el texto de entrenamiento), `D4.web` (shard 52 de Sangraha) y literatura de Project Madurai. Se muestran los resultados mas relevantes:

| Tokenizador | Vocab | fresh.web | vs Ezhuthu | D4.web | Literatura | Cortes de letra | Round trip |
|---|---|---|---|---|---|---|---|
| `murai-labs/agaram-2.5b` | 64.000 | 1,532 | -7,4% | 1,677 | 1,926 | 17,1% | 100,0% |
| Ezhuthu sin cortes de lexema (no publicado) | 64.000 | 1,544 | -6,8% | 1,677 | 1,914 | 0,003% | 100,0% |
| `ai4bharat/IndicBERTv2-MLM-only` | 250.000 | 1,601 | -3,3% | 1,763 | 2,083 | 10,0% | 0,1% |
| **Ezhuthu 64k** | 64.001 | 1,656 | - | 1,783 | 1,968 | 0,003% | 100,0% |
| `google/muril-base-cased` | 197.258 | 1,722 | +4,0% | 1,887 | 2,214 | 7,9% | 99,7% |
| `bigscience/bloom-560m` | 250.680 | 2,016 | +21,7% | 2,154 | 2,415 | 39,3% | 100,0% |
| `sarvamai/sarvam-30b` | 262.144 | 2,279 | +37,6% | 2,436 | 2,691 | 24,0% | 100,0% |
| `sarvamai/sarvam-1` | 68.096 | 2,289 | +38,3% | 2,463 | 2,772 | 25,0% | 100,0% |
| `FacebookAI/xlm-roberta-base` | 250.002 | 2,306 | +39,3% | 2,485 | 2,785 | 15,5% | 98,4% |
| `google/gemma-3-4b-it` | 262.145 | 2,279 | +37,6% | 2,436 | 2,691 | 24,0% | 100,0% |
| `theschoolofai/BrahmicTokenizer-131K` | 131.072 | 3,011 | +81,9% | 3,165 | 3,379 | 62,6% | 100,0% |
| `openai/gpt-oss-20b` | 200.019 | 3,032 | +83,2% | 3,189 | 3,410 | 63,1% | 100,0% |
| `mistralai/Mistral-Nemo-Base-2407` | 131.072 | 3,624 | +118,9% | 3,774 | 3,889 | 76,0% | 100,0% |
| `Qwen/Qwen3.5-0.8B` | 248.077 | 4,132 | +149,6% | 4,276 | 4,344 | 63,2% | 100,0% |
| `deepseek-ai/DeepSeek-V3` | 128.815 | 4,841 | +192,4% | 4,963 | 4,939 | 87,2% | 100,0% |
| `LiquidAI/LFM3-Omni-2B` | 125.033 | 5,086 | +207,2% | 5,199 | 5,241 | 99,0% | 100,0% |
| `krutrim-ai-labs/Krutrim-1-instruct` | 70.212 | 6,587 | +297,9% | 6,680 | 6,706 | 99,0% | 100,0% |
| `Qwen/Qwen3-8B` | 151.669 | 9,868 | +496,0% | 9,990 | 10,015 | 99,0% | 100,0% |
| `CohereLabs/aya-expanse-8b` | 255.029 | 10,014 | +504,9% | 10,137 | 10,136 | 99,0% | 100,0% |
| `meta-llama/Llama-3.1-8B` | 128.256 | 12,040 | +627,3% | 12,185 | 12,264 | 99,0% | 100,0% |

Los cortes de letra indican la proporcion de palabras tamil de `fresh.web` con un limite de token entre una consonante y su signo vocal o pulli. El round trip es la proporcion de pasajes que se decodifican de vuelta al mismo texto ignorando espacios. Ezhuthu ocupa la cuarta posicion de 21 tokenizadores en `fresh.web`. Los cortes de lexema le cuestan un 7,2% en `fresh.web`, un 6,3% en `D4.web` y un 2,9% en literatura respecto a la misma variante sin ellos. El autor tambien reporta que, con el mismo tamano de vocabulario, texto y computo, Ezhuthu obtuvo menores bits por byte en prosa tamil retenida que BPE convencional y que su variante sin cortes de lexema, tanto a 85M como a 350M parametros, y que el tokenizador de Agaram a 85M. No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K) porque se trata de un tokenizador.

## Requisitos de hardware

- No requiere GPU: es un tokenizador CPU-bound, con huella de memoria del orden de unos pocos megabytes para el vocabulario y las tablas de merges.
- No cabe plantear VRAM de inferencia porque no ejecuta un modelo neuronal; cualquier maquina capaz de ejecutar `transformers` en CPU puede cargarlo.
- No aplica recomendacion de GPU (A100, H100, RTX 4090 u otras); el cuello de botella real es la CPU y el ancho de banda de memoria al procesar grandes volumenes de texto.
- Despliegue: se integra en cualquier pipeline que use `transformers` (`AutoTokenizer`), y al exportar `tokenizer.json` puede utilizarse en servidores de inferencia como vLLM, TGI o llama.cpp cuando se empareja con un modelo que lo adopte, siempre que el formato de tokenizador sea compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen de la implementacion (Rust de `tokenizers` frente a Python puro) y del volumen de texto.

## Comparativa con modelos similares

| Tokenizador | Vocab | Licencia | Idiomas | fresh.web (tokens/palabra) | Cortes de letra | Round trip |
|---|---|---|---|---|---|---|
| **Ezhuthu 64k** | 64.001 | Apache 2.0 | ta, en | 1,656 | 0,003% | 100,0% |
| `murai-labs/agaram-2.5b` | 64.000 | no disponible | ta, en | 1,532 | 17,1% | 100,0% |
| `ai4bharat/IndicBERTv2-MLM-only` | 250.000 | no disponible | indico | 1,601 | 10,0% | 0,1% |
| `google/muril-base-cased` | 197.258 | no disponible | indico | 1,722 | 7,9% | 99,7% |
| `sarvamai/sarvam-1` | 68.096 | no disponible | indico | 2,289 | 25,0% | 100,0% |
| `FacebookAI/xlm-roberta-base` | 250.002 | no disponible | multilingue | 2,306 | 15,5% | 98,4% |

Ezhuthu destaca por combinar una fragmentacion de letras practicamente nula (0,003%, solo superada por su propia variante sin cortes de lexema) con un round trip del 100% y una licencia Apache 2.0 permisiva. Agaram obtiene menos tokens por palabra en `fresh.web` (1,532 frente a 1,656), pero fragmenta el 17,1% de las palabras tamil. IndicBERTv2 y MuRIL tienen vocabularios mucho mayores (250.000 y 197.258) y un rendimiento ligeramente mejor en tokens por palabra, pero con mayor fragmentacion de letras y, en el caso de IndicBERTv2, un round trip del 0,1%. El resto de tokenizadores multilingues genericos (XLM-R, Sarvam, Llama, Qwen, DeepSeek) queda muy por detras en eficiencia sobre tamil.

## Limitaciones y advertencias

- Sesgos conocidos: el tokenizador se entrena sobre texto tamil (Sangraha, FineWeb-2 y Project Madurai), por lo que su cobertura lexica puede ser menor en variantes dialectales, tamil antiguo o dominios muy especializados no representados en el corpus.
- Riesgo de alucinacion: no aplica directamente a un tokenizador, pero un modelo entrenado con el heredara los sesgos del corpus y la calidad de su segmentacion.
- Limitaciones de contexto o idioma: el vocabulario esta orientado a tamil e ingles; el rendimiento en otros idiomas depende del byte fallback y sera peor que el de tokenizadores multilingues dedicados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; no se han identificado restricciones adicionales en la informacion proporcionada.
- Caveat de produccion: el token `<|endoftext|>` no se anade automaticamente; si se entrena un modelo hay que anteponerlo manualmente. El pre-tokenizador sigue el patron de Qwen3.5, por lo que conviene alinear la configuracion con la del modelo base elegido.
- Caveat metodologico: el autor reconoce que una decision posterior (publicar Ezhuthu frente a su variante sin cortes de lexema) miro `fresh.web`, por lo que la comparacion entre ambas variantes no es completamente ciega.
- Los cortes de lexema incrementan el numero de tokens entre un 6% y un 7% en texto web tamil respecto a la variante sin ellos; si la eficiencia bruta de tokens es prioritaria sobre la fidelidad morfologica, debe tenerse en cuenta.
- 4 letras raras (ஙெ, ஙௌ, ஞௌ, ழௌ) si pueden dividirse internamente, por lo que no se garantiza integridad total en todos los casos.
- El repositorio registra 0 descargas y 2 likes en la fecha de la informacion, lo que indica un proyecto muy reciente y con poca validacion externa todavia.

## Enlaces

- Hugging Face: https://huggingface.co/zhagaramlabs/ezhuthu-64k
- Zhagaram Labs: https://zhagaramlabs.com
- Dataset TamilMorph: https://huggingface.co/datasets/Surendhar32/TamilMorph
- Tokenizador Agaram: https://huggingface.co/murai-labs/agaram-2.5b
- Tokenizador IndicBERTv2: https://huggingface.co/ai4bharat/IndicBERTv2-MLM-only
- Tokenizador MuRIL: https://huggingface.co/google/muril-base-cased
