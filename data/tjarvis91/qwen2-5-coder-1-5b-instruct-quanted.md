# tjarvis91/Qwen2.5-Coder-1.5B-Instruct-quanted

## Resumen

Qwen2.5-Coder-1.5B-Instruct-quanted es una version cuantizada del modelo Qwen2.5-Coder-1.5B-Instruct de Alibaba Qwen, publicada por Thomas D. Jarvis (JE Horizon LLC) bajo el identificador tjarvis91. El modelo original es un transformer decoder-only de 1.540 millones de parametros especializado en generacion de codigo y conversacion tecnica. Esta version aplica la tecnica propietaria LookAtMyQuant (LAMQ), que combina una transformada de Hadamard con cuantizacion row-trellis para comprimir los pesos a 3,013 bits efectivos por peso.

El resultado es un pack de pesos de 0,541 GiB frente a los 2,875 GiB del modelo original en BF16, lo que supone una compresion de 5,31 veces. El coste en calidad medido por el autor es un incremento de perplejidad del 4,97 por ciento en un conjunto held-out (de 48,6556 a 51,0715) y una divergencia KL de 0,33604 nats/token respecto a BF16. El modelo esta pensado para entornos con VRAM muy limitada que dispongan de un runtime compatible con LAMQ.

La relevancia de esta ficha es doble: por un lado documenta una alternativa de despliegue de bajo consumo para un modelo de codigo pequeno; por otro, advierte de que el formato de pesos no es estandar (no es GGUF ni safetensors convencional cargable por transformers) y requiere software especifico, lo que limita su portabilidad frente a otras cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizacion LAMQ con transformada de Hadamard y row-trellis |
| Parametros totales | 1.462.193.920 (metadatos del Hub); 1,54B segun la model card |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-1.5B-Instruct soporta 32.768 tokens, dato no confirmado para esta version) |
| Tipos de cuantizacion | LAMQ row-trellis con Hadamard, 3,013 bits efectivos por peso; 197 matrices cuantizadas |
| Idiomas soportados | Ingles (segun metadatos del Hub y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado, requiere lamq.json y un runtime compatible con LookAtMyQuant |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-Coder-1.5B-Instruct es un transformer decoder-only denso de la familia Qwen2.5, entrenado por Alibaba Qwen sobre un corpus orientado a codigo y ajustado con instrucciones. Esta version no reentrena el modelo: aplica post-entrenamiento una cuantizacion de pesos. La tecnica LAMQ combina una rotacion de Hadamard (que reparte la energia de los pesos y reduce outliers) con una cuantizacion trellis por filas, alcanzando 3,013 bits efectivos por peso sobre 197 matrices. El pack resultante ocupa 0,541 GiB.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni sobre las fases de RLHF o DPO del modelo base en la documentacion proporcionada. Tampoco se detalla el proceso exacto de calibracion de la cuantizacion (tamano y composicion del conjunto de calibracion). La innovacion tecnica destacable es el propio esquema LAMQ, que prioriza la compresion extrema sobre la compatibilidad con ecosistemas estandar.

## Capacidades

- Generacion de texto y codigo en ingles, heredadas del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Razonamiento tecnico y respuesta a instrucciones conversacionales (variante Instruct).
- Generacion y explicacion de codigo en multiples lenguajes de programacion (capacidad del base, no verificada tras la cuantizacion).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta version cuantizada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Sin soporte de vision ni audio.
- Sin modo thinking explicito documentado.

## Casos de uso

- Autocompletado de codigo en entornos con GPU de gama baja: el pack de 0,541 GiB permite mantener el modelo residente en VRAM junto con el contexto en tarjetas de 4-6 GB, algo inviable con los 2,875 GiB en BF16 mas cache.
- Asistente de codigo en portatiles y equipos de desarrollo sin GPU dedicada: con un runtime LAMQ y CPU, el modelo puede ofrecer sugerencias de codigo en local sin depender de la nube.
- Generacion de tests unitarios y documentacion tecnica: el modelo base esta ajustado para instrucciones, por lo que puede redactar docstrings y casos de prueba a partir de fragmentos de codigo.
- Prototipado rapido de pipelines de IA en entornos con recursos restringidos: util para validar flujos de generacion de codigo antes de migrar a un modelo mayor.
- Educacion y ensenanza de programacion: explicacion de fragmentos de codigo y generacion de ejemplos en ingles con bajo coste de inferencia.
- Investigacion sobre cuantizacion extrema: el modelo sirve como caso de estudio para medir el impacto de 3 bits efectivos por peso en tareas de codigo, comparando contra el base en BF16.
- Despliegue en dispositivos edge o contenedores con limites estrictos de memoria: el peso de 0,541 GiB encaja en imagenes de contenedor pequenas.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion, no resultados en benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | BF16 (base) | LAMQ | Variacion |
|---|---|---|---|
| Tamano de pesos | 2,875 GiB | 0,541 GiB | 5,31x de compresion |
| Bits efectivos por peso | 16 | 3,013 | - |
| Perplejidad held-out | 48,6556 | 51,0715 | +4,97% |
| KL next-token vs BF16 | - | 0,33604 nats/token | - |
| Matrices cuantizadas | - | 197 | - |

No se han publicado resultados de benchmarks de tareas (HumanEval, MBPP, MMLU) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para pesos: aproximadamente 0,55 GB (0,541 GiB) solo para el pack LAMQ; hay que anadir cache KV y overhead del runtime segun la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para contextos cortos; RTX 3050, RTX 4060, GTX 1660 o superiores son suficientes. En A100/H100 el modelo queda sobredimensionado y el cuello de botella sera el runtime LAMQ, no la GPU.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de 4 GB o mas, y potencialmente en CPU.
- Opciones de despliegue: exclusivamente runtimes compatibles con LookAtMyQuant (repositorio github.com/ShinMegamiBoson/lookatmyquant). No es cargable directamente con vLLM, llama.cpp, Ollama ni TGI en su formato actual, salvo conversion previa no documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct-quanted (LAMQ) | 1,54B | No disponible | safetensors LAMQ | Apache 2.0 | Hugging Face, runtime LAMQ |
| Qwen2.5-Coder-1.5B-Instruct (BF16) | 1,54B | 32.768 tokens (modelo base) | safetensors | Apache 2.0 | Hugging Face, transformers/vLLM |
| Qwen2.5-Coder-1.5B-Instruct GGUF (varias comunidades) | 1,54B | 32.768 tokens | GGUF | Apache 2.0 | Hugging Face, llama.cpp/Ollama |
| DeepSeek-Coder-1.3B-Instruct | 1,3B | 16.384 tokens | safetensors/GGUF | DeepSeek License | Hugging Face |

La ventaja de la version LAMQ es el tamano (0,541 GiB frente a los aproximadamente 1 GB de un GGUF Q4_K_M tipico para 1,5B), a costa de perder compatibilidad con el ecosistema estandar de inferencia. Para la mayoria de despliegues en produccion, un GGUF Q4 o Q5 del mismo modelo base ofrece mejor relacion entre compresion, calidad y soporte de herramientas.

## Limitaciones y advertencias

- Formato propietario: requiere un runtime LAMQ especifico; no funciona con transformers, vLLM, llama.cpp, Ollama ni TGI de forma directa.
- Perdida de calidad medible: +4,97 por ciento de perplejidad y 0,33604 nats/token de divergencia KL respecto a BF16; en tareas de codigo el impacto puede ser mayor que en texto general.
- Solo ingles segun metadatos; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion de API, funciones y librerias: inherente a modelos de codigo de 1,5B, agravado por la cuantizacion agresiva.
- Sesgos: no documentados en la model card; se heredan los del modelo base Qwen2.5-Coder, no auditados aqui.
- Licencia Apache 2.0 permite uso comercial, pero la cadena de atribucion incluye tanto a Alibaba Qwen como a JE Horizon LLC; conviene conservar el archivo LICENSE incluido.
- Documentacion limitada: sin benchmarks de tareas, sin detalles de calibracion, sin garantias de soporte a largo plazo del runtime LAMQ.
- Modelo con 0 likes y 196 descargas en el momento de la consulta: comunidad muy reducida, lo que implica poco soporte y validacion independiente escasa.
- Fecha de creacion en el Hub (2026-12-11) posterior a la mayoria de referencias del ecosistema; verificar integridad y procedencia antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tjarvis91/Qwen2.5-Coder-1.5B-Instruct-quanted
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- JE Horizon (organizacion): https://jehorizon.com/
- Papers de JE Horizon: https://jehorizon.com/research/
- Resumenes y citas en GitHub: https://github.com/jarvist0254/research
- Coleccion de Hugging Face de JE Horizon: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Discord de JE Horizon: https://discord.gg/PtuHZDv5ju
