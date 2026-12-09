# ThakiCloud/Thaki-MemoryPolicy-vLLM-Ranker

## Resumen

Thaki-MemoryPolicy-vLLM-Ranker es un ranker listwise de muy pequeno tamano (en torno a 10.000 parametros) desarrollado por ThakiCloud que selecciona, de forma offline, una de entre 15 configuraciones de servicio de vLLM (`--max-num-seqs`, `--max-num-batched-tokens`, `--gpu-memory-utilization` y activacion o desactivacion de prefix caching) para un modelo y una carga de trabajo dados. El problema que aborda es la eleccion de hiperparametros de serving antes de arrancar el servidor, un ajuste que habitualmente se hace por prueba y error o con heuristicas fijas.

El modelo solo consume informacion conocida a priori: arquitectura del modelo servido (tamano de pesos, capas, hidden size, bytes de KV por token), longitud de prompt, presupuesto de `max_new_tokens`, ratio de prefijo compartido disenado en la carga y concurrencia. No observa metricas en tiempo de ejecucion. Se distribuye como un artefacto PyTorch (MLP con dependencias de `torch`, `safetensors` y `numpy`), con inferencia en CPU de aproximadamente 0,15 ms.

Es relevante por su honestidad metodologica mas que por su rendimiento: el propio autor lo etiqueta como research preview y declara explicitamente que no supera de forma significativa la configuracion por defecto de vLLM. En el conjunto de test, la tasa de violacion de SLO es identica (0,25) para el ranker y para el default, y las mejoras de goodput y throughput tienen intervalos de confianza que incluyen el cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP ranker listwise (12 -> 128 -> 64 -> 1), perdida ListNet |
| Parametros totales | en torno a 10.000 (aproximadamente 10K) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; consume features, no texto) |
| Tipos de cuantizacion | no disponible (artefacto de ~10K parametros, sin cuantizacion publicada) |
| Idiomas soportados | en, ko (documentacion y model card; el modelo no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | artefacto PyTorch con `safetensors` (libreria `pytorch`) |

## Arquitectura y entrenamiento

El modelo es un perceptron multicapa de tres capas (12 entradas, 128 y 64 unidades ocultas, una salida) que actua como ranker listwise sobre 15 configuraciones candidatas de vLLM. El vector de estado de entrada es identico para las 15 candidatas de un mismo escenario, de modo que la red puntua cada configuracion y el sistema devuelve la de mayor score. Se entrena con perdida ListNet (temperatura softmax 0,1), optimizador AdamW, 400 epocas y semilla 0, con una utilidad definida como throughput normalizado respecto al mejor del escenario si se cumple el SLO, y -1 en caso contrario. El SLO exige p95 TTFT <= 3 s, p95 TPOT <= 60 ms, tasa de error <= 1% y servidor arrancado.

Los datos de entrenamiento proceden de un barrido controlado sobre un unico servidor vLLM 0.28 privado en una GPU B200: 15 configuraciones x 6 familias de carga sintetica x 4 niveles de concurrencia x 4 modelos (Qwen3-0.6B, 1.7B, 4B y 8B), lo que da 1.440 celdas medidas sin huecos ni duplicados. Los prompts son secuencias de token-ids aleatorios con un prefijo compartido fijo y cada peticion genera exactamente su presupuesto (`min_tokens = max_tokens`, EOS ignorado). No se uso trafico de produccion ni logs operativos. Los splits se hacen a nivel de escenario (train: chat, rag, longgen; dev: summarize; test: agent y codeassist) y la normalizacion de features se calcula solo con train. Una version anterior (v1) filtraba metricas post-ejecucion de la configuracion por defecto y fue descartada; el codigo de entrenamiento actual rechaza ejecutarse si algun campo prohibido aparece como entrada o si el vector de estado difiere entre candidatas.

## Capacidades

- Seleccion offline de configuracion de vLLM: devuelve un `config_id` y el diccionario de `vllm_args` listo para arrancar el servidor.
- Puntuacion de todas las candidatas mediante `mp.scores(...)`, lo que permite inspeccionar el ranking completo y no solo la mejor opcion.
- Extraccion de features de arquitectura desde un `config.json` de Hugging Face y el tamano total de pesos en bytes mediante `arch_from_hf_config`.
- Generalizacion a familias de carga no vistas en entrenamiento (agent, codeassist) sobre modelos que si aparecian en entrenamiento.
- Inferencia muy ligera en CPU (aproximadamente 0,15 ms) con dependencias minimas (`torch`, `safetensors`, `numpy`).
- No soporta tool calling, agentes, vision, audio, thinking mode ni generacion de texto: es un modelo tabular de ranking.

## Casos de uso

- Aprovisionamiento de servidores vLLM en pipelines de despliegue: antes de lanzar un endpoint, el ranker propone `--max-num-seqs`, `--max-num-batched-tokens` y `--gpu-memory-utilization` a partir del modelo y la carga prevista, evitando barridos manuales de configuracion en cada release.
- Planificacion de capacidad para cargas con prefijo compartido: en escenarios tipo RAG con un ratio de prefijo disenado alto, el modelo puede sugerir activar prefix caching y ajustar el tamano de lote en consecuencia.
- Generacion de configuraciones base para entornos de staging: sirve como punto de partida reproducible (semilla fija, inferencia determinista) antes de afinar con mediciones reales en el hardware objetivo.
- Documentacion y auditoria de decisiones de serving: al devolver scores por candidata, permite justificar por que se eligio una configuracion concreta en una revision de infraestructura.
- Experimentacion academica sobre learning-to-rank aplicado a sistemas: el artefacto es un ejemplo compacto y reproducible de formulacion listwise con perdida ListNet sobre datos tabulares de serving.
- Filtrado previo en busquedas de hiperparametros costosas: dado su coste de 0,15 ms, puede descartar configuraciones claramente suboptimas antes de lanzar un barrido real con servidores dedicados.
- Evaluacion comparativa de heuristicas: su API de scores permite contrastar heuristicas manuales frente a una politica aprendida en el mismo espacio de 15 configuraciones.

## Benchmarks y rendimiento

Conjunto de dev (familia summarize, usado para seleccionar entre LightGBM y MLP; incluye optimismo de seleccion):

| Politica | Violacion de SLO | Fallo | Goodput (tok/s) | Regret vs oraculo |
|---|---|---|---|---|
| Default de vLLM | 0,5625 | 0,375 | 593 | 0,194 |
| Heuristica | 0,500 | 0,125 | 682 | 0,024 |
| LightGBM (clasificador + regresor) | 0,375 | 0,000 | 1049 | 0,0091 |
| Este modelo (MLP ranker) | 0,375 | 0,000 | 1054 | 0,0063 |

Conjunto de test (16 escenarios, evaluado una sola vez, familias agent y codeassist no vistas en entrenamiento, modelos 1.7B y 4B presentes en entrenamiento, concurrencia 4-256, una GPU B200):

| Metrica | Ranker | Default de vLLM | Delta |
|---|---|---|---|
| Tasa de violacion de SLO | 0,25 | 0,25 | 0,0 (IC 95% [0, 0]) |
| Goodput | no disponible en valor absoluto | no disponible en valor absoluto | +26,0 tok/s observado (media bootstrap +26,6; IC 95% [-17,0, +77,7]) |
| Throughput | no disponible en valor absoluto | no disponible en valor absoluto | +19,0 tok/s observado (media bootstrap +20,4; IC 95% [-82,8, +119,9]) |
| Percentil 95 del p95 TTFT por escenario | 12,99 s | 10,78 s | peor en el ranker |

Las seis puertas preregistradas se superaron, pero su criterio es "no peor que el default", por lo que el resultado debe leerse como paridad y no como mejora. Ninguno de los intervalos de confianza de goodput y throughput excluye el cero. La evaluacion es exclusivamente offline: cada candidata se midio en un servidor nuevo y no se probo el cambio de configuracion en caliente sobre un servidor en produccion.

## Requisitos de hardware

- VRAM para inferencia: practicamente nula; el artefacto tiene en torno a 10.000 parametros y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU para la inferencia del ranker. El entrenamiento y la generacion de datos se hicieron en una B200, pero no es un requisito de despliegue.
- Cabe en cualquier GPU consumer y tambien en CPU sin problema; no hay datos publicados de latencia en GPU porque la inferencia es en CPU (aproximadamente 0,15 ms).
- Opciones de despliegue: uso como libreria Python (`memorypolicy.MemoryPolicy`) cargada desde un snapshot de Hugging Face; no esta pensado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput del propio ranker: aproximadamente 0,15 ms por consulta en CPU. No se publican cifras de throughput para el modelo servido bajo cada configuracion mas alla de las tablas de dev y test.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thaki-MemoryPolicy-vLLM-Ranker | Ranker listwise tabular | en torno a 10K | Aprendizaje offline sobre 1.440 celdas medidas en B200 | Apache 2.0 | Hugging Face |
| Heuristica de referencia (incluida en la model card) | Reglas fijas | 0 | Reglas sobre arquitectura y carga | no disponible | Referencia interna del estudio |
| LightGBM (clasificador + regresor) | Modelo de arboles | no disponible | Clasificacion de SLO + regresion de throughput | no disponible | Baseline del estudio |
| Default de vLLM | Configuracion fija | 0 | Valores por defecto del servidor | Apache 2.0 (vLLM) | vLLM |

No se conocen otros rankers publicos de configuracion de vLLM con los que comparar directamente; la model card solo ofrece los baselines internos recogidos en la tabla.

## Limitaciones y advertencias

- Rendimiento declarado como paridad, no mejora: la tasa de violacion de SLO en test es identica a la del default (0,25) y los intervalos de confianza de goodput y throughput incluyen el cero.
- La cola empeora: el percentil 95 del p95 TTFT por escenario es 12,99 s frente a 10,78 s del default.
- Evaluacion exclusivamente offline: no se probo el cambio de configuracion en caliente sobre un servidor vivo.
- Cobertura limitada de modelos: el test solo incluye Qwen3-1.7B y Qwen3-4B, ambos presentes en entrenamiento; no hay evidencia de generalizacion a modelos nuevos.
- Cobertura limitada de hardware: todos los datos se midieron en una unica GPU B200; el comportamiento en A100, H100 o GPUs consumer no esta validado.
- Rango de concurrencia acotado a 4-256; fuera de ese rango no hay garantias.
- Entrenado con prompts sinteticos de token-ids aleatorios y prefijo compartido fijo, sin trafico de produccion ni logs reales; la distribucion de cargas reales puede diferir.
- La feature `prefix_share_spec` debe ser el ratio disenado de la carga, no una tasa de acierto de cache medida; usarla mal invalida la recomendacion.
- Estado de research preview y no de politica de serving de produccion, segun el propio autor.
- La version v1 contenia fuga de informacion y sus resultados no son validos; cualquier referencia a esa version debe descartarse.
- Riesgo de sobreajuste a las 15 configuraciones concretas evaluadas: no propone valores fuera de ese conjunto.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantias de idoneidad ni soporte asociadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Thaki-MemoryPolicy-vLLM-Ranker
- Model card en coreano: https://huggingface.co/ThakiCloud/Thaki-MemoryPolicy-vLLM-Ranker/blob/main/MODEL_CARD.ko.md
- Blog de ingenieria (ingles): https://thakicloud.com/tech-blog/en/llmops/thaki-memorypolicy-vllm-config-ranker/
- Blog de ingenieria (coreano): https://thakicloud.com/tech-blog/ko/llmops/thaki-memorypolicy-vllm-config-ranker/
