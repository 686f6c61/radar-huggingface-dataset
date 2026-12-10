# Xylolabs/Phi-4-mini-instruct-GGUF

## Resumen

Phi-4-mini-instruct-GGUF es una familia de cuantizaciones en formato GGUF del modelo microsoft/Phi-4-mini-instruct, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de aproximadamente 3.836 millones de parametros (3,8 B), orientado a generacion de texto conversacional, razonamiento y codigo. Esta publicacion no aporta pesos nuevos: su valor esta en ofrecer una escalera de cuantizaciones calibradas con imatrix, desde Q2_K (1,73 GB) hasta Q8_0 (4,08 GB), con metricas de divergencia KL frente a la referencia BF16.

El interes practico es claro para desarrolladores que quieren ejecutar un modelo de 3,8 B en hardware de consumo o en servidores modestos sin renunciar a una calidad medible. La model card documenta la perdida de fidelidad de cada nivel de cuantizacion (KL y top-1 frente a BF16 sobre WikiText-2 y prosa reservada), lo que permite elegir el compromiso tamano/calidad con datos en lugar de a ojo.

La licencia es MIT, heredada del modelo base, y el repositorio ocupa 23,5 GB en total por incluir todos los niveles. La fecha de creacion indicada en el repositorio es 2026-12-03, con una actualizacion el 2026-12-09 que revaluo la escalera completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/Phi-4-mini-instruct) |
| Parametros totales | 3.836.021.856 (3,8 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL (Xylolabs) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 3,8 B de parametros, una variante "mini" de la familia Phi-4 de Microsoft. La model card de esta publicacion no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card del modelo base original, no incluida en la informacion proporcionada.

La aportacion tecnica de esta publicacion es el proceso de cuantizacion: una escalera de niveles GGUF calibrada con imatrix y evaluada contra una referencia BF16 completa en GPU. La model card reporta divergencia KL media y acuerdo top-1 sobre WikiText-2 y sobre prosa reservada, y en la actualizacion del 2026-12-09 se reconstruyo Q4_K_M con calibracion imatrix limpia para obtener una escalera estrictamente monotona. El nivel IQ4_NL aparece marcado como "pending" en la tabla de ficheros, aunque incluye su tamano (2,325 GB) y bpw (4,849).

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla de chat propia del modelo base.
- Razonamiento y resolucion de problemas de complejidad media, incluyendo matematicas.
- Generacion y explicacion de codigo, con capacidades de instruccion heredadas del modelo base.
- Uso como modelo de instrucciones: responde a prompts directos, resumenes, reescritura y extraccion.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema llama.cpp.
- Capacidad de ejecucion local en CPU y GPU mediante llama.cpp, sin dependencias de servicio externo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan en esta publicacion capacidades de vision, audio, tool calling nativo ni modo de razonamiento extendido; deben verificarse en la model card del modelo base.

## Casos de uso

- Asistente conversacional local en portatiles y estaciones de trabajo: con Q4_K_M (2,67 GB) el modelo cabe holgadamente en GPU de consumo y permite un chatbot privado sin conexion, manteniendo el contexto de 32K para conversaciones largas.
- Clasificacion y extraccion de informacion en pipelines de datos: usar Q8_0 en servidor para tareas de etiquetado, resumen o extraccion de entidades donde la fidelidad frente a BF16 importa (top-1 del 96,18 % en WikiText-2).
- Generacion de codigo asistida en IDE o CI: el modelo puede integrarse via llama.cpp en herramientas de autocompletado y revision de parches; su tamano permite ejecutarlo junto al resto del toolchain en una sola GPU.
- Prototipado rapido de aplicaciones de IA: la escalera de cuantizaciones permite empezar con Q2_K (1,73 GB) en hardware muy limitado y subir de nivel segun la calidad observada, sin cambiar de codigo.
- Despliegue en entornos con restricciones de memoria: IQ4_XS (2,22 GB) ofrece un buen equilibrio con top-1 del 85,73 % en WikiText-2, adecuado para contenedores con limites estrictos de RAM/VRAM.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas sirven para decidir que nivel usar en produccion y para validar el impacto de la cuantizacion en tareas propias.
- Educacion e investigacion: modelo pequeno y de licencia permisiva para experimentos de prompting, evaluacion de sesgos o ajuste fino ligero sobre una base ya cuantizada.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K). Lo que si publica es la fidelidad de cada cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL reservado | Top-1 reservado |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,73 GB | 0,569702 | 62,98 % | 0,597137 | 63,81 % |
| Q3_K_M | 2,12 GB | 0,113649 | 82,03 % | 0,114701 | 82,20 % |
| IQ4_XS | 2,22 GB | 0,069340 | 85,73 % | 0,061631 | 86,32 % |
| Q4_K_S | 2,35 GB | 0,059689 | 86,34 % | 0,048213 | 87,89 % |
| Q4_K_M | 2,67 GB | 0,063527 | 84,31 % | 0,037154 | 89,72 % |
| Q5_K_M | 2,81 GB | 0,050209 | 86,20 % | 0,025609 | 91,22 % |
| Q6_K | 3,16 GB | 0,045848 | 86,25 % | 0,020520 | 92,51 % |
| Q8_0 | 4,08 GB | 0,003487 | 96,18 % | 0,002397 | 97,36 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde unos 2,0 GB con Q2_K hasta unos 4,5-5 GB con Q8_0, mas el espacio para la cache KV segun la longitud de contexto.
- La model card indica Q8_0 con contexto de 32K en RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB) y Mac Studio M5 Max (128 GB).
- Cabe en GPU de consumo: cualquier tarjeta con 6-8 GB o mas puede ejecutar Q4_K_M o Q5_K_M; Q8_0 requiere aproximadamente 6 GB o mas para contexto moderado.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier frontend compatible con GGUF. El tag endpoints_compatible sugiere uso con endpoints.
- Comando de ejemplo de la model card: `llama-cli -hf Xylolabs/Phi-4-mini-instruct-GGUF:Q4_K_M`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Phi-4-mini-instruct-GGUF | 3,8 B | 32K | MIT | GGUF | Cuantizaciones calibradas con metricas KL publicadas |
| microsoft/Phi-4-mini-instruct | 3,8 B | 32K | MIT | safetensors | Modelo base original, referencia BF16 |
| no disponible | - | - | - | - | No se dispone de datos de otros modelos cuantizados comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: Q2_K baja a un 62,98 % de top-1 en WikiText-2, lo que puede degradar tareas de razonamiento o codigo; no se recomienda para produccion exigente.
- Q4_K_M muestra una top-1 en WikiText-2 (84,31 %) inferior a Q4_K_S (86,34 %) pese a ser mayor; conviene validar el nivel elegido en la tarea concreta y no asumir monotonia estricta entre niveles proximos.
- Riesgo de alucinacion inherente a un modelo de 3,8 B: no debe usarse como fuente de verdad sin verificacion externa.
- Idiomas soportados no documentados en esta publicacion; verificar el comportamiento multilingue en el modelo base antes de desplegar en produccion.
- La model card no detalla sesgos conocidos ni composicion del dataset de entrenamiento; esa informacion debe consultarse en la model card de microsoft/Phi-4-mini-instruct.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y las licencias de las herramientas de inferencia utilizadas.
- IQ4_NL figura como "pending" en la model card; su calidad no esta validada con las mismas metricas que el resto de niveles.
- El repositorio completo ocupa 23,5 GB; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de llama.cpp: no disponible en la informacion proporcionada
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada
