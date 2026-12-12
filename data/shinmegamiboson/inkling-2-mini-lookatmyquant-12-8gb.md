# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-12.8GB es una cuantizacion post-entrenamiento del modelo thinkingmachines/Inkling-2-Mini, un transformer de tipo mixture-of-experts (MoE) con 26.400 millones de parametros totales y 5.400 millones activos, distribuidos en 48 visitas logicas de capa. El modelo base lo desarrolla Thinking Machines y esta especializado en generacion de texto con torre de vision. Esta version la publica el usuario shinmegamiboson bajo el metodo LookAtMyQuant v4, que compila los pesos nativos BF16 (18,89 GB) a 12,739 GB manteniendo la torre de vision intacta en BF16 (636,6 MB), con un total de 13,375 GB en disco.

El interes de esta ficha es practico: permite ejecutar un MoE de 26B con vision en GPUs de consumo de 16 GB o en Apple Silicon, con una divergencia KL de 0,0159 nats/token en 13 idiomas frente al profesor BF16 original. Incorpora decodificacion especulativa sin perdida mediante un drafter DSpark de 4 bits de 179 MB, y el metodo de cuantizacion asigna anchos de bit de forma conjunta entre embeddings, proyecciones de atencion, cabeza de salida y buckets de expertos bajo un limite exacto de bytes.

La relevancia actual radica en que reduce en un 24% la divergencia KL en 13 idiomas respecto a la build v5 anterior con el mismo limite de bytes, y elimina por completo el adaptador de steering de 121,8 MB. Es una opcion realista para desplegar un modelo con capacidad de razonamiento y tool calling en hardware modesto, aunque la licencia del modelo base no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle recurrente (24 capas fisicas, 48 visitas logicas) |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 5.400 millones (5,4B) por token |
| Longitud de contexto | no disponible (la evaluacion menciona recall multi-needle a 16K) |
| Tipos de cuantizacion | LookAtMyQuant v4 (3,91 bits/parametro de texto), NVFP4 nativo en buckets de expertos sensibles, BF16 en torre de vision |
| Idiomas soportados | Ingles y multilingue (13 idiomas en la calibracion) |
| Licencia | no disponible |
| Formato de pesos | Formato propietario de la libreria `trellis` / `lookatmyquant` (no safetensors ni GGUF estandar) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 26,4B de parametros totales y 5,4B activos, organizado en un bucle recurrente de 24 capas fisicas que se visitan 48 veces (tres pasadas por las capas 6 a 17). Esta estructura de "layer visits" es la que justifica el conteo de 48 visitas logicas y explica por que el numero de parametros activos por token es relativamente bajo respecto al total. Incluye una torre de vision separada de 636,6 MB en BF16.

La cuantizacion LookAtMyQuant v4 se aplica en un solo paso sobre una libreria candidata compartida de 24 capas y 48 visitas, calibrada con secuencias verificadas contra fugas de datos de prosa en ingles, codigo, 13 idiomas y trazas de razonamiento on-policy. En la pasada recurrente, cada capa fisica acumula curvatura de Hessian a lo largo de sus tres visitas en lugar de aproximarla solo desde la primera. La optimizacion Rate-Constrained Optimization multi-visita asigna anchos de bit de forma conjunta entre embeddings, proyecciones de atencion, cabeza de salida y buckets de expertos bajo un limite exacto de bytes de texto. La innovacion destacable es la decodificacion especulativa sin perdida con el drafter DSpark de 4 bits (179 MB), que acelera la generacion manteniendo la distribucion del profesor.

## Capacidades

