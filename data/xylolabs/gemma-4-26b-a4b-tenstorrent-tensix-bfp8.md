# Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8

## Resumen

Repositorio de pesos cuantizados y empaquetados de `google/gemma-4-26B-A4B` preparados por Xylolabs para ejecutarse en aceleradores NPU de Tenstorrent (Wormhole y Blackhole) mediante sus herramientas `tensix-runner`, `tensix-kernels` y `tensix-bfp-gptq`. El modelo base es un Gemma 4 de tipo Mixture-of-Experts con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos (segun la nomenclatura A4B), con capacidad multimodal de entrada imagen y texto (`pipeline: image-text-to-text`).

La relevancia de esta publicacion radica en que no es una cuantizacion convencional para GPU, sino un formato propietario de punto flotante por bloques (block floating point) adaptado al bloque Tensix de las NPUs de Tenstorrent: se ofrecen dos variantes empaquetadas, `bfp4-packed` (17,926 GB) y `bfp8-packed` (30,168 GB), que reducen el peso respecto al BF16 y se ejecutan directamente sobre hardware Tensix. Es un ejemplo de despliegue de un MoE multimodal grande fuera del ecosistema CUDA, con metricas de rendimiento y potencia publicadas para TT-QuietBox 2.

El proyecto se declara independiente de Tenstorrent Inc. y conserva la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal image-text-to-text; modelo base google/gemma-4-26B-A4B |
| Parametros totales | 26B (segun nomenclatura del modelo base; recuento no verificado en esta ficha) |
| Parametros activos | aproximadamente 4B (nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8); atencion, MLP y expertos enrutados en BFP, resto en `bf16` |
| Idiomas soportados | no disponible en la model card (la evaluacion KL incluye WikiText-2 y Wikipedia en coreano) |
| Licencia | Apache 2.0 (coincide con el modelo base) |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; desempaquetables a BF16 con `tensix-bfp-gptq` |
| Tamano del repositorio | 44,0 GB |
| Tamano de cada variante empaquetada | 17,926 GB (BFP4) y 30,168 GB (BFP8) |
| Hardware objetivo | NPUs Tenstorrent Wormhole y Blackhole (TT-QuietBox 2) |
| Libreria declarada | transformers (formato de pesos); ejecucion mediante `tensix-runner` y TT-NN 0.83.0 |
| Pipeline | image-text-to-text |
| Fecha de creacion / actualizacion | 2026-11-11 / 2026-12-22 |
| Descargas / likes | 48 / 1 |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-26B-A4B`, un transformer con arquitectura Mixture-of-Experts y entrada multimodal de imagen y texto. Esta publicacion no reentrena ni ajusta el modelo: aplica cuantizacion post-entrenamiento mediante GPTQ en formato de punto flotante por bloques (block floating point) sobre las capas de atencion, las capas MLP y los expertos enrutados, manteniendo el resto de pesos en `bf16`. El resultado se empaqueta en un layout especifico para las operaciones de la unidad Tensix, gestionado por el kernel de `tensix-kernels` y liberado en TT-NN 0.83.0.

La fidelidad de la cuantizacion se mide con divergencia KL media sobre 8.184 posiciones de WikiText-2 (test) y Wikipedia en coreano en texto plano: 0,04541 para BFP4 y 0,00268 para BFP8. La evaluacion comparativa entre arquitecturas (BFP4 y BFP8 frente a otras opciones) se documenta en el archivo `BENCHMARKS.md` del repositorio. En el hardware indicado, la salida greedy-32 coincide con `transformers` en 32 de 32 casos en todas las configuraciones medidas, con un PCC por capa igual o superior a 0,999977.

No se dispone de informacion sobre datos de entrenamiento, composicion del dataset ni fases de RLHF o DPO: esa informacion corresponderia a la model card de `google/gemma-4-26B-A4B`, no se incluye en esta publicacion.

## Capacidades

- Generacion de texto y razonamiento sobre entradas de texto (validado en la ejecucion basica con `tensix-runner`).
- Capacidad multimodal de entrada: imagen y texto (`pipeline_tag: image-text-to-text`); en Blackhole se soporta `--image` con `tensix-runner` v0.2.0 o superior.
- Ejecucion de decodificacion autoregresiva en modo traced decode con batch 1, sin MTP (multi-token prediction) activado en las pruebas publicadas.
- Despliegue en multiples chips con paralelismo de tensor (TP2 y TP4) sobre Blackhole.
- Desempaquetado de pesos empaquetados a BF16 para inspeccion, conversion o ejecucion en otro entorno con `tensix-bfp-gptq`.
- Soporte multilingue: el modelo base de Gemma es multilingue y la evaluacion de la cuantizacion incluye texto en coreano, aunque la model card no publica la lista de idiomas.
- Capacidades que no se detallan en esta publicacion (tool calling, function calling, comportamiento de agentes y modo de razonamiento) heredarian del modelo base; no hay evidencia explicita de ellas en la informacion disponible.

## Casos de uso

- Despliegue en datacenter de NPU Tenstorrent: ejecutar Gemma 4 MoE multimodal en TT-QuietBox 2 con `bfp4-packed` cuando prima la eficiencia energetica (0,612 J/tok por chip en BFP4 con 1 chip, segun la tabla publicada) y en `bfp8-packed` cuando se prioriza la fidelidad numerica (KL 0,00268 frente a 0,04541 en BFP4).
- Razonamiento multimodal en local: usar la entrada imagen y texto con `tensix-runner` v0.2.0 o superior en Blackhole para aplicaciones de descripcion de imagenes, extraccion de informacion de documentos escaneados o asistencia visual a baja latencia.
- Servicio de generacion de texto con carga moderada: en configuracion de 1 chip BFP4 el throughput de generacion llega a 89,28 tok/s en tg128 y 80,54 tok/s con contexto de 4.096 tokens (d4096), suficiente para casos internos y prototipos.
- Escalado horizontal por chip: con TP2 en BFP4 el modelo alcanza 103,71 tok/s en tg128 y 122,14 tok/s en regimen estable, lo que cubre cargas de mas usuarios concurrentes en un mismo nodo; TP4 aporta 105,24 tok/s con un coste de 1,620 J/tok, aceptable cuando el rendimiento depende mas del ancho de banda que de la eficiencia.
- Eficiencia energetica en borde: el consumo medido es de 62,4 W en 1 chip BFP4 con 0,612 J/tok, lo que hace viable este MoE en despliegues con presupuesto termico y energetico restringido.
- Evaluacion de un MoE grande en hardware no NVIDIA: como referencia para equipos que quieren comparar el rendimiento de Gemma 4 MoE cuantizado en BFP4/BFP8 sobre Tensix frente a GPU, usando las cifras publicadas de pp512, tg128 y d4096.
- Procesos de conversion y verificacion de pesos: usar `tensix-bfp-gptq` para desempaquetar a BF16 y validar la fidelidad de la cuantizacion (KL y PCC) antes de desplegar.

## Benchmarks y rendimiento

Rendimiento publicado en Tenstorrent Blackhole (TT-QuietBox 2), p300c con limite de placa de 180 W, batch 1, decodificacion traced sin MTP, con `tensix-runner` (codigo del 15 al 18 de diciembre de 2026) y `tensix-kernels` (codigo del 14 al 17 de diciembre de 2026) sobre TT-NN 0.83.0:

| Carpeta | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.519,67 | 89,28 | 80,54 | 101,85 | 62,4 | 0,612 |
| `bfp4-packed/` | 2 (TP2) | 3.098,96 | 103,71 | 98,58 | 122,14 | 112,5 | 0,921 |
| `bfp4-packed/` | 4 (TP4) | 3.338,33 | 105,24 | 99,80 | 123,21 | 199,6 | 1,620 |
| `bfp8-packed/` | 2 (TP2) | 2.639,21 | 87,51 | 83,47 | 101,87 | 120,4 | 1,181 |

Metricas de calidad de cuantizacion (divergencia KL media sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Variante | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| Xylolabs BFP4 | atencion, MLP y expertos enrutados en `bfloat4_b`; resto `bf16` | 17,926 | 0,04541 |
| Xylolabs BFP8 | atencion, MLP y expertos enrutados en `bfloat8_b`; resto `bf16` | 30,168 | 0,00268 |

Verificacion de equivalencia funcional: coincidencia greedy-32 con `transformers` en 32 de 32 casos en todas las filas, con PCC por capa igual o superior a 0,999977. No se han publicado resultados de benchmarks estandar tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM de acelerador: no es una cuantizacion para GPU con VRAM convencional; la ejecucion es sobre NPUs Tenstorrent (Wormhole y Blackhole). El espacio ocupado por los pesos empaquetados es de 17,926 GB en BFP4 y 30,168 GB en BFP8, y el repositorio completo ocupa 44,0 GB.
- Sistemas de referencia: TT-QuietBox 2 con Blackhole; una placa p300c con limite de 180 W por chip o por placa segun la medicion publicada (se indica "Blackhole p300c (180 W board limit)").
- Escalado medido: 1 chip, 2 chips en TP2 y 4 chips en TP4. El consumo agregado pasa de 62,4 W a 199,6 W.
- Cabe en GPU de consumo: no es la via soportada por esta publicacion. Existe la opcion de desempaquetar a BF16 con `tensix-bfp-gptq`, pero no se documentan requisitos ni rendimiento en GPU.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga con `hf download ... --include "bfp4-packed/*"`; conversion con `python -m tensix_bfp.packed unpack`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Rendimiento y latencia: pp512 de 2.519,67 tok/s (1 chip BFP4) a 3.338,33 tok/s (4 chips BFP4); decodificacion de 89,28 tok/s (tg128, 1 chip BFP4) a 105,24 tok/s (TP4). En BFP8 con TP2, 2.639,21 tok/s en pp512 y 87,51 tok/s en tg128.
- Multimodalidad: la ejecucion con imagen (`--image`) requiere `tensix-runner` v0.2.0 o superior en Blackhole.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8 (esta ficha) | 26B totales / ~4B activos (MoE, base Gemma 4) | no disponible | 87,51 tok/s tg128 y 2.639,21 tok/s pp512 en 2 chips Blackhole BFP8; 89,28 tok/s en 1 chip BFP4 | Apache 2.0 | Hugging Face, 44,0 GB de repo, 48 descargas |
| google/gemma-4-26B-A4B (modelo base) | 26B totales / ~4B activos (MoE) | no disponible en esta informacion | no disponible en esta informacion (ejecucion BF16; no comparable en Tensix) | Apache 2.0 segun la publicacion derivada | Hugging Face |
| Otras cuantizaciones para Tensix de modelos de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible en la busqueda realizada |
| Cuantizaciones de Gemma 4 MoE para GPU (GPTQ/AWQ en 4 y 8 bits) | 26B totales en el modelo base | no disponible | no comparable directamente: otra arquitectura de acelerador | Apache 2.0 (segun el modelo base) | no disponible en esta informacion |

No se dispone de datos publicados de comparativas cuantitativas con alternativas de la misma categoria en la informacion proporcionada; la unica comparativa con numeros es la publicada internamente entre BFP4 y BFP8.

## Limitaciones y advertencias

- Las metricas de rendimiento y de calidad son del autor del repositorio y cubren un numero limitado de medidas: batch 1, decodificacion traced sin MTP, pp512, tg128 y d4096, y KL sobre 8.184 posiciones en dos dominios. No hay evaluaciones de calidad por tarea (razonamiento, codigo, vision) ni datos de concurrencia alta.
- La cuantizacion BFP4 reintroduce degradacion medible: KL media de 0,04541 frente a 0,00268 en BFP8. Conviene evaluar en dominio propio antes de usar BFP4 en tareas sensibles a la fidelidad.
- La salida greedy-32 fue validada, pero no se informa de resultados con muestreo estocastico ni de comparativas de respuestas multimodales frente a `transformers`.
- No hay informacion sobre sesgos, tasas de alucinacion ni limites de contexto en esta publicacion; habria que remitirse a la documentacion del modelo base.
- El despliegue esta acoplado al ecosistema de Tenstorrent: requiere `tensix-runner`, `tensix-kernels` y TT-NN 0.83.0, con soporte multimodal a partir de `tensix-runner` v0.2.0. No se documentan rutas de ejecucion para CUDA.
- La ejecucion en 2 o 4 chips multiplica el consumo (hasta 199,6 W en TP4) sin mejorar proporcionalmente el rendimiento de decodificacion: tg128 pasa de 89,28 a 105,24 tok/s entre 1 y 4 chips en BFP4, y la eficiencia cae de 0,612 a 1,620 J/tok.
- El proyecto no esta afiliado, patrocinado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de dicha empresa.
- Licencia Apache 2.0, compatible con uso comercial, siempre que se conserven las notas de modificacion (`NOTICE`) y se cumplan los terminos del modelo base.
- El recuento de parametros no esta verificado en esta ficha y no debe usarse para inferir el tamano de los pesos ni los requisitos de VRAM.
- El repositorio tiene una adopcion muy baja (48 descargas, 1 like) y solo un mes de vida desde la ultima actualizacion relevante; su estabilidad para produccion no esta acreditada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado: archivo `BENCHMARKS.md` en el repositorio de Hugging Face del modelo
- Licencia y avisos: archivos `LICENSE` y `NOTICE` en el repositorio de Hugging Face del modelo
