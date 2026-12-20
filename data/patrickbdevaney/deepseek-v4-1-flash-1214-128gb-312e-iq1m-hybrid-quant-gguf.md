# patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-Hybrid-Quant-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-Hybrid-Quant-GGUF es una cuantizacion agresiva del modelo MoE DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek y publicado en `deepseek-ai/DeepSeek-V4.1-Flash-1214`) realizada por el usuario patrickbdevaney. El modelo base cuenta con aproximadamente 763.000 millones de parametros, la mayoria alojados en 384 expertos enrutados por capa a lo largo de 40 capas. Esta ficha empaqueta el modelo en un GGUF de 104,8 GB (6 shards) para que quepa en una maquina con 128 GB de memoria unificada, concretamente una NVIDIA Jetson AGX Thor.

La relevancia de esta publicacion radica en que demuestra una via practica para ejecutar un modelo de casi 763B en hardware de borde con memoria unificada, combinando poda de expertos (se conservan 312 de 384 por capa), cuantizacion mixta IQ1_M/NVFP4 a unos 1,77 bits por peso, y un fork especifico de llama.cpp con soporte para Engram (tablas de lookup n-grama) y vision (mmproj). Incluye ademas un drafter especulativo opcional (DSpark) y una plantilla de chat embebida compatible con tool calling y llamadas paralelas.

