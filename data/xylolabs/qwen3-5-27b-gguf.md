# Xylolabs/Qwen3.5-27B-GGUF

## Resumen

Qwen3.5-27B-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo base Qwen/Qwen3.5-27B, publicado por Xylolabs para su uso con llama.cpp. El modelo original, desarrollado por el equipo Qwen de Alibaba, es un transformer denso de aproximadamente 27.320 millones de parametros orientado a generacion de texto conversacional. Esta version cuantizada resuelve el problema practico de ejecutar un modelo de ese tamano en hardware de consumo y estaciones de trabajo, ofreciendo una escalera de cuantizaciones desde Q2_K (10,86 GB) hasta Q8_0 (29,05 GB).

La relevancia de esta publicacion radica en el uso de calibracion imatrix y en la evaluacion sistematica de la degradacion mediante divergencia KL y acuerdo top-1 frente a la referencia BF16. Esto permite elegir la cuantizacion con un compromiso medible entre tamano y fidelidad, algo especialmente util en un modelo de 27B donde cada gigabyte cuenta para encajar en VRAM de 24 GB o 32 GB.

La licencia Apache 2.0 del modelo base facilita su adopcion en entornos comerciales, y el tag endpoints_compatible sugiere compatibilidad con APIs de inferencia estandar. No obstante, la informacion disponible se limita a la model card de la cuantizacion; los detalles de arquitectura interna, contexto nativo y datos de entrenamiento del modelo base no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la del modelo base Qwen3.5-27B; detalles no disponibles) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B es un transformer denso de 27.320 millones de parametros. La model card de la cuantizacion no detalla la arquitectura interna (numero de capas, dimensiones de atencion, tipo de atencion, uso de RoPE u otras innovaciones), por lo que estos datos se consideran no disponibles en la informacion proporcionada. Tampoco se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La aportacion tecnica de esta publicacion es el proceso de cuantizacion: se generan pesos GGUF calibrados con imatrix (matriz de importancia) a partir del checkpoint BF16 identificado como `81a287ca`. La calibracion imatrix permite ponderar la importancia de cada peso durante la cuantizacion, reduciendo la perdida de calidad respecto a una cuantizacion uniforme. La evaluacion se realiza midiendo la divergencia KL media y el acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada (held-out), lo que proporciona una metrica objetiva de fidelidad por cada nivel de cuantizacion.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation y el tag conversational indica uso orientado a dialogo.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.5-27B; no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no lista idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion local con llama.cpp: soportada mediante los ficheros GGUF publicados.
- Compatibilidad con endpoints: el tag endpoints_compatible sugiere integracion con APIs de inferencia estandar.

## Casos de uso