- Generacion de texto en ingles y multilingue (13 idiomas calibrados).
- Razonamiento de cadena larga con modo de pensamiento de alto esfuerzo (hasta 8.192 tokens de techo en la evaluacion).
- Generacion de codigo, con divergencia KL de 0,0344 nats/token en la clase code, la mas baja de las seis clases evaluadas.
- Tool calling y function calling, con divergencia KL de 0,1036 nats/token en la clase tools (la mas alta, lo que indica mayor degradacion relativa).
- Razonamiento agentico multi-paso (clase agentic con KL de 0,0822).
- Vision: torre BF16 intacta con 4/4 en preguntas visuales de la evaluacion.
- Recuperacion de contexto largo: 16/16 en recall multi-needle a 16K.
- Decodificacion especulativa opcional mediante drafter DSpark de 4 bits.
- Ejecucion en Apple Silicon (MLX) y NVIDIA CUDA.

## Casos de uso

- Razonamiento matematico en produccion: con MATH-500 al 77,5% y AIME al 48,3% en la build de 5,4 GB, el modelo sirve para resolver problemas paso a paso en asistentes educativos o validacion de calculos, activando el modo de pensamiento de alto esfuerzo.
- Generacion de codigo en pipelines de CI/CD: la clase code presenta la menor divergencia KL (0,0344), por lo que el modelo es adecuado para autocompletado, generacion de tests y revision de parches donde la fidelidad al comportamiento del profesor es critica.
- Agentes con tool calling: soporta function calling y razonamiento multi-paso; conviene monitorizar la calidad porque la clase tools es la que mas degradacion sufre (KL 0,1036) y puede requerir validacion adicional de argumentos.
- Analisis de documentos con imagenes: la torre de vision BF16 intacta permite responder preguntas sobre capturas, diagramas o formularios sin perdida de calidad visual, con 4/4 en la evaluacion visual.
- Procesamiento de contexto largo: el recall 16/16 a 16K lo hace apto para resumir contratos, informes o hilos de conversacion extensos, aunque la longitud maxima de contexto no esta documentada.
- Despliegue en estaciones de trabajo con GPU de 16 GB: con 13,375 GB en disco y soporte de KV cache en dos niveles (k2v1) cuando la memoria es ajustada, cabe en GPUs de consumo de 16 GB o superiores.
- Asistencia multilingue: con 13 idiomas calibrados y KL de 0,0159 nats/token, es util para atencion al cliente o traduccion asistida en entornos con varios idiomas, aunque el rendimiento por idioma individual no esta desglosado.

## Benchmarks y rendimiento

Divergencia KL frente al profesor BF16 sin tocar (nats/token, menor es mejor):

| Build | Tamano texto (GB) | Bits/parametro | KL ingles general | KL 13 idiomas | KL plantillas 6 clases | KL thinking held-out |
|---|---:|---:|---:|---:|---:|---:|
| Profesor BF16 original | 18,89 | 5,80 | 0,0000 | 0,0000 | 0,0000 | 0,0000 |
| Este fichero (12,8 GB) | 12,739 | 3,91 | 0,0106 | 0,0159 | 0,0597 | 0,0101 |
| LookAtMyQuant 11,2 GB | 11,159 | 3,42 | 0,0166 | 0,0243 | 0,0741 | 0,0151 |
| LookAtMyQuant 8,9 GB | 8,849 | 2,72 | 0,0348 | 0,0497 | 0,0930 | 0,0296 |
| LookAtMyQuant 5,4 GB | 5,378 | 1,65 | 0,1169 | 0,1657 | 0,1591 | 0,1107 |
| LookAtMyQuant 4,7 GB | 4,716 | 1,45 | 0,1735 | 0,2518 | 0,1987 | 0,1506 |
| LookAtMyQuant 3,9 GB | 3,846 | 1,18 | 0,2590 | 0,3935 | 0,2467 | 0,2469 |

KL por clase de chat en la build de 12,8 GB:

| Clase | KL (nats/token) |
|---|---:|
| Media 6 clases | 0,0597 |
| Reasoning | 0,0372 |
| Multilingual | 0,0582 |
| Prose | 0,0425 |
| Agentic | 0,0822 |
| Code | 0,0344 |
| Tool calling | 0,1036 |

Resultados de tareas en la build de 5,4 GB v4 frente a v5 (suite de 1.206 items, techo de 8.192 tokens, temp = 1,0):

