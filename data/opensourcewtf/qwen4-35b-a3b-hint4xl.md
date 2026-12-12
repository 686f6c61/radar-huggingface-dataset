# OpensourceWTF/Qwen4-35B-A3B-HINT4XL

## Resumen

Qwen4-35B-A3B-HINT4XL es un pack cuantizado del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por el equipo Qwen. El pack lo publica OpensourceWTF, un tercero independiente, y no el autor original del modelo base. La cuantizacion emplea los formatos propietarios HINT4XL (4 bits para los expertos enrutados) y HINT8 (8 bits para el tronco), generados con la libreria TurboNAX del mismo autor.

El modelo base es un MoE de 35.000 millones de parametros totales con 3.000 millones activos, segun la nomenclatura A3B del identificador. El pack resultante ocupa 64,44 GB en disco, de los cuales 40,96 GB corresponden a una tabla de embedding n-gram en BF16 que no se ha cuantizado. Sin esa tabla, el pack pesa 23,48 GB. La cuantizacion deja los pesos lineales en 4,857 bits por peso de media.

La relevancia de este pack es acotada: esta disenado exclusivamente para mlx-serve, un servidor de inferencia para Apple silicon, mediante el plugin CommunityServe `qwen4_hint8`, que aprovecha los aceleradores neuronales (NAX) de los chips Apple M5. En el momento de la publicacion el repositorio solo contenia la model card y la licencia, con los archivos del pack aun en proceso de subida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (aproximado, segun el identificador del modelo base) |
| Parametros activos | 3.000 millones (aproximado, segun el identificador A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HINT4XL (4 bits, expertos enrutados) y HINT8 (8 bits, tronco); 4,857 bits por peso de media en pesos lineales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 archivos), con tabla n-gram en BF16 |
| Tamano en disco | 64,44 GB (23,48 GB sin la tabla n-gram) |
| Bits por peso (expertos) | 4,625 |
| Bits por peso (tronco) | 8,125 |
| Id de formato HINT4XL | `hint4l-g16-m8` |
| Runtime soportado | mlx-serve con plugin CommunityServe `qwen4_hint8` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. Incluye una cabeza MTP (multi-token prediction), ya que el pack cuantiza dos bancos de expertos y 16 matrices del tronco pertenecientes a esa cabeza. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica de este pack reside en los formatos de cuantizacion. HINT8 aplica a cada bloque de 256 pesos una rotacion de Hadamard con signo de 256 puntos, almacena un codigo int8 por peso y una escala f32 por bloque (`s = max(a / 127, 1e-20)`, donde `a` es el mayor valor absoluto del bloque); los kernels aplican la misma rotacion a las activaciones de entrada para preservar el producto. HINT4XL reutiliza la rotacion y la escala por bloque de 256 pesos, pero anade un selector de 8 bits por cada grupo de 16 pesos que elige una de las 256 filas de una tabla int8 fija, y un codigo de 4 bits que elige uno de los 16 valores de esa fila; las tablas residen en los kernels TurboNAX y no se almacenan en el pack. Los codigos GPTQ se seleccionaron a partir de las matrices de Hessian del modelo BF16 sobre texto de RedPajama.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B, aunque la model card del pack no las detalla.
- Codigo y matematicas: no documentadas de forma especifica en la informacion disponible.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidad especial: cabeza MTP (multi-token prediction) presente en el modelo base y cuantizada parcialmente en el pack.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple silicon de gama alta: el pack esta pensado para ejecutarse en mlx-serve sobre chips Apple M5, aprovechando los aceleradores neuronales mediante el plugin `qwen4_hint8`. Es adecuado para desarrolladores que quieran servir un MoE de 35.000 millones de parametros en hardware de escritorio Apple sin depender de GPUs dedicadas.
- Despliegue con restricciones de memoria en Mac: con 23,48 GB sin la tabla n-gram, el pack permite cargar el modelo en equipos con memoria unificada moderada, a costa de la tabla de embedding en BF16 que eleva el total a 64,44 GB.
- Evaluacion de tecnicas de cuantizacion: el pack incluye metricas de divergencia KL frente al modelo BF16 (KLD medio 0,034452, misma prediccion top-1 en el 92,59 % de posiciones), lo que lo hace util como referencia para estudiar el impacto de la cuantizacion de 4 y 8 bits en modelos MoE.
- Investigacion sobre formatos de tabla de consulta (lookup table): el esquema HINT4XL con selectores de 8 bits por grupo de 16 pesos y tablas embebidas en los kernels es un caso practico para comparar con GPTQ, AWQ o tecnicas de rotacion tipo QuaRot.
- Prototipado de servidores LLM en macOS: la integracion con mlx-serve y el plugin CommunityServe permite montar un endpoint compatible con OpenAI en un Mac para pruebas de integracion antes de migrar a produccion.
- Analisis de compromiso precision-almacenamiento: la combinacion de 4,625 bits por peso en expertos y 8,125 en el tronco sirve para estudiar estrategias de cuantizacion mixta por tipo de capa.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si incluye metricas de fidelidad frente al modelo BF16:

