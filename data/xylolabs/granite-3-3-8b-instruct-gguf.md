# Xylolabs/granite-3.3-8b-instruct-GGUF

## Resumen

Granite-3.3-8b-instruct-GGUF es una coleccion de cuantizaciones GGUF calibradas con imatrix del modelo ibm-granite/granite-3.3-8b-instruct, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer decoder-only de 8.170.864.640 parametros (aproximadamente 8,17 mil millones) desarrollado por IBM, orientado a generacion de texto conversacional e instrucciones. Esta publicacion concreta no introduce un modelo nuevo, sino una escalera de cuantizaciones desde Q2_K hasta Q8_0 que permite ejecutar el modelo en hardware de consumo con perdidas de calidad medibles y documentadas.

La relevancia de esta ficha radica en que ofrece, por primera vez para este modelo base, una evaluacion cuantitativa de la degradacion por cuantizacion mediante divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite elegir el nivel de compresion adecuado segun las restricciones de memoria. El repositorio ocupa 42,4 GB en total y la licencia es Apache 2.0, heredada del modelo base.

La ventana de contexto soportada en las configuraciones de hardware documentadas es de 32K tokens, y el modelo esta pensado para despliegues locales y en servidor unico con llama.cpp, sin necesidad de infraestructura de inferencia distribuida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base IBM Granite 3.3) |
| Parametros totales | 8.170.864.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de IBM perteneciente a la familia Granite 3.3, con 8,17 mil millones de parametros. La model card de esta publicacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponderia a la model card del modelo base original y no se incluye aqui.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: las ocho variantes GGUF estan calibradas con imatrix, un metodo que ajusta los pesos cuantizados usando estadisticas de activacion sobre un corpus de calibracion, lo que reduce la perdida de calidad respecto a la cuantizacion ingenua. Ademas, el autor publica una evaluacion de divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que permite cuantificar la degradacion de cada nivel.

## Capacidades

- Generacion de texto conversacional e instrucciones, heredadas del modelo base instruct.
- Razonamiento y respuesta a instrucciones multi-turno.
- Generacion de codigo y matematicas (capacidades del modelo base, no verificadas de forma independiente en esta publicacion).
- Compatible con el ecosistema llama.cpp y con endpoints compatibles (tag endpoints_compatible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estacion de trabajo: usar la variante Q4_K_M (4,94 GB) con llama.cpp para tener un asistente conversacional de 8B en una GPU de consumo, con un equilibrio documentado entre tamano y calidad (KL en WikiText-2 de 0,081845 y acuerdo top-1 del 89,32%).
- Servicio de atencion al cliente autoalojado: con contexto de 32K tokens y la variante Q8_0 en una RTX 4090, se pueden gestionar conversaciones multi-turno con historial largo sin salir de la infraestructura propia.
- Generacion de codigo en pipelines de desarrollo: la variante Q5_K_M (5,80 GB, acuerdo top-1 del 92,12% en WikiText-2) permite integrar el modelo en herramientas de asistencia a la programacion ejecutadas en local.
- Prototipado rapido en portatiles con GPU limitada: la variante Q2_K (3,10 GB) permite ejecutar el modelo en equipos con poca VRAM, asumiendo una degradacion notable (acuerdo top-1 del 74,25% en WikiText-2).
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas KL y top-1 por variante, lo que sirve para estudios de compresion de modelos y para elegir el nivel de cuantizacion optimo en funcion de la tolerancia a la degradacion.
- Despliegue en Mac Studio con memoria unificada: con 128 GB y la variante Q8_0 se puede servir el modelo con contexto de 32K en hardware Apple Silicon, segun la tabla de hardware del autor.
- Entornos sin conectividad o con requisitos de privacidad: al ser un GGUF local con licencia Apache 2.0, se puede ejecutar en maquinas aisladas sin enviar datos a terceros.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K). Incluye metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,10 GB | 0,515055 | 74,25% | 0,381987 | 72,72% |
| Q3_K_M | 4,00 GB | 0,248070 | 82,61% | 0,111249 | 84,48% |
| IQ4_XS | 4,43 GB | 0,155289 | 87,36% | 0,042057 | 90,70% |
| Q4_K_S | 4,69 GB | 0,093909 | 88,57% | 0,038634 | 90,56% |
| Q4_K_M | 4,94 GB | 0,081845 | 89,32% | 0,031220 | 91,50% |
| Q5_K_M | 5,80 GB | 0,098864 | 92,12% | 0,010759 | 95,09% |
| Q6_K | 6,71 GB | 0,017476 | 95,52% | 0,004127 | 96,71% |
| Q8_0 | 8,68 GB | 0,025946 | 96,70% | 0,001354 | 98,41% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,10 GB (Q2_K) y 8,68 GB (Q8_0) solo para los pesos; hay que anadir la memoria para el contexto KV, que con 32K tokens incrementa el consumo de forma significativa.
- GPU recomendadas segun la model card: RTX 4090 y RTX 3090 (24 GB) con Q8_0 y contexto de 32K; RTX 5090 (32 GB); RTX 6000 Ada (48 GB); H100 (80 GB); RTX PRO 6000 (96 GB).
- Cabe en GPU de consumo: si, desde tarjetas con 6-8 GB para las variantes Q2_K a Q4_K_S, y con 24 GB para Q8_0 con contexto completo.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Memoria unificada: Mac Studio M5 Max con 128 GB soporta Q8_0 con 32K de contexto segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite-3.3-8b-instruct (este GGUF) | 8,17B | 32K | Apache 2.0 | GGUF | Cuantizaciones calibradas con imatrix y metricas KL publicadas |
| ibm-granite/granite-3.3-8b-instruct (base) | 8,17B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Alternativas de 7-8B de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos de 7-8B en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: Q2_K baja al 74,25% de acuerdo top-1 en WikiText-2, lo que puede afectar a tareas de razonamiento y codigo.
- La model card no documenta sesgos conocidos del modelo base; deben consultarse en la ficha del modelo original de IBM.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 8B; no se han publicado evaluaciones especificas de factualidad en esta publicacion.
- Idiomas soportados no documentados en esta ficha; no se debe asumir cobertura multilingue sin verificar el modelo base.
- El contexto documentado es de 32K tokens en las configuraciones de hardware indicadas; superarlo puede degradar la calidad o fallar.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base de IBM por si anaden condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre estas cuantizaciones.
- Las fechas de creacion y actualizacion del repositorio (diciembre de 2026) deben tratarse con cautela.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Repositorio del autor (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
