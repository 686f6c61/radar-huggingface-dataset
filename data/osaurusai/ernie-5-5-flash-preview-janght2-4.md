# OsaurusAI/ERNIE-5.5-Flash-Preview-JANGHT2.4

## Resumen

OsaurusAI/ERNIE-5.5-Flash-Preview-JANGHT2.4 es una cuantizacion para Apple Silicon del modelo de texto ERNIE 5.5 Flash Preview de Baidu, publicada por OsaurusAI. Se trata de una adaptacion orientada al runtime propietario Osaurus (basado en MLX) que reduce el checkpoint original de 279.590 millones de parametros a un paquete de 92,98 GB en disco (84,97 GB de pesos objetivo mas 8,01 GB de un drafter especulativo DSpark empaquetado).

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 43 capas: 37 capas de atencion HCA y 6 capas de atencion MLA/DSA dispersa. Activa aproximadamente 14.000 millones de parametros por token, lo que lo situa en la categoria de modelos MoE de gran tamano pero coste de inferencia contenido. Esta version concreta aplica cuantizacion JANGT2 en el tronco y bancos de expertos JANGH2/JANGH3, alcanzando 2,431 bits por parametro fuente en los shards objetivo (excluyendo DSpark).

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un MoE de casi 280.000 millones de parametros en hardware de consumo de gama alta (Apple M5 Ultra con 256 GB de memoria unificada), con velocidades medidas de 38,8 a 67,7 tokens por segundo segun se active o no la decodificacion especulativa. Es un caso practico de cuantizacion agresiva con preservacion de fidelidad de distribucion de tokens (86,00 % de acuerdo top-1 frente al checkpoint nativo en la suite de evaluacion del autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 43 capas (37 HCA + 6 MLA/DSA dispersa) |
| Parametros totales | 27.831.445.535 (segun safetensors del repo cuantizado); 279.590 millones en el modelo base original |
| Parametros activos | Aproximadamente 14.000 millones por token (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | JANGT2 (tronco), JANGH2/JANGH3 (bancos de expertos), MXFP8/BF16 nativo en el tronco objetivo, W4A8 y affine 4-bit g64 en el drafter DSpark; 2,431 bits por parametro fuente en shards objetivo |
| Idiomas soportados | Ingles, espanol, frances, japones |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX), con drafter DSpark empaquetado en `dspark/` |

## Arquitectura y entrenamiento

El modelo base ERNIE 5.5 Flash Preview emplea una arquitectura MoE con 43 capas, de las cuales 37 son capas de atencion HCA y 6 son capas de atencion MLA/DSA (Multi-head Latent Attention con atencion dispersa). Activa aproximadamente 14.000 millones de parametros de un total de 279.590 millones, lo que reduce el coste computacional por token manteniendo una capacidad de representacion propia de un modelo mucho mayor.

Esta version cuantizada sustituye los expertos nativos en MXFP4 empaquetado por bancos calibrados JANGT2 y JANGH2/JANGH3, manteniendo el tronco objetivo en MXFP8/BF16 nativo. Incorpora un drafter especulativo DSpark de 3 capas (JANGH3 W4A8 mas proyeccion de caracteristicas affine 4-bit con grupo g64), con tamano de bloque 7 y una escalera adaptativa de borrador de 1 a 14 tokens. El drafter se descubre automaticamente por el runtime Osaurus y permite alternar entre decodificacion autorregresiva pura y decodificacion especulativa adaptativa sin descargar los pesos objetivo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto con modo de razonamiento nativo configurable en cuatro niveles: Off, Low, Medium y High (por defecto High).
- Razonamiento de multiples pasos y matemáticas, con especial fidelidad en el slice de razonamiento y matematicas (90,06 % de acuerdo top-1 frente al checkpoint nativo).
- Generacion de codigo en Python, Rust, Swift, Go, TypeScript, C++, SQL y Java.
- Protocolo nativo de llamada a herramientas mediante las etiquetas `ernie:tool_call` y `ernie:tool_output`.
- Capacidades multilingues en ingles, espanol, frances y japones.
- Decodificacion especulativa adaptativa mediante el drafter DSpark empaquetado, con conmutacion en caliente entre modo autorregresivo y adaptativo.
- Flujos de terminal y seguridad defensiva, con rendimiento medido en los slices correspondientes de la suite de evaluacion del autor.
- No dispone de capacidades de vision ni audio: el modelo base es explicitamente de texto.

## Casos de uso

- Asistencia de codigo en local: el modelo puede generar y completar codigo en ocho lenguajes distintos (Python, Rust, Swift, Go, TypeScript, C++, SQL, Java) ejecutandose integramente en un Mac de gama alta, lo que permite usarlo en entornos con requisitos de privacidad estrictos sin enviar codigo a la nube.
- Automatizacion de flujos de terminal: con el protocolo nativo de herramientas y el slice de terminal workflows evaluado por el autor, el modelo puede encadenar comandos, interpretar salidas y decidir el siguiente paso en tareas de administracion de sistemas.
- Agentes con llamada a herramientas: la etiqueta `ernie:tool_call` y la fidelidad medida del 94,12 % en el slice de tool protocol lo hacen adecuado para orquestar APIs externas, consultas a bases de datos y servicios web en pipelines de agentes.
- Analisis de seguridad defensiva: el modelo cubre tareas de revision de configuraciones, deteccion de patrones de riesgo y explicacion de hallazgos, con un 86,49 % de acuerdo top-1 en el slice de defensive security de la evaluacion del autor.
- Razonamiento matematico y analisis tecnico: el modo de razonamiento High, con 90,06 % de acuerdo top-1 en razonamiento y matematicas, sirve para resolver problemas de varios pasos, verificar calculos y explicar derivaciones en documentacion tecnica.
- Atencion multilingue: con soporte de espanol, frances, japones e ingles, el modelo puede gestionar conversaciones y generacion de contenido en estos cuatro idiomas, util para equipos distribuidos o documentacion multilingue.
- Prototipado e investigacion en hardware Apple: al ser una cuantizacion MLX con drafter especulativo integrado, permite experimentar con tecnicas de decodificacion especulativa y evaluar el equilibrio entre velocidad y fidelidad en un solo equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona mediciones de fidelidad de distribucion de tokens y velocidad de inferencia local.

Fidelidad de tokens frente al checkpoint nativo (suite de 22 casos, 1.364 posiciones):

| Slice | Posiciones | Acuerdo top-1 | KL medio | KL mediana | KL P95 | KL P99 | ΔNLL |
|---|---:|---:|---:|---:|---:|---:|---:|
| Todas las categorias | 1.364 | 86,00 % | 0,1760 | 0,0368 | 0,7019 | 2,0230 | -0,4018 |
| Razonamiento y matematicas | 312 | 90,06 % | 0,0749 | 0,0295 | 0,2871 | 0,5468 | -0,0151 |
| Codigo | 516 | 88,95 % | 0,1654 | 0,0118 | 0,7268 | 2,1655 | -0,5258 |
| Flujos de terminal | 109 | 70,64 % | 0,2181 | 0,1438 | 0,7497 | 1,1649 | -0,4917 |
| Seguridad defensiva | 111 | 86,49 % | 0,2301 | 0,1172 | 0,5224 | 1,8803 | -0,4630 |
| Multilingue | 194 | 78,87 % | 0,2958 | 0,0439 | 1,4477 | 2,9080 | -0,6645 |
| Instrucciones estructuradas | 71 | 83,10 % | 0,3034 | 0,0756 | 0,8634 | 3,4544 | -0,4715 |
| Protocolo de herramientas | 51 | 94,12 % | 0,0609 | 0,0007 | 0,3599 | 0,5245 | -0,0899 |

Fidelidad por nivel de esfuerzo de razonamiento:

| Slice | Posiciones | Acuerdo top-1 | KL medio | KL mediana | KL P95 | KL P99 | ΔNLL |
|---|---:|---:|---:|---:|---:|---:|---:|
| Esfuerzo alto, continuacion completa | 312 | 90,06 % | 0,0749 | 0,0295 | 0,2871 | 0,5468 | -0,0151 |
| Thinking off, continuacion completa | 1.052 | 84,79 % | 0,2060 | 0,0422 | 0,8036 | 2,3708 | -0,5164 |
| Esfuerzo alto, razonamiento y marcador de cierre | 193 | 90,16 % | 0,0794 | 0,0333 | 0,2833 | 0,5556 | +0,0183 |
| Esfuerzo alto, respuesta y parada | 119 | 89,92 % | 0,0677 | 0,0219 | 0,3025 | 0,4566 | -0,0692 |

En la repeticion de traza nativa de 252 posiciones usada durante la seleccion de variantes, el paquete final alcanzo 94,05 % de acuerdo top-1, 0,0289 de KL medio y +0,0174 de ΔNLL.

Velocidad medida en Apple M5 Ultra con 256 GB:

| Carga de trabajo | Velocidad | Notas |
|---|---:|---|
| Prefill sin cache de 4.591 tokens | 1.564 tok/s en frio / 1.640 tok/s en caliente | 2,80 s en caliente, 82,4 GiB de huella |
| Decodificacion autorregresiva pura (RunBench) | 38,8-40,6 tok/s | 82,5 GiB de huella |
| DSpark adaptativo, codigo greedy (RunBench) | 63,7-67,7 tok/s | Cola 65,6-71,5 tok/s, 90,4 GiB |
| DSpark adaptativo, codigo muestreado (temp=1,0, top_p=0,95) | 49,5-55,4 tok/s | Cola 52,6-59,7 tok/s |
| DSpark adaptativo, razonamiento muestreado (thinking=1) | 48,3 tok/s | Parametros de muestreo del paquete |
| Osaurus.app en Release (Medium + DSpark, muestreado) | 44,0-56,5 tok/s | Respuestas de 478-933 tokens, 3.947-4.844 pp/s en acierto de cache SSD |

## Requisitos de hardware

- Memoria: huella residente medida de 82,4 GiB en modo autorregresivo puro y de 86,4 a 90,8 GiB con DSpark adjunto, en un Apple M5 Ultra con 256 GB de memoria unificada.
- Hardware objetivo: Apple Silicon exclusivamente (libreria MLX y runtime Osaurus 1.0.14 o superior). No es compatible con CUDA ni con GPUs NVIDIA de forma nativa.
- Viabilidad en equipos de consumo: cabe en un Mac con 128 GiB de memoria unificada segun el diseno del paquete, aunque el autor indica que la residencia y la longitud de contexto en un Mac fisico de 128 GiB no se han medido.
- Despliegue: requiere el runtime Osaurus (version minima 1.0.14, con `required_osaurus_version` 1.0.14 y `model_version` 1). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: 92,98 GB en disco (86,59 GiB), de los cuales 84,97 GB corresponden a los pesos objetivo y 8,01 GB al drafter DSpark.
- Latencia y throughput: ver tabla de velocidad medida en la seccion de benchmarks; el prefill sin cache alcanza 1.564 tok/s en frio y la decodificacion oscila entre 38,8 tok/s en modo autorregresivo y 67,7 tok/s con DSpark en codigo greedy.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de comparativas directas con otros modelos en la informacion proporcionada. La comparacion mas directa es con el checkpoint nativo de Baidu del que deriva:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| OsaurusAI/ERNIE-5.5-Flash-Preview-JANGHT2.4 | 279.590 M totales, ~14.000 M activos (base) | no disponible | Apache 2.0 | safetensors MLX cuantizado | Hugging Face, runtime Osaurus |
| baidu/ERNIE-5.5-Flash-Preview | 279.590 M totales, ~14.000 M activos | no disponible | Apache 2.0 | checkpoint nativo | Hugging Face |

## Limitaciones y advertencias

- Dependencia total del runtime Osaurus 1.0.14 o superior: no funciona con vLLM, llama.cpp, Ollama ni TGI, lo que limita su integracion en infraestructuras de servidor convencionales.
- Exclusivo para Apple Silicon: no hay soporte CUDA ni para GPUs NVIDIA, AMD o Intel.
- Contexto no especificado en la informacion disponible, lo que impide planificar aplicaciones que dependan de ventanas largas.
- La fidelidad frente al checkpoint nativo no es total: 86,00 % de acuerdo top-1 global, con degradacion notable en flujos de terminal (70,64 %) y multilingue (78,87 %), y KL medio de 0,2958 en el slice multilingue.
- El modo thinking off presenta un acuerdo top-1 inferior (84,79 %) y un ΔNLL de -0,5164, por lo que el modo de razonamiento alto es el recomendado para tareas sensibles a la fidelidad.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas de sesgo en la informacion disponible.
- El rendimiento medido corresponde a un Apple M5 Ultra con 256 GB; en equipos con 128 GiB la residencia y el contexto no estan medidos y podrian no ser viables.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base de Baidu antes de un uso comercial a gran escala.
- El drafter DSpark anade 8,01 GB y eleva la huella hasta 90,8 GiB; en equipos con memoria justa puede ser necesario desactivarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OsaurusAI/ERNIE-5.5-Flash-Preview-JANGHT2.4
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Checkpoint fuente fijado: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview/tree/ace1100dcde7bf4eb06add6ae11ce4f43a11ddfe
- Anuncio de Baidu: https://ernie.baidu.com/release/ernie-5-5-flash-preview/
- Runtime Osaurus: https://osaurus.ai
- Mediciones por caso: https://huggingface.co/OsaurusAI/ERNIE-5.5-Flash-Preview-JANGHT2.4/blob/main/evaluation.json
- Licencia: https://huggingface.co/OsaurusAI/ERNIE-5.5-Flash-Preview-JANGHT2.4/blob/main/LICENSE
