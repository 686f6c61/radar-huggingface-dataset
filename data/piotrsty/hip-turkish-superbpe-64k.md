# PiotrSty/HIP-turkish-superbpe-64k

## Resumen

HIP-turkish-superbpe-64k es un tokenizador de nivel de byte para turco basado en SuperBPE (BPE en dos etapas) con un vocabulario de 63.488 entradas. Lo publica el usuario PiotrSty bajo licencia Apache-2.0 y se distribuye como artefacto de la librería `tokenizers`, no como un modelo de lenguaje con pesos. Su funcion es convertir texto turco en identificadores y reconstruirlo sin perdida, reduciendo el numero de tokens necesarios frente a tokenizadores genericos.

La relevancia del proyecto esta en la familia SuperBPE: la segunda etapa anade 12.288 fusiones "cruzadas entre palabras" (superword merges) aprendidas como BPE a nivel de caracter sobre la salida de un BPE base de 51.200 tokens. Esa combinacion logra una fertilidad de 1.5494 tokens por palabra en la validacion `c4-tr` con la mitad de vocabulario que alternativas de 128.000 entradas, con 5.356 bytes por token y 8 tokens para la palabra de prueba `Çekoslovakyalılaştıramadıklarımızdanmışsınız`.

Al tratarse de un tokenizador, no aplican parametros, longitud de contexto ni capacidades generativas: su uso previsto es como componente de preprocesado o como base vocabular de futuros modelos de lenguaje en turco. La publicacion no registra descargas ni "likes" en el momento de la consulta (0/0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador SuperBPE en dos etapas: BPE byte-level (etapa 1) + BPE a nivel de caracter con fusiones cruzadas entre palabras (etapa 2) |
| Parametros totales | No aplica: es un tokenizador, sin pesos neuronales |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica: no es un modelo de lenguaje; el limite practico lo fija el chunk de entrenamiento de superwords (max. 8 tokens / 32 caracteres) |
| Tipos de cuantizacion | No aplica (el artefacto es `tokenizer.json`, no un checkpoint de pesos) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`), mas `tokenizer_config.json`, `REPORT.md`, `benchmark_results_superbpe_64k.json`, `superbpe.py` y `train_superbpe.py` |

Datos adicionales del vocabulario:

| Metrica | Valor |
|---|---|
| Vocabulario final | 63.488 entradas (63.269 fusiones + alfabeto de bytes) |
| Vocabulario etapa 1 | 51.200 |
| Fusiones etapa 2 | 12.288 (cross-word) |
| Normalizador | `null` |
| Byte fallback | `true` |
| Datos de entrenamiento | `train_mix_200M.txt`: 100M caracteres de Wikipedia turca (2023-11-01) + 100M caracteres de `allenai/c4` turco |
| Fecha de creacion en el Hub | 2026-12-29 |

## Arquitectura y entrenamiento

El pipeline sigue la receta SuperBPE en dos fases. La etapa 1 entrena un BPE a nivel de byte con `normalizer: null`, `byte_fallback=true` y pretokenizador Split + ByteLevel (identico al de HIP-turkish-128k), hasta un vocabulario de 51.200 tokens. La etapa 2 aprende 12.288 fusiones adicionales "cruzadas entre palabras" mediante BPE a nivel de caracter sobre el flujo de tokens resultante de la etapa 1, usando un esquema de simbolos placeholder para agrupar superwords de como maximo 8 tokens y 32 caracteres. El resultado es un vocabulario de 63.488 entradas, de las cuales 63.269 son fusiones sobre el alfabeto de bytes.

La propiedad de perdida nula esta verificada sobre 200 de 200 documentos aleatorios de validacion, ademas de casos limite (emoji, codigo, numeros, NFD, vacio, tabuladores y saltos de linea) y bytes latin-1 crudos. La penalizacion sobre entrada ya normalizada en NFD es de +51,0 % de tokens (HIP-turkish-128k-v1: +49,2 %; Bilge: +71,2 %): afecta solo a la eficiencia, no a la reconstruccion del texto. No hay datos de RLHF, DPO ni ajuste por instrucciones porque no hay un modelo de lenguaje subyacente.

## Capacidades

- Codificacion y decodificacion exacta (round-trip 100 % sin perdida) de texto turco en byte-level BPE con `byte_fallback`.
- Manejo correcto de caracteres turcos (ç, ğ, ı, İ, ö, ş, ü) sin normalizador intermedio.
- Aprendizaje de piezas multimodales de fragmentos de dos palabras (cross-word merges), lo que reduce la fertilidad frente a BPE de la primera etapa.
- Manejo robusto de entradas no textuales: emoji, codigo fuente, numeros, bytes arbitrarios latin-1 y secuencias de control.
- Compatible con `tokenizers` y con `transformers` mediante `PreTrainedTokenizerFast`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni modo de pensamiento: no es un modelo de lenguaje.
- Etiquetas think: no procede; ni la model card ni el repositorio las mencionan.

## Casos de uso

- Preprocesado de corpus turcos para entrenamiento de modelos de lenguaje: el tokenizador reduce la secuencia de tokens frente a vocabularios genericos (fertilidad 1,5494 frente a 2,3610 de o200k en la misma evaluacion), lo que abarata el coste de entrenamiento y amplia el contexto efectivo por secuencia.
- Reduccion del coste de inferencia en modelos turcos con vocabulario de 64.000 entradas: al emitir mas bytes por token (5,356 en media), se generan menos pasos de decodificacion para el mismo texto.
- Base vocabular para modelos pequenos o medianos (7B-13B) desplegados en GPU consumer, donde un vocabulario de 128.000 incrementa la matriz de embedding y de salida.
- Normalizacion y verificacion de pipelines de datos en turco: el round-trip exacto y la independencia de normalizador permiten validar corpus sin riesgo de mutacion de texto.
- Analisis de tokens y estudios de eficiencia multilingue: el paquete incluye `REPORT.md`, `benchmark_results_superbpe_64k.json` y los scripts de construccion, utiles para reproducir las metricas y comparar recipes.
- Integracion en infraestructura de tokenizacion propia (servidores de tokenizacion, gateways para LLM turcos) mediante `Tokenizer.from_file` sin dependencias de framework.
- Segmentacion para tareas de recuperacion o indexacion en turco: los fragmentos multi-palabra pueden mejorar la cobertura de n-gramas en indices invertidos.

## Benchmarks y rendimiento

Evaluacion sobre `allenai/c4`, split `tr` de validacion, primeras 4.000 lineas (112.180 palabras), la misma usada por HIP-turkish-128k. Valores de la model card:

| Tokenizador | Vocabulario | Fertilidad (menor mejor) | Bytes/token (mayor mejor) | Palabra famosa (tokens, menor mejor) |
|---|---:|---:|---:|---:|
| HIP-turkish-128k (v2) | 128.068 | 1,4443 | 5,746 | 6 |
| HIP-turkish-128k (v1) | 128.000 | 1,4445 | 5,745 | 8 |
| BERTurk 128k | 128.000 | 1,5058 | 5,511 | 8 |
| NC-128k | 128.000 | 1,5226 | 5,450 | 9 |
| **HIP-turkish-superbpe-64k** | **63.488** | **1,5494** | **5,356** | **8** |
| Bilge-9B 144k | 144.000 | 1,6347 | 5,077 | 10 |
| TURNA 32k | 32.000 | 1,7268 | 4,806 | 10 |
| o200k (GPT-4o) | 200.019 | 2,3610 | 3,515 | 18 |

Palabra de prueba: `Çekoslovakyalılaştıramadıklarımızdanmışsınız`. Ademas, la model card enlaza la variante de 128.000 entradas HIP-turkish-superbpe-128k con fertilidad 1,3775. No hay datos de benchmark de tareas downstream (MMLU, HumanEval, GSM8K, etc.) porque el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM para inferencia como tokenizador: practicamente nula; el `tokenizer.json` ocupa pocos MB y se ejecuta en CPU (Rust dentro de la libreria `tokenizers`), sin necesidad de GPU.
- GPU recomendadas: ninguna. Si se integra en un pipeline de entrenamiento, el coste lo determina el modelo de lenguaje que use este vocabulario, no el tokenizador.
- GPU consumer: cabe en cualquier equipo, incluidos CPU y sistemas con menos de 1 GB de RAM disponible para la libreria.
- Opciones de despliegue: `tokenizers` (nativo, Rust), `transformers` con `PreTrainedTokenizerFast`, y cualquier servidor de inferencia que acepte un `tokenizer.json` en lugar del vocabulario de un modelo concreto (por ejemplo, endpoints de tokenizacion de vLLM o TGI para un modelo turco propio).
- Latencia y throughput: no se publican medidas. A nivel orientativo, la codificacion de texto con `tokenizers` es de orden de microsegundos por documento corto, pero no es un dato verificado en el repositorio.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Fertilidad (c4-tr val) | Bytes/token | Palabra famosa | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| HIP-turkish-superbpe-64k (este) | 63.488 | 1,5494 | 5,356 | 8 | Apache-2.0 | Hub, 0 descargas al consultar |
| HIP-turkish-superbpe-128k | 128.000 (familia 128k) | 1,3775 | no disponible en esta fuente | no disponible | Apache-2.0 | Hub, enlazado desde la model card |
| HIP-turkish-128k (v2) | 128.068 | 1,4443 | 5,746 | 6 | no disponible | Hub |
| BERTurk 128k | 128.000 | 1,5058 | 5,511 | 8 | no disponible | Hub |
| NC-128k | 128.000 | 1,5226 | 5,450 | 9 | no disponible | Hub |
| TURNA 32k | 32.000 | 1,7268 | 4,806 | 10 | no disponible | Hub |
| o200k (GPT-4o) | 200.019 | 2,3610 | 3,515 | 18 | no disponible | Propietario |

Lectura: frente a BERTurk 128k, este tokenizador pierde 0,0436 puntos de fertilidad con la mitad de vocabulario; frente a o200k gana 0,8116 puntos de fertilidad con un tercio de vocabulario. La variante SuperBPE de 128k de la misma familia mejora la fertilidad a 1,3775 a cambio de duplicar el tamano del embedding.

## Limitaciones y advertencias

- Es un tokenizador, no un modelo: no genera texto ni responde instrucciones. Cualquier evaluacion de calidad linguistica requiere emparejarlo con un modelo entrenado sobre este vocabulario.
- Cubre exclusivamente turco; no hay garantia de eficiencia en otros idiomas ni de alineacion con vocabularios multilingues.
- La entrada normalizada en NFD cuesta un 51,0 % mas de tokens; conviene verificar la forma Unicode del corpus antes de usarlo.
- La penalizacion por NFD, sumada al uso de fusiones cruzadas entre palabras, puede complicar la interoperabilidad con herramientas que asumen tokens independientes de palabra (analizadores morfologicos, alineadores, puntuacion).
- Sin datos publicados de latencia, throughput ni comportamiento con entradas muy largas; las fusiones superword se aprendieron con chunks de como maximo 8 tokens / 32 caracteres.
- Estado de adopcion minimo (0 descargas, 0 likes, creado y actualizado el 2026-12-29): no hay validacion externa ni soporte comunitario.
- La licencia Apache-2.0 permite uso comercial y modificacion con atribucion y aviso de cambios; revisar el cumplimiento del aviso si se redistribuye el `tokenizer.json`.
- La model card no detalla la procedencia detallada ni las condiciones de uso del subcorpus de `allenai/c4` turco; conviene comprobar las condiciones de la fuente original antes de reentrenar con el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PiotrSty/HIP-turkish-superbpe-64k
- Variante de 128k en la misma familia: https://huggingface.co/PiotrSty/HIP-turkish-superbpe-128k
- Dataset de evaluacion: https://huggingface.co/datasets/allenai/c4 (configuracion `tr`, validacion)
- Libreria de tokenizadores: https://github.com/huggingface/tokenizers
- Libreria transformers: https://github.com/huggingface/transformers
- Paper de SuperBPE: no disponible en la informacion proporcionada
- Blog o demo del autor: no disponible en la informacion proporcionada