| Benchmark | v5 | v4 (5,4 GB) |
|---|---:|---:|
| Items resueltos | 766 / 1.206 (63,5%) | 938 / 1.206 (77,8%) |
| AIME | 10,0% | 48,3% |
| GPQA | 18,7% | 46,0% |
| MATH-500 | 62,0% | 77,5% |
| MMLU-Pro | 58,0% | 74,5% |
| Recall multi-needle 16K | 14/16 | 16/16 |

No se han publicado resultados de benchmarks para la build exacta de 12,8 GB mas alla de las divergencias KL; los datos de tareas corresponden a la build de 5,4 GB.

## Requisitos de hardware

- VRAM estimada: 13,375 GB en disco; en inferencia se anade el KV cache, por lo que se recomienda un minimo de 16 GB de VRAM.
- GPU recomendadas: NVIDIA con 16 GB o mas (RTX 4080, RTX 4090, A100, H100). En CUDA, `lamq` activa `--global-kv auto` para mantener KV cache FP16 o cambiar a `k2v1` en dos niveles si falta memoria.
- Apple Silicon: soportado via MLX.
- Cabe en GPU de consumo: si, en RTX 4080/4090 de 16 GB o superiores; en GPUs de 16 GB justas conviene usar `k2v1` y omitir el drafter en contextos largos.
- Opciones de despliegue: libreria `lookatmyquant >= 0.8.0` con comandos `lamq generate` y `lamq chat`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se menciona decodificacion especulativa sin perdida con el drafter DSpark de 4 bits (179 MB), que acelera la generacion, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Inkling-2-Mini LookAtMyQuant 12,8 GB | 26,4B | 5,4B | no disponible | no disponible | trellis/lookatmyquant | Vision BF16, drafter especulativo |
| Inkling-2-Mini LookAtMyQuant 11,2 GB | 26,4B | 5,4B | no disponible | no disponible | trellis/lookatmyquant | KL 13 idiomas 0,0243 |
| Inkling-2-Mini LookAtMyQuant 8,9 GB | 26,4B | 5,4B | no disponible | no disponible | trellis/lookatmyquant | KL 13 idiomas 0,0497 |
| thinkingmachines/Inkling-2-Mini (BF16) | 26,4B | 5,4B | no disponible | no disponible | BF16 | Profesor sin cuantizar, 18,89 GB |

No se dispone de datos de modelos de otros autores para una comparativa cruzada; las alternativas documentadas son las distintas builds del mismo modelo.

## Limitaciones y advertencias

- La licencia no esta declarada, por lo que no se puede confirmar el uso comercial; hay que verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini antes de desplegar.
- La cuantizacion introduce divergencia respecto al BF16: 0,0159 nats/token en 13 idiomas y 0,0597 en plantillas de 6 clases; la clase tool calling es la mas afectada (0,1036), con riesgo de errores en argumentos de funciones.
- El formato de pesos es propietario de `lookatmyquant`/`trellis`; no es compatible con safetensors, GGUF ni con runners estandar como llama.cpp, Ollama o vLLM, lo que limita las opciones de despliegue.
- La longitud de contexto no esta documentada; la evaluacion solo cubre recall multi-needle a 16K.
- Riesgo de alucinacion y sesgos: no hay informacion especifica sobre sesgos del modelo base ni sobre evaluaciones de seguridad.
- El rendimiento por idioma individual no esta desglosado; la cifra multilingue es una media de 13 idiomas.
- Los benchmarks de tareas (AIME, GPQA, MATH-500, MMLU-Pro) corresponden a la build de 5,4 GB, no a la de 12,8 GB, por lo que no deben extrapolarse directamente.
- En CUDA con contextos largos se recomienda omitir el drafter; su uso conjunto con `k2v1` no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DSpark 4 bits: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Build 11,2 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- Build 8,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Build 5,4 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Build 4,7 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Build 3,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
- Repositorio de la libreria: https://github.com/ShinMegamiBoson/lookatmyquant
- Sitio web del metodo: https://lookatmyquant.com
