# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-4.7GB es una cuantizacion extrema del modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE de 26.400 millones de parametros totales con 5.400 millones activos, distribuidos en 48 visitas logicas a capas (24 capas fisicas con un bucle recurrente de tres pasadas sobre las capas 6-17). El autor, shinmegamiboson, lo compila de 18,89 GB de pesos de texto en BF16 a 4,716 GB, lo que equivale a 1,45 bits por parametro de texto, manteniendo intacta la torre de vision de 636,6 MB en BF16 para un total de 5,353 GB en disco.

La relevancia de esta ficha esta en que demuestra que un MoE de 26B con vision puede ejecutarse en un espacio de almacenamiento inferior a 5 GB sin colapsar, gracias a una combinacion de optimizacion con restriccion de tasa (Rate-Constrained Optimization, RCO) multi-visita y 160 pasos de destilacion de vocabulario completo con coste cero en bytes (zero-byte QAD). Frente a la build v5 con el mismo limite de bytes, reduce la divergencia KL en 13 idiomas un 33 por ciento (de 0,3731 a 0,2518 nats/token).

El modelo se distribuye bajo licencia apache-2.0, esta etiquetado para text-generation y conversacion, y requiere la libreria propietaria `lookatmyquant >= 0.8.0` para su ejecucion en Apple Silicon (MLX) o NVIDIA CUDA. No es un checkpoint compatible con transformers, vLLM ni llama.cpp de forma nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle recurrente (24 capas fisicas, 48 visitas logicas; tres pasadas sobre capas 6-17) |
| Parametros totales | 26.400 millones (modelo base) |
| Parametros activos | 5.400 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LookAtMyQuant v4 (RCO multi-visita + 160 pasos zero-byte QAD), 1,45 bits por parametro de texto; torre de vision en BF16 |
| Idiomas soportados | Ingles y multilingue (etiquetas `en`, `multilingual`; evaluacion KL sobre 13 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compilado para el runtime `lookatmyquant`; no compatible con transformers estandar) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer de mezcla de expertos con 24 capas fisicas que se recorren en 48 visitas logicas mediante un bucle recurrente de tres pasadas sobre las capas 6 a 17. Esta comparte 26.400 millones de parametros totales con 5.400 millones activos por token, e incorpora una torre de vision separada de 636,6 MB en BF16. La compilacion LookAtMyQuant v4 construye una biblioteca candidata unica de 24 capas y 48 visitas, calibrada sobre secuencias verificadas contra fugas de datos de prosa en ingles, codigo, 13 idiomas y trazas de razonamiento on-policy.

El proceso de cuantizacion aplica tres tecnicas combinadas. Primero, en el bucle recurrente, cada capa fisica acumula la curvatura de Hessian a lo largo de sus tres visitas en lugar de aproximarla solo desde la pasada cero. Segundo, la RCO multi-visita asigna anchos de bits de forma conjunta entre embeddings, proyecciones de atencion, cabeza de salida y buckets de expertos bajo un limite exacto de bytes de texto. Tercero, por debajo de 2 bits por parametro, se aplican 160 pasos de destilacion de vocabulario completo con coste cero en bytes sobre los parametros continuos del spine (normas, consultas residuales, compuertas de mensaje entre pasadas y convoluciones cortas), routers MoE con L2 acotado y escalas de fila FP16 existentes, sin modificar ningun codigo de peso cuantizado ni anadir un solo byte a los ficheros `.safetensors` enviados. La model card no detalla el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y otros idiomas (la evaluacion KL cubre 13 lenguas).
- Razonamiento de cadena larga, incluyendo modo de pensamiento de alta intensidad con techo de 8.192 tokens.
- Generacion de codigo, con la mayor divergencia KL observada en esa clase (0,2776 nats/token), lo que indica mayor degradacion relativa.
- Tool calling y function calling, con clase de evaluacion dedicada (KL de 0,2719 nats/token).
- Capacidades agenticas y razonamiento multi-paso (clase `agentic`, KL de 0,1946 nats/token).
- Vision: la torre BF16 de 636,6 MB se preserva intacta y obtiene 4 de 4 en preguntas visuales de la suite de evaluacion.
- Recuperacion en contexto largo: 16 de 16 en la prueba multi-needle de 16K tokens.
- Decodificacion especulativa sin perdida mediante el drafter DSpark de 4 bits de 179 MB.
- Matemáticas y razonamiento cientifico: la model card reporta mejoras sustanciales en AIME, GPQA, MATH-500 y MMLU-Pro respecto a la build v5 de 5,4 GB.

