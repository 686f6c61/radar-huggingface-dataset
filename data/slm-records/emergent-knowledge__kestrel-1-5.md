# SLM-Records/Emergent-Knowledge__kestrel-1.5

## Resumen

Kestrel 1.5 es un modelo de lenguaje base en ingl\u00e9s de 98,1 millones de par\u00e1metros, entrenado desde cero por Emergent Knowledge. Introduce una arquitectura h\u00edbrida recurrente-atenci\u00f3n con bucles: f\u00edsicamente tiene 24 capas, pero los bloques centrales (capas 6 a 17) se ejecutan dos veces, lo que proporciona 36 capas efectivas de c\u00f3mputo sin sobrepasar el recuento de par\u00e1metros de su predecesor, Kestrel 1.1. Cada grupo de tres capas f\u00edsicas combina dos capas recurrentes KDA+ con una capa de atenci\u00f3n con consultas agrupadas, y el modelo incorpora tablas exactas de bigramas y trigramas como memoria composicional.

El modelo est\u00e1 orientado a completar texto y a investigaci\u00f3n sobre arquitecturas peque\u00f1as, con una ventana de contexto de 4.096 tokens y un tokenizador ByteLevel BPE de 8.192 tokens. Seg\u00fan la model card, alcanza 30,46 en los tres componentes p\u00fablicos del Open SLM Intelligence Index (una subida de 2,01 puntos respecto a Kestrel 1.1) y mejora 17,2 puntos en ArithMark-3, lo que lo hace relevante como referencia de c\u00f3mo el c\u00f3mputo efectivo y las recurrencias estructuradas pueden compensar un presupuesto de par\u00e1metros muy reducido. Se distribuye bajo licencia Apache 2.0.

## Especificaciones t\u00e9cnicas

