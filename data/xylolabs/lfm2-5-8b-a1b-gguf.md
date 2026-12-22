# Xylolabs/LFM2.5-8B-A1B-GGUF

## Resumen

LFM2.5-8B-A1B-GGUF es una cuantizacion en formato GGUF del modelo LFM2.5-8B-A1B de LiquidAI, realizada por Xylolabs con calibracion imatrix. El modelo base es un transformer hibrido de tipo MoE (mezcla de expertos) disenado para despliegue en dispositivo, con 8.300 millones de parametros totales y 1.500 millones activos, lo que le permite mantener un rendimiento competitivo con modelos densos mucho mas grandes mientras reduce el coste computacional por token.

La relevancia de esta version GGUF radica en que facilita la ejecucion local en CPU y GPU de consumo mediante llama.cpp, con cuantizaciones que van desde Q8_0 (9,01 GB) hasta Q2_K (3,37 GB), acompanadas de metricas de divergencia KL frente al modelo en BF16. Esto permite a desarrolladores e investigadores desplegar un modelo de 128.000 tokens de contexto en hardware modesto sin renunciar por completo a la calidad.

El modelo soporta diez idiomas (incluido el espanol), esta orientado a tareas de razonamiento, agentes y encadenamiento de llamadas a herramientas, y se distribuye bajo la licencia LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (18 capas conv double-gated + 6 capas GQA) |
| Parametros totales | 8.300 millones (8.467.856.832 segun metadatos del Hub) |
| Parametros activos | 1.500 millones |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (repo de 55,9 GB con todos los ficheros) |

## Arquitectura y entrenamiento

LFM2.5-8B-A1B emplea una arquitectura hibrida de 24 capas que combina 18 capas convolucionales double-gated con 6 capas de atencion GQA (grouped-query attention). El modelo es de tipo MoE con 8.300 millones de parametros totales y 1.500 millones activos, lo que reduce el coste de inferencia por token frente a un modelo denso equivalente. El vocabulario tiene 128.000 entradas y la ventana de contexto alcanza los 128.000 tokens.

El entrenamiento se realizo con un presupuesto de 38 billones de tokens, seguido de ajuste por refuerzo (RL) para la version reasoning-tuned. La version cuantizada de Xylolabs aplica calibracion imatrix para preservar la calidad en cuantizaciones bajas, y publica metricas de divergencia KL frente al modelo BF16 en WikiText-2, chat y texto reservado, junto con la tasa de acuerdo Top-1 y el numero de respuestas correctas en un conjunto de evaluacion.

## Capacidades

- Generacion de texto en diez idiomas, incluido el espanol.
- Razonamiento y seguimiento de instrucciones complejas, con ajuste por refuerzo.
- Encadenamiento de llamadas a herramientas (tool calling) y comportamiento agentico multi-paso.
- Capacidad de asistente personal en dispositivo, disenado para aplicaciones en tiempo real.
- Inferencia con contexto largo de hasta 128.000 tokens.
- Compatibilidad con llama.cpp, MLX, vLLM y SGLang desde el primer dia.
- Modelo solo de texto (no multimodal).
- Parametros de generacion recomendados: temperature 0,2, top_k 80, repetition_penalty 1,05.

## Casos de uso

- Asistente personal en dispositivo: el modelo puede ejecutarse en portatiles y equipos de escritorio con cuantizaciones Q4_K_M (5,46 GB) o inferiores, gestionando conversaciones multi-turno con hasta 128.000 tokens de contexto sin depender de la nube.
- Automatizacion de agentes con tool calling: su entrenamiento en RL y su capacidad de encadenar llamadas a herramientas lo hacen adecuado para flujos agenticos que consultan APIs, bases de datos o servicios externos en varios pasos.
- Generacion de codigo asistida en local: con soporte para llama.cpp y vLLM, puede integrarse en editores o pipelines de CI/CD para autocompletado y revision de codigo sin enviar datos a terceros.
- Atencion al cliente multilingue: al cubrir diez idiomas, incluido el espanol, puede gestionar conversaciones de soporte en varios idiomas con contexto largo para recordar el historial del cliente.
- Procesamiento de documentos largos: la ventana de 128.000 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos en una sola pasada.
- Despliegue en entornos con memoria limitada: las cuantizaciones Q3_K_M (4,38 GB) y Q2_K (3,37 GB) permiten ejecutar el modelo en GPUs de consumo con 4-6 GB de VRAM, aunque con mayor divergencia respecto al BF16.
- Investigacion y evaluacion de cuantizaciones: el repositorio incluye metricas KL y Top-1 por cuantizacion, util para estudiar el compromiso entre tamano y calidad en modelos MoE hibridos.

## Benchmarks y rendimiento

