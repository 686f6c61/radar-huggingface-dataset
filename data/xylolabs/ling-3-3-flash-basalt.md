# Xylolabs/Ling-3.3-flash-Basalt

## Resumen

Ling-3.3-flash-Basalt es una cuantizacion empaquetada de Ling-3.3-flash (inclusionAI) desarrollada por Xylolabs para ejecutarse en un unico NVIDIA DGX Spark con 128 GB de memoria compartida. El paquete ocupa 139,1 GB en disco y corresponde al formato IQ1_M de la serie GGUF de Xylolabs: los expertos enrutados se almacenan a aproximadamente 1 bit, algunos en IQ2_XXS, con el objetivo de caber completo en una maquina de memoria unificada de 128 GB.

Su relevancia reciente radica en dos factores. Primero, demuestra que un modelo originalmente de varios cientos de gigabytes puede servirse integro en hardware de escritorio de NVIDIA si se acepta una perdida de fidelidad notable (KL de chat de 0,4259 y 78,9% de acuerdo top-1). Segundo, introduce un runtime propio, Basalt, que segun los datos de Xingolabs procesa prompts unas 3,4 veces mas rapido que su GGUF equivalente en llama.cpp (62,98 frente a 18,62 tok/s en pp512) y mantiene practicamente la misma velocidad de generacion (4,48 frente a 4,25 tok/s en tg128).

El modelo base es inclusionAI/Ling-3.3-flash; la model card no aporta datos sobre arquitectura, numero de parametros, contexto nativo ni idiomas del modelo original, por lo que esos campos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base inclusionAI/Ling-3.3-flash, con expertos enrutados segun la descripcion del cuantizado) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 65.536 tokens por defecto en el servidor Basalt (configurable al lanzar `serve.sh`) |
| Tipos de cuantizacion | IQ1_M (expertos enrutados a ~1 bit, algunos en IQ2_XXS); formato propietario Basalt equivalente al IQ1_M GGUF |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos y runtime Basalt) |
| Formato de pesos | Basalt (empaquetado específico para DGX Spark); origen en IQ1_M GGUF |

## Arquitectura y entrenamiento

La model card describe el modelo como un pack de texto cuantizado de inclusionAI/Ling-3.3-flash, relacionado con el modelo base como `quantized` y con el mismo conjunto de pesos que el GGUF IQ1_M de Xylolabs. La cuantizacion aplica aproximadamente 1 bit a los expertos enrutados, con algunos expertos en IQ2_XXS. No se documenta la arquitectura exacta del modelo original (transformers, mezcla de expertos, estado de espacio, hibrida), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal del paquete es el runtime Basalt, un fork pitneado de Xylolabs (revision d24e770cdad69e2e37f6e474e463832addbf0168) que incorpora codigo Strata con licencia MIT y datos de normalizacion bajo Unicode License V3. El motor incrementa sustancialmente la velocidad de prellenado (pp512: 62,98 tok/s frente a 18,62 tok/s en llama.cpp con mmap) manteniendo una velocidad de generacion similar (4,48 frente a 4,25 tok/s). Las mediciones de fidelidad (KL por tamano GGUF) se realizaron en llama.cpp contra los pesos FP8 de inclusionAI; la KL de Basalt no fue medida directamente, aunque comparte pesos con la fila IQ1_M.

## Capacidades

- Generacion de texto en modo chat y continuacion de secuencias, con un contexto operativo de 65.536 tokens en configuracion por defecto.
- Razonamiento y respuesta a prompts largos: se reporta respuesta correcta a un prompt de 19.953 tokens, con primer token tras 391 segundos.
- Cuantizacion agresiva a ~1 bit en expertos enrutados que reduce el espacio en disco a 139,1 GB.
- Ejecucion en memoria unificada de DGX Spark (128 GB), sin GPUs dedicadas adicionales.
- Runtime basado en servidor HTTP compatible con la API de OpenAI en `http://127.0.0.1:8080/v1`.
- Reanudacion automatica de descargas interrumpidas en el siguiente arranque.
- Capacidad de tool calling, agentes, multi-step reasoning, vision o audio: no disponible en la documentacion.
- Capacidad multilingue: no disponible.

