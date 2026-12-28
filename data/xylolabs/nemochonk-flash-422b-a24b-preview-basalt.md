# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Basalt

## Resumen
NemoChonk-Flash-422B-A24B-Preview-Basalt es un empaquetado cuantizado para inferencia de texto de un modelo base de Mistral AI identificado como NemoChonk-Flash-422B-A24B-Preview. Lo publica Xylolabs y esta pensado para ejecutar el modelo en un unico DGX Spark, una plataforma con memoria unificada y almacenamiento SSD local. El repositorio ocupa 244,4 GB y utiliza el formato de pesos y el runtime propios de Basalt, con cuantizacion MXFP4 en los expertos enrutados y MXFP8 en las proyecciones densas.

La propuesta tecnica no busca maximizar el rendimiento, sino permitir que un modelo de 422.000 millones de parametros con 24.000 millones de parametros activos quepa y funcione en un unico nodo de escritorio con memoria unificada, apoyandose en la lectura de parte de los expertos directamente desde el SSD. El script de arranque construye una version parcheada de Basalt y expone una API compatible con OpenAI en el puerto 8080.

Es relevante hoy para quienes quieren evaluar modelos de la clase Mixture-of-Experts de gran escala en hardware de borde o de laboratorio sin un clúster de GPU de datacenter. El paquete esta orientado a Linux Arm64 con CUDA 13 y no se publica informacion sobre idiomas, contexto nativo del modelo base ni benchmarks estandar como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer Mixture-of-Experts (segun el nombre 422B-A24B del modelo base; el README no detalla la arquitectura) |
| Parametros totales | 422B (segun el nombre del modelo base) |
| Parametros activos | 24B (segun el nombre del modelo base) |
| Longitud de contexto | 4.096 tokens por defecto en el lanzador; configurable (por ejemplo 16.384 con `bash serve.sh 8080 16384`). La longitud nativa del modelo base no se indica |
| Tipos de cuantizacion | MXFP4 en expertos enrutados y MXFP8 en proyecciones densas |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (categoria `other` en Hugging Face) |
| Formato de pesos | paquete Basalt (runtime y formato propios); el repo mide 244,4 GB |

Datos adicionales relevantes:

| Aspecto | Valor |
|---|---|
| Modelo base | mistralai/NemoChonk-Flash-422B-A24B-Preview |
| Relacion con el modelo base | cuantizado |
| Biblioteca / runtime | Basalt |
| Etiquetas | basalt, dgx-spark, mxfp4, text-generation |
| Plataforma del lanzador | Linux Arm64, CUDA 13 en `/usr/local/cuda` |
| Espacio libre recomendado en SSD | 260 GB |
| Endpoint | `http://127.0.0.1:8080/v1` |

## Arquitectura y entrenamiento
El README no describe la arquitectura interna ni el entrenamiento del modelo original. La informacion disponible se limita al identificador del modelo base, que indica 422.000 millones de parametros totales con 24.000 millones activos, lo que es coherente con una arquitectura Mixture-of-Experts, y a la descripcion de los expertos como "routed experts" y a la existencia de "dense projections". Sobre datos de entrenamiento (tokens, composicion del dataset, fases de RLHF o DPO) no se publica ningun detalle en la model card.

La intervencion tecnica de este repositorio consiste en una cuantizacion selectiva: los expertos enrutados conservan sus valores MXFP4 originales, mientras que las proyecciones densas se almacenan en MXFP8. Ademas, el paquete se apoya en un parche de Basalt que permite leer expertos directamente desde el SSD, con lo que se reduce la presion sobre los 128 GB de memoria unificada del DGX Spark. El lanzador descarga un `serve.sh` que compila Basalt parcheado y sirve el modelo; si la descarga del paquete se interrumpe, al volver a ejecutarlo se reanuda.

## Capacidades
- Generacion de texto en ingles o multilingue: no se especifican idiomas soportados.
- Razonamiento de larga longitud de contexto: el lanzador permite configurar ventanas mayores que 4.096 tokens; se cita un ejemplo con un texto de 9.037 tokens en el que el modelo localizo una etiqueta.
- Conversacion multi-turno: el servidor expone `http://127.0.0.1:8080/v1`, con una interfaz compatible con OpenAI.
- Capacidades de codigo, matematicas o vision: no disponible; el pipeline publicado es `text-generation`.
- Tool calling / function calling: no disponible en la informacion publicada.
- Uso en agentes y razonamiento multi-paso: el README solo sugiere un arranque rapido mediante agentes, sin detallar capacidades especificas.
- Modo de pensamiento: no disponible; no se documenta en el repositorio.
- Ajuste preciso: el evaluador de referencia en H200 muestra una divergencia KL media de 0,0062 frente al modelo original tras aplicar el redondeo MXFP8 a las proyecciones densas.

## Casos de uso
- Evaluacion de modelos Mixture-of-Experts de gran escala en un unico nodo: el paquete permite cargar un modelo de 422B/24B activos en un DGX Spark con 128 GB de memoria unificada y 260 GB de SSD libre, algo inviable en configuraciones convencionales de escritorio.
- Prototipado de agentes conversacionales con API local: el lanzador abre un endpoint compatible con OpenAI en `http://127.0.0.1:8080/v1`, util para integrar el modelo en aplicaciones internas sin depender de un servicio externo.
- Analisis de documentos largos dentro de un presupuesto acotado: se puede ampliar el contexto con `bash serve.sh 8080 16384` y procesar textos de varios miles de tokens, como en el ejemplo citado de 9.037 tokens.
- Experimentos academicos de cuantizacion: el repositorio documenta el efecto de MXFP8 sobre las proyecciones densas con metricas de divergencia KL por conjunto (WikiText-2, chat y held-out), lo que permite reproducir el analisis de degradacion.
- Inferencia en entornos sin GPU de datacenter: el paquete esta pensado para hardware de escritorio con memoria unificada, lo que ayuda a validar cargas de 24B activos antes de desplegar en infraestructura mayor.
- Servicio de inferencia de baja concurrencia: el rendimiento es bajo para cargas simultaneas (ocho peticiones alcanzan 3,12 tok/s en total por el cuello de botella del SSD), por lo que es adecuado para uso personal o validacion intermitente en lugar de produccion multiusuario.