El autor publica metricas de divergencia KL frente al modelo BF16 medidos con llama.cpp (b13270, `-ngl 99`) en WikiText-2, chat y texto reservado, junto con la tasa de acuerdo Top-1 y el numero de respuestas correctas en un conjunto de evaluacion de 7 preguntas.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 9,01 GB | 0,02599 | 0,02713 | 0,01693 | 0,02335 | 94,02% | 7/7 |
| Q6_K | 7,13 GB | 0,02903 | 0,02842 | 0,01911 | 0,02552 | 93,56% | 7/7 |
| Q5_K_M | 6,45 GB | 0,03700 | 0,03550 | 0,02237 | 0,03163 | 92,80% | 7/7 |
| Q5_K_S | 6,10 GB | 0,04050 | 0,03760 | 0,02556 | 0,03455 | 92,36% | 6/7 |
| Q4_K_M | 5,46 GB | 0,05426 | 0,05405 | 0,04040 | 0,04957 | 90,40% | 6/7 |
| Q4_K_S | 5,15 GB | 0,06347 | 0,06842 | 0,04685 | 0,05958 | 89,73% | 7/7 |
| IQ4_XS | 4,83 GB | 0,07437 | 0,05991 | 0,05708 | 0,06379 | 89,05% | 7/7 |
| Q3_K_M | 4,38 GB | 0,12642 | 0,10229 | 0,10580 | 0,11150 | 85,39% | 7/7 |
| Q3_K_S | 4,04 GB | 0,15861 | 0,12499 | 0,13119 | 0,13826 | 83,61% | 7/7 |
| Q2_K | 3,37 GB | 0,29477 | 0,22801 | 0,27240 | 0,26506 | 77,55% | 7/7 |

Las cuantizaciones por debajo de 4,5 bits por peso (IQ4_XS, Q3_K_M, Q3_K_S, Q2_K) estan marcadas como destinadas a entornos con memoria limitada. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo base incluye una referencia al indice AA-Omniscience de Artificial Analysis, pero sin cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,4 GB (Q2_K) y 9,0 GB (Q8_0) solo para los pesos; anadir margen para la cache KV, que con 128.000 tokens de contexto puede ser considerable.
- GPU recomendadas para cuantizaciones altas: A100, H100 o RTX 4090 con 24 GB para Q8_0 y Q6_K con contexto largo.
- GPU de consumo: Q4_K_M (5,46 GB) y Q4_K_S (5,15 GB) caben en RTX 3060 12 GB, RTX 4070 12 GB y similares; Q3_K_M y Q2_K caben en GPUs de 6-8 GB.
- Despliegue: llama.cpp (soporte nativo GGUF, `llama-cli -hf Xylolabs/LFM2.5-8B-A1B-GGUF:Q4_K_M`), Ollama, vLLM y SGLang (para el modelo base en formato nativo), MLX en Apple Silicon.
- Latencia y throughput: el autor afirma que es el mas rapido de su clase en CPU y GPU, pero no se proporcionan cifras concretas de latencia o tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM2.5-8B-A1B (este, GGUF) | 8,3B total / 1,5B activos | 128.000 | LFM Open License v1.0 | GGUF en Hugging Face |
| LFM2.5-8B-A1B-Base | 8,3B total / 1,5B activos | 128.000 | LFM Open License v1.0 | Formato nativo en Hugging Face |
| Alternativas densas de ~8B | ~8B | variable | variable | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo solo de texto: no soporta vision, audio ni otras modalidades.
- Riesgo de alucinacion: el modelo base incluye el indice AA-Omniscience, que penaliza las respuestas incorrectas, pero no se ofrecen cifras concretas; en produccion conviene validar las salidas.
- Las cuantizaciones bajas (Q3_K_M, Q3_K_S, Q2_K) muestran una divergencia KL notablemente mayor (0,11 a 0,27) y una caida de Top-1 hasta el 77,55% en Q2_K, por lo que no se recomiendan para tareas sensibles a la precision.
- La licencia LFM Open License v1.0 puede imponer restricciones para uso comercial; es necesario revisar el fichero LICENSE antes de desplegar en produccion.
- El contexto de 128.000 tokens incrementa el uso de memoria de la cache KV; en GPUs de consumo puede ser necesario reducir la ventana efectiva.
- El modelo esta disenado para despliegue en dispositivo; su rendimiento en tareas de razonamiento complejo puede ser inferior al de modelos densos mucho mas grandes.
- Los idiomas soportados son diez; no se garantiza un rendimiento uniforme en todos ellos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-8B-A1B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Modelo base (pre-entrenamiento): https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-Base
- Blog de LiquidAI: https://www.liquid.ai/blog/lfm2-5-8b-a1b
- Documentacion: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- LEAP: https://leap.liquid.ai/
- Discord: https://discord.com/invite/liquid-ai
- Evaluacion AA-Omniscience: https://artificialanalysis.ai/evaluations/omniscience
- Paper (arxiv:2511.23404): https://arxiv.org/abs/2511.23404
- Paper (arxiv:2607.15232): https://arxiv.org/abs/2607.15232
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