## Casos de uso

- Inferencia local de un modelo de gran tamano en una unica DGX Spark: el paquete cabe completo en 116 GiB de memoria compartida disponible (requiere 116 GiB libres al cargar) y permite servir un modelo que en precision original supera el espacio de la maquina.
- Asistentes de codigo impulsados por agentes: la plantilla de inicio rapido permite delegar a un agente de programacion la ejecucion de `serve.sh` y exponer un endpoint compatible con la API de OpenAI para conectar loops agente-herramienta.
- Desarrollo de aplicaciones de razonamiento de contexto largo en entornos de investigacion: el modo de 65.536 tokens acepta entradas extensas con un primer token documentado tras 391 segundos en un prompt de 19.953 tokens, util para tareas de resumen y analisis que no requieren baja latencia.
- Experimentacion con cuantizacion extrema (~1 bit en expertos): permite comparar el compromiso entre tamano (139,1 GB) y fidelidad (KL de chat 0,4259 frente a 0,0410 en Q5_K_M) sin adquirir hardware de mayor capacidad.
- Servidor de pruebas para pipelines que consumen la API de OpenAI: el puerto y el contexto son parametrizables (`bash serve.sh 8080 32768`), lo que permite integrarlo en un entorno de pruebas con configuraciones reducidas.
- Evaluacion comparativa de motores: el runtime Basalt y su equivalente GGUF en llama.cpp pueden medirse sobre la misma maquina para estimar el impacto de la velocidad de prellenado en cargas de prompt largo.
- Escenarios de investigacion con internet limitado: la reanudacion de descargas facilita la instalacion en redes inestables o en laboratorios con ventanas de descarga acotadas.

## Benchmarks y rendimiento

Rendimiento en DGX Spark con formato IQ1_M (unica prueba de velocidad publicada en la model card):

| Formato y motor | Contexto | pp512 (tok/s) | tg128 (tok/s) |
|---|---:|---:|---:|
| Basalt | 65.536 | 62,98 | 4,48 |
| GGUF en llama.cpp (`mmap`) | 4.096 | 18,62 | 4,25 |

Fidelidad medida en llama.cpp contra pesos FP8 de inclusionAI (menor KL es mejor; la KL de Basalt no se midio):

| GGUF | Tamano | Chat KL | WikiText-2 KL | Held-out KL | 32K KL | Chat top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q5_K_M | 406,0 GB | 0,0410 | 0,0144 | 0,0156 | 0,0123 | 94,2% |
| Q4_K_M | 336,9 GB | 0,0575 | 0,0278 | 0,0248 | 0,0238 | 93,1% |
| Q3_K_M | 277,7 GB | 0,0960 | 0,0670 | 0,0460 | 0,0608 | 90,8% |
| IQ3_M | 255,2 GB | 0,1273 | 0,0903 | 0,0639 | 0,0991 | 89,4% |
| IQ2_M | 194,4 GB | 0,2137 | 0,2223 | 0,1361 | 0,1899 | 85,6% |
| IQ2_S | 171,0 GB | 0,2681 | 0,3267 | 0,1743 | 0,2592 | 84,1% |
| **IQ1_M** | **139,1 GB** | **0,4259** | **0,6822** | **0,3596** | **0,5224** | **78,9%** |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: 116 GiB de memoria compartida libre en el momento de la carga, sobre un DGX Spark con 128 GB de memoria unificada.
- Disco: 150 GB libres en SSD local para el paquete de 139,1 GB y la compilacion.
- Plataforma: Linux Arm64 con CUDA 13 instalado en `/usr/local/cuda`, mas Git, curl, `sha256sum`, CMake, Ninja y Python 3.12 a 3.14.
- GPU: el destino declarado es un unico DGX Spark; no se documenta compatibilidad con A100, H100, RTX 4090 ni otras GPU.
- Despliegue: runtime Basalt pitneado, lanzado con `bash serve.sh`, con servidor HTTP en `http://127.0.0.1:8080/v1`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este formato; el equivalente GGUF IQ1_M si existe para llama.cpp.
- Rendimiento de referencia: pp512 de 62,98 tok/s y tg128 de 4,48 tok/s en Basalt con 65.536 tokens de contexto.
- Latencia: primer token tras 391 segundos en un prompt de 19.953 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Ling-3.3-flash-Basalt (Xylolabs) | No disponible | 65.536 (servidor) | IQ1_M, ~1 bit en expertos | MIT | Paquete Basalt de 139,1 GB |
| Ling-3.3-flash-GGUF IQ1_M (Xylolabs) | No disponible | 4.096 en la prueba comparativa | IQ1_M | MIT | GGUF, mismo tamano de 139,1 GB |
| Ling-3.3-flash-GGUF IQ2_M (Xylolabs) | No disponible | No disponible | IQ2_M | MIT | GGUF de 194,4 GB |
| inclusionAI/Ling-3.3-flash FP8 (base) | No disponible | No disponible | FP8 | No disponible | Pesos de referencia para mediciones KL |

