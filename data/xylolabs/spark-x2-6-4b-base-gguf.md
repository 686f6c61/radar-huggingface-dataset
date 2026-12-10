# Xylolabs/Spark-X2.6-4B-Base-GGUF

## Resumen

Spark-X2.6-4B-Base-GGUF es la version cuantizada en formato GGUF del modelo base XHToken/Spark-X2.6-4B-Base, publicada por Xylolabs para su uso con llama.cpp. Se trata de una escalera de cuantizaciones calibradas con imatrix que abarca desde Q2_K hasta Q8_0, ademas de variantes propias del autor (IQ1_S, IQ2_S e IQ4_NL) pensadas para entornos con memoria limitada. El modelo subyacente es un transformer denso de 4.112.079.360 parametros (aproximadamente 4,1 mil millones).

La relevancia de esta publicacion reside en la documentacion detallada de la degradacion de calidad por cuantizacion: el autor publica divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que permite elegir el nivel de compresion con criterio cuantitativo en lugar de por intuicion. La cuantizacion Q4_K_M, por ejemplo, mantiene un 91,21% de acuerdo top-1 en WikiText-2 con solo 2,60 GB de peso.

El modelo esta liberado bajo licencia Apache 2.0 y esta orientado a generacion de texto conversacional. La model card no especifica la longitud de contexto nativa del modelo base ni los idiomas soportados; la tabla de hardware del autor asume 32K de contexto en todas las configuraciones listadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer denso, sin confirmar en la informacion) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K (segun la tabla de hardware del autor; no confirmado en la model card del base) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ1_S, IQ2_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base XHToken/Spark-X2.6-4B-Base: no se confirma si es un transformer denso clasico, si emplea atencion lineal, decodificacion especulativa u otra innovacion. Lo unico verificable es el recuento de parametros (4.112.079.360) y que se distribuye en safetensors como modelo original y en GGUF como version cuantizada.

El trabajo tecnico documentado en esta publicacion es el proceso de cuantizacion: las cuantizaciones estan calibradas con imatrix (importance matrix) y evaluadas contra una referencia BF16 en GGUF mediante divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada. No se aportan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation y el tag conversational indica uso orientado a dialogo.
- Modelo base (no instruct): al tratarse de la variante Base, no incorpora por si misma un formato de instrucciones ni plantilla de chat; requiere prompt engineering o fine-tuning posterior.
- Tool calling / function calling: no disponible en la informacion.
- Razonamiento multi-paso y agentes: no disponible en la informacion.
- Capacidades multilingues: no disponible; la model card no lista idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Inferencia local: compatible con llama.cpp, lo que permite ejecucion en CPU, GPU y Apple Silicon.

## Casos de uso

- Prototipado rapido en local: con la cuantizacion IQ1_S (1,22 GB) o IQ2_S (1,55 GB) el modelo cabe en equipos con poca memoria, lo que permite validar pipelines de generacion de texto antes de escalar a un modelo mayor.
- Fine-tuning sobre base cuantizada o sobre el modelo original: el tag base_model y la licencia Apache 2.0 permiten adaptar el modelo a dominios concretos (legal, sanitario, tecnico) sin restricciones de uso comercial.
- Generacion de texto en produccion con presupuesto de VRAM ajustado: Q4_K_M ofrece un 91,21% de acuerdo top-1 frente a BF16 con 2,60 GB, un compromiso razonable para servicios con latencia y memoria acotadas.
- Despliegue en Apple Silicon: la tabla de hardware del autor contempla Mac Studio M5 Max con 128 GB ejecutando Q8_0 a 32K de contexto, util para desarrollo y demos sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: los datos de KL y top-1 publicados permiten estudiar el impacto de la cuantizacion en un modelo de 4B y elegir el nivel adecuado segun la tolerancia a la perdida de calidad.
- Generacion de texto conversacional de bajo coste: el tag conversational y el tamano compacto lo hacen apto para chatbots internos o asistentes embebidos donde no se justifica un modelo de mayor escala.
- Base para experimentacion academica: al ser un modelo base pequeno con licencia permisiva, sirve para estudiar tecnicas de prompting, decodificacion o adaptacion sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Prosa reservada KL | Prosa reservada top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,79 GB | 0,342462 | 73,60% | 0,327963 | 72,89% |
| Q3_K_M | 2,17 GB | 0,086883 | 86,20% | 0,073539 | 86,87% |
| IQ4_XS | 2,38 GB | 0,039405 | 90,56% | 0,031179 | 91,35% |
| Q4_K_S | 2,43 GB | 0,037025 | 90,67% | 0,031269 | 91,32% |
| Q4_K_M | 2,60 GB | 0,032443 | 91,21% | 0,026768 | 92,02% |
| Q5_K_M | 2,98 GB | 0,010625 | 94,84% | 0,007802 | 95,36% |
| Q6_K | 3,38 GB | 0,005166 | 96,63% | 0,002594 | 97,25% |
| Q8_0 | 4,38 GB | 0,001883 | 98,44% | 0,000674 | 98,93% |

Las variantes IQ1_S (1,22 GB, 2,373 bpw), IQ2_S (1,55 GB, 3,018 bpw) e IQ4_NL (2,476 GB, 4,818 bpw) figuran como pendientes de evaluacion ("pending") en la model card.

## Requisitos de hardware

- VRAM estimada: desde 1,22 GB (IQ1_S) hasta 4,38 GB (Q8_0) solo para pesos; hay que sumar la memoria del contexto KV cache, que a 32K puede ser significativa.
- GPU recomendadas por el autor: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB), todas con Q8_0 y 32K de contexto.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 8 GB o mas puede ejecutar Q4_K_M o Q8_0; las variantes IQ1_S e IQ2_S estan pensadas para equipos con memoria muy limitada.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por compatibilidad de formato GGUF, tambien Ollama y otros runners basados en llama.cpp. Los tags endpoints_compatible e imatrix aparecen en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion disponible no incluye comparaciones con otros modelos. Como referencia de categoria, el modelo se situaria en el segmento de transformers densos de 4B parametros con licencia permisiva (tipo Llama 3.2 3B, Qwen2.5 3B o Gemma 2 2B), pero no se aportan datos de rendimiento que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| Spark-X2.6-4B-Base | 4,11B | 32K (segun autor) | Apache 2.0 | Si |
| Alternativas de 3-4B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones de forma nativa ni tiene plantilla de chat; usarlo como asistente requiere prompting especifico o fine-tuning.
- La model card no documenta sesgos conocidos, composicion del dataset ni evaluaciones de seguridad; no hay garantias sobre comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos de lenguaje; sin benchmarks publicados no se puede acotar su magnitud.
- Idiomas soportados no declarados: no se puede asumir un rendimiento multilingue equilibrado.
- La longitud de contexto de 32K aparece solo en la tabla de hardware del autor; no esta confirmada en la model card del modelo base.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ1_S, IQ2_S) degradan la calidad de forma notable y el propio autor las recomienda solo para entornos con memoria limitada; ademas figuran como pendientes de evaluacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base XHToken/Spark-X2.6-4B-Base antes de desplegar en produccion.
- Fecha de creacion del repositorio: 2026-12-03; el modelo es reciente y carece de validacion independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Repositorio del autor (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
