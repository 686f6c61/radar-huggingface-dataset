# Xylolabs/Spark-X2.6-4B-GGUF

## Resumen

Spark-X2.6-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo base XHToken/Spark-X2.6-4B, publicada por Xylolabs para su uso con llama.cpp. El modelo original cuenta con 4.112.079.360 parametros (aproximadamente 4,1 mil millones) y esta pensado para generacion de texto conversacional. Esta version GGUF resuelve el problema de desplegar el modelo en hardware de consumo y estaciones de trabajo sin necesidad de GPUs de datacenter, manteniendo una fidelidad medible frente a la referencia BF16.

La relevancia de esta publicacion radica en su escalera de cuantizaciones calibradas con imatrix, que va desde Q2_K (1,79 GB) hasta Q8_0 (4,38 GB), acompanada de una evaluacion cuantitativa de divergencia KL y acuerdo top-1 frente al modelo de referencia. Esto permite a los desarrolladores elegir el punto de equilibrio entre tamano y calidad con datos objetivos, algo que no siempre se publica en las distribuciones GGUF.

La model card indica soporte de contexto de hasta 32K tokens segun la tabla de hardware, y el modelo se distribuye bajo licencia Apache 2.0, lo que facilita su adopcion en entornos comerciales. No se detalla en la informacion disponible la arquitectura interna del modelo base ni la composicion de sus datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, no confirmado) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base XHToken/Spark-X2.6-4B (tipo de transformer, atencion, posibles componentes MoE o hibridos). Lo que si se documenta es el proceso de cuantizacion: las versiones GGUF han sido calibradas con imatrix, una tecnica que ajusta los factores de cuantizacion por capa usando estadisticas de activaciones, lo que mejora la fidelidad respecto a cuantizaciones sin calibracion.

La evaluacion publicada compara cada cuantizacion contra una referencia BF16 en GGUF sobre WikiText-2 y prosa reservada, midiendo divergencia KL media y acuerdo top-1. No se aportan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (text-generation) y la etiqueta "conversational".
- Despliegue local mediante llama.cpp, incluida la ejecucion directa desde Hugging Face con llama-cli.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en una RTX 4090 o 3090 con 24 GB usando Q8_0 y contexto de 32K, lo que permite mantener conversaciones multi-turno con historial extenso sin depender de servicios en la nube.
- Prototipado en estaciones de trabajo sin GPU dedicada: con la cuantizacion Q4_K_M (2,60 GB) el modelo cabe en equipos con poca VRAM o incluso en CPU mediante llama.cpp, facilitando pruebas rapidas de ideas.
- Generacion de texto en aplicaciones de escritorio: al ser un GGUF de 4B, puede integrarse en herramientas de escritorio o plugins que requieran inferencia local con baja latencia y sin conexion.
- Despliegue en Mac Studio: la model card contempla Mac Studio M5 Max con 128 GB, lo que permite usar Q8_0 con contexto completo en entornos de desarrollo sobre Apple Silicon.
- Evaluacion comparativa de cuantizaciones: la tabla de divergencia KL y acuerdo top-1 permite a equipos de investigacion seleccionar la cuantizacion optima para su presupuesto de memoria con criterios medibles.
- Servicio de generacion de texto de bajo coste: al ser Apache 2.0 y ligero, puede alojarse en un endpoint compatible para tareas de generacion de texto a escala moderada con coste de infraestructura reducido.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Lo que si se publica es la fidelidad de cada cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,79 GB | 1,292075 | 54,30% | 0,666725 | 61,87% |
| Q3_K_M | 2,17 GB | 0,362804 | 73,64% | 0,167681 | 80,58% |
| IQ4_XS | 2,38 GB | 0,157157 | 82,26% | 0,081486 | 86,17% |
| Q4_K_S | 2,43 GB | 0,166996 | 81,89% | 0,075683 | 86,85% |
| Q4_K_M | 2,60 GB | 0,178509 | 81,69% | 0,067742 | 87,36% |
| Q5_K_M | 2,98 GB | 0,063557 | 89,09% | 0,024266 | 92,50% |
| Q6_K | 3,38 GB | 0,021499 | 93,73% | 0,008334 | 95,35% |
| Q8_0 | 4,38 GB | 0,005506 | 97,08% | 0,002338 | 97,86% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde aproximadamente 2 GB para Q2_K hasta unos 4,4 GB para Q8_0 solo en pesos; el contexto de 32K anade memoria para la cache KV.
- GPU recomendadas segun la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 8 GB o mas puede ejecutar Q4_K_M o Q5_K_M; con 24 GB se usa Q8_0 con contexto completo.
- Apple Silicon: Mac Studio M5 Max (128 GB) con Q8_0 y 32K de contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por el formato GGUF cualquier frontend compatible como Ollama o interfaces basadas en llama.cpp. Tambien se indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas del modelo base ni de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel de formato y categoria, esta distribucion GGUF de 4B compite con otras cuantizaciones GGUF de modelos de ~4B en llama.cpp, pero no se aportan cifras que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; se recomienda evaluar el comportamiento en dominios sensibles antes de produccion.
- Riesgo de alucinacion inherente a modelos de generacion de texto de este tamano; no hay datos de evaluacion de veracidad.
- Idiomas soportados no especificados: el rendimiento multilingue es incierto.
- Las cuantizaciones bajas (Q2_K, Q3_K_M) muestran una fidelidad notablemente inferior (top-1 del 54,30% y 73,64% en WikiText-2 respectivamente); para produccion se recomienda Q5_K_M o superior.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base XHToken/Spark-X2.6-4B mantenga la misma licencia y no imponga restricciones adicionales.
- No hay informacion sobre tool calling, agentes ni modo de razonamiento, por lo que no debe asumirse su soporte en produccion.
- El contexto de 32K se indica en la tabla de hardware; no se confirma en las especificaciones del modelo base.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
