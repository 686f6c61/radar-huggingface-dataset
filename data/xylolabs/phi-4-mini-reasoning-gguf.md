# Xylolabs/Phi-4-mini-reasoning-GGUF

## Resumen

Phi-4-mini-reasoning-GGUF es la colección de cuantizaciones GGUF, calibradas con imatrix, del modelo microsoft/Phi-4-mini-reasoning, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de 3.836.021.856 parámetros (aproximadamente 3,8 mil millones) especializado en razonamiento, desarrollado por Microsoft dentro de la familia Phi-4. Esta publicación no entrena un modelo nuevo: convierte los pesos originales en BF16 a una escalera de cuantizaciones que va desde Q2_K hasta Q8_0, con el objetivo de hacer viable la inferencia local en hardware de consumo.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de casi 4 mil millones de parámetros en GPUs de consumo con pérdidas de calidad medibles y documentadas. El autor publica métricas de divergencia KL y de acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que permite elegir la cuantización adecuada con datos objetivos en lugar de estimaciones. La licencia MIT del modelo base se mantiene en esta redistribución.

El contexto máximo documentado en la model card es de 32K tokens, y el repositorio ocupa 21,0 GB en total, sumando todos los ficheros de cuantización. La fecha de creación indicada en el repositorio es 2026-12-03, y el modelo base referenciado es la revisión `0e3b1e2d` de microsoft/Phi-4-mini-reasoning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-mini-reasoning de Microsoft); esta publicacion son cuantizaciones GGUF |
| Parametros totales | 3.836.021.856 (aproximadamente 3,8 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp); el modelo base original en safetensors/BF16 |

## Arquitectura y entrenamiento

Esta publicacion no incluye entrenamiento propio: es un proceso de cuantizacion post-entrenamiento sobre los pesos del modelo base microsoft/Phi-4-mini-reasoning (revision `0e3b1e2d`). El modelo base es un transformer denso de aproximadamente 3,8 mil millones de parametros orientado a tareas de razonamiento. La model card de esta publicacion no detalla la composicion del dataset de entrenamiento original, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden a la documentacion de Microsoft y no se reproducen aqui.

La innovacion tecnica de esta publicacion es el uso de calibracion imatrix para generar la escalera de cuantizaciones, junto con una evaluacion de calidad frente a la referencia BF16 en formato GGUF. Se publican dos metricas por cuantizacion: divergencia KL media y porcentaje de acuerdo top-1, calculadas sobre WikiText-2 y sobre un conjunto de prosa reservada. Los resultados muestran una progresion monotona de calidad: Q2_K alcanza un 44,01% de acuerdo top-1 en WikiText-2, mientras que Q8_0 llega al 91,53%, con Q5_K_M en un punto intermedio del 75,09%. La divergencia KL cae desde 2,738845 en Q2_K hasta 0,042652 en Q8_0.

## Capacidades

- Generacion de texto y razonamiento: el modelo base esta especializado en tareas de razonamiento, incluyendo razonamiento multi-paso.
- Razonamiento matematico y resolucion de problemas, propia de la familia Phi-4-mini-reasoning.
- Generacion de codigo: capacidad esperable en la familia Phi-4, aunque no se detalla explicitamente en la model card de esta cuantizacion.
- Conversacion multi-turno: la etiqueta `conversational` aparece en los tags del repositorio.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse mediante infraestructura de endpoints compatible.
- Ejecucion local con llama.cpp: todos los ficheros estan en formato GGUF y se pueden lanzar con `llama-cli` o integrarse en servidores compatibles.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: la model card no detalla el uso de etiquetas think en esta publicacion; consultese la documentacion del modelo base.

## Casos de uso

