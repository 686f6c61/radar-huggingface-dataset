# patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-GGUF es una cuantizacion GGUF del modelo MoE DeepSeek-V4.1-Flash-1214 (aproximadamente 763.000 millones de parametros totales), empaquetada en unos 104,8 GB para ejecutarse en una unica maquina con 128 GB de memoria unificada. El trabajo lo firma el usuario patrickbdevaney y se apoya en un fork propio de llama.cpp con soporte para la arquitectura DeepSeek V4.1, vision (mmproj) y un drafter especulativo opcional (DSpark).

El modelo base es un mixture-of-experts de 40 capas con 384 expertos enrutados por capa, mas dos tablas de lookup n-gram (Engram) de unos 203 GB. La cuantizacion aplica poda de expertos (se conservan 312 de 384 por capa, seleccionados por saliencia) y un pool de expertos en precision mixta de aproximadamente 1,77 bits por peso, mayoritariamente IQ1_M. El resultado cabe en 128 GB de memoria unificada y mantiene una fidelidad medida frente al modelo sin podar de 0,7295 de acuerdo top-1 y 0,7406 de KL top-32 sobre 104.107 tokens reservados.

Es relevante porque demuestra que un MoE de clase 700B puede servirse en hardware de borde con memoria unificada (Jetson AGX Thor, 128 GB) manteniendo entrada de imagen, tool calling y plantilla de chat propia, aunque exige compilar un fork especifico de llama.cpp y construir ficheros auxiliares Engram de unos 203 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con 40 capas, 384 expertos enrutados por capa y tablas Engram n-gram |
| Parametros totales | 449.944.496.952 (metadatos del Hub); el modelo base se describe con ~763B |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens probados en este repo; el motor CUDA del autor reporta 200K |
| Tipos de cuantizacion | IQ1_M (pool mixto de expertos a ~1,77 bits por peso), mmproj en bf16, drafter en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (6 shards, 104,8 GB) + mmproj (0,97 GB) + drafter opcional (7,98 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 40 capas y 384 expertos enrutados por capa, complementado con dos tablas de lookup n-gram denominadas Engram que ocupan aproximadamente 203 GB. La cuantizacion de este repo parte de `deepseek-ai/DeepSeek-V4.1-Flash-1214` y aplica tres movimientos tecnicos: poda de expertos a 312 de 384 por capa (ranking por saliencia, medida como masa de enrutamiento y norma de salida por dominio sobre un corpus de calibracion), seleccion conjunta de keep-set y precision por experto bajo un presupuesto fijo de bytes (build "U312g"), y un pool de expertos en precision mixta a unos 1,77 bits por peso, mayoritariamente IQ1_M.

La ficha del autor no detalla datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO). Si documenta mecanismos de inferencia: decodificacion especulativa mediante un drafter DSpark opcional (Q8_0, hasta 3 tokens de borrador, `p-min` 0,5) que aporta aproximadamente un 14 % de mejora en decodificacion, y ficheros Engram obligatorios que se construyen una sola vez a partir del modelo base. Todos los controles de calidad se registraron antes de ejecutarse (fidelidad, 20/20 prompts de humo, plantilla de chat, fin de turno, drafter y 12/12 en comprobacion de imagen).

## Capacidades

