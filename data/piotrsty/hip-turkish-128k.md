# PiotrSty/HIP-turkish-128k

## Resumen

HIP-turkish-128k es un tokenizador BPE de nivel de byte (byte-level BPE) para turco, desarrollado por el usuario PiotrSty y publicado en Hugging Face bajo licencia Apache-2.0. No es un modelo de lenguaje con parámetros entrenados, sino un componente de tokenización de vocabulario de 128 000 merges, diseñado específicamente para texto turco.

El tokenizador está entrenado sobre una mezcla de 192 millones de caracteres, con predominio de web turca limpia (100 M de caracteres de web + 100 M de fuentes curadas como Wikipedia, Wikisource, legislación, noticias y libros). Su objetivo es reducir la fertilidad (tokens por palabra) en texto web turco neutral, donde los tokenizadores multilingües genéricos como el de GPT-4o presentan tasas notablemente peores.

Es relevante ahora porque ofrece una alternativa sin pérdida (round-trip del 100%) con mejor fertilidad que BERTurk y Bilge en dominio web, aunque como tokenizador aislado requiere integrarse en un pipeline propio de entrenamiento o inferencia, ya que no viene emparejado con pesos de modelo. Su estado en el repositorio es recién creado (0 descargas, 0 likes), por lo que su adopción y validación externa son aún inexistentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica: tokenizador byte-level BPE (vocabulario de 128 000 merges, sin normalizador, `byte_fallback=true`) |
| Parámetros totales | No aplica: no es un modelo con pesos; es un `tokenizer.json` |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | No aplica |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (librería `tokenizers`); compatible con `PreTrainedTokenizerFast` de `transformers` |

## Arquitectura y entrenamiento

El tokenizador usa un modelo BPE con `unk_token=None`, `byte_fallback=True`, `fuse_unk=False` e `ignore_merges=False`, con un vocabulario de 128 000 entradas y `min_frequency=2`. El pre-tokenizador es una secuencia de dos pasos: primero un `Split` con patrón `[\r\n]|(?:\S+| (?=\S))+|[^\S\r\n]{1,16}` en modo aislado, y después `ByteLevel(add_prefix_space=False, use_regex=False, trim_offsets=True)`. El decodificador es `ByteLevel`. No se aplica normalización Unicode (`normalizer: null`), decisión deliberada para preservar la ortografía turca (İ/i/ı y diacríticos ç/ğ/ş/ö/ü), alineada con la elección de Bilge.

La mezcla de entrenamiento son 192 M de caracteres en total: 100 M de caracteres de web turca limpia y 100 M de texto turco curado (Wikipedia, Wikisource, legislación, noticias, libros). La proporción orientada a web es lo que mejora frente a BERTurk y Bilge en texto web fuera de dominio. El repositorio incluye los scripts `train_mix.py` y `benchmark_tr2.py` para reproducción.

## Capacidades

- Tokenización y decodificación exacta de texto turco con round-trip del 100%.
- Codificación sin pérdida de bytes crudos y secuencias no UTF-8 gracias a `byte_fallback=True`.
- Manejo correcto de emoji, código mixto, números, fechas y monedas.
- Fertilidad de 1,4445 tokens por palabra y 5,745 bytes/token en validación de `allenai/c4` (tr).
- Prueba de estrés de aglutinación: la palabra `Çekoslovakyalılaştıramadıklarımızdanmışsınız` se tokeniza en 8 tokens.
- Sin normalización Unicode: comportamiento idéntico para variantes NFC/NFD a nivel de corrección (aunque la eficiencia cae en NFD).
- Integración con la librería `tokenizers` y con `PreTrainedTokenizerFast` de `transformers`.
- No tiene capacidades de generación, razonamiento, visión ni tool calling, por ser un tokenizador.

## Casos de uso

- Entrenamiento de modelos de lenguaje turcos desde cero: el tokenizador puede usarse como base para preentrenamiento en turco con menores costes de cómputo derivados de la baja fertilidad en texto web.
- Adaptación de modelos multilingües al turco: sustituir el tokenizador genérico (como o200k con fertilidad 2,3610) por este reduce el número de tokens en la misma longitud de texto, abaratando inferencia.
- Sistemas RAG en turco: permite trocear y codificar documentos web turcos con una tokenización más eficiente y sin pérdida de información en la reconstrucción del texto.
- Preprocesamiento de corpus legales, periodísticos o de Wikipedia: la mezcla de entrenamiento cubre estos dominios, adecuado para pipelines de clasificación o etiquetado.
- Telemetría y conteo de tokens en producción: con 5,745 bytes/token, permite estimar con precisión el coste de peticiones turcas en un servicio con LLM.
- Análisis de robustez ortográfica: `byte_fallback` permite procesar texto mal codificado o cadenas latin-1 sin errores de codificación.
- Investigación de tokenizadores: el repositorio incluye scripts reproducibles para comparar fertilidad y round-trip frente a BERTurk, Bilge, NC-128k y TURNA.

