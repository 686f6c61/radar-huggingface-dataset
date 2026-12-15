# vaquero-labs/cabeza-mini-dflash2

## Resumen

`vaquero-labs/cabeza-mini-dflash2` es un modelo borrador (draft model) de decodificacion especulativa basado en la tecnica DFlash 2, publicado por el usuario `vaquero-labs` y derivado del modelo base `thinkingmachines/Inkling-2-Mini`. No es un modelo de lenguaje autonomo: se ejecuta dentro de un servidor de decodificacion especulativa (SGLang) y propone bloques de tokens que el modelo objetivo verifica. Su proposito es acelerar la inferencia del modelo Inkling-2-Mini sin alterar su distribucion de muestreo.

Tecnicamente es un drafter de difusion por bloques (block-diffusion) que predice un bloque completo de tokens en una sola pasada, manteniendo los mejores candidatos en cada posicion; un selector ligero traza despues una ruta coherente entre ellos. El backbone incorpora convoluciones dinamicas de dos tomas (two-tap dynamic convolutions) para evitar la degradacion de la calidad del borrador hacia el final del bloque. El checkpoint tiene 494.983.424 parametros en safetensors (aproximadamente 1.0 GB de repositorio) y licencia Apache 2.0.

Su relevancia actual radica en que la decodificacion especulativa se ha convertido en la palanca principal para reducir latencia en despliegues de LLM, y DFlash 2 reporta mejoras de aceptacion y throughput sustanciales frente al mecanismo MTP (DSpark) integrado en el modelo objetivo, segun las mediciones del autor en una NVIDIA H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-diffusion drafter para decodificacion especulativa, con backbone de convoluciones dinamicas de dos tomas y selector de ruta de candidatos |
| Parametros totales | 494.983.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (heredados del modelo objetivo Inkling-2-Mini, no documentados en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Tamano del bloque de especulacion evaluado | 8 (7 tokens borrador por paso de verificacion) |
| Backend de inferencia soportado | SGLang (algoritmo DFLASH, backend de atencion fa4) |
| Inferencia standalone | no (requiere el modelo objetivo y un servidor de decodificacion especulativa) |

## Arquitectura y entrenamiento

El modelo implementa DFlash 2, un drafter de difusion por bloques para decodificacion especulativa. En lugar de generar tokens de forma autoregresiva, predice un bloque completo en una unica pasada y conserva los mejores candidatos en cada posicion del bloque; un selector ligero recorre esos candidatos para construir una ruta coherente. El backbone emplea convoluciones dinamicas de dos tomas que contrarrestan la perdida de calidad del borrador conforme avanza el bloque, un problema tipico de los drafters paralelos. La verificacion contra el modelo objetivo preserva la distribucion de muestreo del modelo objetivo, de modo que la aceleracion no introduce sesgo en la generacion.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo es un fine-tune del checkpoint `thinkingmachines/Inkling-2-Mini` y se distribuye junto con un parche de compatibilidad (`sglang_inkling_dflash2.py`) para la imagen oficial `lmsysorg/sglang:inkling-2-mini`. La innovacion destacable frente a DFlash original es el selector de ruta de candidatos y las convoluciones dinamicas de dos tomas, orientadas a mantener la aceptacion a lo largo de bloques mas largos.

## Capacidades

- Generacion especulativa de tokens: propone bloques de hasta 7 tokens borrador por paso de verificacion (tamano de bloque 8) para el modelo objetivo.
- Decodificacion paralela por difusion de bloques: predice el bloque completo en una pasada, no token a token.
- Seleccion de ruta de candidatos: mantiene los mejores candidatos por posicion y traza una ruta coherente mediante un selector ligero.
- Preservacion de la distribucion del modelo objetivo: la verificacion garantiza que el muestreo final corresponde al modelo objetivo.
- Integracion con SGLang mediante el algoritmo `DFLASH` y el backend de atencion `fa4` (FlashAttention 4).
- No es un modelo autonomo: no realiza generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues por si mismo; esas capacidades residen en el modelo objetivo Inkling-2-Mini.

## Casos de uso

- Reduccion de latencia en atencion al cliente automatizada: desplegado junto a Inkling-2-Mini en SGLang, acelera la generacion de respuestas multi-turno; el autor reporta entre 2,03x y 2,77x de speedup con concurrencia 1 frente a decodificacion autoregresiva en tareas como MT-Bench, GSM8K o MATH-500.
- Servicio de generacion de codigo en produccion: con HumanEval y MBPP evaluados, el modelo acelera la generacion de completado y reparacion de codigo (2,50x y 2,77x con concurrencia 1; 1,76x y 1,92x con concurrencia 32), integrable en pipelines que ya sirvan Inkling-2-Mini mediante SGLang.
- Razonamiento matematico de alto volumen: en cargas con muchos usuarios concurrentes, el throughput con concurrencia 32 alcanza 2.855,4 tok/s en MATH-500 (1,81x frente a autoregresivo), util para plataformas de resolucion de problemas.
- Asistentes conversacionales generales: en MT-Bench con concurrencia 8 el modelo logra 1.158,3 tok/s (1,37x), adecuado para chats con trafico moderado donde la latencia percibida importa.
- Evaluacion de benchmarks en investigacion: los scripts de `z-lab/dflash` permiten reproducir las mediciones de aceptacion y throughput para comparar tecnicas de decodificacion especulativa.
- Optimizacion de costes de GPU en despliegues existentes: al aumentar el throughput por GPU sin cambiar el modelo objetivo, reduce el numero de instancias necesarias para una misma carga de peticiones.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor. Entorno: SGLang sobre una NVIDIA H200, FlashAttention 4 para atencion del modelo objetivo y del borrador, tamano de bloque de especulacion 8 (7 tokens borrador por verificacion), muestreo con los valores por defecto de Inkling-2-Mini (temperatura 1.0, top-p 1.0, top-k desactivado), maximo de 4096 tokens nuevos y prompts de `z-lab/dflash`. Se compara con decodificacion autoregresiva y con el MTP integrado de Inkling (DSpark), proponiendo ambos metodos especulativos siete tokens borrador por paso.

Longitud de aceptacion (tokens de completado por paso de verificacion; mayor es mejor):

| Tarea | MTP (DSpark) | DFlash 2 |
|---|---:|---:|
| GSM8K | 3,52 | 4,96 |
| MATH-500 | 3,47 | 4,97 |
| HumanEval | 3,66 | 4,80 |
| MBPP | 3,49 | 4,88 |
| MT-Bench | 2,95 | 3,90 |

Throughput con concurrencia 1 (tokens de salida por segundo y speedup frente a autoregresivo):

| Tarea | Autoregresivo | MTP (DSpark) | DFlash 2 |
|---|---:|---:|---:|
| GSM8K | 180,1 | 375,0 (2,08x) | 482,1 (2,68x) |
| MATH-500 | 190,5 | 375,7 (1,97x) | 525,8 (2,76x) |
| HumanEval | 190,2 | 374,7 (1,97x) | 475,9 (2,50x) |
| MBPP | 181,7 | 393,8 (2,17x) | 503,4 (2,77x) |
| MT-Bench | 190,7 | 297,6 (1,56x) | 387,3 (2,03x) |

Throughput con concurrencia 8:

| Tarea | Autoregresivo | MTP (DSpark) | DFlash 2 |
|---|---:|---:|---:|
| GSM8K | 851,1 | 1.100,8 (1,29x) | 1.452,2 (1,71x) |
| MATH-500 | 919,4 | 1.157,5 (1,26x) | 1.522,3 (1,66x) |
| HumanEval | 879,3 | 1.136,8 (1,29x) | 1.425,4 (1,62x) |
| MBPP | 845,1 | 1.160,3 (1,37x) | 1.524,6 (1,80x) |
| MT-Bench | 847,3 | 893,7 (1,05x) | 1.158,3 (1,37x) |

Throughput con concurrencia 32:

| Tarea | Autoregresivo | MTP (DSpark) | DFlash 2 |
|---|---:|---:|---:|
| GSM8K | 1.462,1 | 2.049,9 (1,40x) | 2.582,1 (1,77x) |
| MATH-500 | 1.577,1 | 2.173,1 (1,38x) | 2.855,4 (1,81x) |
| HumanEval | 1.522,0 | 2.120,9 (1,39x) | 2.686,1 (1,76x) |
| MBPP | 1.516,0 | 2.230,1 (1,47x) | 2.908,4 (1,92x) |
| MT-Bench | 1.494,8 | 1.713,7 (1,15x) | 2.206,8 (1,48x) |

No se han publicado resultados de benchmarks de calidad del modelo objetivo en la informacion disponible; las metricas anteriores miden exclusivamente aceptacion y throughput de la decodificacion especulativa.

## Requisitos de hardware

- VRAM estimada para el borrador: no disponible de forma explicita. Con 494.983.424 parametros en safetensors (1,0 GB de repositorio), los pesos en precision completa o media ocupan aproximadamente 1-2 GB, a los que se suma la memoria del modelo objetivo Inkling-2-Mini y las cachés KV.
- GPU recomendadas: la evaluacion del autor se realizo en una NVIDIA H200 con FlashAttention 4. No se documentan pruebas en otras GPU.
- GPU de consumo: no disponible; no hay datos de ejecucion en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: SGLang con el algoritmo `DFLASH`, el parche `sglang_inkling_dflash2.py` y la imagen `lmsysorg/sglang:inkling-2-mini`. La model card marca `inference: false` para uso standalone y no documenta soporte en llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: segun las tablas anteriores, con concurrencia 1 el throughput oscila entre 387,3 y 525,8 tok/s segun la tarea; con concurrencia 32, entre 2.206,8 y 2.908,4 tok/s. La latencia por peticion no se reporta.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| DFlash 2 (este modelo) | Draft model block-diffusion | 494.983.424 | no disponible | Aceptacion 3,90-4,97; speedup 2,03x-2,77x (conc. 1) | Apache 2.0 | Hugging Face, integracion SGLang |
| MTP (DSpark) de Inkling-2-Mini | Cabecera de prediccion multi-token integrada | no disponible | no disponible | Aceptacion 2,95-3,66; speedup 1,56x-2,17x (conc. 1) | la del modelo objetivo | Integrada en Inkling-2-Mini |
| DFlash original (Chen et al., ICML 2026) | Draft model block-diffusion | no disponible | no disponible | no disponible en esta ficha | no disponible | Paper ICML y repositorio `z-lab/dflash` |

No se dispone de datos de otros drafters comparables (por ejemplo, EAGLE o Medusa) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo `thinkingmachines/Inkling-2-Mini` y un servidor de decodificacion especulativa compatible (SGLang con el parche incluido); no puede usarse con `transformers` de forma directa pese a la etiqueta de libreria.
- Las mediciones de rendimiento proceden exclusivamente del autor y de un unico entorno (una H200, FlashAttention 4, SGLang); no hay verificacion independiente ni resultados en otras GPU.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (15 de diciembre de 2026): es un artefacto reciente y sin validacion comunitaria.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma propias; estos dependen del modelo objetivo, cuya ficha no se incluye en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Inkling-2-Mini antes de desplegar en produccion.
- El rendimiento depende criticamente del tamano de bloque y de la tasa de aceptacion; en tareas con menor aceptacion (MT-Bench es la peor en todas las tablas) la ganancia se reduce hasta 1,37x con concurrencia 8.
- No se documentan tipos de cuantizacion ni soporte en backends distintos de SGLang, lo que limita las opciones de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/vaquero-labs/cabeza-mini-dflash2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- Repositorio GitHub de DFlash: https://github.com/z-lab/dflash
- Referencia de la model card a un repositorio del autor: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2 (mencionado en los comandos de inicio rapido; no verificado)