| Par\u00e1metro | Valor |
|---|---|
| Arquitectura | H\u00edbrida recurrente-atenci\u00f3n con bucles (24 capas f\u00edsicas, 36 efectivas); capas recurrentes KDA+ y capas de atenci\u00f3n con consultas agrupadas; residuos de atenci\u00f3n por bloques de 3 capas |
| Par\u00e1metros totales | 98.099.890 (metadatos del Hub: 98.214.578) con embeddings compartidos |
| Par\u00e1metros activos | No disponible (no es un MoE; no se publica este desglose) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizaci\u00f3n | No disponible (la model card solo reporta ejecuci\u00f3n en FP32) |
| Idiomas soportados | Ingl\u00e9s (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; requiere `trust_remote_code` (biblioteca `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es una h\u00edbrida recurrente-atenci\u00f3n de 24 capas f\u00edsicas en la que las capas 6 a 17 se ejecutan dos veces, lo que da 36 capas efectivas con normas de revisita y consultas de enrutamiento de profundidad espec\u00edficas en la segunda pasada. La anchura oculta es de 512; las capas recurrentes son KDA+ con 4 cabezas de anchura 128 (16 capas f\u00edsicas, 24 ejecutadas) y las capas de atenci\u00f3n usan 8 cabezas de consulta y 2 de clave/valor de anchura 64 (8 capas f\u00edsicas, 12 ejecutadas). Las capas feed-forward emplean SwiGLU con anchura intermedia de 1.536, los residuos usan Block Attention Residuals en grupos de tres capas y los embeddings de entrada y salida est\u00e1n compartidos. Adem\u00e1s, el modelo mantiene tablas exactas de bigramas (98.304 entradas) y trigramas (16.384 entradas) de anchura 32, con respaldo composicional ante fallos de coincidencia.

Emergent Knowledge no publica las fuentes, mezclas ni detalles de la receta de entrenamiento, por lo que no hay datos verificables sobre el n\u00famero de tokens, la composici\u00f3n del dataset ni si se aplic\u00f3 RLHF o DPO; la model card lo describe expl\u00edcitamente como un modelo base preentrenado sin ajuste de instrucciones. El trabajo se apoya en investigaci\u00f3n abierta citada por el autor: Gated DeltaNet-2, Attention Residuals, Token-Superposition Training y MuonEq. El c\u00f3mputo se obtuvo mediante una beca de Lium con instancias de 8x RTX 5090.

## Capacidades

- Generaci\u00f3n de texto y completado de texto en ingl\u00e9s, el \u00fanico idioma declarado.
- Razonamiento b\u00e1sico y sentido com\u00fan a escala de 98M de par\u00e1metros (puntuaciones en ARC-Easy, ARC-Challenge, HellaSwag y PIQA).
- Aritm\u00e9tica de varios d\u00edgitos, evaluada con ArithMark-3 (62,50 %) y ArithMark-4 (44,66 %).
- Memoria de secuencias cortas mediante tablas exactas de bigramas y trigramas con respaldo composicional.
- C\u00f3digo, tool calling, function calling, agentes y razonamiento multi-paso: no disponible; no se documentan estas capacidades ni existe ajuste de instrucciones.
- Modo de pensamiento (etiquetas think), visi\u00f3n o audio: no disponible.
- Capacidades multiling\u00fces: no disponible; solo se declara ingl\u00e9s.

## Casos de uso

- Evaluaci\u00f3n comparativa de arquitecturas h\u00edbridas recurrentes: el modelo permite reproducir en CPU o en una sola GPU la comparaci\u00f3n entre capas recurrentes KDA+ y capas de atenci\u00f3n con consultas agrupadas, ejecutando las mismas capas dos veces para medir el efecto del c\u00f3mputo efectivo frente al recuento de par\u00e1metros.
- Investigaci\u00f3n sobre bucles de profundidad: las capas 6 a 17 se ejecutan dos veces con normas de revisita y consultas de enrutamiento de profundidad, lo que lo convierte en una base para experimentos sobre \u201crazonamiento\u201d impl\u00edcito en modelos por debajo de 100M de par\u00e1metros.
- Completado de texto en entornos con recursos muy limitados: con 393 MB de pesos en FP32 y ejecuci\u00f3n en PyTorch puro (CPU, CUDA o Apple Silicon) sirve para prototipos de autocompletado y generaci\u00f3n de continuaciones con 4.096 tokens de contexto.
- Estudio de memorizaci\u00f3n n-grama: las tablas exactas de bigramas (98.304 entradas) y trigramas (16.384 entradas) con respaldo composicional permiten analizar cu\u00e1nta se\u00f1al local pueden capturar expl\u00edcitamente los modelos peque\u00f1os frente a los par\u00e1metros del transformer.
- Base para ajuste fino (pre-training de partida): al ser un modelo base bajo Apache 2.0, se puede adaptar a dominios concretos en ingl\u00e9s y usarlo como referencia en experimentos de destilaci\u00f3n o de curriculum de datos.
- Evaluaci\u00f3n acad\u00e9mica reproducible: la model card reporta resultados detallados de ARC-Easy (61,91 %), ARC-Challenge (32,25 %), HellaSwag (44,35 %), PIQA (68,06 %), ArithMark-3 (62,50 %) y ArithMark-4 (44,66 %) en FP32 con conjuntos completos, lo que facilita la replicaci\u00f3n de experimentos de evaluaci\u00f3n zero-shot.
- An\u00e1lisis de tokenizaci\u00f3n compacta: el tokenizador ByteLevel BPE de 8.192 tokens es un caso de estudio \u00fatil para medir el impacto de vocabularios peque\u00f1os en longitud de secuencia y uso de contexto.

## Benchmarks y rendimiento

| Benchmark | Kestrel | Kestrel 1.1 | Kestrel 1.5 |
|---|---:|---:|---:|
| ARC-Easy | 56,86 % | 57,79 % | 61,91 % |
| ARC-Challenge | 28,67 % | 28,75 % | 32,25 % |
| HellaSwag | 41,93 % | 43,40 % | 44,35 % |
| PIQA | 66,54 % | 68,23 % | 68,06 % |
| ArithMark-3 | 42,00 % | 45,30 % | 62,50 % |
| ArithMark-4 | 36,08 % | 37,54 % | 44,66 % |
| Intelligence Index (3-bench) | 26,45 | 28,45 | 30,46 |
| Intelligence Index (leaderboard) | 24,11 | 26,10 | 29,61 |

Los resultados se obtuvieron en zero-shot, en FP32, con los mismos conjuntos y reglas de puntuaci\u00f3n que las versiones anteriores: ARC-Easy, ARC-Challenge, HellaSwag y PIQA se puntuaron por verosimilitud de continuaci\u00f3n normalizada por longitud de car\u00e1cter, y ArithMark-3 con las indicaciones oficiales normalizadas por n\u00famero de tokens de continuaci\u00f3n. El \u00edndice promedia tres puntuaciones ajustadas por azar (HellaSwag, PIQA y ARC), combinando ARC-Easy y ARC-Challenge con el mismo peso; ArithMark-3 se reporta aparte. El equipo del leaderboard reserva ArithMark-4, por lo que la puntuaci\u00f3n oficial que lo incluya puede diferir. No se aportan comparaciones con modelos externos en la informaci\u00f3n disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 393 MB en FP32 para los pesos, seg\u00fan la model card; el estado de la cach\u00e1 de contexto y las tablas de bigramas y trigramas a\u00f1aden una cantidad peque\u00f1a adicional no cuantificada en la informaci\u00f3n disponible.
- GPU recomendadas: no se especifican requisitos m\u00ednimos; el modelo se ejecuta en PyTorch est\u00e1ndar sobre CPU, CUDA o Apple Silicon sin extensiones personalizadas. El entrenamiento y la evaluaci\u00f3n se realizaron en instancias de 8x RTX 5090.
- Cabe en GPU de consumo: s\u00ed; con menos de 0,4 GB de pesos en FP32 es viable en cualquier GPU de consumo actual y en Apple Silicon.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ni se publican cuantizaciones GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Par\u00e1metros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Kestrel 1.5 | 98,1 M | 4.096 | Intelligence Index 30,46; ArithMark-3 62,50 % | Apache 2.0 | Hugging Face, `transformers` con c\u00f3digo remoto |
| Kestrel 1.1 | 98,1 M (seg\u00fan la model card, ligeramente superior) | No disponible | Intelligence Index 28,45; ArithMark-3 45,30 % | Apache 2.0 | Hugging Face |
| Kestrel | No disponible | No disponible | Intelligence Index 26,45; ArithMark-3 42,00 % | Apache 2.0 | Hugging Face |
| Otros modelos de ~100M | No disponible | No disponible | No disponible | No disponible | No disponible |

La informaci\u00f3n proporcionada solo permite comparar con las versiones anteriores de la propia familia Kestrel; no se incluyen datos de modelos externos de tama\u00f1o equivalente.

## Limitaciones y advertencias

- Es un modelo base preentrenado, sin ajuste de instrucciones: no debe usarse como asistente conversacional sin ajuste posterior, y la model card advierte de que el texto generado puede contener errores factuales.
- Riesgo de alucinaci\u00f3n relevante a 98M de par\u00e1metros y con puntuaciones de conocimiento de sentido com\u00fan moderadas (ARC-Challenge 32,25 %, HellaSwag 44,35 %).
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo ingl\u00e9s declarado; no hay soporte multiling\u00fce verificado.
- Tokenizador de solo 8.192 tokens: penaliza el manejo de vocabulario t\u00e9cnico y c\u00f3digo y aumenta la longitud de las secuencias.
- Licencia Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribuci\u00f3n y aviso de cambios; no se a\u00f1aden restricciones adicionales en la model card.
- Requiere `trust_remote_code=True` por contener c\u00f3digo personalizado; la propia model card recomienda revisar el c\u00f3digo del modelo antes de habilitarlo.
- Los detalles de entrenamiento (datos, mezclas y receta) no son p\u00fablicos, lo que dificulta auditar sesgos y composici\u00f3n del corpus.
- Las puntuaciones del \u00edndice son agregaciones con ponderaci\u00f3n espec\u00edfica definida por el autor y el leaderboard; la inclusi\u00f3n de ArithMark-4, retenido por el equipo del leaderboard, puede alterar la puntuaci\u00f3n oficial.
- No se publican cuantizaciones oficiales ni integraciones con motores de inferencia optimizados, por lo que el despliegue en producci\u00f3n requiere trabajo propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/Emergent-Knowledge__kestrel-1.5
- Versi\u00f3n anterior citada en la model card: https://huggingface.co/Emergent-Knowledge/kestrel-1.1
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Gated DeltaNet-2: https://arxiv.org/abs/2605.22791
- Attention Residuals: https://arxiv.org/abs/2603.15031
- Token-Superposition Training: https://arxiv.org/abs/2605.06546
- MuonEq: https://arxiv.org/abs/2603.28254
- Lium (proveedor de c\u00f3mputo): https://lium.io
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
