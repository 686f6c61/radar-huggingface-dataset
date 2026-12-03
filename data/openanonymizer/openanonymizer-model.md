# openanonymizer/openanonymizer-model

## Resumen

OpenAnonymizer model es el componente neuronal del modo Strict del motor OpenAnonymizer, una herramienta source-available para detectar y enmascarar datos personales en texto. No es un modelo de lenguaje generativo, sino un modelo de clasificación de tokens y secuencias construido sobre XLM-RoBERTa base, empaquetado en ONNX con cuantización int8 dinámica, pensado para ejecutarse en CPU con latencias de milisegundos. Lo desarrolla el proyecto OpenAnonymizer (repositorio de samtin0x) y se distribuye bajo Business Source License 1.1.

El modelo resuelve un problema concreto: reducir los falsos positivos de un sistema de reglas (regex y heurísticas) que detecta candidatos a PII. Para ello combina dos tareas que comparten embeddings y las cuatro primeras capas: un juez (clasificador de secuencia) que decide si un candidato es realmente dato personal en su contexto, y un etiquetador de nombres con cuatro cabezas BIO (nombre de pila, apellido, organización, localización) sobre una rama de 8 capas. El motor solo reporta PERSON y ORGANIZATION; las localizaciones se entrenan pero no se exponen.

Es relevante para equipos que necesitan anonimización on-premise, sin dependencia de APIs externas y con coste de cómputo mínimo: el modelo completo ocupa 0,4 GB, corre en ONNX Runtime y procesa un mensaje de chat en 4,6 ms (p50) en un solo hilo de CPU. La contrapartida es una licencia restrictiva para uso comercial a partir de ciertos umbrales de facturación y financiación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa base con dos cabezas (juez de secuencia y etiquetador BIO de 4 etiquetas sobre rama de 8 capas), exportado a ONNX opset 17 |
| Parametros totales | no disponible (repo de 0,4 GB; base XLM-RoBERTa base, ~278M parametros en el backbone) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona ventanas de procesado configurables en el bloque `openanonymizer` de `config.json`, sin cifra publicada) |
| Tipos de cuantizacion | int8 dinamica (unico artefacto publicado: `model_int8.onnx`) |
| Idiomas soportados | multilingue (heredado de XLM-RoBERTa base; sin lista explicita de idiomas evaluados) |
| Licencia | Business Source License 1.1 (conversion a Apache-2.0 cuatro anos despues del primer release publico); atribuciones adicionales de REDACT Dataset Terms v1.0 |
| Formato de pesos | ONNX (`model_int8.onnx`), tokenizer en `tokenizer.json`, configuracion en `config.json` |

## Arquitectura y entrenamiento

El modelo es un transformer encoder XLM-RoBERTa base con dos caminos que comparten embeddings y las cuatro primeras capas. El camino juez es un clasificador de secuencia que emite `judge_logits` [batch, 2] y decide si un candidato detectado por reglas es PII en contexto. El camino etiquetador usa una rama de 8 capas con cuatro cabezas BIO (given name, family name, organisation, location) y emite `token_logits` [batch, tokens, 12]. Una entrada escalar obligatoria `task` (0 = juez, 1 = etiquetador) selecciona el camino, de modo que cada llamada ejecuta solo las capas necesarias. La exportacion es a ONNX opset 17 con cuantizacion int8 dinamica.

El juez se mantiene bit-identico al que ya usaba el motor y se congelo durante el entrenamiento de la rama etiquetadora, que se entreno encima. Los datos del juez incluyen OpenPII 1M (subconjunto del split de validacion, CC BY 4.0), el corpus REDACT (excluyendo su test sample1000) y unas 1.400 muestras de mC4. El etiquetador se entreno con OpenPII 1M (split de train), Nemotron-PII de NVIDIA (train), Gretel PII masking EN v1 y Gretel synthetic PII finance multilingual, MAPA, y textos sinteticos propios (plantillas, chats y correos, parcialmente generados con gpt-oss-20b en local) rellenados con nombres de Wikidata, GLEIF y nombres de bebes del Social Security estadounidense. Las etiquetas del juez se produjeron con gpt-oss-20b. Todos los textos de entrenamiento se filtraron contra PrivacyBench y PIIMark (coincidencia exacta, plantilla, MinHash y solapamiento de 8 palabras); los umbrales se ajustaron solo en el dev de PIIMark.