| Metrica | HINT4XL |
|---|---|
| KLD medio ± error estandar | 0,034452 ± 0,000777 |
| Misma prediccion top-1 ± error estandar | 92,59 ± 0,11 % |
| Ratio de perplejidad ± error estandar | 0,998728 ± 0,000626 |
| KLD p99 | 0,3773 |
| KLD maximo | 8,613 |

La medicion se realizo sobre el conjunto de test de Wikitext-2, preparado como en el codigo de OPTQ (GPTQ), en 36 ventanas de 8.192 tokens y evaluando 294.876 posiciones sobre el vocabulario completo. La referencia fue la release BF16 de Qwen4-35B-A3B ejecutada en oMLX 0.8.5, y el pack se ejecuto en el plugin `qwen4_hint8` en el commit `0ffd0893` con TurboNAX en `13e349fc`. La velocidad no se midio.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 64,44 GB para cargar el pack completo con la tabla n-gram en BF16; 23,48 GB si se omite la tabla.
- Hardware objetivo: chips Apple M5 de la familia M5 (M5, M5 Pro, M5 Max, M5 Ultra), que disponen de aceleradores neuronales (NAX) requeridos por los kernels TurboNAX.
- Equipo de medida declarado: Apple M5 Ultra con 512 GB de memoria unificada.
- GPU dedicadas (NVIDIA, AMD): no soportadas segun la informacion disponible, ya que el runtime es mlx-serve.
- Cabe en GPU de consumo: no aplica; el pack no esta pensado para GPUs dedicadas.
- Opciones de despliegue: mlx-serve con el plugin CommunityServe `qwen4_hint8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HINT4XL (este pack) | 35B totales / 3B activos | no disponible | HINT4XL + HINT8 (4,857 bits/peso) | Apache 2.0 | mlx-serve (Apple M5) |
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Multiples (oMLX, etc.) |
| Otros packs cuantizados de Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de informacion sobre otros packs cuantizados del mismo modelo base ni sobre alternativas de tamano similar con las que comparar rendimiento de forma directa.

## Limitaciones y advertencias

- El repositorio solo contenia la model card y la licencia en el momento de la publicacion (2026-12-11); los archivos del pack estaban en proceso de subida, por lo que no era posible descargar los pesos.
- El pack esta atado al runtime mlx-serve y al plugin `qwen4_hint8`; no es portable a vLLM, llama.cpp u otros servidores sin trabajo adicional.
- Requiere chips Apple M5 con aceleradores neuronales (NAX); no funciona en generaciones anteriores de Apple silicon ni en GPUs dedicadas.
- La tabla de embedding n-gram en BF16 (40,96 GB) representa aproximadamente dos tercios del tamano del pack y no esta cuantizada, lo que limita el ahorro de memoria.
- La fidelidad frente al modelo BF16 no es perfecta: KLD maximo de 8,613 y KLD p99 de 0,3773 indican que algunas posiciones se desvian notablemente de la distribucion original.
- La evaluacion de calidad se limita a Wikitext-2; no hay datos sobre rendimiento en codigo, matematicas, razonamiento o tareas multilingues.
- No se han publicado mediciones de velocidad ni de latencia.
- Los sesgos conocidos del modelo base no se documentan en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del runtime mlx-serve.
- El autor del pack es un tercero (OpensourceWTF), no el equipo Qwen; la responsabilidad sobre la calidad de la cuantizacion recae en el publicador del pack.

## Enlaces

- Repositorio del pack: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT4XL
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Runtime mlx-serve: https://github.com/ddalcu/mlx-serve
