# PiotrSty/HIP-korean-unigram-32k

## Resumen

HIP-korean-unigram-32k es un tokenizador de tipo Unigram (estilo SentencePiece) para coreano, con un vocabulario de 32 000 entradas, desarrollado por PiotrSty (firmado como Piotr Styla en la cita). No es un modelo de lenguaje generativo, sino el componente de tokenizacion que se situa delante de un LM: convierte texto en hangul en secuencias de identificadores y viceversa. Resuelve un problema acotado pero critico en el preentrenamiento y el ajuste fino en coreano: la eficiencia y el equilibrio de la distribucion de tokens.

La eleccion de Unigram frente a BPE responde a un compromiso explicito del autor. El BPE a nivel de byte logra mejor compresion (menos tokens por silaba hangul) pero genera una cola larga de tokens raros correspondientes a combinaciones de silabas poco frecuentes, lo que penaliza el entrenamiento posterior del LM. Unigram produce una distribucion mas equilibrada, la misma decision que adoptan klue y kanana. La variante emplea normalizacion NFKC (que preserva las silabas hangul intactas), pre-tokenizacion Metaspace con el marcador de frontera de palabra y un token `<unk>` para entradas fuera de vocabulario.

Es relevante ahora porque los tokenizadores coreanos abiertos con vocabulario de 32 000 y receta Unigram son escasos frente a la oferta BPE, y porque el autor publica mediciones reproducibles de tokens por silaba frente a alternativas conocidas (klue/roberta-large, kanana-2-30b y sus propias variantes BPE de 32k y 128k). La ficha se publica el 31 de diciembre de 2026, con cero descargas y cero "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Unigram (modelo de lenguaje unario, estilo SentencePiece) |
| Parametros totales | No aplica (no es un modelo neuronal; el vocabulario tiene 32 000 entradas) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el tokenizador no define ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (se carga con la libreria `tokenizers` de Hugging Face mediante `Tokenizer.from_pretrained`) |

## Arquitectura y entrenamiento

El componente es un modelo Unigram de SentencePiece: un vocabulario de 32 000 piezas con probabilidades unarias aprendidas mediante un algoritmo de poda sobre un vocabulario candidato inicial. La segmentacion de una secuencia se obtiene maximizando la probabilidad del producto de sus piezas (equivalente a minimizar la suma de log-probabilidades, resuelto con Viterbi). La normalizacion aplicada es NFKC, que deja intactas las silabas hangul precompuestas, y la pre-tokenizacion es Metaspace, que inserta el simbolo `▁` para marcar fronteras de palabra. Las entradas no cubiertas se mapean al token `<unk>`.

El autor indica que el tokenizador se entreno sobre texto coreano con licencia abierta, pero no detalla el corpus, el numero de tokens de entrenamiento, la composicion del dataset ni el metodo de seleccion final de piezas; esos datos figuran como no disponibles. Tampoco se describen fases de RLHF o DPO, que no aplican a un tokenizador. La innovacion tecnica relevante es la propia eleccion de la receta Unigram con NFKC y Metaspace, justificada por el equilibrio de la distribucion de tokens frente al BPE a nivel de byte.

## Capacidades

- Tokenizacion y detokenizacion de texto en hangul mediante la libreria `tokenizers` de Hugging Face.
- Vocabulario de 32 000 piezas con token `<unk>` para entradas fuera de vocabulario.
- Normalizacion NFKC que preserva las silabas hangul precompuestas.
- Pre-tokenizacion Metaspace con marcador `▁` de frontera de palabra.
- Segmentacion optima por programacion dinamica (Viterbi) sobre probabilidades unarias.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- Capacidad multilingue: limitada al coreano; no se declara soporte para otros idiomas.

## Casos de uso

- Preparacion de corpus de preentrenamiento en coreano: el tokenizador convierte el texto en secuencias de identificadores y permite calcular la longitud en tokens de un corpus antes de entrenar; la metrica de tokens por silaba hangul (0,994 en ko-wiki y 1,027 en c4-ko) sirve para presupuestar el coste de entrenamiento y la longitud efectiva de las secuencias.
- Alineacion con recetas tipo klue o kanana: permite reproducir un pipeline de entrenamiento que asume normalizacion NFKC y pre-tokenizacion Metaspace, sin depender de tokenizadores derivados de modelos cerrados.
- Analisis de distribucion de tokens: al tener una cola de frecuencias mas equilibrada que BPE a nivel de byte, resulta adecuado para estudiar como afecta la eleccion de tokenizador a la transferencia de aprendizaje en un LM coreano de tamano pequeno o medio.
- Evaluacion comparativa de tokenizadores: los datos publicados de tokens por silaba permiten usar este tokenizador como referencia controlada de la familia HIP al comparar variantes BPE de 32k y 128k sobre un mismo corpus de validacion.
- Construccion de datasets e indices para busqueda: la segmentacion Unigram con Metaspace y normalizacion NFKC proporciona una base estable para indexar texto coreano y para paralelizar preprocesamiento en distintos idiomas dentro de un mismo framework de tokenizacion.
- Sistemas con restricciones de licencia permisiva: al distribuirse bajo Apache 2.0, puede integrarse en productos propietarios o en pipelines internos de empresa, a diferencia de tokenizadores derivados de modelos con licencias mas restrictivas.
- Verificacion de ida y vuelta en pipelines de datos: el token `<unk>` permite detectar de forma explicita caracteres o secuencias fuera del vocabulario durante el saneamiento de corpus.

