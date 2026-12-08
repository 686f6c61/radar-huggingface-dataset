# openanonymizer/openanonymizer-model

## Resumen

OpenAnonymizer model es el componente de aprendizaje automatico que impulsa el modo Full del motor OpenAnonymizer, una herramienta source-available para detectar y enmascarar datos personales (PII) en texto. Lo desarrolla el equipo de openanonymizer y se distribuye como un unico grafo ONNX derivado de XLM-RoBERTa-base, cuantizado a int8, con 278 millones de parametros aproximados y ventana de contexto de 512 tokens heredada del modelo base.

El modelo resuelve un problema concreto: reducir los falsos positivos de un sistema basado en reglas. En lugar de marcar cualquier numero o identificador como PII, incorpora una cabeza clasificadora (judge) que decide si un candidato detectado por las reglas es realmente dato personal en su contexto, y una cabeza de etiquetado de nombres (name tagger) con cuatro etiquetas BIO sobre nombres propios, apellidos, organizaciones y localizaciones. Ambas tareas comparten embeddings y las cuatro primeras capas del transformer.

Es relevante porque ofrece una alternativa ligera y desplegable en CPU para anonimizacion en tiempo real: 4,6 ms por mensaje de chat y 111 ms por pagina en un solo hilo de CPU, con un F1 de 84,8 en PrivacyBench v1 y un recall de nombres del 84,4 % en PIIMark v1. La licencia Business Source License 1.1 limita el uso comercial gratuito a organizaciones por debajo de 5 millones de dolares de ingresos y financiacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder XLM-RoBERTa-base con dos cabezas (clasificador judge de 2 clases y tagger BIO de 12 etiquetas) sobre ramas parcialmente compartidas |
| Parametros totales | Aproximadamente 278 M (XLM-RoBERTa-base); el repositorio ocupa 0,4 GB en int8 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de XLM-RoBERTa-base) |
| Tipos de cuantizacion | int8 dinamica (ONNX Runtime), opset 17 |
| Idiomas soportados | Multilingue (heredado del tokenizer XLM-R); el entrenamiento se centra en datos en ingles y multilingues de PII |
| Licencia | Business Source License 1.1 (limitaciones comerciales; cada version pasa a Apache-2.0 cuatro anos despues) |
| Formato de pesos | ONNX (`model_int8.onnx`), mas `tokenizer.json` y `config.json` |
| Entrada adicional | Escalar `task` obligatorio: 0 = judge, 1 = tagger |
| Salidas | `judge_logits` [batch, 2] y `token_logits` [batch, tokens, 12] |
| Libreria | onnx (ONNX Runtime) |

## Arquitectura y entrenamiento

El modelo es una red XLM-RoBERTa-base con dos tareas que comparten los embeddings y las cuatro primeras capas. La cabeza judge es un clasificador de secuencia que emite `judge_logits` de dimension 2 y decide si un candidato propuesto por las reglas es PII en contexto. La cabeza name tagger es una rama de 8 capas con cuatro cabezas BIO (nombre de pila, apellido, organizacion y localizacion) que emite `token_logits` de dimension 12. Un escalar de entrada `task` selecciona la ruta, de modo que cada llamada ejecuta solo las capas necesarias.

El entrenamiento se hizo en dos fases. La ruta judge se mantiene bit-identica a la que ya usaba el motor, con etiquetas generadas por gpt-oss-20b y datos de OpenPII 1M (subconjunto de validacion, CC BY 4.0), el corpus REDACT (excluyendo su test sample1000) y unas 1.400 muestras de mC4. La rama name tagger se entreno despues con el judge congelado, usando el split de entrenamiento de OpenPII 1M, Nemotron-PII de NVIDIA, Gretel PII masking EN v1 y Gretel synthetic PII finance multilingual, MAPA, y textos sinteticos propios (plantillas, chats y correos, en parte generados con gpt-oss-20b) rellenados con nombres de Wikidata, GLEIF y nombres de bebes del Social Security estadounidense. No se uso nada de PrivacyBench ni de PIIMark en entrenamiento: cada texto se filtro contra ambos conjuntos por coincidencia exacta, plantilla, MinHash y solapamiento de 8 palabras, y los umbrales se ajustaron solo sobre el split dev de PIIMark.