## Casos de uso

- Razonamiento matematico y cientifico en local: con un techo de 8.192 tokens de pensamiento y los resultados reportados en AIME (48,3 por ciento) y GPQA (46,0 por ciento), el modelo sirve para resolver problemas de competicion y preguntas de posgrado en una estacion de trabajo con 16 GB de VRAM, sin depender de APIs externas.
- Asistente de codigo en portatiles Apple Silicon: al ocupar 5,353 GB en disco y ejecutarse via MLX, permite integrar un asistente de programacion en un MacBook con 16 o 24 GB de memoria unificada; conviene validar la salida porque la clase code es la mas degradada por la cuantizacion.
- Agentes con tool calling en produccion de bajo presupuesto: la clase tools mantiene una KL de 0,2719 nats/token y el modelo soporta function calling, lo que permite orquestar APIs, consultas a bases de datos y pipelines de automatizacion en GPUs de consumo.
- Analisis de documentos con imagenes: la torre de vision BF16 intacta (4 de 4 en VQA) habilita la extraccion de informacion de capturas, diagramas y formularios escaneados combinada con razonamiento textual.
- Recuperacion aumentada con contexto largo: el resultado de 16 de 16 en multi-needle a 16K tokens lo hace apto para resumir expedientes, contratos o historiales extensos, siempre que se verifique la longitud de contexto real del modelo base (no publicada en esta ficha).
- Despliegue en entornos con restricciones de memoria o air-gapped: con 5,353 GB totales y licencia apache-2.0, se puede distribuir en imagenes de contenedor pequenas o en equipos sin GPU dedicada de gran capacidad, ejecutando inferencia local sin conexion.
- Prototipado multilingue: la evaluacion KL sobre 13 idiomas (0,2518 nats/token) respalda su uso para borradores y clasificacion en lenguas distintas del ingles, aunque la model card solo declara oficialmente `en` y `multilingual`.

## Benchmarks y rendimiento

La model card no publica resultados absolutos de benchmarks para esta build de 4,7 GB, sino divergencias KL frente al profesor BF16 y una comparacion agregada de la build v5 de 5,4 GB. Se reproducen los datos disponibles sin inferir cifras adicionales.

| Metrica (KL en nats/token vs. BF16) | Este modelo (4,7 GB) | Build 5,4 GB | Build 3,9 GB |
|---|---:|---:|---:|
| Ingles general | 0,1735 | 0,1169 | 0,2590 |
| 13 idiomas | 0,2518 | 0,1657 | 0,3935 |
| Plantilla de 6 clases | 0,1987 | 0,1591 | 0,2467 |
| Trazas de pensamiento retenidas | 0,1506 | 0,1107 | 0,2469 |
| Bits por parametro | 1,45 | 1,65 | 1,18 |

Desglose por clase de la plantilla de chat (build de 4,7 GB):

| Clase | KL (nats/token) |
|---|---:|
| Media de 6 clases | 0,1987 |
| Razonamiento | 0,1036 |
| Multilingue | 0,1615 |
| Prosa | 0,1828 |
| Agentico | 0,1946 |
| Codigo | 0,2776 |
| Tool calling | 0,2719 |

