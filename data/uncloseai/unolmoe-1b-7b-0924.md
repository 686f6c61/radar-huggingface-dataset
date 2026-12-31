# uncloseai/unOLMoE-1B-7B-0924

## Resumen

unOLMoE-1B-7B-0924 es una variante de pesos "drop-in" del modelo allenai/OLMoE-1B-7B-0924, publicada por el usuario uncloseai en Hugging Face. No es un modelo nuevo entrenado desde cero, sino un conjunto de pesos modificados para soportar ejecucion con profundidad recurrente (depth-recurrent / looped transformer) sobre la misma arquitectura del modelo base, sin anadir parametros adicionales. El modelo base es un transformer disperso de tipo MoE con 16 capas, 64 expertos y top-8 activos, con aproximadamente 1.300 millones de parametros activos y 6.900 millones totales.

La innovacion principal consiste en aplicar un esquema de bucle por bandas (loop schedule) sobre capas concretas (L02-03, L06-07 y L10-11), de modo que con K=1 el comportamiento coincide exactamente con el modelo original (diferencia maxima de 0.000000e+00) y con K>=2 se reutilizan bloques de capas varias veces mediante un runtime especifico (unloop_runtime.py) y una cache de slots virtuales (VirtualSlotCache). Esto permite aumentar el computo en tiempo de inferencia (test-time compute) sin incrementar el numero de parametros.

Es relevante ahora porque explora una via barata de mejorar el rendimiento de un MoE abierto via test-time compute, con ganancias modestas pero medibles en benchmarks de sentido comun y perplejidad, manteniendo la licencia Apache 2.0 y la compatibilidad directa con el ecosistema transformers. El repositorio ocupa 41.5 GB y tiene un uso muy bajo (68 descargas, 1 like), lo que indica que es un experimento de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (16 capas, 64 expertos, top-8 activos) con soporte depth-recurrent / looped transformer |
| Parametros totales | 6.919.161.856 (~6,9 mil millones) |
| Parametros activos | no disponible (el modelo base OLMoE-1B-7B-0924 declara ~1,3 mil millones activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo allenai/OLMoE-1B-7B-0924: un transformer de 16 capas con mezcla de expertos (MoE) de 64 expertos y enrutamiento top-8, lo que da un total de ~6,9 mil millones de parametros con una fraccion activa por token mucho menor. Sobre esa base, unOLMoE introduce un mecanismo de profundidad recurrente: ciertas bandas de capas (L02-03, L06-07 y L10-11) se ejecutan en bucle K veces, reutilizando los mismos pesos. Con K=1 el modelo reproduce exactamente la salida del base (diferencia maxima 0.000000e+00); con K>=2 se requiere el script unloop_runtime.py y la VirtualSlotCache para gestionar las claves y valores de las capas repetidas.

No se dispone de informacion sobre el proceso de entrenamiento o ajuste de estos pesos: la model card no describe datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF, DPO o SFT. Tampoco se detalla como se obtuvieron los pesos recurrentes (si mediante fine-tuning, destilacion o reutilizacion directa de los pesos del base). La innovacion tecnica destacable es precisamente el esquema de bucle por bandas con coste cero en parametros adicionales y la posibilidad de escalar el computo en inferencia mediante K, con un trade-off observado entre K y la calidad (K=2 mejora, K=3-4 mejoran algo mas en raw pero degradan la perplejidad en Wikipedia, y K>=6 empeora claramente el BPB).

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del modelo base OLMoE-1B-7B-0924.
- Razonamiento y respuesta a preguntas de sentido comun (evaluado en ARC-Easy, ARC-Challenge, PIQA y HellaSwag).
- Test-time compute escalable mediante el parametro K del loop schedule (K=1 reproduce el base; K=2, 3, 4, 6, 8 exploran distintos niveles de computo).
- Compatibilidad directa con transformers (AutoModelForCausalLM, AutoTokenizer) y carga en bfloat16.
- Ejecucion con runtime externo (unloop_runtime.py) para K>=2, con VirtualSlotCache para las capas repetidas.
- Capacidades de codigo, matematicas, tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada (el modelo base es un LLM de texto en ingles; no se documentan capacidades adicionales en esta variante).
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas del repositorio.

## Casos de uso

- Investigacion sobre test-time compute en MoE: el modelo permite comparar directamente K=1, 2, 3, 4, 6 y 8 sobre el mismo checkpoint para estudiar el trade-off entre computo adicional y calidad, con la ventaja de que K=1 es identico al base.
- Evaluacion de tecnicas de profundidad recurrente: util para reproducir y extender experimentos de looped transformers sobre un MoE abierto, ya que el runtime y el schedule estan documentados y el codigo de ejemplo esta en la model card.
- Benchmarking de sentido comun en ingles: puede usarse en pipelines de evaluacion de ARC-Easy, ARC-Challenge, PIQA y HellaSwag con el formato de prompt documentado (Question:/Answer:, activity_label:), lo que facilita comparaciones controladas.
- Medicion de perplejidad y BPB en texto limpio: el modelo reporta BPB en Wikipedia limpia para cada K, por lo que sirve como banco de pruebas para estudiar como el bucle afecta a la modelizacion de lenguaje.
- Prototipado de inferencia con cache virtual: el uso de VirtualSlotCache y unloop_runtime.py es un caso practico para desarrolladores interesados en implementar caches de slots para capas repetidas en transformers.
- Experimentos academicos de eficiencia: al no anadir parametros, es adecuado para estudiar si el computo extra en inferencia sustituye parcialmente a mas parametros o mas datos, con un coste de memoria de pesos identico al base.
- Base para fine-tuning exploratorio: al ser compatible con transformers y Apache 2.0, puede servir como punto de partida para ajustes que aprovechen el esquema de bucle, aunque no hay evidencia publicada de que el fine-tuning funcione bien con K>=2.

## Benchmarks y rendimiento

Los datos provienen de la model card y corresponden a una evaluacion con n=1.000 preguntas (250 de ARC-Easy test, 250 de ARC-Challenge test, 250 de PIQA validation con prefijo Question:/Answer: y 250 de HellaSwag validation con prefijo activity_label:), indices 600..849, BOS nativo, mas 4 extractos de prosa limpia de Wikipedia para el BPB.

| Configuracion | Raw (/1000) | Normalizado por longitud (/1000) | Clean Wiki BPB |
|---|---:|---:|---:|
| Base sin cambios (allenai/OLMoE-1B-7B-0924, K=1) | 624 | 664 | 0.2806 |
| unOLMoE-1B-7B-0924 (K=1) | 622 | 664 | 0.2801 |
| unOLMoE-1B-7B-0924 (K=2) | 630 | 676 | 0.2788 |
| unOLMoE-1B-7B-0924 (K=3) | 639 | 681 | 0.2956 |
| unOLMoE-1B-7B-0924 (K=4) | 639 | 678 | 0.3110 |
| unOLMoE-1B-7B-0924 (K=6) | 627 | 674 | 0.3311 |
| unOLMoE-1B-7B-0924 (K=8) | 624 | 672 | 0.3469 |

Lectura de los datos: K=2 es la configuracion recomendada por el autor (+6 raw y +12 normalizado frente al base; +12 normalizado frente a su propio K=1) y mejora tambien el BPB (0.2788 frente a 0.2806 del base). K=3 y K=4 alcanzan el maximo en raw (639) pero degradan el BPB de forma apreciable (0.2956 y 0.3110). A partir de K=6 el rendimiento en raw vuelve a niveles del base mientras el BPB empeora de forma marcada (0.3311 y 0.3469). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo de ~6,9 mil millones de parametros en bfloat16 requiere del orden de 14 GB solo para pesos, mas memoria para cache KV y activaciones; el repositorio ocupa 41,5 GB, lo que sugiere que contiene multiples copias o artefactos adicionales.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria esperar ejecucion comoda en A100, H100, L40S o RTX 4090 (24 GB) en bfloat16, pero el autor no lo documenta.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 (24 GB) en bfloat16, aunque no esta confirmado en la model card; en GPUs de 16 GB requeriria cuantizacion, no documentada.
- Opciones de despliegue: transformers (AutoModelForCausalLM con device_map="auto" y dtype=torch.bfloat16) es la via documentada. Para K>=2 es obligatorio cargar unloop_runtime.py desde el repositorio y usar rt.generate_looped. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Cabe esperar que K>=2 multiplique el coste de las capas incluidas en el bucle (tres bandas de dos capas cada una), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| unOLMoE-1B-7B-0924 | ~6,9 mil millones | no disponible (~1,3 mil millones segun base) | no disponible | Apache 2.0 | Hugging Face (68 descargas) | Variante depth-recurrent del OLMoE base; K=2 recomendado |
| allenai/OLMoE-1B-7B-0924 | ~6,9 mil millones | ~1,3 mil millones | no disponible en esta ficha | Apache 2.0 | Hugging Face (modelo base ampliamente usado) | Modelo base sin bucle; K=1 de unOLMoE lo reproduce |
| Otros MoE abiertos de tamano similar (p. ej. Mixtral 8x7B, Qwen MoE) | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa mas directa y fiable es con el propio modelo base allenai/OLMoE-1B-7B-0924: misma arquitectura, mismos parametros y misma licencia; la unica diferencia es el esquema de bucle y el runtime asociado. Frente al base, unOLMoE con K=2 mejora +6 puntos raw y +12 normalizados en el benchmark agregado, y mejora el BPB de 0.2806 a 0.2788. No hay datos en la informacion proporcionada para comparar con otros MoE de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar del OLMoE base en ingles, hereda los sesgos de su corpus de entrenamiento, no descritos aqui.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el modelo no incluye mecanismos de verificacion ni citas.
- Limitaciones de contexto e idioma: solo ingles segun el campo de idiomas; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar LICENSE y NOTICE y atribuir a allenai/OLMoE-1B-7B-0924 como modelo base.
- Caveat de produccion: para K>=2 es necesario cargar y ejecutar unloop_runtime.py y VirtualSlotCache, lo que anade dependencia de codigo externo no estandar y puede complicar el despliegue en servidores de inferencia (vLLM, TGI) que no soportan el bucle de forma nativa.
- K=1 no aporta ninguna mejora sobre el base (622 raw frente a 624, 664 normalizado en ambos, BPB 0.2801 frente a 0.2806); el beneficio solo aparece con K>=2.
- K>=3 incrementa el raw pero degrada el BPB de Wikipedia de forma progresiva; K>=6 empeora claramente la modelizacion de lenguaje, por lo que no se recomienda su uso general.
- El modelo tiene un uso muy bajo (68 descargas, 1 like) y no hay evidencia de validacion independiente ni de resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.
- El repositorio ocupa 41,5 GB, muy por encima de lo esperable para 6,9 mil millones de parametros en bfloat16 (~14 GB), lo que sugiere artefactos adicionales no documentados; conviene revisar el contenido antes de descargarlo.
- No se documenta cuantizacion ni soporte para llama.cpp/Ollama, lo que limita su uso en hardware de consumo sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/uncloseai/unOLMoE-1B-7B-0924
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0924
- Repositorio de OLMoE (AllenAI): no disponible en la informacion proporcionada
- Paper de OLMoE: no disponible en la informacion proporcionada
- Runtime de bucle: unloop_runtime.py dentro del repositorio de Hugging Face
- Demos: no disponibles en la informacion proporcionada
