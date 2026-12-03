# Xylolabs/Spark-X2.6-4B-GGUF

## Resumen

Spark-X2.6-4B-GGUF es la escalera de cuantizaciones GGUF publicada por Xylolabs para el modelo base XHToken/Spark-X2.6-4B, un transformer de 4.112.079.360 parametros (aproximadamente 4,1 mil millones) orientado a generacion de texto conversacional. El repositorio no contiene pesos originales, sino ocho ficheros GGUF calibrados con imatrix (Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K y Q8_0) listos para ejecutarse con llama.cpp.

La relevancia de esta publicacion es practica: permite desplegar un modelo de 4B en hardware de consumo con perdida de calidad medible y documentada. El autor aporta una tabla de divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que permite elegir la cuantizacion segun el presupuesto de VRAM y la tolerancia a degradacion. La ventana de contexto indicada en la tabla de hardware es de 32K tokens.

La licencia es Apache 2.0, lo que facilita el uso comercial sin restricciones adicionales conocidas. El repo ocupa 22,1 GB en total (suma de todas las cuantizaciones) y no registra descargas ni likes en el momento de la consulta. No se dispone de informacion sobre composicion del dataset de entrenamiento, idiomas soportados ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles); cuantizacion GGUF para llama.cpp |
| Parametros totales | 4.112.079.360 (~4,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |
| Commit del modelo base | 3460bfa8 |
| Tamano del repo | 22,1 GB (todas las cuantizaciones) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 4,1B parametros del que no se detallan en la informacion disponible ni la composicion del dataset, ni el numero de tokens de entrenamiento, ni si hubo fases de RLHF o DPO. La model card del repositorio GGUF se centra exclusivamente en el proceso de cuantizacion, no en el entrenamiento del modelo original.

La innovacion tecnica documentada es el uso de calibracion imatrix para generar las cuantizaciones, una tecnica que ajusta los pesos cuantizados usando estadisticas de activaciones sobre un corpus de calibracion, mejorando la fidelidad respecto a la cuantizacion ingenua en rangos bajos (Q2_K, Q3_K_M, IQ4_XS). El autor evalua cada variante midiendo divergencia KL media y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada, lo que constituye una validacion cuantitativa poco habitual en publicaciones de GGUF.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Ejecucion local con llama.cpp, incluida la carga directa desde Hugging Face mediante `llama-cli -hf`.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere integracion en servicios de inferencia.
- Ventana de contexto de 32K tokens segun la tabla de hardware del autor.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso o modo thinking: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).

## Casos de uso

- Asistente conversacional local: con la cuantizacion Q4_K_M (2,60 GB) el modelo cabe en GPUs de consumo y permite desplegar un chatbot multi-turno en estaciones de trabajo sin GPU dedicada de datacenter, usando llama.cpp como backend.
- Generacion de texto en el borde (edge): la variante Q2_K (1,79 GB) permite ejecutar el modelo en equipos con poca VRAM o en CPU, adecuada para prototipos y tareas de baja criticidad donde prima la latencia y el coste.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir o extraer informacion de contratos, informes o transcripciones de decenas de paginas en una sola pasada.
- Clasificacion y etiquetado de texto por lotes: el bajo coste de inferencia de un 4B cuantizado a Q5_K_M (2,98 GB) lo hace viable para pipelines de etiquetado a gran escala en CPU o GPU modesta.
- Prototipado rapido de aplicaciones LLM: la disponibilidad de ocho niveles de cuantizacion con metricas de fidelidad permite al desarrollador elegir el punto de equilibrio entre calidad y recursos antes de comprometerse con un despliegue mayor.
- Evaluacion comparativa de cuantizaciones: el repositorio sirve como caso de estudio para medir el impacto real de imatrix y de cada nivel de cuantizacion sobre la calidad, util para equipos que calibran sus propios despliegues.
- Despliegue en Apple Silicon: la tabla de hardware incluye Mac Studio M5 Max con 128 GB, lo que permite ejecutar Q8_0 (4,38 GB) con contexto completo de 32K en hardware de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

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

Lectura de los datos: Q5_K_M es el primer nivel que supera el 89% de acuerdo top-1 en WikiText-2, mientras que Q4_K_M se queda en 81,69%. Q2_K degrada severamente la fidelidad (54,30% top-1) y no deberia usarse en produccion. IQ4_XS ofrece mejor KL que Q4_K_S y Q4_K_M con menor tamano, lo que lo convierte en la opcion de 4 bits mas eficiente en calidad por byte.

## Requisitos de hardware

- VRAM estimada: desde ~2 GB para Q2_K hasta ~4,5 GB para Q8_0, mas el espacio de cache KV correspondiente al contexto configurado.
- GPU recomendadas segun el autor: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB), todas ellas ejecutando Q8_0 con contexto de 32K.
- Cabe en GPU de consumo: si. Cualquier GPU con 6-8 GB de VRAM puede ejecutar Q5_K_M o Q6_K; Q8_0 requiere ~5 GB efectivos.
- Apple Silicon: Mac Studio M5 Max (128 GB) validado por el autor para Q8_0 a 32K de contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por formato GGUF, cualquier frontend compatible como Ollama o LM Studio (no listados explicitamente por el autor). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que no se garantiza su uso.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base frente a alternativas, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Spark-X2.6-4B-GGUF | ~4,1B | 32K | GGUF | Apache 2.0 | Escalera de 8 cuantizaciones con metricas KL |
| XHToken/Spark-X2.6-4B | ~4,1B | no disponible | safetensors | Apache 2.0 | Modelo base, sin benchmarks publicos en esta ficha |
| Alternativas de ~4B (p. ej. familias Llama, Qwen, Phi) | 3-4B | variable | safetensors/GGUF | variable | No se dispone de comparacion cuantitativa en la informacion proporcionada |

No es posible establecer una comparacion de rendimiento con modelos de la misma categoria porque no hay benchmarks publicados del modelo base en la informacion disponible.

## Limitaciones y advertencias

- Ausencia total de benchmarks estandar: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de razonamiento, lo que impide validar la calidad del modelo base frente a alternativas.
- Idiomas no documentados: no se especifica que lenguas soporta ni su calidad en castellano; conviene evaluar antes de usarlo en produccion en espanol.
- Degradacion severa en cuantizaciones bajas: Q2_K y Q3_K_M pierden mas del 25% y el 45% de acuerdo top-1 respectivamente; no son aptas para tareas sensibles a la fidelidad.
- Riesgo de alucinacion: inherente a modelos generativos de este tamano; no hay evaluacion de factualidad publicada.
- Sesgos: no hay informacion sobre el dataset de entrenamiento ni sobre evaluaciones de sesgo, por lo que no pueden descartarse sesgos de genero, raza o idioma.
- Contexto efectivo: los 32K se indican en la tabla de hardware, pero no se documenta la calidad de recuperacion en contextos largos (needle-in-a-haystack u otras pruebas).
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la model card de XHToken/Spark-X2.6-4B.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni comunidad que valide los resultados.
- Sin soporte documentado de tool calling ni agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio de herramientas del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada.
