# sabiyarn/sabiyarn-abl-m5_s050

## Resumen

sabiyarn-abl-m5_s050 es un modelo GPT de 50,87 millones de parametros desarrollado por sabiyarn como parte de un experimento de ablacion sobre el uso de texto traducido frente a texto humano en lenguas africanas de bajos recursos (swahili, yoruba y luganda). Se trata de un modelo monolingue por familia linguistica: un unico checkpoint entrenado conjuntamente con las tres lenguas, con un tokenizador BPE de nivel de bytes de 24.576 piezas. El modelo se entreno durante 1.000 millones de tokens (7.629 pasos de 131.072 tokens) con semilla 0 para inicializacion, orden de datos y evaluacion.

Su relevancia es metodologica mas que de producto: sirve para medir de forma controlada como afecta la proporcion de datos traducidos frente a datos humanos a la perplexidad en bytes por byte (bits per byte) de cada lengua. No es un modelo instructivo ni conversacional, sino una base de lenguaje pequena pensada para analisis empirico y para desarrolladores que quieran replicar ablaciones de datos en lenguas africanas.

El repositorio ocupa 0,1 GB, es de acceso publico y su licencia figura como "other", con una advertencia explicita del autor sobre la aplicacion de los Terminos de Uso de Gemma porque los traductores utilizados derivan de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT (decoder-only), no disponible el detalle de capas y dimensiones |
| Parametros totales | 50.868.736 (50,87 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors/PyTorch; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | sw (swahili), yo (yoruba), lg (luganda) |
| Licencia | other (con advertencia de sujecion a los Gemma Terms of Use) |
| Formato de pesos | safetensors, libreria pytorch |

## Arquitectura y entrenamiento

El modelo es un GPT decoder-only de 50,87 millones de parametros entrenado desde cero con semilla 0 para inicializacion de pesos, orden de datos y evaluacion. El tokenizador es un BPE de nivel de bytes de 24.576 piezas entrenado sobre el texto humano de las tres lenguas. La longitud de contexto, el numero de capas, las dimensiones ocultas y la funcion de activacion no estan disponibles en la informacion proporcionada.

El entrenamiento cubrio 1.000 millones de tokens en 7.629 pasos de 131.072 tokens cada uno. La composicion de la segunda etapa del corpus, en tokens por lengua:

| Lengua | Traducido | Humano |
|---|---|---|
| swh | 42.965.879 | 43.010.113 |
| yor | 72.152.536 | 72.152.536 |
| lug | 80.156.748 | 80.156.748 |

El texto humano procede de FineWeb-2, HPLT 2.0, GlotCC, MADLAD-400 y Wikipedia, con descontaminacion frente a FLORES+, Belebele, SIB-200, AfriXNLI, MasakhaNEWS, AfriMMLU, XNLI, XCOPA y XStoryCloze. El texto traducido (presente solo en las ejecuciones con proporcion traducida mayor que cero) se genero con traductores propios afinados a partir de corpus en ingles (FineWeb, FineWeb-Edu, DCLM, C4, Wikipedia, Cosmopedia y colecciones de relatos); no se empleo traduccion automatica de terceros ni texto escrito por LLM. No se documenta el uso de RLHF, DPO u otra alineacion posterior.

## Capacidades

- Modelado de lenguaje autoregresivo y generacion de texto en continuacion de contexto; no es un modelo de instrucciones ni de chat.
- Capacidad de evaluacion en tres lenguas africanas: swahili, yoruba y luganda.
- Tokenizacion BPE de nivel de bytes compartida por las tres lenguas, con 24.576 piezas.
- Utilizable como base para medir bits per byte en conjuntos humanos y traducidos (evaluacion de calidad de datos, no de tarea final).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo instructivo ni hay modo de razonamiento documentado).
- Vision, audio o multimodalidad: no disponible.
- Capacidades multilingues fuera de sw, yo y lg: no disponibles.

## Casos de uso

- Investigacion sobre datos sinteticos en lenguas de bajos recursos: el checkpoint permite comparar, junto con las demas ejecuciones de la ablacion, la bits per byte en desarrollo y test humanos frente a traducidos y cuantificar el coste o beneficio de sustituir texto humano por traducido.
- Replicacion de ablaciones de entrenamiento: al publicarse el diseno (cpt_2026-11/translation_ablation/DESIGN.md), la composicion de tokens por lengua y la semilla, sirve como punto de partida reproducible para equipos que quieran estudiar mezclas de datos con presupuesto de computo pequeno.
- Modelado de lenguaje base para swahili, yoruba o luganda: con 50,87 M de parametros y 0,1 GB de repo, cabe en recursos modestos como base para experimentos de domain adaptation con datos propios (por ejemplo, texto legal o sanitario en swahili).
- Evaluacion de tokenizadores: el BPE de 24.576 piezas entrenado sobre texto humano de las tres lenguas permite estudiar la eficiencia de compresion y el impacto en bits per byte en lenguas con morfologia rica como el yoruba.
- Filtro y control de calidad de corpus traducidos: las diferencias de bits per byte entre test humano (1,0070 / 0,7589 / 1,0048) y test traducido (1,1877 / 1,3737 / 2,1466 en humano) delatan la brecha de dominio y ayudan a disenar validaciones para corpus generados.
- Benchmark interno de infraestructura de entrenamiento: con 7.629 pasos de 131.072 tokens, sirve como referencia de throughput y estabilidad para validar pipelines de entrenamiento reproducibles con semilla fija.