El paquete Basalt se diferencia del GGUF IQ1_M de referencia por un prellenado aproximadamente 3,4 veces mas rapido con velocidad de generacion equivalente, y del IQ2_M por un tamano 55 GB menor a costa de mayor KL (0,4259 frente a 0,2137 en chat). Frente a los pesos FP8 de inclusionAI, la cuantizacion a ~1 bit es la variante mas agresiva y la de menor fidelidad de la serie mostrada.

## Limitaciones y advertencias

- Perdida de fidelidad elevada: el chat top-1 se situa en 78,9% y la KL de chat (0,4259) es 10,4 veces mayor que la de Q5_K_M (0,0410). Es la variante de menor fidelidad de la tabla.
- La KL de Basalt no se midio directamente; las cifras de precisión provienen de la fila IQ1_M de llama.cpp, que comparte pesos pero no motor.
- Requiere el parche Basalt de Xylolabs para cargar; no se documentan caminos alternativos de despliegue.
- Plataforma muy especifica: Linux Arm64, CUDA 13 y una unica DGX Spark; no hay soporte documentado para mo mde hardware distinto ni para arquitecturas x86.
- Costes de instalacion considerables: 150 GB de disco, compilacion de una revision pitneada y 116 GiB de memoria libre en la carga.
- Contexto por defecto de solo 65.536 tokens, reducible; no se documenta el contexto nativo del modelo base.
- No se documentan idiomas soportados, sesgos conocidos ni si el modelo base entrenado fue alineado con RLHF o DPO.
- El primer token puede tardar 391 segundos en un prompt de 19.953 tokens, lo que descarta cargas interactivas de prompt largo.
- Licencia MIT tanto en pesos como en el runtime; la caveat esta en el mantenimiento de un fork pitneado de terceros y no en la restriccion de uso comercial.

## Enlaces

- [Hugging Face: Xylolabs/Ling-3.3-flash-Basalt](https://huggingface.co/Xylolabs/Ling-3.3-flash-Basalt)
- [GGUF de fuente: Xylolabs/Ling-3.3-flash-GGUF](https://huggingface.co/Xylolabs/Ling-3.3-flash-GGUF)
- [Cifras de precision en la tarjeta GGUF](https://huggingface.co/Xylolabs/Ling-3.3-flash-GGUF#accuracy)
- [Repositorio de Xylolabs tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Revision pitneada de Basalt](https://github.com/jesdga95/basalt/tree/d24e770cdad69e2e37f6e474e463832addbf0168)
- [Script de arranque serve.sh](https://huggingface.co/Xylolabs/Ling-3.3-flash-Basalt/resolve/main/serve.sh)
- [Fichero BENCHMARKS.md](https://huggingface.co/Xylolabs/Ling-3.3-flash-Basalt/blob/main/BENCHMARKS.md)
- [CSV de precision](https://huggingface.co/Xylolabs/Ling-3.3-flash-Basalt/blob/main/accuracy-by-size.csv)
- [LICENSE](https://huggingface.co/Xylolabs/Ling-3.3-flash-Basalt/blob/main/LICENSE)
- [NOTICE](https://huggingface.co/Xylolabs/Ling-3.3-flash-Basalt/blob/main/NOTICE)
- [Modelo base: inclusionAI/Ling-3.3-flash](https://huggingface.co/inclusionAI/Ling-3.3-flash)
