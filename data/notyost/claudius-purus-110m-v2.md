# notyost/claudius-purus-110m-v2

## Resumen

Claudius Purus 110M v2 es un modelo de generacion de texto entrenado desde cero por el autor independiente notyost, disenado como un "time capsule" linguistico: su corpus de entrenamiento excluye de forma mecanica cualquier texto posterior al ano 0 a.C. La version v2 anade 792.592 palabras de papiros documentales griegos (contratos de prestamo, arrendamientos, recibos, peticiones y cartas procedentes del Duke Databank, 8.256 documentos) al corpus limpio de v1, lo que amplia el registro mas alla de la literatura elitista hacia la escritura cotidiana de la Antiguedad.

Tecnicamente es un GPT-2-small de 110,9 millones de parametros (12 capas, 768 dimensiones, 12 cabezas de atencion, contexto de 1.024 tokens) entrenado sobre 27,83 millones de tokens en seis lenguas antiguas: griego antiguo (43,8%), acadiense (22,3%), latin (14,7%), chino clasico (9,1%), sumerio (7,9%) y hebreo consonantico (2,2%). El tokenizador BPE de 32k se mantiene congelado respecto a v1 para permitir una comparacion pareada controlada.

Su relevancia es acotada pero clara: demuestra que un modelo diminuto entrenado con un corpus curado y filtrado por criterios reproducibles puede capturar el registro estilistico de generos documentales antiguos, con una mejora de perplejidad de 11,9 veces en papiros no vistos. No es una herramienta de razonamiento ni de chat, sino un generador de estilo periodico para filologia y humanidades digitales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2-small: 12 capas, 768 d_modelo, 12 cabezas) |
| Parametros totales | 111.007.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16; compatible con cuantizacion estandar de transformers/llama.cpp no confirmada) |
| Idiomas soportados | grc (griego antiguo), la (latin), akk (acadiense), sux (sumerio), hbo (hebreo consonantico), lzh (chino clasico) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GPT-2-small estandar: transformer decoder-only con atencion causal, 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, con un contexto maximo de 1.024 tokens. El tokenizador es un BPE de 32k entrenado sobre el corpus y congelado desde v1-clean, lo que garantiza que la comparacion v1 frente a v2 sea pareada y controlada. Los pesos se exportaron con paridad de logits exacta (0.00e+00).

El entrenamiento utilizo 27,83 millones de tokens (27,51M de entrenamiento, 0,32M de validacion) procedentes de 1.156 obras, durante 16 epocas en fp16 con semilla 1453, alcanzando una perdida de validacion de 3,702. El entrenamiento completo se ejecuto en una unica NVIDIA H200 NVL en aproximadamente 30 minutos (coste estimado de 2 dolares). La innovacion metodologica principal es la regla de inclusion de papiros: un texto entra solo si toda asercion de datacion en sus metadatos HGV (todos los fragmentos y dataciones alternativas) tiene un ano maximo menor o igual a 0; los textos sin datar se excluyen. De 66.645 textos, 9.749 superaron la regla de datacion y 8.256 el filtro de dano (al menos 10 palabras, maximo 50% de restauracion editorial, al menos 50% de escritura griega). Los papiros conservan su ortografia original, saltos de linea y convenciones de laguna de los editores. No se menciona RLHF ni DPO; el entrenamiento es de modelado de lenguaje puro.

## Capacidades

- Generacion de texto en seis lenguas antiguas con fuerte fidelidad de estilo y gramatica periodica.
- Reproduccion de registros documentales: contratos de prestamo, arrendamientos, recibos, peticiones y correspondencia.
- Generacion de formulas legales y protocolos de datacion regia (preambulos, clausulas de penalizacion, ejecucion y validez).
- Coherencia en la ortografia historica de los papiros (formas como ἐμ Πίτωι o τὸμ μῆνα) y en las convenciones editoriales de laguna.
- Capacidad multilingue limitada a las seis lenguas del corpus, con especial rendimiento en griego antiguo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking) ni de vision ni audio.
- No es un modelo de chat: no esta alineado para conversacion.

## Casos de uso