El modelo se distribuye bajo licencia MIT, con pipeline `image-text-to-text`, y esta pensado para despliegue local en entornos con 128 GB de memoria unificada. No es compatible con llama.cpp estandar, Ollama ni LM Studio: requiere el fork del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer con 40 capas y 384 expertos enrutados por capa (312 conservados tras poda), mas tablas Engram de lookup n-grama |
| Parametros totales | ~763.000 millones (modelo base); 449.944.496.952 parametros en los pesos del GGUF segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens probados en llama.cpp; el motor CUDA del mismo autor reporta hasta 200.000 tokens |
| Tipos de cuantizacion | IQ1_M (mayoria de expertos), mezcla con NVFP4; drafter opcional en Q8_0; mmproj en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (6 shards, 104,8 GB) + mmproj (0,97 GB) + drafter opcional (7,98 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de aproximadamente 763B parametros con 40 capas, donde casi todos los parametros residen en 384 expertos enrutados por capa, complementados por dos tablas Engram de lookup n-grama de unos 203 GB en total. La cuantizacion aplicada por el autor combina cuatro tecnicas: poda de expertos (se conservan 312 de 384 por capa, seleccionados por saliencia medida como masa de enrutamiento y norma de salida por dominio sobre un corpus de calibracion, con un solver que elige conjuntamente el conjunto de expertos y la precision de cada uno bajo un presupuesto fijo de bytes), cuantizacion mixta a unos 1,77 bits por peso (mayoria IQ1_M con algunos expertos en NVFP4), y soporte de tablas Engram mediante ficheros de filas construidos una vez a partir del modelo base (unos 203 GB en NVMe local).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta ficha es el fork de llama.cpp (`patrickbdevaney/llama.cpp`, rama `deepseek-v4.1-reap-thor`, tag `v41-1214-u312`) que anade soporte para Engram, plantilla de chat Jinja embebida byte a byte identica a la del modelo 1214, parseo de tool calls y tool calls paralelas, vision via mmproj, y decodificacion especulativa con el drafter DSpark. El autor reporta fidelidad medida frente al modelo sin podar: en 104.107 tokens reservados, la concordancia top-1 es 0,7295 y la KL top-32 es 0,7406 con el fork de llama.cpp (0,7278 y 0,7511 con su motor CUDA).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat propia del modelo 1214 embebida en el GGUF.
- Entrada de imagen (vision) mediante el fichero mmproj en bf16; el autor reporta una comprobacion de cordura de imagen con 12/12 aciertos.
- Tool calling y tool calls paralelas, con parseo integrado en el fork de llama.cpp.
- Razonamiento y generacion de codigo (capacidades inherentes al modelo base DeepSeek-V4.1-Flash-1214, aunque no se detallan benchmarks en la informacion disponible).
- Modo de decodificacion especulativa opcional con el drafter DSpark (Q8_0), que aporta aproximadamente un 14 % adicional de velocidad de decode.
- API compatible con OpenAI (`/v1/chat/completions`) servida por `llama-server`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en Jetson AGX Thor o maquina con 128 GB de memoria unificada: el modelo cabe completo en memoria con 11,6 GiB libres a 16K de contexto (sin drafter), lo que permite inferencia de un MoE de ~763B en hardware de borde sin GPU de datacenter.
- Asistente conversacional con vision en entornos aislados: al incluir mmproj y plantilla de chat propia, puede gestionar conversaciones multi-turno con imagenes en un unico servidor llama.cpp con API OpenAI, adecuado para escenarios sin conectividad a la nube.
- Agentes con tool calling: el fork parsea tool calls y tool calls paralelas, lo que permite integrar el modelo en flujos agenticos que invocan funciones externas (busqueda, calculo, APIs) desde un endpoint local.
- Generacion de codigo asistida en estaciones de trabajo con memoria unificada: el modelo base es un DeepSeek-V4.1-Flash, familia orientada a codigo y razonamiento; el endpoint OpenAI permite conectarlo a editores o pipelines locales.
- Prototipado de investigacion sobre poda de expertos y cuantizacion extrema: la ficha documenta el metodo U312g (poda por saliencia + precision mixta bajo presupuesto de bytes) y publica metricas de fidelidad (KL top-32, concordancia top-1), lo que la convierte en referencia reproducible para estudiar el compromiso entre compresion y calidad.
- Servicio de inferencia con latencia moderada en borde: con el drafter DSpark se alcanzan ~9,1 tok/s en decode (frente a ~8,1 tok/s en modo plano) a 16K de contexto, suficiente para aplicaciones interactivas no criticas en tiempo real.
- Evaluacion comparativa de motores de inferencia: el autor publica cifras del mismo peso en llama.cpp frente a su motor CUDA (24,1 tok/s a 8K y 22,4 tok/s a 200K en decode), util para decidir el stack de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad frente al modelo base sin podar y cifras de rendimiento de inferencia en Jetson AGX Thor (128 GB):

| Metrica | llama.cpp fork (esta ficha) | Motor CUDA (repo Thor) |
|---|---|---|
| Decode plano | ~8,1 tok/s (16K contexto) | 24,1 tok/s @ 8K; 22,4 tok/s @ 200K |
| Decode especulativo | ~9,1 tok/s (drafter DSpark) | 32,1 tok/s @ 8K |
| Prefill | ~36 tok/s en prompts cortos; lento en largos | 311 tok/s @ 8K |
| KL top-32 vs modelo base | 0,7406 | 0,7511 |
| Concordancia top-1 vs modelo base | 0,7295 | 0,7278 |
| Pesos | 104,8 GB GGUF en 6 shards + 0,97 GB mmproj + 7,98 GB drafter opcional | 108,3 GiB + 3,42 GiB overlay |

Las velocidades de llama.cpp son medianas sobre 12 prompts con salidas de 256 tokens. El brazo plano tenia el mmproj cargado; el brazo con drafter no.

## Requisitos de hardware

- Memoria: aproximadamente 128 GB de memoria unificada. Probado solo en NVIDIA Jetson AGX Thor (128 GB, CUDA, sm_110). A 16K de contexto, la memoria libre minima observada fue de 11,6 GiB en modo plano (con mmproj) y 3,8 GiB con el drafter (sin mmproj).
- Plataformas no probadas: DGX Spark, AMD Strix Halo 128 GB y Apple Silicon de 128 GB se consideran plausibles pero no se han ejecutado; el autor publica recetas de portado en el directorio `PORTING/` de su repositorio.
- Disco: unos 105 GB para el GGUF; adicionalmente unos 203 GB en NVMe local para los dos ficheros de filas Engram, que se construyen una vez a partir del modelo base.
- GPU recomendadas: Jetson AGX Thor (unico probado). Para otra GPU NVIDIA hay que fijar su compute capability en la compilacion (por ejemplo `89`), aunque el autor indica que no esta probado.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de menos de 128 GB de memoria unificada.
- Opciones de despliegue: exclusivamente el fork `patrickbdevaney/llama.cpp` (rama `deepseek-v4.1-reap-thor`, tag `v41-1214-u312`) con `llama-server`. llama.cpp estandar, Ollama y LM Studio no pueden cargar el fichero todavia. El autor ofrece tambien un motor CUDA propio en el repo Thor, aproximadamente 3x mas rapido.
- Latencia y throughput: ~8,1 tok/s decode plano y ~9,1 tok/s con drafter en llama.cpp; prefill ~36 tok/s en prompts cortos y lento en prompts largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M (esta ficha) | ~763B totales (449.944.496.952 en pesos GGUF) | 16K probado en llama.cpp; 200K en motor CUDA | MIT | GGUF en HF, requiere fork de llama.cpp | Poda a 312/384 expertos, ~1,77 bits/peso, vision y tool calling |
| DeepSeek-V4.1-Flash-1214 (modelo base) | ~763B | no disponible | no disponible en esta ficha | `deepseek-ai/DeepSeek-V4.1-Flash-1214` en HF | Sin poda ni cuantizacion; requiere mucho mas de 128 GB |
| DeepSeek-V4.1-Flash-1214-128GB-312E-Thor (motor CUDA del mismo autor) | mismos pesos | hasta 200K | MIT | repo Thor en HF | ~3x mas rapido en decode (24,1 tok/s @ 8K) y prefill (311 tok/s @ 8K) |
| Alternativas de la misma categoria (MoE ~700B en 128 GB) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Requiere un fork especifico de llama.cpp: llama.cpp estandar, Ollama y LM Studio no cargan el fichero. Esto limita la portabilidad y anade mantenimiento.
- Probado unicamente en Jetson AGX Thor (sm_110); otras plataformas con 128 GB de memoria unificada son plausibles pero no verificadas.
- La cuantizacion a ~1,77 bits por peso y la poda de 72 expertos por capa introducen degradacion medible: concordancia top-1 de 0,7295 y KL top-32 de 0,7406 frente al modelo sin podar. No es equivalente al modelo base en calidad.
- El prefill es lento en prompts largos (~36 tok/s en cortos), lo que penaliza cargas con contextos extensos o RAG.
- Los ficheros de filas Engram (~203 GB en NVMe) son obligatorios y deben construirse una vez a partir del modelo base; no vienen incluidos en el repo.
- El drafter y el mmproj compiten por memoria: con ambos cargados en el build 1017 quedaban menos de 3 GiB libres, por lo que en la practica hay que elegir entre vision y decodificacion especulativa.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base.
- Licencia MIT: permite uso comercial, pero la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` no se detalla en la informacion proporcionada y conviene verificarla antes de produccion.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay datos de evaluacion especificos para esta cuantizacion.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-Hybrid-Quant-GGUF
- Modelo base: `deepseek-ai/DeepSeek-V4.1-Flash-1214` (referenciado en la model card; URL no proporcionada)
- Fork de llama.cpp: https://github.com/patrickbdevaney/llama.cpp/tree/deepseek-v4.1-reap-thor (tag `v41-1214-u312`)
- Repositorio del proyecto y recetas de portado: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor (directorio `PORTING/`)
- Variante con motor CUDA: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-Thor
