# rausch/mlo-moe-routing

## Resumen

`rausch/mlo-moe-routing` es una coleccion de checkpoints de un proyecto de semestre (MLO) que investiga si el enrutamiento (routing) de un modelo de mezcla de expertos (MoE) puede mejorarse utilizando senales derivadas del propio dataset de entrenamiento. El autor, `rausch`, entrena modelos MoE desde cero sobre texto web en ingles (corpus WebOrganizer/Corpus-200B) con tokenizador GPT-2, 12 capas y ancho 512, y publica cada ejecucion en una carpeta bajo `runs/`.

Cada ejecucion compara variantes del router: linea base Top-2 con 32 expertos, Topic-EDL (una perdida de separacion de temas sobre el router con 24 temas y peso 0,0005), clusters de URL, clusters de texto, grupos de formato, clusters de embeddings GTE, sesgos por sitio web aprendidos en el router, y controles aleatorios o permutados. Todas las ejecuciones reportadas consumen 4.0B tokens (algunas continuan hasta 8.0B, 16.0B o 17.6B), y el resultado principal se mide como NLL de desarrollo natural en nats por token (menor es mejor).

Es relevante ahora porque publica de forma abierta y reproducible (misma semilla = mismos pesos iniciales) un barrido sistematico de tecnicas de routing en MoE, incluyendo controles negativos, lo que permite evaluar que senales del dataset aportan ganancias reales frente a ruido de semilla. El repositorio ocupa 3156.4 GB, lo que refleja el gran numero de checkpoints almacenados (cada uno con pesos, estado de AdamW y cursor de datos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 12 capas, ancho 512, Top-2 o Top-4 segun ejecucion |
| Parametros totales | no disponible (no se reporta el recuento exacto) |
| Parametros activos | no disponible (Top-2 con 32 expertos; Top-4 con 64 expertos de mitad de ancho en las ejecuciones `finer-*`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican checkpoints `.pt` en precision de entrenamiento) |
| Idiomas soportados | ingles (texto web en ingles, tokenizador GPT-2) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (`checkpoint.pt`, `checkpoint-pre-cooldown.pt`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 12 capas con anchura 512 y capas MoE con enrutador Top-2 sobre 32 expertos en la mayoria de ejecuciones. Las variantes `finer-*` usan 64 expertos de mitad de ancho con Top-4 a igual recuento de parametros, y las `edl-cap64-*` usan 64 expertos con Top-2. Las ejecuciones `edl-long-*` usan solo 8 expertos y se entrenan hasta 16.0B tokens; `edl-cool-1106-*` continua con un enfriamiento (cooldown) de la tasa de aprendizaje hasta 17.6B tokens.

El entrenamiento es desde cero sobre WebOrganizer/Corpus-200B con tokenizador GPT-2, usando AdamW. Las innovaciones tecnicas exploradas son variantes de la perdida del router: Topic-EDL (separacion de temas con 24 temas y peso 0,0005), agrupaciones por URL, texto, formato, embeddings GTE o combinaciones conjuntas, sesgos por sitio web aprendidos en el router (`metarouter-host`, `hostperm`, `topichost`), congelacion de pesos del router, aumento del peso de la perdida de balanceo de carga (0,002 y 0,005), router compartido entre cuatro capas consecutivas (`rfunc-shared4`), y controles con grupos aleatorios o permutados. No se reporta uso de RLHF ni DPO; el objetivo es modelado de lenguaje autorregresivo medido por NLL.

## Capacidades

- Generacion de texto autorregresiva en ingles (modelado de lenguaje sobre texto web).
- Razonamiento y conocimiento general limitados por el tamano del modelo (12 capas, ancho 512) y por entrenamiento exclusivamente en ingles.
- No se reporta soporte de tool calling ni function calling.
- No se reporta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles (solo ingles).
- No se reporta modo de pensamiento (etiquetas think), vision ni audio.
- Capacidad destacada: inspeccion del comportamiento del router MoE (asignacion de tokens a expertos) para estudiar el efecto de senales del dataset en el enrutamiento.

## Casos de uso

- Investigacion sobre routing en MoE: usar los checkpoints para reproducir y comparar variantes de perdida del router (Topic-EDL, sesgos por sitio web, controles) con la misma semilla y medir NLL de desarrollo.
- Estudio de la influencia de metadatos del dataset: analizar como los clusters de URL, texto, formato o embeddings GTE afectan la asignacion de tokens a expertos en un modelo controlado de 12 capas.
- Analisis de balanceo de carga: evaluar el efecto de aumentar el peso de la perdida de balanceo (0,002 y 0,005) sobre el NLL y la utilizacion de expertos.
- Experimentos de granularidad de expertos: comparar 32 expertos Top-2 frente a 64 expertos de mitad de ancho Top-4 a igual recuento de parametros (`finer-*`).
- Docencia y formacion: utilizar el proyecto como ejemplo reproducible de entrenamiento MoE desde cero con tokenizador GPT-2 y corpus web en ingles.
- Auditoria de controles experimentales: emplear los controles negativos (grupos aleatorios, URLs permutadas, sitios permutados) para validar metodologias de evaluacion de routing.
- Base para experimentos de escalado: partir de los checkpoints de 4.0B tokens y continuar hasta 8.0B, 16.0B o 17.6B tokens con enfriamiento de tasa de aprendizaje.

## Benchmarks y rendimiento

Los resultados publicados son NLL de desarrollo natural (nats por token, menor es mejor) para ejecuciones seleccionadas; no se reportan MMLU, HumanEval ni GSM8K.

| Ejecucion | Semilla | Expertos | Tokens | Dev NLL |
|---|---|---|---|---|
| `edl-cap-1108-baseline-s101` | 101 | 32 | 4.0B | 3.1485 |
| `edl-rep-1124-baseline-s101` | 101 | 32 | 4.0B | 3.1395 |
| `edl-cap-1108-edl24-s101` | 101 | 32 | 4.0B | 3.1317 |
| `edl-group-1117-urlcluster24-s101` | 101 | 32 | 4.0B | 3.1342 |
| `edl-group-1117-textcluster24-s101` | 101 | 32 | 4.0B | 3.1475 |
| `edl-joint-1124-joint24-s101` | 101 | 32 | 4.0B | 3.1328 |
| `edl-screen-1119-random24-s101` | 101 | 32 | 4.0B | 3.1465 |
| `metarouter-host-s101` | 101 | 32 | 4.0B | 3.1336 |
| `hostperm-1122-host-s101` | 101 | 32 | 4.0B | 3.1459 |
| `topichost-1124-s101` | 101 | 32 | 4.0B | 3.1494 |
| `edl-screen-1119-baseline-s102` | 102 | 32 | 4.0B | 3.1588 |
| `edl-screen-1119-topic24-s102` | 102 | 32 | 4.0B | 3.1514 |
| `seedrep-1125-baseline-s103` | 103 | 32 | 4.0B | 3.1075 |
| `seedrep-1125-topic-s103` | 103 | 32 | 4.0B | 3.1233 |
| `seedrep-1125-baseline-s104` | 104 | 32 | 4.0B | 3.1451 |
| `seedrep-1125-topic-s104` | 104 | 32 | 4.0B | 3.1385 |
| `levers-1127-balance5-s101` | 101 | 32 | 4.0B | 3.1143 |
| `levers-1127-balance5-s103` | 103 | 32 | 4.0B | 3.1146 |
| `levers-1127-edl10-s101` | 101 | 32 | 4.0B | 3.1181 |
| `finer-1127-split-s101` | 101 | 64 | 4.0B | 3.0763 |
| `finer-1127-split-s102` | 102 | 64 | 4.0B | 3.0627 |
| `finer-1127-split-s103` | 103 | 64 | 4.0B | 3.0789 |
| `finer-1127-split-s104` | 104 | 64 | 4.0B | 3.0763 |
| `edl-cap64-1114-baseline-s101` | 101 | 64 | 4.0B | 3.0983 |
| `edl-cap64-1114-edl24-s101` | 101 | 64 | 4.0B | 3.0879 |
| `edl-cap64-8b-1121-baseline-s101` | 101 | 64 | 8.0B | 2.9368 |
| `edl-cap64-8b-1121-edl24-s101` | 101 | 64 | 8.0B | 2.9250 |
| `edl-long-1030-baseline-s101` | 101 | 8 | 16.0B | 3.0335 |
| `edl-long-1030-edl24-s101` | 101 | 8 | 16.0B | 3.0392 |
| `edl-long-1030-sticky-s101` | 101 | 8 | 16.0B | 3.0455 |
| `edl-cool-1106-baseline-s101` | 101 | 8 | 17.6B | 2.9493 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo tiene 12 capas y ancho 512, por lo que es pequeno, pero no se publica el recuento exacto de parametros ni requisitos de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (no se confirma, aunque el tamano de arquitectura sugiere que cabria en GPU de consumo; no hay dato publicado).
- Opciones de despliegue: no se reportan integraciones con vLLM, llama.cpp, Ollama ni TGI; los checkpoints se distribuyen como `.pt` de PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria (MoE de investigacion con routing basado en senales del dataset). No se reportan alternativas ni datos de comparacion.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rausch/mlo-moe-routing` | no disponible (12 capas, ancho 512) | no disponible | Dev NLL 3.0627-3.1588 (4.0B tokens) | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se reportan; el entrenamiento sobre texto web en ingles puede heredar sesgos del corpus, pero no hay analisis publicado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo es pequeno (12 capas, ancho 512) y entrenado solo en ingles.
- Limitaciones de contexto o idioma: solo ingles; longitud de contexto no disponible.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- Caveat para produccion: se trata de checkpoints de investigacion de un proyecto de semestre, no de un modelo listo para produccion; no hay pipeline declarado ni formato GGUF/cuantizado.
- El repositorio ocupa 3156.4 GB, lo que implica un coste de almacenamiento y descarga muy elevado.
- Los resultados de NLL muestran variacion entre semillas (por ejemplo, la linea base s101 oscila entre 3.1395 y 3.1485 en repeticiones), por lo que las diferencias pequenas deben interpretarse con cautela.
- No se reportan datos de benchmarks estandar (MMLU, HumanEval, GSM8K) ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/rausch/mlo-moe-routing
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
