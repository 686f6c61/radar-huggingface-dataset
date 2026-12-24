# nsaroiu/mtg-deck-completion

## Resumen

MTG Commander Deck Completion es un sistema de recomendacion de cartas para el formato Commander (EDH) de Magic: The Gathering, desarrollado por el usuario nsaroiu. Dado un comandante y, opcionalmente, una lista parcial, sugiere que otras cartas deberian formar parte del mazo. El modelo se entreno sobre 189.108 listas publicas reales de Commander extraidas de Moxfield, disponible como dataset `nsaroiu/moxfield-dump`.

No es un modelo de lenguaje generativo, sino un sistema de recomendacion basado en embeddings aprendidos por carta combinados con caracteristicas estructuradas y embeddings semanticos de texto oracle. El repositorio aloja tres checkpoints de PyTorch, un tokenizador de vocabulario de cartas y ficheros auxiliares, con un tamano total de 0,3 GB.

Su relevancia radica en que aborda la completitud de mazos con un enfoque de conjunto permutacion-invariante en dos fases (sinergia y relleno de staples) mas una pasada opcional de poda, lo que permite combinar recomendaciones especificas de combo con cartas casi universales del formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoders de conjuntos sobre embeddings de carta: Set Transformer de 6 capas y 256 dimensiones (sinergia) y encoder DeepSets con mean-pool (staples) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre conjuntos de cartas, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision nativa) |
| Idiomas soportados | no disponible (dominio especifico de nombres y textos de cartas de Magic: The Gathering) |
| Licencia | MIT |
| Formato de pesos | checkpoints `.pt` de PyTorch, `tokenizer.json`, `tokenizer_text_embeddings.npy`, `card_tiers.json` |

## Arquitectura y entrenamiento

Cada carta dispone de un embedding hibrido: un vector aprendido por carta sumado a un MLP pequeno sobre caracteristicas estructuradas (identidad de color, coste de mana, tipo, palabras clave) y a un embedding semantico de su texto oracle. Asi, las cartas poco frecuentes parten de una representacion significativa en lugar de una casi aleatoria.

El mazo se trata como un conjunto desordenado: un encoder permutacion-invariante (mean-pool o self-attention) agrega las cartas conocidas y el comandante en un unico vector, que se puntua contra el vocabulario completo de cartas mediante un producto escalar con pesos compartidos (al estilo word2vec). La inferencia en produccion usa un ensamblado de dos checkpoints especializados: una fase de sinergia con un Set Transformer conjunto de 6 capas y 256 de ancho que genera de forma iterativa recondicionandose sobre sus propias elecciones, y una fase de relleno de staples con encoder DeepSets que anade cartas casi universales (Sol Ring, Command Tower, etc.) hasta un recuento objetivo realista. Una pasada opcional de poda, mediante un modelo discriminador separado (`prune_checkpoint_inject_lowdensity.pt`), re-puntua el mazo ensamblado y elimina la carta con peor ajuste.

El entrenamiento se realizo sobre 189.108 listas publicas de Commander de Moxfield; solo se publica el codigo de tokenizador, modelo y pipeline de entrenamiento/evaluacion en el repositorio de GitHub, no el pipeline de recoleccion de datos ni la interfaz web.

## Capacidades

- Recomendacion de cartas para completar un mazo de Commander a partir de un comandante y una lista parcial opcional.
- Soporte de comandantes en pareja (partner commanders) mediante el parametro repetible `--commander`.
- Generacion iterativa por lotes en la fase de sinergia, con parametros de `chunk-size` y `temperature`.
- Clasificacion de cartas por niveles de popularidad (staple / mid-tier / long-tail) mediante `card_tiers.json`.
- Reconocimiento de staples casi universales del formato.
- Poda opcional del mazo ensamblado mediante un modelo discriminador.
- Generalizacion a comandantes no vistos en entrenamiento gracias a los embeddings hibridos de contenido (Recall@50 de 0,29 a 0,44 en el split de comandantes no vistos).
- No dispone de capacidades de generacion de texto libre, vision, audio, tool calling ni agentes.

## Casos de uso