## Benchmarks y rendimiento

Los resultados publicados en la model card (todos sobre validación de `allenai/c4` en tr para fertilidad y bytes/token, prueba de estrés para la palabra famosa y sondeo de round-trip):

| Métrica | HIP-turkish-128k | Bilge-9B (144k) | BERTurk (128k) | NC-128k | TURNA (32k) | o200k (GPT-4o) |
|---|---:|---:|---:|---:|---:|---:|
| Fertilidad en c4-tr validación (↓) | 1,4445 | 1,6347 | 1,5058 | 1,5226 | 1,7268 | 2,3610 |
| Bytes/token (↑) | 5,745 | 5,077 | 5,511 | 5,450 | 4,806 | 3,515 |
| Tokens de la palabra famosa (↓) | 8 | 10 | 8 | 9 | 10 | 18 |
| Round-trip sin pérdida | 100% | 100% | 0,1% | 100% | 13% | 100% |

Además, el tokenizador reporta una degradación del ~49% en eficiencia cuando la entrada ya llega en NFD; Bilge sufre un +71% en la misma prueba. No se han publicado resultados en benchmarks estándar de modelos (MMLU, HumanEval, GSM8K) porque no es un modelo de lenguaje.

## Requisitos de hardware

- No requiere GPU: un tokenizador BPE es un componente en CPU que trabaja en memoria del proceso.
- El archivo `tokenizer.json` de 128 000 entradas ocupa del orden de decenas de MB; no se ha publicado el tamaño exacto en el repositorio.
- No aplican cuantizaciones ni opciones de despliegue como vLLM, llama.cpp, Ollama o TGI, porque no hay pesos de red neuronal.
- Se puede integrar en cualquier pipeline Python mediante `tokenizers` o `transformers`, en CPU, y en servicios de inferencia de terceros que admitan tokenizadores personalizados.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Fertilidad c4-tr | Bytes/token | Round-trip | Licencia |
|---|---:|---:|---:|---:|---|
| HIP-turkish-128k | 128 000 | 1,4445 | 5,745 | 100% | Apache-2.0 |
| Bilge-9B (tokenizador) | 144 000 | 1,6347 | 5,077 | 100% | No disponible en la información |
| BERTurk (tokenizador) | 128 000 | 1,5058 | 5,511 | 0,1% | No disponible en la información |
| NC-128k | 128 000 | 1,5226 | 5,450 | 100% | No disponible en la información |
| TURNA | 32 000 | 1,7268 | 4,806 | 13% | No disponible en la información |
| o200k (GPT-4o) | 200 000 | 2,3610 | 3,515 | 100% | No disponible en la información |

HIP-turkish-128k lidera la tabla en fertilidad y bytes/token entre los comparados; empatado con BERTurk en tokens de la palabra famosa y con el grupo mayoritario en round-trip del 100%.

## Limitaciones y advertencias

- Es un tokenizador aislado, no un modelo entrenado: no genera texto ni tiene capacidades de razonamiento, visión o tool calling.
- Sin normalización Unicode, la entrada en NFD es ~49% menos eficiente que en NFC; conviene normalizar a NFC antes del encode si se trabaja con texto no normalizado.
- Solo está orientado a turco: su fertilidad en otros idiomas no se reporta y puede ser peor que la de tokenizadores multilingües.
- El repositorio es reciente (creado el 2026-12-28), con 0 descargas y 0 likes; no existe validación externa ni adopción demostrada.
- Los datos de fertilidad provienen de un benchmark propio incluido en el repositorio; no se han contrastado con evaluaciones independientes.
- El origen de los datos de entrenamiento se declara procedente de fuentes abiertamente licenciadas (Wikipedia CC-BY-SA, Wikisource, OpenSLR, mc4), pero no se detalla el conjunto exacto; su distribución debe verificarse para usos en producción.
- La licencia Apache-2.0 permite uso comercial, pero la compatibilidad con datasets derivados y pesos finales de modelos entrenados con este tokenizador debe revisarse por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PiotrSty/HIP-turkish-128k
- Scripts de entrenamiento y benchmark citados en el repositorio: `train_mix.py` y `benchmark_tr2.py` (en la pestaña "Files" del repositorio en Hugging Face)
- Documentación de la librería `tokenizers`: https://huggingface.co/docs/tokenizers/index
- Documentación de `PreTrainedTokenizerFast`: https://huggingface.co/docs/transformers/main_classes/tokenizer
- Dataset de evaluación citado (`allenai/c4`, configuración `tr`): https://huggingface.co/datasets/allenai/c4
