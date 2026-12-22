# Xylolabs/Ling-3.0-tiny-DEEPX

## Resumen

Ling-3.0-tiny-DEEPX es un paquete de grafos DXNN para la NPU DEEPX DX-M1 que ejecuta el modelo base inclusionAI/Ling-3.0-tiny, una arquitectura MoE de razonamiento con modo de pensamiento opcional. Lo publica Xylolabs como proyecto comunitario independiente, no afiliado a DEEPX Co., Ltd., y se distribuye bajo licencia MIT, la misma que el modelo original. El objetivo es desplegar un MoE de razonamiento en hardware de borde (edge NPU) en lugar de en una GPU.

La particularidad del paquete es la mezcla de precisiones: los 128 expertos enrutados de cada una de las capas 1 a 23 estan cuantizados a 4 bits con GPTQ, el resto de pesos de la NPU usa 6 bits y algunas filas concretas quedan en 8 bits. Las embeddings, el enrutamiento, las normalizaciones y el calculo de atencion se ejecutan en el host. El repositorio ocupa 4,7 GB, de los cuales 4,12 GB son grafos y escalas de la NPU y 566 MB son tensores del host, tokenizador y configuracion.

Es relevante ahora porque demuestra que un MoE con decenas de expertos por capa puede caber en 3,84 GiB de memoria de dispositivo (145 grafos) con una perdida de calidad acotada y medible frente a BF16 en GPU, lo que abre la puerta a inferencia local con razonamiento en equipos de consumo con NPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con 128 expertos enrutados por capa en las capas 1 a 23; atencion y enrutamiento en host |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `--ctx 1024` |
| Tipos de cuantizacion | 4 bits GPTQ (expertos enrutados), 6 bits (resto de pesos NPU), algunas filas en 8 bits; embeddings y tensores de host en el formato original |
| Idiomas soportados | en, ko |
| Licencia | MIT |
| Formato de pesos | Grafos DXNN (carpetas `graphs/` y `scales/`) mas tensores de host en safetensors (`hf/`) |
| Modelo base | inclusionAI/Ling-3.0-tiny (relacion: quantized) |
| Runtime | dx-open-runtime v0.4.0 o superior |
| Hardware objetivo | DEEPX DX-M1 (tarjeta M.2), firmware 2.7.6, driver dxm1-open |
| Memoria de dispositivo | 3.84 GiB (145 grafos) |
| Tamano del repositorio | 4.7 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos: las capas 1 a 23 contienen 128 expertos enrutados cada una. En este paquete, la ejecucion se reparte entre dos dominios: la NPU DX-M1 ejecuta los pesos cuantizados empaquetados como grafos DXNN, mientras que el host (CPU) ejecuta las embeddings, la logica de enrutamiento, las normalizaciones y el calculo de atencion. Esta division es lo que permite mantener el coste de memoria de dispositivo en 3.84 GiB pese al numero elevado de expertos.

La cuantizacion combina GPTQ a 4 bits para los expertos con 6 bits para el resto de pesos de la NPU y filas sueltas en 8 bits. El paquete incluye un simulador del compilador (dx-open-compiler) que reproduce la tarjeta en las 3.060 llamadas a NPU de una ejecucion grabada. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO; esos datos corresponden a la model card de inclusionAI/Ling-3.0-tiny y no aparecen en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y coreano.
- Modo de razonamiento conmutable: el ejemplo de uso desactiva el pensamiento con `enable_thinking=False`; si se omite, el pensamiento queda activado.
- Razonamiento multi-paso en modo thinking: 7 de 7 aciertos en las preguntas de razonamiento de la evaluacion del autor, igual que BF16 en GPU.
- Respuestas directas de un token en preguntas cortas (24 de 33 frente a 25 de 33 de BF16 en GPU).
- Ejecucion en NPU de borde con decodificacion greedy.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Asistente de razonamiento en dispositivo de borde: el modelo puede ejecutar preguntas que requieren cadena de pensamiento (7 de 7 en la prueba del autor) sobre una NPU DX-M1 de bajo consumo, sin depender de la nube, activando el modo thinking solo cuando la consulta lo justifica.
- Preguntas y respuestas rapidas en ingles y coreano: con el pensamiento desactivado, el modelo responde en un unico token en la mayoria de preguntas cortas (24 de 33), lo que lo hace adecuado para asistentes de FAQ o clasificacion de intenciones en tiempo real.
- Validacion previa al despliegue en simulador: el runtime incluye un simulador que coincide con la tarjeta en las 3.060 llamadas a NPU de una ejecucion grabada, de modo que se puede verificar el comportamiento y la memoria necesaria (3.84 GiB) antes de flashear el firmware 2.7.6 en la tarjeta.
- Prototipado de MoE cuantizado en hardware no-GPU: investigadores que quieran medir el impacto de GPTQ a 4 bits en un MoE de 128 expertos por capa pueden usar los datos del paquete (KL de 0,0574 frente a FP32 en 16.276 tokens, 89,1% de coincidencia en el token top) como referencia reproducible.
- Integracion en equipos compactos con Ryzen y NPU M.2: el ejemplo de la model card usa un Ryzen 5 9600X como host con 6 hilos, un perfil realista para estaciones de trabajo pequenas o dispositivos industriales.
- Evaluacion comparativa de precisiones: el paquete permite contrastar el resultado cuantizado (4/6/8 bits) con BF16 en GPU sobre el mismo conjunto de preguntas, util para decidir si la perdida de un punto en 33 preguntas es aceptable en una aplicacion concreta.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (tarjeta DX-M1 M.2, firmware 2.7.6, host Ryzen 5 9600X, decodificacion greedy):

