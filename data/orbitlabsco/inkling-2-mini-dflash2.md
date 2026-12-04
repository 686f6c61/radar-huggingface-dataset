# OrbitLabsCo/Inkling-2-Mini-DFlash2

## Resumen

Inkling-2-Mini-DFlash2 es un modelo borrador (draft model) para decodificacion especulativa, no un modelo de lenguaje autonomo. Lo publica OrbitLabsCo y esta construido sobre thinkingmachines/Inkling-2-Mini, del que hereda la tokenizacion y el espacio de vocabulario. Su funcion es proponer bloques de tokens candidatos que el modelo objetivo verifica despues, acelerando la generacion sin alterar la distribucion de muestreo del modelo grande.

Tecnicamente implementa DFlash 2, un drafter de difusion por bloques que predice un bloque completo de tokens en una sola pasada y conserva los mejores candidatos en cada posicion; un selector ligero traza despues una ruta coherente entre ellos. Incorpora convoluciones dinamicas de dos tomas en el backbone para evitar la degradacion de la calidad del borrador hacia el final del bloque.

Con 494.983.424 parametros y un repositorio de 1,0 GB, su relevancia es practica: en las pruebas del autor sobre una NVIDIA H200 multiplica por 2,03x a 2,77x el throughput autoregresivo con concurrencia 1, y por 1,37x a 1,92x con concurrencia 32, superando al MTP nativo (DSpark) de Inkling-2-Mini. Se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador con difusion por bloques (block diffusion) y convoluciones dinamicas de dos tomas; disenado para decodificacion especulativa |
| Parametros totales | 494.983.424 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un drafter de difusion por bloques para decodificacion especulativa. En lugar de generar token a token, predice un bloque entero en una sola pasada y mantiene los mejores candidatos en cada posicion del bloque; un selector ligero recorre esos candidatos y elige una trayectoria coherente. La verificacion contra el modelo objetivo preserva la distribucion de muestreo del modelo grande, de modo que la aceleracion no degrada la calidad de salida. Las convoluciones dinamicas de dos tomas del backbone mitigan la perdida de calidad del borrador conforme avanza el bloque.

No se han publicado en la informacion disponible detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo se evalua con un tamano de bloque de especulacion de 8 (7 tokens borrador por paso de verificacion) y se ejecuta dentro de SGLang con FlashAttention 4 tanto en atencion objetivo como en atencion del borrador.

## Capacidades

- Generacion de tokens borrador para decodificacion especulativa sobre thinkingmachines/Inkling-2-Mini.
- Prediccion paralela de bloques de tokens con seleccion de trayectoria coherente.
- Verificacion por el modelo objetivo que conserva la distribucion de muestreo original.
- Integracion con SGLang mediante el algoritmo de especulacion DFLASH.
- Aceleracion en tareas de razonamiento matematico (GSM8K, MATH-500), codigo (HumanEval, MBPP) y conversacion (MT-Bench).
- No es un modelo autonomo: no genera respuestas finales por si mismo ni soporta tool calling, agentes o vision de forma independiente.

## Casos de uso

- Servicio de inferencia de Inkling-2-Mini con baja latencia: desplegar el modelo objetivo con este drafter en SGLang para reducir el tiempo por peticion en cargas interactivas, donde el throughput con concurrencia 1 alcanza 482,1 tok/s en GSM8K frente a 180,1 tok/s en modo autoregresivo.
- Generacion de codigo en produccion: en tareas HumanEval y MBPP el borrador mantiene longitudes de aceptacion de 4,80 y 4,88 tokens por paso de verificacion, lo que acelera pipelines de autocompletado y generacion de tests.
- Razonamiento matematico por lotes: con concurrencia 32 en MATH-500 el sistema alcanza 2.855,4 tok/s (1,81x), adecuado para procesos batch de resolucion de problemas.
- Chatbots de multiple turno: en MT-Bench con concurrencia 8 se obtienen 1.158,3 tok/s (1,37x), util para atencion conversacional con muchos usuarios simultaneos.
- Reduccion de coste de GPU: al aumentar el throughput por GPU se puede servir el mismo trafico con menos instancias H200 o con menor tiempo de ocupacion.
- Evaluacion comparativa de tecnicas de especulacion: sirve como referencia para medir DFlash 2 frente al MTP nativo (DSpark) en un mismo entorno SGLang.

## Benchmarks y rendimiento

Longitud de aceptacion (media de tokens de completion por paso de verificacion; mayor es mejor):

| Tarea | MTP (DSpark) | DFlash 2 |
|---|---:|---:|
| GSM8K | 3,52 | 4,96 |
| MATH-500 | 3,47 | 4,97 |
| HumanEval | 3,66 | 4,80 |
| MBPP | 3,49 | 4,88 |
| MT-Bench | 2,95 | 3,90 |