- Razonamiento local en estaciones de trabajo con GPU de consumo: con Q4_K_M (2,49 GB) el modelo cabe holgadamente en una RTX 4090 o 3090 y permite ejecutar tareas de razonamiento sin depender de la nube, con un acuerdo top-1 del 65,80% frente a BF16 en WikiText-2.
- Asistente de codigo en el IDE: al ser un modelo de casi 4 B parámetros y licencia MIT, se puede integrar en plugins locales de autocompletado y explicacion de codigo, manteniendo los datos del desarrollador en la maquina.
- Prototipado rapido de pipelines de razonamiento: Q5_K_M (2,81 GB) ofrece un equilibrio razonable entre calidad (75,09% top-1) y huella de memoria, adecuado para iterar sobre prompts y cadenas de razonamiento antes de pasar a modelos mayores.
- Despliegue en portatiles con GPU integrada o Apple Silicon: Q3_K_M (2,12 GB) o IQ4_XS (2,22 GB) permiten ejecutar el modelo en equipos con 8-16 GB de memoria unificada, util para demos y pruebas de concepto.
- Evaluacion de cuantizaciones en investigacion: las metricas KL y top-1 publicadas por el autor permiten estudiar el impacto de la cuantizacion en modelos de razonamiento y comparar metodos de calibracion (imatrix frente a calibracion estandar).
- Servicio de inferencia de bajo coste: con Q8_0 (4,08 GB) y 32K de contexto, el modelo se puede servir en una sola GPU para cargas de razonamiento moderadas donde la calidad importa mas que el throughput, con un 91,53% de acuerdo top-1 frente a BF16.
- Filtrado y clasificacion de texto con razonamiento: la ventana de 32K permite procesar documentos largos y aplicar cadenas de razonamiento para extraer conclusiones estructuradas.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Lo que si publica son metricas de fidelidad de la cuantizacion frente a la referencia BF16 en GGUF, sobre WikiText-2 y un conjunto de prosa reservada:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL reservado | Top-1 reservado |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,73 GB | 2,738845 | 44,01% | 2,275584 | 43,05% |
| Q3_K_M | 2,12 GB | 1,678286 | 55,69% | 1,173046 | 56,46% |
| IQ4_XS | 2,22 GB | 1,144482 | 63,07% | 0,820378 | 62,93% |
| Q4_K_S | 2,35 GB | 1,034189 | 64,60% | 0,714718 | 65,05% |
| Q4_K_M | 2,49 GB | 0,913769 | 65,80% | 0,679654 | 65,40% |
| Q5_K_M | 2,81 GB | 0,448501 | 75,09% | 0,394259 | 73,35% |
| Q6_K | 3,16 GB | 0,272090 | 79,91% | 0,246015 | 78,28% |
| Q8_0 | 4,08 GB | 0,042652 | 91,53% | 0,049414 | 89,51% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 1,73 GB (Q2_K) y 4,08 GB (Q8_0) solo para los pesos; hay que sumar el espacio para la cache KV segun la longitud de contexto utilizada.
- GPU recomendadas por el autor: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB), todas con Q8_0 y contexto de 32K.
- Apple Silicon: Mac Studio M5 Max (128 GB) con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 6 GB o mas puede ejecutar Q4_K_M; con 4 GB o mas se puede usar Q2_K o Q3_K_M.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Xylolabs/Phi-4-mini-reasoning-GGUF:Q4_K_M`), y por el formato GGUF tambien servidores compatibles como llama.cpp server, Ollama (previa importacion) y otras herramientas que acepten GGUF. La etiqueta `endpoints_compatible` sugiere soporte en infraestructura de endpoints compatibles.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-GGUF (esta ficha) | 3,8 B | 32K | MIT | GGUF cuantizado | Escalera Q2_K a Q8_0 con metricas KL y top-1 publicadas |
| microsoft/Phi-4-mini-reasoning | 3,8 B | 32K | MIT | Safetensors BF16 | Modelo base original; sin cuantizar, requiere mas VRAM |
| Otras cuantizaciones GGUF de Phi-4-mini-reasoning | 3,8 B | 32K | MIT | GGUF | No disponible en la informacion proporcionada para comparar metricas |

No se dispone en la informacion proporcionada de datos de benchmarks de tareas que permitan comparar el rendimiento del modelo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Las cuantizaciones agresivas degradan la calidad de forma notable: Q2_K solo conserva un 44,01% de acuerdo top-1 con BF16 en WikiText-2, por lo que no es recomendable para tareas de razonamiento exigentes.
- La calibracion imatrix y las metricas KL/top-1 se han medido sobre WikiText-2 y prosa reservada; no se han publicado evaluaciones en tareas de razonamiento, matematicas o codigo, por lo que la fidelidad en esos dominios es desconocida.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modelo base no incluye mecanismos de verificacion factual.
- Idiomas soportados no documentados en esta publicacion; no se garantiza un rendimiento multilingue equivalente al ingles.
- La licencia MIT del modelo base se mantiene, pero conviene revisar los terminos de Microsoft para el modelo original antes de un uso comercial a gran escala.
- La fecha de creacion del repositorio (2026-12-03) y el tamano total del repo (21,0 GB) deben tenerse en cuenta al planificar la descarga; conviene bajar solo el fichero de cuantizacion necesario.
- No se publican datos de latencia ni throughput, por lo que el dimensionamiento de produccion debe medirse en el hardware objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggerganov/llama.cpp