- Filologia clasica asistida: generar variantes estilisticas de pasajes griegos o latinos para contrastar hipotesis de registro y datacion, aprovechando su fidelidad a la ortografia y formulas de epoca.
- Epigrafia y papirologia experimental: producir borradores de contratos o peticiones con la estructura formulaica correcta (penalizacion, ejecucion, validez) para comparar con documentos reales del archivo de Zenon.
- Docencia de lenguas antiguas: crear ejercicios de composicion en griego documental o latin con vocabulario y sintaxis periodica, util en cursos de griego helenistico.
- Humanidades digitales: generar texto sintetico de control para tareas de atribucion de autoría o de deteccion de registros, con la ventaja de que el modelo nunca ha visto texto posterior a la Antiguedad.
- Investigacion sobre sesgos de corpus: estudiar como un corpus elitista y filtrado por supervivencia moldea la generacion, comparando la produccion con la de la variante -g que incluye fuentes NC.
- Prototipado de interfaces para corpus antiguos: servir como generador de completaciones en herramientas de exploracion de papiros, con la advertencia de que su fiabilidad factica es practicamente nula.
- Experimentos de perplejidad controlada: evaluar la adaptacion de dominio de un modelo pequeno a un registro documental concreto, replicando el diseno pareado v1/v2.

## Benchmarks y rendimiento

| Metrica | v1 | v2 | Variacion |
|---|---:|---:|---:|
| Perplejidad en papiros no vistos | 382,33 | 32,18 | 11,9x mejor |
| Perplejidad validacion griego antiguo | 86,5 | 39,1 | -55% |
| Perplejidad validacion acadiense | 12,6 | 12,5 | -0,8% |
| Perplejidad validacion latin | 114,3 | 115,5 | +1,1% |
| Perplejidad validacion chino clasico | 497,2 | 474,2 | -4,6% |
| Perdida de validacion (mejor) | no disponible | 3,702 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras de perplejidad por token no son comparables entre tokenizadores de densidad distinta; la clasificacion por NLL por palabra situa al griego en primer lugar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (111M parametros, aproximadamente 0,22 GB de pesos) y alrededor de 0,5 GB en fp32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU sin problema.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, GTX 1660, e incluso en Raspberry Pi o portatiles sin GPU dedicada.
- Opciones de despliegue: transformers (referencia oficial), llama.cpp y Ollama si se convierte a GGUF, y vLLM o TGI para servir con throughput alto (aunque el modelo es demasiado pequeno para necesitar estas infraestructuras).
- Latencia y throughput: no disponibles de forma oficial; por tamano, la generacion en GPU de consumo es del orden de cientos de tokens por segundo, y el entrenamiento completo costo unos 30 minutos en una H200 NVL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Claudius Purus 110M v2 | 111M | 1.024 | 6 lenguas antiguas | CC BY-SA 4.0 | GPT-2 desde cero, corpus pre-0 a.C. |
| Claudius Purus 110M v1 | 111M | 1.024 | 6 lenguas antiguas | CC BY-SA 4.0 | Version sin papiros |
| Claudius Purus 110M -g v2 | 111M | 1.024 | 6 lenguas antiguas | no disponible (incluye fuentes NC) | Variante de investigacion con sanscrito vedico y Gilgamesh |
| GPT-2 small original | 124M | 1.024 | ingles principalmente | MIT | Modelo generalista de referencia |

No se dispone de datos de benchmarks comparativos con otros modelos de lenguas antiguas en la informacion proporcionada.

## Limitaciones y advertencias

- Fiabilidad factica practicamente nula: el autor lo describe como "un rapsoda, no un oraculo"; genera estilo y gramatica, no hechos verificables.
- Sin razonamiento ni capacidad de chat: no esta alineado para conversacion ni para tareas de instruccion.
- Corpus sesgado: elitista, alfabetizado, masculino y filtrado por supervivencia; la v2 mitiga parcialmente este sesgo con deudores, contribuyentes y viudas peticionarias, pero no lo elimina.
- El hebreo es texto consonantico sin puntuacion vocalica, lo que limita su uso como modelo de hebreo biblico vocalizado.
- El split de validacion no contiene obras en hebreo ni sumerio (laguna de cobertura heredada de v1).
- La perplejidad por token no es comparable entre tokenizadores de densidad distinta; las comparaciones entre familias deben hacerse con cautela.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia (share-alike).
- No se han publicado datos de sesgos medidos ni evaluaciones de seguridad.
- El contexto de 1.024 tokens es muy corto para documentos extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/notyost/claudius-purus-110m-v2
- Variante de investigacion -g v2: https://huggingface.co/notyost/claudius-purus-110m-g-v2
- Duke Databank of Documentary Papyri (fuente de los papiros, CC BY): no disponible en la informacion proporcionada
- Manifiestos de datacion: `manifest/dating-papyri-documents.csv`, `manifest/dating.csv`, `manifest/dating-extended.csv` (incluidos en el repositorio del modelo)