## Capacidades

- Deteccion de PII en texto: identificadores, numeros, IDs y palabras adyacentes a nombres, con juicio contextual para descartar falsos positivos de las reglas.
- Etiquetado de entidades de nombre: nombre de pila, apellido, organizacion y localizacion (las localizaciones se entrenan pero no se reportan en el motor).
- Clasificacion binaria contextual (judge) sobre candidatos generados por reglas.
- Anonimizacion y redaccion como parte del pipeline del motor OpenAnonymizer (modo Full).
- Procesamiento multilingue gracias al tokenizer XLM-R.
- Inferencia en CPU con latencia baja: 4,6 ms por mensaje de chat, 48 ms por parrafo de 256 tokens y 111 ms por pagina.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento; es un modelo discriminativo de token-classification, no generativo.

## Casos de uso

- Anonimizacion de logs y mensajes de chat en produccion: el modelo procesa cada mensaje en 4,6 ms en CPU y permite enmascarar nombres y organizaciones antes de persistir los registros, sin depender de GPU.
- Redaccion de documentos antes de enviarlos a terceros: con 111 ms por pagina, se puede integrar en un pipeline de preprocesado que elimine PII de contratos o informes en lote.
- Cumplimiento de RGPD en atencion al cliente: el judge contextual reduce los falsos positivos sobre numeros de pedido o identificadores internos que no son datos personales, algo que un sistema puramente basado en reglas no distingue.
- Preprocesado para entrenamiento de modelos: filtrar PII de corpus multilingues antes de usarlos en fine-tuning, aprovechando el soporte de XLM-R y el recall de nombres del 84,4 %.
- Enmascarado en herramientas internas de soporte: integrado en el motor, anonimiza conversaciones de empleados (chats de trabajo) antes de almacenarlas o analizarlas.
- Deteccion de organizaciones en textos financieros: las cabezas BIO incluyen organizacion y se entrenaron con el dataset sintetico de finanzas de Gretel, util para redactar nombres de empresas en documentacion sensible.
- Despliegue en entornos sin GPU: al ser ONNX int8 y ejecutarse en CPU con 4 hilos de ONNX Runtime, encaja en contenedores ligeros o funciones serverless con requisitos de latencia estrictos.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| PrivacyBench v1 (Tonic official scorer, typed, any overlap) | F1 84,8, precision 93,7, recall 77,4 |
| PIIMark v1 test (80.575 items): recall estructurado | 91,8 %, con 13,0 % de items inocuos enmascarados |
| PIIMark v1 test: recall de nombres | 84,4 % (modo Fast sin modelo: 49,5 %) |
| PIIMark v1 dev: recall de nombres | 85,2 % (Fast: 54,0 %) |
| PIIMark v1 dev: texto inocuo enmascarado | 11,8 % (datos personales 10,8 %, organizaciones +1,0 pt) |
| Latencia p50 en un hilo de CPU (modelo en 4 hilos de ONNX Runtime) | 4,6 ms mensaje de chat; 48 ms parrafo de 256 tokens; 111 ms pagina |
| Latencia modo Fast (sin modelo) | 0,02 ms por mensaje de chat |

