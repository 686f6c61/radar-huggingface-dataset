# Xylolabs/Qwen3.5-4B-DEEPX

## Resumen

Qwen3.5-4B-DEEPX es una compilación y cuantificación del modelo multimodal Qwen/Qwen3.5-4B (commit `851bf6e806ef`) realizada por Xylolabs para su ejecución sobre la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El artículo se publica como grafos DXNN: un decodificador de texto cuantificado a 6 bits y un codificador visual cuantificado a 8 bits, con la pipeline `image-text-to-text` heredada del modelo base.

El objetivo es habilitar inferencia de un modelo vision-language de 4.000 millones de parámetros en hardware de borde (edge NPU) con un consumo de memoria de 2,96 GiB para los 128 grafos de decodificación de texto y 322 MiB para el codificador visual de 99 grafos a 448x448. Es relevante porque demuestra que es viable desplegar un VLM de esta escala en una tarjeta M.2 DX-M1 (PCIe 3.0 x4) manteniendo una fidelidad numérica alta respecto a FP32: KL de 0,0100 y top-1 del 96,4% en WikiText-2.

El proyecto es una iniciativa comunitaria independiente, sin afiliación con DEEPX Co., Ltd., y se distribuye bajo licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen/Qwen3.5-4B (transformer multimodal vision-language); el detalle interno de la arquitectura base no esta disponible en la informacion proporcionada. Se compila a grafos DXNN para la NPU DX-M1 |
| Parametros totales | ~4.000 millones (segun el nombre del modelo base Qwen3.5-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; los ejemplos de quickstart usan `--ctx 512` como configuracion de ejecucion |
| Tipos de cuantizacion | Decodificador de texto a 6 bits (grafos DXNN); codificador visual a 8 bits (DXNN) |
| Idiomas soportados | no disponible (el benchmark de respuesta incluye items en EN y KO) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (paquete `pack/` + `graphs/` + `vision/`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

Este artefacto no entrena un modelo nuevo: es una cuantificacion y compilacion del Qwen/Qwen3.5-4B original. La parte de texto se materializa en 128 grafos DXNN cuantificados a 6 bits, que caben en 2,96 GiB de DRAM de la NPU (2,98 GiB con la opcion `--prefill`). La parte visual se compila en 99 grafos DXNN a 8 bits con resolucion de entrada de 448x448, ocupando 322 MiB.

El runtime admite rutas de ejecucion orientadas a latencia (`--fast`, `--spin-us 2000`, `--fast-math`, `--threads 4`), y dispone de modos `--prefill` para texto y `--embeds` junto con `--splice-token 248056` para insertar los embeddings de imagen generados por el codificador visual. No se dispone de informacion sobre datos de entrenamiento, RLHF/DPO ni innovaciones de atencion, ya que dichos datos pertenecen al modelo base y no se detallan en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva con decodificacion voraz (greedy) verificada en benchmarks.
- Procesamiento de imagenes y texto conjuntamente (pipeline `image-text-to-text`), con codificador visual de 448x448.
- Razonamiento y respuesta a preguntas: se reporta una tasa de acierto de 29/33 en un conjunto de comprobacion en ingles y coreano, identica al modelo en FP32.
- Ejecucion integrada en NPU de borde mediante dx-open-runtime, con modos de prefill para reducir la latencia del primer token.
- Soporte de entrada multimodal mediante insercion de embeddings de imagen en el flujo de texto (`--embeds` + `--splice-token 248056`).
- No hay informacion en la model card sobre tool calling, function calling, agentes o modo de razonamiento extendido; estas capacidades dependerian del modelo base Qwen3.5-4B y no estan verificadas en este artefacto.

## Casos de uso

- Inferencia de vision-language en dispositivos de borde sin GPU: el modelo cabe en 2,96 GiB de DRAM de NPU mas 322 MiB para el codificador visual, lo que permite desplegar descripcion de imagenes y VQA en equipos con una tarjeta DX-M1 y host x86-64 con AVX2/FMA.
- Clasificacion y anotacion de imagenes en linea de produccion: el codificador visual procesa 448x448 en 190 ms en NPU (1,27 s de tiempo total de reloj), adecuado para inspeccion visual o etiquetado automatizado en cadenas de montaje.
- Asistentes de documento con imagen y texto: el pipeline `--embeds` permite insertar la salida visual en una secuencia de texto de hasta 512 tokens de contexto en los ejemplos del quickstart.
- Prototipado rapido con agentes de codigo: el proyecto ofrece un prompt de inicio pensado para que un agente de programacion ejecute el quickstart en dx-open-runtime, util para equipos que evaluan el modelo sin infraestructura GPU.
- Despliegue de bajo consumo en kioscos o terminales: al residir enteramente en NPU, la inferencia de 10,85 tok/s se ejecuta sin cargar el modelo en GPU, lo que simplifica la refrigeracion y el presupuesto energetico.
- Evaluacion comparativa de cuantizacion: los datos de KL (0,0100) y top-1 (96,4%) frente a FP32 sirven para auditar la perdida de calidad antes de adoptar el modelo en produccion.
- Investigacion sobre cuantizacion de VLM en NPU: el reparto 6 bits texto / 8 bits vision y el empaquetado en grafos DXNN son un caso de estudio reproducible.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X y `dxm1-open 3.2.2`: prompt de 128 tokens de WikiText-2 y 32 tokens greedy (`--fast --spin-us 2000 --fast-math`, mediana de 5 ejecuciones en placa fria). El primer token se midio con `dxm1-open 2.8.1`, firmware 2.8.1, mediana de 2 ejecuciones con 128 tokens de prompt. KL y top-1 se comparan contra PyTorch FP32 sobre 6 ventanas de WikiText-2 (512 tokens de prompt y 32 de continuacion).

| Metrica | Valor |
|---|---:|
| Decodificacion de texto (`--fast --spin-us 2000 --fast-math`) | 10,85 tok/s (92,2 ms/token) |
| Primer token con `--prefill` | 1.583 ms |
| Primer token sin `--prefill` | 10.476 ms |
| Primer token (referencia DEEPX) | 1.113 ms |
| Huella en NPU (texto) | 2,96 GiB (128 grafos); 2,98 GiB con `--prefill` |
| WikiText-2 KL / top-1 / top-5 | 0,0100 / 96,4% / 99,5% |
| Comprobacion de respuestas (33 items, EN/KO) | 29/33 (FP32: 29/33, sin perdidas) |
| Codificador visual (`448x448`, 99 grafos) | 190 ms en NPU / 1,27 s de reloj (322 MiB, coseno 0,986-0,988) |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible; las cifras anteriores son de fidelidad numerica y rendimiento.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4). Consumo de memoria: 2,96 GiB de DRAM de NPU para el decodificador de texto (2,98 GiB con `--prefill`) y 322 MiB para el codificador visual.
- Host recomendado: Ubuntu 26.04 x86-64 con `dxm1-open`, soporte AVX2/FMA y `curl`; el benchmark utilizo un Ryzen 5 9600X.
- No es un modelo para GPU convencional: los pesos se distribuyen como grafos DXNN, no como safetensors o GGUF, por lo que no cabe plantear su carga en RTX 4090, A100 o H100 con el runtime incluido.
- Opciones de despliegue: dx-open-runtime v0.7.2 (instalacion precompilada via script), con el binario `dx_open_vlm --pack model/pack --graphs model/graphs`. El paquete se descarga desde Hugging Face (`hf download`), con un tamano de repositorio de 7,5 GB.
- Latencia y throughput: decodificacion de 10,85 tok/s (92,2 ms/token); primer token de 1.583 ms con `--prefill`; codificador visual de 190 ms en NPU. Los resultados son de placa fria y host de referencia; no se reportan cifras para otros hosts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | NPU/DX-M1 | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-DEEPX | ~4B | no disponible (ejecucion con `--ctx 512` en el quickstart) | Grafos DXNN (6 bits texto, 8 bits vision) | Si (DX-M1) | Apache 2.0 |
| Qwen/Qwen3.5-4B | 4B | no disponible | Safetensors (modelo base original) | No, requiere compilacion | Apache 2.0 |
| Referencia DEEPX (primer token 1.113 ms) | no disponible | no disponible | Grafos DXNN | Si | no disponible |

No se dispone de alternativas publicadas en la informacion proporcionada con especificaciones suficientes para una comparativa mas amplia en la misma categoria (VLM de ~4B para NPU de borde); no disponible.

## Limitaciones y advertencias

- Dependencia de hardware especifico: solo funciona en NPU DEEPX DX-M1 con dx-open-runtime v0.7.2 y `dxm1-open` 3.2.2/2.8.1; no hay ruta oficial para GPU convencional en la documentacion proporcionada.
- Contexto efectivo acotado en los ejemplos: los comandos de inicio usan 512 tokens de contexto; no se documentan longitudes mayores ni su degradacion.
- Perdida de precision por cuantizacion: aunque el KL frente a FP32 es de 0,0100, existe una diferencia numerica no nula; los datos de comprobacion de respuestas provienen de solo 33 items.
- Cobertura idiomatica no documentada: los idiomas soportados no estan disponibles en la ficha; el unico dato es que el test de respuesta incluye ingles y coreano.
- Sin garantia de soporte de tool calling ni de agentes: estas capacidades dependen del modelo base y no estan verificadas en este artefacto.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, y fecha de creacion 2026-12-18; el proyecto es reciente y no cuenta con validacion externa.
- Aviso de marcas: el proyecto es independiente y no esta afiliado ni patrocinado por DEEPX Co., Ltd.; DX-M1 y DEEPX son marcas de DEEPX.
- Possible riesgo de alucinacion propio de modelos generativos de 4B, no mitigado en este artefacto.
- La informacion disponible no detalla sesgos conocidos del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el archivo NOTICE del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Script de instalacion dx-open-runtime v0.7.2: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.2/scripts/install.sh
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark de referencia DEEPX: https://community.deepx.ai/t/88
- Detalles completos de layout y comparativas: BENCHMARKS.md y NOTICE incluidos en el repositorio del modelo (no se proporciona URL directa en la informacion disponible)