- Generacion de texto conversacional con plantilla de chat propia incrustada en el GGUF.
- Entrada multimodal de imagen mediante mmproj (pipeline `image-text-to-text`); comprobacion de imagen superada 12/12.
- Tool calling y tool calling en paralelo, con parseo integrado en el fork de llama.cpp.
- Razonamiento multi-paso y soporte de agentes mediante el formato de chat y el parseo de llamadas a herramientas.
- Decodificacion especulativa opcional con drafter DSpark.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`) a traves de `llama-server`.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local para estaciones de trabajo con 128 GB de memoria unificada: el modelo puede atender peticiones de generacion y refactorizacion con tool calling, integrándose en flujos tipo IDE o CLI sin salida a la nube.
- Atencion al cliente automatizada con contexto medio: la ventana probada de 16K tokens permite conversaciones multi-turno con historial e instrucciones de sistema extensas, y la plantilla de chat propia asegura formato consistente.
- Analisis de documentos con imagenes: la entrada multimodal (mmproj) permite extraer informacion de capturas, diagramas o formularios y devolver texto estructurado.
- Agentes con uso de herramientas: el parseo de tool calls y de llamadas paralelas permite construir agentes que consulten APIs o bases de datos y encadenen varios pasos.
- Prototipado de investigacion en modelos MoE de gran escala: sirve para estudiar el impacto de la poda de expertos y de la cuantizacion agresiva comparando la salida frente al modelo base con metricas de KL y acuerdo top-1.
- Despliegue en borde con memoria unificada (Jetson AGX Thor): un unico nodo de 128 GB puede servir el modelo con vision y tool calling, util en escenarios sin conectividad o con requisitos de privacidad.
- Evaluacion comparativa de motores de inferencia: el mismo juego de pesos esta disponible tambien para un motor CUDA del autor, lo que permite medir diferencias de rendimiento y fidelidad entre llama.cpp y CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica metricas de fidelidad frente al modelo base sin podar y de velocidad en Jetson AGX Thor:

| Metrica | llama.cpp fork (este repo) | Motor CUDA (repo Thor) |
|---|---|---|
| Acuerdo top-1 con el modelo base (104.107 tokens) | 0,7295 | 0,7278 |
| KL top-32 frente al modelo base | 0,7406 | 0,7511 |
| Decodificacion simple | ~8,1 tok/s (contexto 16K) | 24,1 tok/s a 8K; 22,4 a 200K |
| Decodificacion con drafter | ~9,1 tok/s (DSpark) | 32,1 tok/s a 8K |
| Prefill | ~36 tok/s en prompts cortos; lento en largos | 311 tok/s a 8K |
| Pesos | 104,8 GB GGUF en 6 shards + 0,97 GB mmproj + 7,98 GB drafter | 108,3 GiB + 3,42 GiB overlay |

Las velocidades de llama.cpp son medianas sobre 12 prompts con salidas de 256 tokens.

## Requisitos de hardware

- Memoria: aproximadamente 128 GB de memoria unificada. Probado solo en NVIDIA Jetson AGX Thor (128 GB, CUDA, sm_110). Con contexto de 16K, la memoria libre minima observada fue de 11,6 GiB en modo simple (con mmproj) y 3,8 GiB con el drafter (sin mmproj).
- GPU recomendadas: Jetson AGX Thor (unico probado). Plataformas plausibles pero no probadas: DGX Spark, AMD Strix Halo 128 GB y Apple Silicon de 128 GB.
- Cabida en GPU de consumo: no; el peso de 104,8 GB excede la VRAM de cualquier GPU de consumo actual.
- Disco: unos 105 GB para el GGUF y unos 203 GB adicionales en NVMe local para los dos ficheros de filas Engram, que se construyen una vez desde el modelo base.
- Despliegue: requiere el fork `patrickbdevaney/llama.cpp` (rama `deepseek-v4.1-reap-thor`, tag `v41-1214-u312`). llama.cpp estandar, Ollama y LM Studio no pueden cargar el fichero todavia.
- Latencia y throughput: ~8,1 tok/s de decodificacion y ~36 tok/s de prefill en prompts cortos en llama.cpp; el motor CUDA del autor alcanza 24,1 tok/s de decodificacion a 8K y 311 tok/s de prefill a 8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-GGUF (este repo) | ~763B totales (449.944.496.952 en metadatos del Hub), 312/384 expertos por capa | 16K probado en llama.cpp; 200K en motor CUDA | ~8,1 tok/s decodificacion en Jetson Thor; acuerdo top-1 0,7295 con el base | MIT | GGUF en Hugging Face, requiere fork de llama.cpp |
| DeepSeek-V4.1-Flash-1214-128GB-312E-Thor | mismos pesos, motor CUDA | hasta 200K | 24,1 tok/s a 8K; 32,1 tok/s con drafter | MIT | Hugging Face, motor CUDA del autor |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | ~763B | no disponible | referencia de fidelidad | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ1_M a ~1,77 bits por peso y la poda de 72 expertos por capa introducen perdida de fidelidad: el acuerdo top-1 con el modelo base es 0,7295, por lo que no es equivalente al modelo sin cuantizar.
- El prefill en prompts largos es lento en llama.cpp (~36 tok/s en cortos y degradacion en largos); para cargas con prompts extensos conviene el motor CUDA del autor.
- No carga en llama.cpp estandar, Ollama ni LM Studio; requiere compilar el fork y construir los ficheros Engram (~203 GB en NVMe).
- El drafter y el mmproj compiten por memoria: con ambos cargados la memoria libre cae por debajo de 3 GiB; el autor recomienda no usar mmproj junto al drafter.
- Solo hay validacion en Jetson AGX Thor (sm_110); otras GPU NVIDIA requieren ajustar `CMAKE_CUDA_ARCHITECTURES` y no estan probadas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; se recomienda validacion en produccion.
- Idiomas soportados: no disponible.
- Licencia MIT, permisiva para uso comercial, pero el modelo base y los ficheros Engram derivados deben revisarse por si heredan restricciones adicionales no documentadas aqui.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repo del motor CUDA (Thor): https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-Thor
- Fork de llama.cpp: https://github.com/patrickbdevaney/llama.cpp/tree/deepseek-v4.1-reap-thor
- Recetas de portabilidad: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/tree/main/PORTING
