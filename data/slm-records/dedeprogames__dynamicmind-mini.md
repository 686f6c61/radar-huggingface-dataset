# SLM-Records/DedeProGames__DynamicMind-Mini

## Resumen

DynamicMind-Mini es un modelo de lenguaje decoder-only de muy pequeno tamano (8.884.992 parametros) desarrollado por SLM-Records, entrenado sobre una mezcla de FineWeb-Edu, SmolLM-Corpus y FineMath. Su arquitectura es un decoder estilo Llama personalizado, heredado de MiniBananaMind-v4-9M, con 9 capas, hidden size de 256 y una longitud de contexto de 1.024 tokens. Incorpora un tokenizer BPE byte-level propio de 8.192 tokens con tokenizacion digit-aware, que mantiene los digitos como tokens independientes para evitar que los numeros colapsen en tokens compuestos.

El modelo resuelve un caso de uso muy especifico: experiments de lenguajes pequenos de bajo coste computacional, prototipado educativo e investigacion sobre tokenizacion numerica. Con menos de 9 millones de parametros, esta disenado para ejecutarse practicamente en cualquier hardware, incluido CPU, y sirve como base para estudiar dinamicas de entrenamiento y tokenizacion especializada en vez de como asistente de uso general.

Su relevancia actual radica en que el ecosisistema de SLMs extremadamente pequenos esta creciendo y la tokenizacion digit-aware es una linea de trabajo activa para mejorar tareas aritmeticas en modelos diminutos. La licencia Apache 2.0 y el formato safetensors lo hacen facil de inspeccionar y redistribuir. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, no se ha publicado pipeline asociado ni datos de benchmarks ni card de idiomas, por lo que debe tratarse como un artefacto experimental con validacion pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only estilo Llama personalizada (custom code) |
| Parametros totales | 8.884.992 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite las cuantizaciones que implemente el codigo personalizado, no documentadas) |
| Idiomas soportados | no disponibles (la card no declara idiomas; los datasets de entrenamiento son predominantemente en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Detalles arquitectonicos declarados en la model card: 9 capas, hidden size 256, intermediate size 768, 8 cabezas de atencion, 2 KV heads (GQA), vocabulario de 8.192 tokens, embeddings de entrada y salida atados (tied), y tokenizer BPE byte-level digit-aware where los digitos 0-9 ocupan los IDs 9 a 18 del vocabulario.

## Arquitectura y entrenamiento

DynamicMind-Mini es un transformer decoder-only con atencion de tipo decoder causal. La configuracion concreta es 9 capas, hidden size 256, intermediate size 768 (ratio de expansion 3x), 8 heads con 2 KV heads (GQA 4:1), vocab 8.192 y embeddings atados. Usa una arquitectura personalizada basada en MiniBananaMind-v4-9M, lo que obliga a cargar el modelo con `trust_remote_code=True` y un codigo Python remoto especifico. El contexto maximo es de 1.024 tokens.

Segun la model card, los datos de entrenamiento son FineWeb-Edu, SmolLM-Corpus y FineMath; no se reportan numero de tokens, composicion exacta del dataset, hiperparametros, ni si hubo fases de post-entrenamiento tipo SFT, RLHF o DPO. La innovacion tecnica mas destacada es el tokenizer: un BPE byte-level de 8.192 tokens con tokenizacion digit-aware, donde los digitos quedan como tokens separados (IDs 9-18) en lugar de fusionarse en tokens numericos grandes. Este diseno busca favorecer el razonamiento aritmetico y la representacion de numeros en modelos muy pequenos. No constan tecnicas de decodificacion especulativa, atencion linear ni arquitecturas hibridas SSM.

## Capacidades

- Generacion de texto autoregresiva con contexto de 1.024 tokens.
- Prediccion y continuacion de texto en el dominio de los datasets de entrenamiento (web educativa, corpus SmolLM y matematicas).
- Tokenizacion digit-aware que representa cada digito como token separado, pensada para facilitar operaciones numericas.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No consta capacidad multilingue declarada; los datos de entrenamiento son mayoritariamente en ingles.
- No consta modo de pensamiento (think), vision ni audio.
- Modelo de base: no se documenta ajuste de instrucciones ni formato de chat.

## Casos de uso

- Investigacion sobre tokenizacion numerica: el tokenizer digit-aware con IDs 9-18 para los digitos permite estudiar si separar cifras mejora tareas aritmeticas en modelos de menos de 10M de parametros, en comparacion con tokenizers que fusionan numeros.
- Prototipado educativo: con 8.884.992 parametros y contexto de 1.024 tokens, cabe en CPU y puede usarse en entornos de formacion para explicar como se entrena y evalúa un transformer causal sin coste GPU.
- Pruebas de pipeline de transformers con custom code: sirve para validar la carga con `trust_remote_code=True`, con `AutoTokenizer` y `AutoModelForCausalLM`, antes de pasar a modelos mayores.
- Experimentos de continuacion de texto en ingles sobre dominios educativos y matematicos, dado que FineWeb-Edu, SmolLM-Corpus y FineMath son los datasets de entrenamiento.
- Bases para ablations y scaling studies: el modelo es una referencia minima (9 capas, hidden size 256) para comparar variaciones de tokenizer o de ratio de expansion sin grandes presupuestos.
- Generacion de datos sinteticos a debatir: su ventana de 1.024 tokens y su tamano lo hacen util solo para continuaciones cortas; no apto para generacion de documentos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 MB en bf16/fp16 (8.884.992 parametros x 2 bytes) mas estado de KV cache y overhead. En la practica cabe en cualquier GPU o CPU.
- GPU recomendadas: no se necesita GPU dedicada; cualquier GPU consumer (RTX 4090, RTX 3060, etc.) o incluso una CPU moderna es suficiente. Tambien en A100/H100 si se usa como prueba de compatibilidad o en lotes grandes.
- Cabe en consumer GPU: si, en todas, incluido hardware integrado.
- Opciones de despliegue: transformers con `trust_remote_code=True` (documentado en la card). No consta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura es personalizada y no se han publicado conversiones GGUF ni configuraciones de servidor.
- Latencia y throughput estimados: no disponibles; con este tamano la latencia sera minima, pero no hay datos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DynamicMind-Mini (SLM-Records) | 8.884.992 | 1.024 | Apache 2.0 | Baseline de comparacion; custom code |
| MiniBananaMind-v4-9M (BananaMind) | no disponible | no disponible | no disponible | Arquitectura de la que deriva; mismo tokenizer digit-aware de 8k |
| No disponible | — | — | — | No se dispone de datos de otros SLMs comparables en la informacion proporcionada. |

## Limitaciones y advertencias

- Tamano extremadamente reducido (8,9M de parametros): la calidad de generacion sera muy limitada y no comparable con modelos de miles de millones de parametros.
- Contexto de 1.024 tokens: insuficiente para conversaciones largas, documentos o agentes con historial extenso.
- La model card no declara idiomas, por lo que no hay garantia de soporte fuera del ingles de los datasets de entrenamiento.
- Riesgo de alucinacion alto en proporción a su tamano; no apto para uso en produccion sin mucha supervisacion.
- Requiere `trust_remote_code=True`: ejecuta codigo remoto del autor del repositorio, lo que supone un riesgo de seguridad en entornos sensibles.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin copyleft, pero el uso debe cumplir tambien las condiciones de los datasets de entrenamiento (FineWeb-Edu, SmolLM-Corpus, FineMath) y del repositorio original de arquitectura.
- Sin benchmarks publicados, sin pipeline asignado, 0 descargas y 0 likes: estado experimental, no validado por la comunidad.
- No se documentan fases de post-entrenamiento (SFT, RLHF, DPO): no se espera comportamiento de instrucciones ni de chat.
- El codigo de arquitectura es personalizado; la compatibilidad con futuras versiones de transformers no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/DedeProGames__DynamicMind-Mini
- Referencia de arquitectura (MiniBananaMind-v4-9M): https://huggingface.co/BananaMind/MiniBananaMind-v4-9M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolLM-Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