## Capacidades

- Clasificacion de secuencia binaria (juez): determina si un candidato aportado por reglas externas es dato personal en su contexto.
- Etiquetado NER BIO multilingue con cuatro tipos: nombre de pila, apellido, organizacion y localizacion.
- Deteccion y enmascarado de PII en texto libre (nombres, identificadores, numeros, organizaciones) en combinacion con el motor de reglas.
- Ejecucion selectiva por tarea mediante la entrada escalar `task`, con coste de computo reducido al camino invocado.
- Inferencia en CPU con ONNX Runtime y cuantizacion int8 dinamica.
- Soporte multilingue heredado de XLM-RoBERTa base.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo discriminativo de extraccion de entidades.

## Casos de uso

- Anonimizacion de logs de aplicacion antes de enviarlos a un proveedor de observabilidad: el modelo marca nombres y organizaciones presentes en mensajes y trazas, y el motor sustituye por placeholders, con 4,6 ms p50 por mensaje de chat en una sola hebra de CPU.
- Redaccion de transcripciones de atencion al cliente: se procesan parrafos de 256 tokens en 48 ms p50, lo que permite anonimizar en tiempo real conversaciones multi-turno antes de almacenarlas o analizarlas.
- Cumplimiento de RGPD en pipelines de datos: deteccion de PII en documentos y correos antes de la persistencia en almacenes analiticos, ejecutando el modelo on-premise sin enviar texto a terceros.
- Preprocesado de datasets para entrenamiento de modelos: eliminacion o enmascarado de PII en corpus propios antes de usarlos como datos de entrenamiento, con un coste de 111 ms p50 por pagina.
- Enmascarado de documentos financieros: uso de las cabezas de nombre y apellido junto con el juez para reducir falsos positivos sobre numeros de cuenta e identificadores que las reglas marcan como candidatos.
- Despliegue en entornos con CPU y sin GPU: el artefacto int8 de 0,4 GB y ONNX Runtime permiten ejecutarlo en servidores modestos o en el borde, sin acelerador dedicado.
- Filtrado previo en herramientas de DLP (data loss prevention): integracion del modelo en el motor OpenAnonymizer para clasificar candidatos antes de aplicar la redaccion definitiva.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con el motor en modo Strict (reglas + juez + etiquetador de nombres, organizaciones activadas):

| Benchmark | Resultado |
|---|---|
| PrivacyBench v1 (Tonic official scorer, typed, any overlap) | F1 84,8; precision 93,7; recall 77,4 |
| PIIMark v1 dev: recall de nombres | 85,2 % (modo Precise: 54,0 %) |
| PIIMark v1 dev: texto inocuo enmascarado | 11,8 % (datos personales 10,8 %, organizaciones +1,0 pt) |

Latencia en una hebra de CPU (modelo en 4 hebras de ONNX Runtime), p50:

| Entrada | Latencia |
|---|---|
| Mensaje de chat | 4,6 ms |
| Parrafo de 256 tokens | 48 ms |
| Pagina | 111 ms |
| Modo Precise (sin modelo) | 0,02 ms por mensaje de chat |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas generativas, ya que el modelo no las cubre.

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario previsto; el modelo esta pensado para CPU. El artefacto int8 ocupa 0,4 GB en disco y su huella en memoria es del orden de cientos de MB.
- GPU recomendadas: no disponibles ni necesarias; el autor no publica requisitos de GPU. Cualquier GPU con soporte de ONNX Runtime CUDA podria ejecutarlo, pero no hay datos de rendimiento.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos ~1 GB de memoria libre, aunque el despliegue de referencia es en CPU.
- Opciones de despliegue: ONNX Runtime (camino oficial, con 4 hebras de ejecucion en el motor OpenAnonymizer); el autor indica que no es necesario cargar el modelo a mano, sino usar el motor, que descarga los ficheros y verifica su SHA-256. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 4,6 ms por mensaje de chat, 48 ms por parrafo de 256 tokens y 111 ms por pagina en una hebra de CPU. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenAnonymizer model | ~278M (XLM-RoBERTa base, int8) | no disponible | Juez de PII + NER BIO | BSL 1.1 | Hugging Face, ONNX |
| XLM-RoBERTa base | ~278M | 512 tokens | Encoder multilingue generico (fine-tuneable) | MIT | Hugging Face |
| Modelos NER de PII genericos (p. ej. fine-tunes de XLM-R/bert-base sobre datasets PII) | 100M-300M | 512 tokens | NER de PII | variable (MIT, Apache-2.0, CC BY) | Hugging Face |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada: el autor no publica comparaciones directas con otros modelos de anonimizacion, solo con el modo Precise de su propio motor (sin modelo). La diferencia principal frente a un fine-tune NER convencional es la arquitectura de dos tareas con juez de contexto y la licencia BSL 1.1, mas restrictiva que las licencias permisivas habituales en modelos NER.

## Limitaciones y advertencias

- Nombres de empresa de una sola palabra, en minusculas o todo en mayusculas se pierden con frecuencia; el recall de organizaciones en PrivacyBench es bajo segun el autor.
- Nombres en minusculas en texto muy informal se detectan con menos frecuencia que los capitalizados.
- Las organizaciones se reportan siempre, por lo que nombres de empresa cuentan como texto enmascarado aunque sean inocuos (contribuye al 11,8 % de texto inocuo enmascarado en PIIMark dev).
- Las puntuaciones int8 dependen ligeramente del batching; el motor agrupa de forma determinista para mitigar la variacion.
- Licencia BSL 1.1: uso en produccion gratuito solo si el usuario y sus afiliadas tienen menos de 5 M USD de ingresos brutos en los ultimos 12 meses y menos de 5 M USD de financiacion externa desde su constitucion; por encima de cualquiera de los dos umbrales se requiere licencia comercial. El uso no productivo esta permitido para todos. Cada version pasa a Apache-2.0 cuatro anos despues de su primer release publico. Es source-available, no open source.
- Atribuciones adicionales: el modelo deriva de REDACT y se distribuye bajo REDACT Dataset Terms v1.0.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el juez puede clasificar incorrectamente candidatos ambiguos, lo que produce falsos positivos o falsos negativos en la redaccion.
- Cobertura idiomatica no documentada: aunque el backbone es multilingue, no se publican evaluaciones por idioma; el rendimiento fuera del ingles puede degradarse.
- No cubre generacion, razonamiento, codigo ni vision; no debe evaluarse con benchmarks de modelos generativos.
- El modelo depende del motor OpenAnonymizer para su uso previsto; cargarlo de forma aislada requiere respetar la interfaz documentada en `docs/modes.md` del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openanonymizer/openanonymizer-model
- Repositorio del motor OpenAnonymizer: https://github.com/samtin0x/openanonymizer
- Documentacion de modos del motor: `docs/modes.md` en el repositorio anterior
- Modelo base XLM-RoBERTa base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset OpenPII 1M: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1m
- Corpus REDACT: https://github.com/guneeshvats/REDACT-PII-Benchmark
- Terminos del dataset REDACT: https://github.com/guneeshvats/REDACT-PII-Benchmark/blob/main/DATASET_TERMS.md
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Gretel PII masking EN v1: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset Gretel synthetic PII finance multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset MAPA: https://huggingface.co/datasets/joelniklaus/mapa
- Dataset mC4: https://huggingface.co/datasets/allenai/c4
- Modelo gpt-oss-20b: https://huggingface.co/openai/gpt-oss-20b
- Wikidata (licencia): https://www.wikidata.org/wiki/Wikidata:Licensing
- GLEIF (terminos de uso): https://www.gleif.org/en/meta/lei-data-terms-of-use