No se han publicado comparaciones directas con otros modelos de deteccion de PII en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo corre en CPU. El repositorio pesa 0,4 GB en int8, por lo que la RAM necesaria es inferior a 1 GB.
- GPU recomendadas: no aplica; si se desea acelerar, cualquier GPU compatible con ONNX Runtime (por ejemplo, RTX 4090, A100, H100) puede ejecutar el grafo, pero el diseno esta orientado a CPU.
- Cabe en cualquier equipo consumer: portatiles, contenedores pequenos y funciones serverless.
- Opciones de despliegue: ONNX Runtime (formato nativo), integracion a traves del motor OpenAnonymizer. No se distribuyen pesos en GGUF, safetensors ni formatos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 4,6 ms por mensaje de chat, 48 ms por parrafo de 256 tokens y 111 ms por pagina en un hilo de CPU con 4 hilos de ONNX Runtime; el modo Fast sin modelo baja a 0,02 ms por mensaje.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| OpenAnonymizer model | ~278 M (XLM-R base) | 512 tokens | Judge contextual + NER BIO de PII | BSL 1.1 | ONNX int8 |
| Microsoft Presidio (analyzer) | Depende del modelo NER subyacente | Depende del modelo | Reglas + NER | MIT (herramienta) | Diversos |
| Modelos NER de PII tipo XLM-R fine-tuned | ~278 M | 512 tokens | Token classification pura | Variable | safetensors / ONNX |

No se dispone de resultados de benchmarks comparativos directos con estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Nombres de empresa de una sola palabra, en minusculas o todo en mayusculas se pierden con frecuencia; el recall de organizaciones en PrivacyBench es bajo.
- Nombres en minusculas dentro de texto muy informal se detectan con menos frecuencia que los capitalizados.
- Las organizaciones se reportan siempre, de modo que nombres de empresa cuentan como texto enmascarado aunque sean inocuos, lo que eleva la tasa de falsos positivos sobre texto no sensible.
- Las puntuaciones int8 dependen ligeramente del batching; el motor agrupa de forma determinista para evitarlo, pero una integracion propia debe replicar ese comportamiento.
- Licencia BSL 1.1: el uso en produccion es gratuito solo si la organizacion y sus afiliadas facturan menos de 5 millones de dolares en los ultimos 12 meses y han recibido menos de 5 millones de financiacion externa desde su constitucion; por encima de cualquiera de los dos umbrales se requiere licencia comercial. El uso no productivo esta permitido para todos.
- El modelo deriva de REDACT y se distribuye bajo los REDACT Dataset Terms v1.0; conviene revisar esas condiciones adicionales.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de clasificacion erronea (falsos positivos y negativos) en contextos alejados de la distribucion de entrenamiento.
- Cobertura limitada a las categorias entrenadas (nombres, apellidos, organizaciones, localizaciones y juicio sobre candidatos); no detecta por si mismo otros tipos de PII sin el soporte de reglas del motor.
- No es un modelo generativo: no admite instrucciones, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openanonymizer/openanonymizer-model
- Dataset PIIMark v1: https://huggingface.co/datasets/openanonymizer/piimark
- Dataset OpenPII 1M (Ai4Privacy): https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1m
- Corpus REDACT: https://github.com/guneeshvats/REDACT-PII-Benchmark
- Terminos del dataset REDACT: https://github.com/guneeshvats/REDACT-PII-Benchmark/blob/main/DATASET_TERMS.md
- Dataset Nemotron-PII (NVIDIA): https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Gretel PII masking EN v1: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset Gretel synthetic PII finance multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset MAPA: https://huggingface.co/datasets/joelniklaus/mapa
- Dataset mC4: https://huggingface.co/datasets/allenai/c4
- Modelo gpt-oss-20b: https://huggingface.co/openai/gpt-oss-20b
- Modelo base XLM-RoBERTa base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset synthetic messages: https://huggingface.co/datasets/openanonymizer/openanonymizer-synthetic-messages-v1
- Dataset casual chat: https://huggingface.co/datasets/openanonymizer/openanonymizer-casual-chat-v1
- Dataset LLM workplace chat: https://huggingface.co/datasets/openanonymizer/openanonymizer-llm-chat-v1
- Dataset case-augmented NER: https://huggingface.co/datasets/openanonymizer/openanonymizer-case-augmented-v1
- Receta de entrenamiento: https://huggingface.co/datasets/openanonymizer/openanonymizer-training-recipe
- Wikidata (licencia): https://www.wikidata.org/wiki/Wikidata:Licensing
- GLEIF (terminos de uso): https://www.gleif.org/en/meta/lei-data-terms-of-use