## Benchmarks y rendimiento
El repositorio no publica resultados estandar como MMLU, HumanEval o GSM8K. Los datos disponibles son metricas de rendimiento en un DGX Spark y de divergencia frente al modelo original.

Rendimiento en un DGX Spark (mediana y rango sobre tres entradas):

| Metrica | Tokens por segundo |
|---|---:|
| pp512 (prefill de 512 tokens) | 39,80 (39,36 a 39,91) |
| tg128 (generacion de 128 tokens) | 5,64 (5,64 a 6,00) |
| Ocho peticiones concurrentes (total) | 3,12 |

Datos de carga y contexto:

| Concepto | Valor |
|---|---|
| Tiempo de primera carga | 14,5 s |
| Memoria unificada en uso | 98,4 GiB |
| Contexto en prueba de 9.037 tokens | etiqueta localizada correctamente |
| Prefill de 512 tokens sin parche de lectura desde SSD | 708 s |

Fidelidad de la cuantizacion frente al original (evaluador de referencia en H200):

| Conjunto | KL | Coincidencia top-1 |
|---|---:|---:|
| WikiText-2 | 0,0067 ± 0,0006 | 96,8% |
| Chat | 0,0039 ± 0,0004 | 97,5% |
| Held-out | 0,0080 ± 0,0020 | 97,0% |
| Media | 0,0062 | no disponible |

## Requisitos de hardware
- Memoria: el paquete ocupa 244,4 GB en disco y se recomiendan 260 GB libres en un SSD local; el propio README menciona un consumo de 98,4 GiB de memoria unificada al cargar.
- Hardware objetivo: un DGX Spark con memoria unificada; el lanzador requiere Linux Arm64 con CUDA 13 en `/usr/local/cuda`.
- GPU de datacenter: en el evaluador de referencia se cita un H200 para medir la divergencia KL de la cuantizacion, pero no se documentan requisitos de VRAM para ese escenario.
- GPU de consumo (RTX 4090, etc.): no disponible; el paquete esta orientado a memoria unificada y lectura desde SSD, no a tarjetas consumer.
- Despliegue: el repositorio proporciona un script `serve.sh` que compila Basalt parcheado, abre un servidor en `http://127.0.0.1:8080/v1` con 4.096 tokens de contexto por defecto y permite ajustar puerto y contexto. No se ofrecen instrucciones para vLLM, llama.cpp ni Ollama.
- Dependencias del lanzador: Git, curl, CMake, Ninja, compilador de C++, Python y CUDA 13.
- Rendimiento estimado: 39,80 tok/s en prefill de 512 tokens y 5,64 tok/s en generacion de 128 tokens en un DGX Spark; el rendimiento cae con concurrencia porque el SSD es el cuello de botella (3,12 tok/s totales con ocho peticiones).

## Comparativa con modelos similares
No se dispone de informacion sobre alternativas comparables en la documentacion proporcionada. La unica referencia directa es el modelo base:

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento relevante |
|---|---|---|---|---|---|
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Basalt | 422B totales / 24B activos | 4.096 por defecto en el lanzador, configurable | Basalt, MXFP4 en expertos y MXFP8 en proyecciones densas | mistral-5-ecosystem-open-weight-license | 39,80 tok/s prefill 512 y 5,64 tok/s generacion en DGX Spark |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se publica informacion sobre sesgos del modelo base ni de esta version cuantizada.
- Riesgo de alucinacion: no hay evaluacion publicada; la divergencia KL de 0,0062 a 0,0080 frente al original indica una degradacion pequena pero no elimina los riesgos propios del modelo base.
- Contexto e idioma: no se documentan los idiomas soportados ni la longitud nativa de contexto del modelo base. El lanzador arranca con 4.096 tokens y la configuracion superior debe probarse en cada entorno.
- Licencia: la Mistral 5 Ecosystem Open-Weight License exige una licencia comercial separada si el usuario o una filial opera un negocio de Model as a Service, o si los ingresos combinados superan 1.000 millones de dolares en cualquiera de los 12 meses consecutivos. Hay excepciones para evaluaciones internas temporales y acceso mediante productos oficiales de Mistral.
- Plataforma: el paquete solo se documenta para Linux Arm64 con CUDA 13 y esta enfocado a un DGX Spark; no hay instrucciones para otras arquitecturas ni runtimes.
- Concurrencia: ocho peticiones simultaneas bajan el rendimiento a 3,12 tok/s en total porque el SSD se convierte en el cuello de botella; no es adecuado para cargas de produccion multiusuario.
- Espacio en disco: se requieren al menos 260 GB libres en un SSD local, ademas de que parte de los expertos se leen directamente desde el disco durante la inferencia.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Script de arranque: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Basalt/resolve/main/serve.sh
- Benchmark detallado: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Basalt/blob/main/BENCHMARKS.md
- CSV de precision: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Basalt/blob/main/accuracy-by-size.csv
- Grafica de precision: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Basalt/blob/main/accuracy-by-size-dark.png
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Basalt/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Basalt/blob/main/NOTICE
- Repositorio Tensix BFP GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