## Benchmarks y rendimiento

El autor publica bits per byte (menor es mejor) por lengua y conjunto. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Conjunto | swh | yor | lug |
|---|---|---|---|
| Test humano reservado | 1,1877 | 1,3737 | 2,1466 |
| Dev humano reservado | 1,0691 | 1,3030 | 1,3295 |
| Test traducido reservado | 1,0070 | 0,7589 | 1,0048 |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,2 GB solo para pesos (50,87 M de parametros), mas activaciones y cache KV dependientes del contexto.
- En bf16/fp16: aproximadamente 0,1 GB de pesos; el modelo cabe con holgura en cualquier GPU con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) es sobrada; en entornos profesionales, A100 o H100 no estan justificadas para inferencia por el tamano del modelo, salvo para ejecuciones de evaluacion en lote.
- Cabe en GPU consumer y en CPU: al tratarse de un modelo de 50 M de parametros, la inferencia en CPU es viable, aunque no se publican cifras de latencia.
- Opciones de despliegue: los pesos estan en PyTorch/safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI ni versiones GGUF. Seria necesario convertir el checkpoint para usarlo en stacks que requieran formatos propios.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos de comparacion publicados por el autor. Como modelos de la misma escala y orientacion multilingue en lenguas africanas, las referencias habituales serian bases tipo GPT de entre 50 M y 150 M de parametros entrenadas con corpus africanos, pero no se dispone de cifras comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Datos comparativos |
|---|---|---|---|---|---|
| sabiyarn-abl-m5_s050 | 50,87 M | no disponible | 1.000 M tokens, sw/yo/lg | other (Gemma Terms) | bits per byte por lengua |
| Alternativas de la misma familia de ablacion | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos base multilingues de ~50-150 M | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint de investigacion para una ablacion controlada, no un modelo instructivo: no responde a instrucciones ni mantiene rol de asistente fuera de continuacion de texto.
- Sesgos: entrenado con corpus web africanos (FineWeb-2, HPLT 2.0, GlotCC, MADLAD-400, Wikipedia) y con traducciones automaticas propias desde ingles, por lo que hereda sesgos de esas fuentes y del ingles como lengua pivote. No se documenta un analisis de sesgos.
- Riesgo de alucinacion: alto para un modelo de 50 M de parametros; no debe usarse para generacion factual sin verificacion.
- Conjuntos de evaluacion: los corpus de validacion reservados son muy especificos (test humano y test traducido por lengua) y la bits per byte no es comparable con metricas de tareas como MMLU o HumanEval.
- Cobertura linguistica limitada a sw, yo y lg; no se garantiza comportamiento en otras lenguas ni en variantes dialectales.
- Licencia: figura como "other" y hay una advertencia expresa de que, al derivar los traductores de Gemma, el modelo esta sujeto a los Gemma Terms of Use. El propio autor indica que la revision legal sobre redistribucion esta pendiente, por lo que el uso comercial requiere verificacion previa.
- La informacion sobre MADLAD-400 indica que sus terminos no estaban confirmados en el momento de publicar la model card.
- No hay datos de longitud de contexto, cuantizacion en GGUF ni rendimiento de latencia; cualquier despliegue en produccion deberia medir esos valores antes de comprometerse.
- El repositorio no tiene descargas ni "likes" registrados y se publico originalmente con fecha 2026-12-30; no hay evidencia de uso comunitario ni de mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/sabiyarn/sabiyarn-abl-m5_s050
- Terminos de uso de Gemma (referenciados en la model card): https://ai.google.dev/gemma/terms
- Diseno de la ablacion citado por el autor: `cpt_2026-11/translation_ablation/DESIGN.md` (no se proporciona URL publica en la informacion disponible)
- Fuentes de datos citadas (sin enlaces proporcionados): FineWeb-2, HPLT 2.0, GlotCC, MADLAD-400, Wikipedia, FineWeb, FineWeb-Edu, DCLM, C4, Cosmopedia