- Construccion asistida de mazos de Commander: a partir de un comandante, el modelo propone una lista inicial de 20 o mas cartas combinando piezas de sinergia y staples, que el usuario puede refinar.
- Completar listas parciales: en un mazo con solo 50-70 cartas definidas, la fase de sinergia sugiere las piezas que mejor encajan con la identidad de color y el texto oracle del comandante.
- Descubrimiento de sinergias especificas: la generacion iterativa recondicionandose sobre sus propias elecciones permite aflorar piezas de combo o sinergia concretas en lugar de un conjunto generico de cartas populares.
- Relleno de staples: la fase DeepSets anade cartas casi universales como Sol Ring o Command Tower hasta alcanzar el recuento objetivo, evitando que el mazo quede infradotado en cartas basicas del formato.
- Poda de mazos sobredimensionados: el discriminador opcional re-puntua una lista completa y elimina la carta de peor ajuste, una operacion que los modelos solo generativos no pueden realizar.
- Analisis de comandantes nuevos: gracias a los embeddings de contenido, el sistema puede sugerir cartas para comandantes lanzados despues del entrenamiento, con un Recall@50 de 0,29-0,44 sobre comandantes no vistos.
- Recomendacion por niveles de popularidad: con `card_tiers.json` se puede filtrar o priorizar entre staples, cartas de nicho y cola larga, util para construir mazos economicos o tematicos.

## Benchmarks y rendimiento

Evaluacion sobre mazos reales de hold-out, con el checkpoint de reconocimiento de staples en el split de validacion, segmentada por proporcion de mazo desconocida (mask ratio):

| Mask ratio | Recall@50 | Precision@50 | MRR |
|---|---|---|---|
| 0,1 (mazo casi completo) | 0,57 | 0,10 | 0,121 |
| 0,5 | 0,48 | 0,40 | 0,066 |
| 0,9 (mazo casi vacio) | 0,36 | 0,54 | 0,045 |

En el split de comandantes no vistos en entrenamiento, el Recall@50 se situa entre 0,29 y 0,44 en el mismo rango de mask ratio, lo que confirma que los embeddings hibridos de contenido aportan senal real para comandantes desconocidos. No se publican resultados de benchmarks para los checkpoints de sinergia y poda en la informacion disponible, aunque el autor indica que el desglose completo esta en la salida de evaluacion del repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 0,3 GB y el modelo consta de encoders de 6 capas y 256 dimensiones, por lo que es previsible que quepa en GPUs de gama baja o incluso en CPU, aunque no se publican cifras concretas.
- GPU recomendadas: no disponible; el codigo dispone de la funcion `pick_device()` para seleccion automatica de dispositivo.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repositorio, aunque no se especifica.
- Opciones de despliegue: solo mediante el codigo de `tokenizer/` y `training/` del repositorio de GitHub; no hay integracion con vLLM, llama.cpp, Ollama ni TGI, ni paquete pip independiente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en el mismo dominio (recomendacion de mazos de Commander) en la documentacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mtg-deck-completion | no disponible | no disponible | Recall@50 0,36-0,57 (validacion) | MIT | Checkpoints en HF + codigo en GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El ranking en el nivel de staples es impreciso en contextos casi vacios: el modelo reconoce con confianza que una carta es staple, pero no distingue bien su posicion relativa.
- Riesgo de sesgo hacia los mazos y arquetipos dominantes en Moxfield, que constituye la unica fuente de entrenamiento.
- Limitacion a un formato concreto (Commander/EDH) y a un juego concreto; no es un modelo general.
- El sistema requiere clonar el repositorio de GitHub y descargar los checkpoints manualmente; no existe paquete pip ni API de servicio.
- La licencia MIT permite uso comercial, pero el modelo no incluye garantias; conviene validar las recomendaciones antes de usarlas en productos orientados a usuarios.
- La poda es una pasada opcional y dependiente de un checkpoint discriminador adicional; sin ella, la calidad del ensamblado final puede variar.
- Los comandantes no vistos en entrenamiento muestran un rendimiento notablemente inferior (Recall@50 0,29-0,44) frente a los vistos.

## Enlaces

- Hugging Face: https://huggingface.co/nsaroiu/mtg-deck-completion
- Dataset: https://huggingface.co/datasets/nsaroiu/moxfield-dump
- Repositorio de codigo: https://github.com/nsaroiu/mtg-deck-completion
- Moxfield (fuente de datos): https://moxfield.com