Resultados absolutos reportados para la build v5 de 5,4 GB frente a la v4 del mismo tamano (no para este fichero de 4,7 GB): items resueltos de 766/1.206 (63,5 por ciento) a 938/1.206 (77,8 por ciento), con 211 victorias y 39 derrotas pareadas (p = 9,6e-30); AIME de 10,0 a 48,3 por ciento; GPQA de 18,7 a 46,0 por ciento; MATH-500 de 62,0 a 77,5 por ciento; MMLU-Pro de 58,0 a 74,5 por ciento; multi-needle 16K de 14/16 a 16/16.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos de texto ocupan 4,716 GB y la torre de vision 636,6 MB, con 5,353 GB totales en disco. A esto hay que sumar la cache KV en FP16 o en modo `k2v1` de dos niveles, cuyo tamano depende de la longitud de contexto (no publicada).
- GPU recomendadas: NVIDIA con 16 GB de VRAM o mas, umbral a partir del cual `lamq` activa `--global-kv auto`; Apple Silicon con memoria unificada suficiente para alojar los 5,353 GB mas la cache KV.
- GPU de consumo: si cabe en tarjetas de 8-16 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti, RTX 4080, RTX 4090) siempre que la cache KV quepa en el espacio restante; la model card solo garantiza el modo automatico de cache a partir de 16 GB.
- Opciones de despliegue: exclusivamente el runtime `lookatmyquant >= 0.8.0` (instalable desde GitHub), con subcomandos `lamq generate` y `lamq chat`. No hay soporte nativo documentado para vLLM, llama.cpp, Ollama ni TGI.
- Aceleracion: decodificacion especulativa sin perdida con el drafter DSpark de 4 bits de 179 MB; en ejecuciones de contexto largo sobre CUDA se recomienda omitir el drafter.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Este modelo (Inkling-2-Mini LookAtMyQuant 4,7 GB) | 26,4B totales / 5,4B activos | no disponible | 1,45 bits/param, 4,716 GB de texto | apache-2.0 | `lookatmyquant` |
| Inkling-2-Mini LookAtMyQuant 5,4 GB | 26,4B / 5,4B | no disponible | 1,65 bits/param, 5,378 GB | apache-2.0 | `lookatmyquant` |
| Inkling-2-Mini LookAtMyQuant 8,9 GB | 26,4B / 5,4B | no disponible | 2,72 bits/param, 8,849 GB | apache-2.0 | `lookatmyquant` |
| Inkling-2-Mini BF16 original | 26,4B / 5,4B | no disponible | 5,80 bits/param, 18,89 GB | no disponible | transformers u otro runtime del modelo base |

La comparativa se limita a las builds del mismo autor publicadas en la model card, ya que no se dispone de datos de modelos alternativos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,45 bits por parametro introduce una divergencia KL medible: 0,1735 nats/token en ingles general y 0,2518 en 13 idiomas frente al profesor BF16. No es una reproduccion fiel del modelo original.
- La clase de codigo y la de tool calling son las mas afectadas (0,2776 y 0,2719 nats/token), por lo que la fiabilidad en generacion de codigo y llamadas a funciones es menor que en razonamiento o prosa.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad; se desconoce el comportamiento en dominios sensibles.
- El modelo solo declara oficialmente el idioma `en`; el soporte multilingue se infiere de la evaluacion KL sobre 13 idiomas, no de una declaracion de capacidades.
- La longitud de contexto no esta publicada en la informacion disponible, lo que impide planificar despliegues de contexto largo con precision.
- Dependencia de un runtime propietario (`lookatmyquant >= 0.8.0`) sin soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita la integracion en infraestructuras estandar y anade riesgo de mantenimiento.
- La licencia apache-2.0 se aplica a esta compilacion, pero la licencia del modelo base thinkingmachines/Inkling-2-Mini no se especifica en la informacion proporcionada; conviene verificarla antes de un uso comercial.
- El repositorio ocupa 19,2 GB pese a que los pesos de texto son de 4,716 GB, probablemente por artefactos intermedios; hay que revisar que ficheros se descargan realmente.
- El modelo tiene 204 descargas y 0 likes, sin validacion independiente de la comunidad; los resultados reportados proceden unicamente del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DSpark de 4 bits: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Build de 12,8 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Build de 11,2 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- Build de 8,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Build de 5,4 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Build de 3,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
- Repositorio del runtime: https://github.com/ShinMegamiBoson/lookatmyquant
- Sitio web del runtime: https://lookatmyquant.com
