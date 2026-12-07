# Xylolabs/InternVL3.5-8B-GGUF

## Resumen

InternVL3.5-8B-GGUF es la coleccion de cuantizaciones GGUF del modelo InternVL3.5-8B de OpenGVLab, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un modelo multimodal de 8.190.735.360 parametros (aproximadamente 8,2 mil millones) que combina un codificador visual con un modelo de lenguaje, orientado a tareas de generacion de texto e inferencia sobre imagenes. Esta version GGUF permite ejecutar el modelo en hardware de consumo y estaciones de trabajo sin necesidad de GPUs de datacenter.

La relevancia de esta publicacion radica en que ofrece una escalera completa de cuantizaciones (desde Q2_K hasta Q8_0) calibradas con imatrix, con evaluacion de divergencia KL frente a la referencia BF16. Esto permite a desarrolladores elegir el equilibrio entre tamano, calidad y requisitos de memoria con datos objetivos de degradacion. El repositorio ocupa 43,1 GB e incluye todos los ficheros de cuantizacion.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta etiquetado como compatible con endpoints. La model card indica una ventana de contexto de 32K en las configuraciones de hardware recomendadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base InternVL3.5-8B); no se detalla la composicion interna en la informacion disponible |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es InternVL3.5-8B de OpenGVLab, un modelo multimodal que integra percepcion visual y generacion de lenguaje. La informacion proporcionada no detalla la composicion exacta de la arquitectura (codificador visual, proyector y backbone de lenguaje), el numero de tokens de entrenamiento ni la composicion del dataset. Tampoco se especifica si hubo fases de RLHF o DPO.

La aportacion de esta publicacion es el proceso de cuantizacion: Xylolabs genera las cuantizaciones GGUF con calibracion imatrix y evalua cada nivel frente a la referencia BF16 mediante divergencia KL media y acuerdo top-1 sobre WikiText-2 y prosa reservada. Esta metodologia permite cuantificar la perdida de fidelidad en cada nivel de compresion, algo que no todas las publicaciones GGUF documentan.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Procesamiento multimodal: al derivar de InternVL3.5, el modelo base esta disenado para tareas de vision-lenguaje, aunque la model card de esta cuantizacion no detalla las capacidades visuales especificas.
- Compatibilidad con llama.cpp y con endpoints (tag endpoints_compatible).
- Ejecucion local en hardware de consumo gracias al formato GGUF.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo: con la cuantizacion Q8_0 (8,71 GB) el modelo cabe en una RTX 4090 o 3090 de 24 GB con contexto de 32K, lo que permite ejecutar inferencia multimodal sin depender de servicios en la nube.
- Prototipado rapido con llama.cpp: el comando `llama-cli -hf Xylolabs/InternVL3.5-8B-GGUF:Q4_K_M` permite arrancar el modelo en minutos para pruebas de concepto y evaluacion de calidad.
- Evaluacion de compromiso calidad-memoria: las tablas de divergencia KL permiten seleccionar la cuantizacion adecuada; por ejemplo, IQ4_XS (4,56 GB) mantiene un 90,08% de acuerdo top-1 en WikiText-2, util cuando la VRAM es limitada.
- Procesamiento de documentos con componente visual: al derivar de un modelo vision-lenguaje, puede emplearse en tareas de descripcion de imagenes o extraccion de informacion, siempre que se valide el soporte multimodal en la build de llama.cpp utilizada.
- Entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita la integracion en productos comerciales sin obligaciones de copyleft.
- Experimentacion academica con cuantizacion: los datos de KL y top-1 por nivel sirven como referencia para estudiar el impacto de la cuantizacion en modelos multimodales de 8B.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si incluye metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL reservado | Top-1 reservado |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,28 GB | 0,370268 | 76,19% | 0,563895 | 72,51% |
| Q3_K_M | 4,12 GB | 0,244798 | 83,60% | 0,273383 | 82,15% |
| IQ4_XS | 4,56 GB | 0,105761 | 90,08% | 0,059973 | 90,21% |
| Q4_K_S | 4,80 GB | 0,043666 | 91,81% | 0,052669 | 90,51% |
| Q4_K_M | 5,03 GB | 0,030895 | 92,77% | 0,066071 | 91,47% |
| Q5_K_M | 5,85 GB | 0,020468 | 94,66% | 0,013339 | 94,79% |
| Q6_K | 6,73 GB | 0,012574 | 96,12% | 0,013232 | 95,63% |
| Q8_0 | 8,71 GB | 0,001352 | 98,19% | 0,002113 | 97,68% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde aproximadamente 3,3 GB (Q2_K) hasta 8,7 GB (Q8_0) solo para los pesos; hay que anadir la memoria del contexto (32K) y del codificador visual.
- GPU recomendadas segun la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB).
- Cabe en GPU de consumo: si, la mayoria de cuantizaciones caben en GPUs de 12-24 GB; Q8_0 con contexto 32K se valida en 24 GB.
- Apple Silicon: Mac Studio M5 Max (128 GB) con Q8_0 y contexto 32K.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server); tag endpoints_compatible sugiere compatibilidad con servidores de endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas para comparar con alternativas. A nivel de especificaciones:

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| InternVL3.5-8B-GGUF (Xylolabs) | 8,19B | 32K | GGUF | Apache 2.0 |
| InternVL3_5-8B (OpenGVLab, base) | 8,19B | no disponible | safetensors | Apache 2.0 |
| Alternativas de 8B en GGUF | no disponible | no disponible | GGUF | no disponible |

No se dispone de informacion sobre modelos comparables adicionales en la busqueda proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion: Q2_K baja a 76,19% de acuerdo top-1 en WikiText-2; para produccion se recomienda Q5_K_M o superior.
- No se documentan sesgos conocidos del modelo base en esta publicacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no cuantificado en la informacion disponible.
- Idiomas soportados no especificados; conviene validar el comportamiento en castellano antes de desplegar.
- La model card no detalla el soporte multimodal en la build de llama.cpp; verificar la version y el proyector visual antes de usar tareas de vision.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben confirmarse en su repositorio original.
- El repositorio es reciente (creado el 2026-12-03) y sin likes; conviene validar la calidad de las cuantizaciones en el caso de uso concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/InternVL3.5-8B-GGUF
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
