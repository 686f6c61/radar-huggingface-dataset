# yusuf1789/overcap-mt-en-tr

## Resumen

`overcap-mt-en-tr` es un modelo de traduccion automatica neuronal especializado en el par ingles-turco (`en` → `tr`), desarrollado por el usuario `yusuf1789` y distribuido en formato CTranslate2 `int8`. Se trata de un ajuste fino del modelo base `quickmt/quickmt-en-tr`, un transformer de 195 millones de parametros con licencia CC-BY 4.0, orientado a traduccion de subtitulos en tiempo real con baja latencia.

El modelo esta pensado para funcionar en CPU sin GPU, sin conexion a internet y sin claves de API, lo que lo hace adecuado para aplicaciones de escritorio. Su caso de uso principal es Overcap, un overlay de subtitulos en vivo para videojuegos de PC, capturas de consola y videos. El paquete pesa aproximadamente 200 MB en disco y el autor reporta una latencia de unos 55-60 ms por frase en CPU.

Su relevancia actual radica en que demuestra que un modelo de traduccion de 195M de parametros, cuantizado a `int8` y ejecutado en CPU, puede superar en metricas de superficie (chrF y BLEU) a modelos multilingues mucho mas grandes como `nllb-200-distilled-1.3B` en el par en-tr, manteniendo una huella de memoria y unos requisitos de hardware muy reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (heredada de quickmt-en-tr) |
| Parametros totales | ~195M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (traduccion por frase individual) |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | en (ingles), tr (turco) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), SentencePiece (`source.spm`, `target.spm`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de aproximadamente 195 millones de parametros, heredado de `quickmt/quickmt-en-tr` y exportado a CTranslate2 con cuantizacion `int8`. La tokenizacion se realiza con SentencePiece mediante dos modelos separados (`source.spm` y `target.spm`), uno para el idioma origen y otro para el destino. La traduccion se ejecuta con decodificacion por haz (`beam_size=4` recomendado por el autor).

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO. La model card indica unicamente que se trata de un ajuste fino del modelo `quickmt/quickmt-en-tr` con datos orientados a subtitulos y contenido de videojuegos. El autor recomienda en inferencia el uso de `repetition_penalty=1.1` y `no_repeat_ngram_size=3` para evitar bucles de repeticion en lineas habladas con interjecciones repetidas.

## Capacidades

- Traduccion directa de ingles a turco frase a frase, con salida en texto plano.
- Ejecucion 100% offline en CPU con cuantizacion `int8` y sin dependencia de GPU.
- Integracion en pipelines Python mediante `ctranslate2`, `sentencepiece` y `huggingface_hub`.
- Compatibilidad con aplicaciones de escritorio en C++, Rust y Python al usar el formato estandar CTranslate2.
- Orientado a subtitulos en tiempo real: baja latencia (55-60 ms por frase en CPU segun el autor).
- Control de repeticiones mediante parametros de decodificacion (`repetition_penalty`, `no_repeat_ngram_size`).
- No dispone de tool calling, function calling, modo de razonamiento, vision ni audio.

## Casos de uso

- Subtitulos en vivo para videojuegos de PC: el modelo traduce lineas de dialogo a turco en menos de 60 ms por frase en CPU, lo que permite mostrar subtitulos sincronizados en un overlay como Overcap sin necesidad de GPU.
- Traduccion de capturas de consola: al ejecutarse offline y con un consumo de memoria inferior a 250 MB, puede integrarse en herramientas de captura que procesan audio o texto en tiempo real en equipos sin GPU dedicada.
- Subtitulado de videos locales: el modelo traduce transcripciones en ingles de archivos de video para generar pistas `.srt` o `.vtt` en turco por lotes, usando `batch_size=64` como sugiere la evaluacion del autor.
- Aplicaciones de escritorio empaquetadas: al estar en formato CTranslate2, puede embeberse en ejecutables de Windows escritos en Rust o C++ (como hace Overcap) sin requerir Python en tiempo de ejecucion.
- Traduccion de chat o texto social corto: funciona razonablemente en el dominio `social` de WMT24++ (chrF 54.50), por lo que puede emplearse en clientes de chat o comunidades de juegos para traducir mensajes informales en ingles.
- Pipelines de traduccion de bajo coste en servidores CPU: para volumenes moderados de texto en-tr, evita el coste de GPU o de APIs externas y se puede desplegar con CTranslate2 en contenedores ligeros.
- Prototipado de sistemas de traduccion especializados: sirve como base para ajustes finos adicionales sobre dominios concretos (videojuegos, subtitulos, jerga) gracias a su tamano reducido y licencia permisiva CC-BY 4.0.

## Benchmarks y rendimiento

Resultados oficiales reportados por el autor, medidos con `sacrebleu 2.6.0` en CPU (`int8`, `beam_size=4`, `batch_size=64`, sin `repetition_penalty`):

| Benchmark | Split / Fuente | N | chrF | chrF++ | BLEU (13a) | BLEU (intl) |
|---|---|---:|---:|---:|---:|---:|
| FLORES-200 | Meta official devtest (`eng_Latn → tur_Latn`) | 1.012 | 64,00 | 60,66 | 33,15 | 35,68 |
| NTREX-128 | `MicrosoftTranslator/NTREX` (`eng → tur`) | 1.997 | 55,13 | 51,29 | 21,85 | 25,68 |
| WMT18 | `sacrebleu wmt18 en-tr` | 3.000 | 58,83 | 54,78 | 23,93 | 27,18 |
| WMT24++ | `google/wmt24pp` `en-tr_TR` | 960 | 58,32 | 54,76 | 26,54 | 28,46 |

Desglose por dominio en WMT24++ (`en-tr_TR`):

| Dominio | N | chrF | chrF++ | BLEU (13a) |
|---|---:|---:|---:|---:|
| `speech` | 111 | 60,70 | 57,45 | 27,85 |
| `news` | 149 | 60,85 | 56,88 | 27,12 |
| `literary` | 206 | 57,04 | 53,12 | 24,41 |
| `social` | 494 | 54,50 | 51,49 | 25,92 |

Comparativa en FLORES-200 `devtest` (`eng_Latn → tur_Latn`). Las puntuaciones de los demas modelos provienen de la model card de `quickmt/quickmt-en-tr`:

| Modelo | Parametros | chrF | BLEU (13a) | COMET22 |
|---|---:|---:|---:|---:|
| `overcap-mt-en-tr` (v1.0, int8 CPU) | ~195M | 64,00 | 33,15 | no disponible |
| `quickmt/quickmt-en-tr` (base) | 195M | 63,77 | 32,72 | 89,42 |
| `facebook/nllb-200-distilled-1.3B` | 1,3B | 61,19 | 28,36 | 89,74 |
| `facebook/nllb-200-distilled-600M` | 600M | 57,76 | 24,23 | 87,91 |
| `facebook/m2m100_1.2B` | 1,2B | 56,43 | 22,44 | 86,85 |
| `facebook/m2m100_418M` | 418M | 54,46 | 20,82 | 84,47 |

El autor senala que tres segmentos de `google/wmt24pp` `en-tr_TR` (dominios `speech` y `social`) presentaban referencias desalineadas, lo que ligeramente infravalora las puntuaciones reales.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo esta disenado para ejecutarse en CPU con cuantizacion `int8`.
- Memoria en disco: aproximadamente 200 MB (`model.bin` de unos 207 MB en `int8`).
- GPU recomendadas: no requiere GPU; funciona en CPU. No hay datos publicados sobre rendimiento en GPU.
- GPU de consumo: no aplica, al no necesitar GPU. Cabe en cualquier equipo de sobremesa o portatil con CPU moderna.
- Opciones de despliegue: CTranslate2 (Python, C++), integracion en aplicaciones de escritorio Rust/C++ (caso de Overcap). No se mencionan exportaciones a llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: aproximadamente 55-60 ms por frase en CPU segun el autor; el throughput exacto en frases por segundo no esta publicado. En la evaluacion se uso `batch_size=64`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF (FLORES-200 en-tr) | BLEU (13a) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| `overcap-mt-en-tr` | ~195M | no disponible | 64,00 | 33,15 | CC-BY 4.0 | Hugging Face (CTranslate2) |
| `quickmt/quickmt-en-tr` | 195M | no disponible | 63,77 | 32,72 | CC-BY 4.0 | Hugging Face |
| `facebook/nllb-200-distilled-1.3B` | 1,3B | no disponible | 61,19 | 28,36 | CC-BY-NC 4.0 | Hugging Face |
| `facebook/nllb-200-distilled-600M` | 600M | no disponible | 57,76 | 24,23 | CC-BY-NC 4.0 | Hugging Face |
| `facebook/m2m100_1.2B` | 1,2B | no disponible | 56,43 | 22,44 | MIT | Hugging Face |
| `facebook/m2m100_418M` | 418M | no disponible | 54,46 | 20,82 | MIT | Hugging Face |

Frente a los modelos multilingues de NLLB y M2M100, `overcap-mt-en-tr` obtiene mejores metricas de superficie en el par en-tr con una fraccion de los parametros, pero no dispone de puntuacion COMET22, lo que impide comparar calidad semantica frente a NLLB 1.3B (COMET22 89,74). NLLB y M2M100 cubren muchos mas pares de idiomas; `overcap-mt-en-tr` solo traduce en → tr.

## Limitaciones y advertencias

- Idiomas y modismos: frases muy cortas o idiomaticas sin contexto se traducen literalmente (por ejemplo, "Make that four times" → "Bunu dört kez yap." o "play <song>" → "oyna" en lugar de "çal").
- Jerga informal: en el dominio `social` aparecen terminos de jerga de internet o interjecciones (`lol`, `facepalmed`, `no-nos`) que a veces se dejan sin traducir.
- Nombres propios y llamadas tacticas: indicativos de radio y marcas poco conocidas pueden traducirse erroneamente (por ejemplo, "Viper One" → "Viper Bir", "Bravo Six out." → "devre dışı" en lugar de "kapatıyorum").
- Bucles de repeticion: lineas con interjecciones repetidas ("whoa, whoa, whoa...") pueden provocar bucles salvo que se active `repetition_penalty` (1.1 recomendado) y `no_repeat_ngram_size=3`.
- Contexto: traduce cada linea de subtitulo de forma independiente, sin contexto entre frases, lo que afecta a la coherencia en dialogos largos.
- Alucinacion: no hay datos especificos sobre tasas de alucinacion; se recomienda revision humana en contenidos sensibles.
- Licencia: CC-BY 4.0 permite uso comercial con atribucion; es necesario citar al autor y al modelo base segun los terminos de la licencia.
- Produccion: el modelo es la primera version publica (v1.0), con pocas descargas y likes en Hugging Face; conviene validar en el dominio concreto antes de desplegarlo.
- Sesgos: no hay informacion publicada sobre sesgos de genero, culturales o de otro tipo.

## Enlaces

- Hugging Face: https://huggingface.co/yusuf1789/overcap-mt-en-tr
- Modelo base: https://huggingface.co/quickmt/quickmt-en-tr
- Proyecto Overcap: https://github.com/ykalcin/overcap
- No se han encontrado otros enlaces (paper, blog o demo) en la informacion proporcionada.