Throughput con concurrencia 1 (tok/s de salida y speedup frente a autoregresivo):

| Tarea | Autoregresivo | MTP (DSpark) | DFlash 2 |
|---|---:|---:|---:|
| GSM8K | 180,1 | 375,0 (2,08x) | 482,1 (2,68x) |
| MATH-500 | 190,5 | 375,7 (1,97x) | 525,8 (2,76x) |
| HumanEval | 190,2 | 374,7 (1,97x) | 475,9 (2,50x) |
| MBPP | 181,7 | 393,8 (2,17x) | 503,4 (2,77x) |
| MT-Bench | 190,7 | 297,6 (1,56x) | 387,3 (2,03x) |

Throughput con concurrencia 32:

| Tarea | Autoregresivo | MTP (DSpark) | DFlash 2 |
|---|---:|---:|---:|
| GSM8K | 1.462,1 | 2.049,9 (1,40x) | 2.582,1 (1,77x) |
| MATH-500 | 1.577,1 | 2.173,1 (1,38x) | 2.855,4 (1,81x) |
| HumanEval | 1.522,0 | 2.120,9 (1,39x) | 2.686,1 (1,76x) |
| MBPP | 1.516,0 | 2.230,1 (1,47x) | 2.908,4 (1,92x) |
| MT-Bench | 1.494,8 | 1.713,7 (1,15x) | 2.206,8 (1,48x) |

Condiciones de evaluacion: SGLang sobre una NVIDIA H200, FlashAttention 4 en atencion objetivo y borrador, bloque de especulacion de 8 (7 tokens borrador por verificacion), muestreo con los valores por defecto oficiales de Inkling-2-Mini (temperatura 1,0, top-p 1,0, top-k desactivado) y maximo de 4096 tokens nuevos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 494.983.424 parametros, los pesos en bf16 ocupan aproximadamente 1 GB, a lo que hay que sumar la memoria del modelo objetivo Inkling-2-Mini y las caches de atencion.
- GPU recomendadas: la evaluacion oficial se realizo en una NVIDIA H200; se requiere una GPU compatible con FlashAttention 4 para el backend de atencion indicado.
- GPU de consumo: no hay datos publicados sobre ejecucion en GPU consumer; el modelo depende de SGLang y del backend fa4, lo que limita su despliegue a entornos compatibles.
- Opciones de despliegue: SGLang con la imagen lmsysorg/sglang:inkling-2-mini y el parche de compatibilidad sglang_inkling_dflash2.py; se lanza con --speculative-algorithm DFLASH y --speculative-draft-model-path.
- Latencia y throughput: medidos en H200 con bloque 8; entre 387,3 y 525,8 tok/s con concurrencia 1 y entre 1.158,3 y 2.908,4 tok/s con concurrencia 32 segun tarea.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Throughput (GSM8K, conc. 1) | Licencia |
|---|---|---:|---|---:|---|
| Inkling-2-Mini-DFlash2 | Drafter de difusion por bloques | 494,98 M | no disponible | 482,1 tok/s (2,68x) | Apache 2.0 |
| Inkling-2-Mini MTP (DSpark) | Drafter MTP integrado en el modelo objetivo | no disponible | no disponible | 375,0 tok/s (2,08x) | la del modelo objetivo |
| Decodificacion autoregresiva de Inkling-2-Mini | Sin especulacion | no disponible | no disponible | 180,1 tok/s (1,00x) | la del modelo objetivo |

No se dispone de datos publicados que comparen este drafter con otros modelos borrador de terceros.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo thinkingmachines/Inkling-2-Mini y un servidor de decodificacion especulativa; la model card marca inference: false.
- Dependencia de infraestructura: el arranque documentado exige SGLang, la imagen especifica inkling-2-mini y el parche de compatibilidad; no se documentan rutas alternativas como llama.cpp, vLLM u Ollama.
- Rendimiento medido en un unico entorno (una H200, FlashAttention 4, bloque 8); los speedups pueden variar con otra GPU, otro backend o distinto tamano de bloque.
- No se han publicado datos sobre sesgos, riesgo de alucinacion ni comportamiento multilingue del drafter; al heredar el modelo objetivo, estos riesgos dependen de Inkling-2-Mini.
- Longitud de contexto, cuantizaciones e idiomas no estan documentados en la informacion disponible.
- Aunque la licencia es Apache 2.0, el uso comercial esta condicionado por la licencia y los terminos del modelo objetivo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; conviene validar la estabilidad del parche de compatibilidad antes de llevarlo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrbitLabsCo/Inkling-2-Mini-DFlash2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- Repositorio GitHub de DFlash: https://github.com/z-lab/dflash
- Repositorio de referencia para formateo de benchmarks: https://github.com/z-lab/dflash