## Benchmarks y rendimiento

El autor publica una medicion de tokens por silaba hangul (cuanto mas bajo, mejor) sobre texto coreano de validacion, con un metodo identico para todos los tokenizadores:

| Tokenizador | Vocabulario | ko-wiki | c4-ko |
|---|---:|---:|---:|
| HIP-korean-128k (BPE) | 128 000 | 0,601 | 0,700 |
| HIP-korean-32k (BPE) | 32 000 | 0,744 | 0,881 |
| klue/roberta-large | 32 000 | 0,886 | 1,106 |
| HIP-korean-unigram-32k | 32 000 | 0,994 | 1,027 |
| kanana-2-30b | 131 072 | 0,950 | 0,991 |

Lectura de los resultados: frente a klue/roberta-large, con el mismo vocabulario de 32 000, este tokenizador usa menos tokens por silaba en ambos conjuntos (0,994 frente a 0,886 en ko-wiki y 1,027 frente a 1,106 en c4-ko), es decir, cifras mas altas, lo que significa mayor compresion. Frente a kanana-2-30b, que usa un vocabulario cuatro veces mayor, queda ligeramente por detras en c4-ko (1,027 frente a 0,991) y por delante de el en ko-wiki (0,994 frente a 0,950). Las variantes BPE de la misma familia HIP comprimen mejor (0,744 y 0,601 en ko-wiki), tal como el propio autor reconoce. No se han publicado resultados de benchmarks de tareas de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible, que no son aplicables a un tokenizador.

## Requisitos de hardware

- VRAM: no aplica. El tokenizador solo necesita almacenar el vocabulario de 32 000 piezas; el consumo de memoria es de unos pocos megabytes en CPU.
- GPU recomendadas: no aplica. La tokenizacion se ejecuta en CPU y puede paralelizarse por hilos con el estado interno de `tokenizers`.
- Cabe en cualquier maquina, incluidos equipos sin GPU, Raspberry Pi y contenedores de baja memoria.
- Opciones de despliegue: libreria `tokenizers` de Hugging Face (`Tokenizer.from_pretrained("PiotrSty/HIP-korean-unigram-32k")`); puede exportarse a formato SentencePiece si el autor lo proporciona, aunque el formato exacto de los pesos figura como no disponible.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocabulario | ko-wiki (tokens/silaba) | c4-ko (tokens/silaba) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| HIP-korean-unigram-32k | Unigram | 32 000 | 0,994 | 1,027 | Apache 2.0 | Hugging Face |
| HIP-korean-32k (BPE) | BPE | 32 000 | 0,744 | 0,881 | No disponible | Hugging Face (familia HIP) |
| klue/roberta-large | BPE | 32 000 | 0,886 | 1,106 | No disponible | Hugging Face |
| kanana-2-30b | No disponible | 131 072 | 0,950 | 0,991 | No disponible | Hugging Face |

Nota: la comparativa se limita a los datos de la model card. Las cifras de la ultima columna de compresion indican mayor compresion cuanto mas bajas son.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; cualquier evaluacion de calidad debe hacerse en el LM que lo utilice.
- Solo cubre coreano. El comportamiento con texto mixto (latin, digitos, emoji) no se documenta; el token `<unk>` absorbera las secuencias fuera de vocabulario.
- Su ventaja principal es el equilibrio de la distribucion de tokens, no la compresion: queda por detras de los BPE de la propia familia HIP (0,744/0,881 frente a 0,994/1,027). Si la metrica dominante es el coste por token, conviene evaluar las variantes BPE.
- La receta de entrenamiento no esta documentada en detalle: se desconoce el corpus, su duracion, su composicion y el metodo de poda, por lo que la reproducibilidad es limitada.
- El repositorio lleva creado el 31 de diciembre de 2026 y no registra descargas ni "likes"; no hay evidencia comunitaria de uso en produccion ni de evaluacion independiente.
- El formato exacto de los artefactos de pesos figura como no disponible, de modo que la integracion con frameworks que esperan un `tokenizer.model` de SentencePiece puede requerir conversiones.
- La licencia Apache 2.0 es permisiva, pero no se ofrecen garantias sobre sesgos ni sobre la calidad de la cobertura de vocabulario en dominios especificos (legal, medico, tecnico).
- No se han publicado requisitos de version de la libreria `tokenizers` ni pruebas de ida y vuelta publicadas; la salida de `decode` debe validarse sobre el corpus propio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PiotrSty/HIP-korean-unigram-32k
- Fabryka AI, proyecto Slayer y benchmarks abiertos de tokenizadores: https://fabryka.ai/
- Referencia de la receta Unigram de SentencePiece: no disponible en la informacion proporcionada
- Modelos comparados en los resultados (klue/roberta-large, kanana-2-30b): no se proporcionan enlaces en la informacion disponible