- Asistente conversacional local: desplegando Q4_K_M (16,81 GB) en una RTX 4090 o 3090 con 24 GB de VRAM, se puede ejecutar un asistente multi-turno con 32K de contexto sin depender de servicios en la nube.
- Prototipado en estaciones de trabajo: con Q8_0 (29,05 GB) en una RTX 6000 Ada o H100, se obtiene la maxima fidelidad (98,75% de acuerdo top-1 en WikiText-2) para tareas que requieren alta precision, como generacion de documentacion tecnica.
- Despliegue en Apple Silicon: en un Mac Studio M5 Max con 128 GB de memoria unificada se puede ejecutar Q8_0 con 32K de contexto, util para equipos de desarrollo que trabajan en local.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten a un equipo elegir el nivel de cuantizacion segun su presupuesto de VRAM y su tolerancia a la degradacion, por ejemplo IQ4_XS (15,31 GB, 94,69% top-1) frente a Q4_K_M (16,81 GB, 95,04% top-1).
- Generacion de texto por lotes en servidores: en H100 con 80 GB se puede servir Q8_0 con contexto de 32K, adecuado para tareas de resumen, clasificacion o extraccion sobre documentos largos.
- Integracion en pipelines de CI/CD para pruebas de modelos: al ser GGUF y compatible con llama.cpp, se puede automatizar la carga del modelo en runners con GPU para validar prompts y respuestas antes de desplegar cambios.
- Educacion e investigacion: la licencia Apache 2.0 y la disponibilidad de cuantizaciones ligeras (Q2_K, 10,86 GB) permiten experimentar con un modelo de 27B en hardware modesto.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL media y acuerdo top-1) frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se presentan a continuacion los datos disponibles:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 10,86 GB | 0,124308 | 85,48% | 0,169930 | 83,71% |
| Q3_K_M | 13,50 GB | 0,047392 | 91,00% | 0,055978 | 91,19% |
| IQ4_XS | 15,31 GB | 0,019789 | 94,69% | 0,018885 | 94,09% |
| Q4_K_S | 15,83 GB | 0,021465 | 94,59% | 0,018919 | 94,69% |
| Q4_K_M | 16,81 GB | 0,017850 | 95,04% | 0,015805 | 95,08% |
| Q5_K_M | 19,54 GB | 0,009929 | 96,80% | 0,006036 | 96,73% |
| Q6_K | 22,43 GB | 0,004910 | 97,97% | 0,001987 | 98,05% |
| Q8_0 | 29,05 GB | 0,003554 | 98,75% | 0,000684 | 98,89% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 10,86 GB (Q2_K) hasta 29,05 GB (Q8_0), segun la tabla de ficheros.
- GPU recomendadas segun la model card:
  - RTX 4090 / 3090 (24 GB): Q4_K_M con contexto de 32K.
  - RTX 5090 (32 GB): Q6_K con contexto de 32K.
  - RTX 6000 Ada (48 GB): Q8_0 con contexto de 32K.
  - H100 (80 GB): Q8_0 con contexto de 32K.
  - RTX PRO 6000 (96 GB): Q8_0 con contexto de 32K.
- Cabe en GPU de consumo: si, en RTX 4090, 3090 y 5090 con las cuantizaciones indicadas. En GPUs con menos de 24 GB seria necesario recurrir a Q2_K o Q3_K_M, o a descarga parcial a RAM.
- Apple Silicon: Mac Studio M5 Max (128 GB) ejecuta Q8_0 con 32K de contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y otras herramientas compatibles con GGUF. El tag endpoints_compatible sugiere soporte en servidores de inferencia con API compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion proporcionada no incluye datos de otros modelos comparables (parametros, contexto, benchmarks o licencia) que permitan una comparativa rigurosa. Se indica a continuacion lo que se puede afirmar con los datos disponibles:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Qwen3.5-27B (base) | 27,32B | 32K (segun cuantizacion) | Apache 2.0 | safetensors/BF16 | Referencia de fidelidad para las cuantizaciones |
| Xylolabs Qwen3.5-27B-GGUF | 27,32B | 32K | Apache 2.0 | GGUF | Escalera Q2_K a Q8_0 con imatrix y evaluacion KL |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; se recomienda evaluar el comportamiento en dominios sensibles antes de un despliegue en produccion.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de veracidad en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingue sin validacion previa.
- Contexto: la tabla de hardware indica 32K, pero no se confirma si es el contexto nativo del modelo base ni si se ha validado la calidad en esa longitud.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-27B por si existieran terminos adicionales no reflejados en esta cuantizacion.
- Las cuantizaciones bajas (Q2_K, Q3_K_M) muestran una degradacion medible: Q2_K baja al 85,48% de acuerdo top-1 en WikiText-2 y al 83,71% en held-out, lo que puede afectar a tareas de razonamiento o codigo.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) para estas cuantizaciones; las metricas KL y top-1 miden fidelidad respecto al BF16, no capacidad absoluta.
- El tamano del repositorio es de 143,4 GB, por lo que la descarga completa requiere espacio en disco considerable; se recomienda descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: no se incluye enlace en la informacion proporcionada
- Papers, blogs y demos: no disponibles en la informacion proporcionada