| Test | Este paquete | BF16 en GPU |
|---|---:|---:|
| Preguntas cortas, thinking off | 24 de 33 | 25 de 33 |
| Preguntas de razonamiento, thinking on | 7 de 7 | 7 de 7 |

| Test en simulador | Este paquete |
|---|---:|
| Token siguiente de FP32 en primera posicion, siete prompts | 91,5 a 99,3% |
| Divergencia KL frente a FP32, 16.276 tokens | 0,0574 |
| Mismo token top que FP32, 16.276 tokens | 89,1% |

Notas del autor: la comprobacion de patron puntua solo el resultado final; una respuesta correcta en modo thinking llama erroneamente al azul la longitud de onda mas larga. Los tokens de la tarjeta coinciden con los del simulador en esas 40 preguntas y en tres prompts mas largos. Las dos ultimas filas de la tabla del simulador provienen de una emulacion en GPU que puede diferir de la tarjeta en el ultimo bit.

## Requisitos de hardware

- NPU: tarjeta DEEPX DX-M1 en formato M.2, firmware 2.7.6, con el driver dxm1-open.
- Memoria de dispositivo: 3,84 GiB para los 145 grafos (el comando `--ling3-plan` imprime la memoria necesaria).
- Host: Linux, Rust 1.100 o superior, Python con `transformers` y `jinja2`; el ejemplo usa un Ryzen 5 9600X con 6 hilos.
- Almacenamiento: 4,7 GB para el repositorio completo (4,12 GB de grafos y escalas, 566 MB de tensores de host).
- GPU: no aplica; el paquete no esta pensado para ejecutarse en GPU. El BF16 en GPU solo aparece como referencia de calidad en los benchmarks.
- Despliegue: runtime propio `dx-open-runtime` v0.4.0 o superior, compilado con Cargo (`dx_open_llm`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-DEEPX | no disponible (MoE, 128 expertos por capa en capas 1-23) | no disponible | 24/33 y 7/7 en la evaluacion del autor | MIT | Hugging Face, runtime dx-open-runtime |
| inclusionAI/Ling-3.0-tiny (BF16) | no disponible | no disponible | 25/33 y 7/7 en la misma evaluacion | MIT | Hugging Face |
| Alternativas de borde con NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente al propio modelo base en BF16 sobre GPU: la diferencia es de un acierto en 33 en preguntas cortas y nula en razonamiento. No se han publicado comparativas con otros modelos en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles y coreano; no hay soporte declarado de castellano.
- La evaluacion es muy pequena (33 preguntas cortas y 7 de razonamiento) y con decodificacion greedy; no hay MMLU, HumanEval ni GSM8K publicados.
- El autor reconoce al menos un error de razonamiento en modo thinking (llamar al azul la longitud de onda mas larga), lo que indica riesgo de alucinacion en conocimiento factual.
- La cuantizacion a 4 bits GPTQ de los expertos introduce divergencia medible frente a FP32: 89,1% de coincidencia en el token top y KL de 0,0574 en 16.276 tokens.
- El simulador puede diferir de la tarjeta en el ultimo bit, por lo que las metricas de simulador no son garantia exacta del comportamiento en hardware.
- Requiere Linux, Rust 1.100 o superior, el driver dxm1-open y firmware 2.7.6; no hay soporte documentado para otros backends.
- El paquete es un proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- La licencia MIT permite uso comercial, pero se debe revisar el archivo NOTICE del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-DEEPX
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Compilador y simulador: https://github.com/XylolabsInc/dx-open-compiler
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE y NOTICE dentro del repositorio de Hugging Face
