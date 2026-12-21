# Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix

## Resumen

Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix es una distribucion cuantizada y empaquetada del modelo multimodal google/gemma-4-26B-A4B, preparada especificamente para ejecutarse sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante el stack tt-metal/ttnn y el runtime tensix-runner del propio autor. El modelo base es un transformer Mixture-of-Experts de 26.000 millones de parametros totales con aproximadamente 4.000 millones activos por token, segun nomenclatura A4B, con capacidad image-text-to-text.

La aportacion principal de esta variante no es el modelo en si, sino el formato de pesos: cuantizacion en bloque mediante block floating point (bfloat4_b y bfloat8_b) aplicada a atencion, MLP y expertos enrutados, manteniendo el resto en bf16. Se ofrecen dos paquetes, BFP4 (17,926 GB) y BFP8 (30,168 GB), con metricas de divergencia KL frente al modelo original (0,04541 y 0,00268 respectivamente, sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano).

Es relevante ahora porque demuestra que un modelo MoE multimodal de 26B puede ejecutarse en hardware NPU alternativo a GPU con una degradacion medible y controlada, con cifras de throughput publicadas (hasta 123,21 tokens/s en modo steady con 4 chips Blackhole en TP4) y verificacion de fidelidad frente a transformers (32/32 coincidencias greedy-32, PCC por capa >= 0,999977).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 26B (segun nomenclatura del modelo base) |
| Parametros activos | ~4B (segun nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: bfloat4_b y bfloat8_b en atencion, MLP y expertos enrutados; resto en bf16 |
| Idiomas soportados | no disponible (evaluacion KL incluye texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados (carpetas bfp4-packed/ y bfp8-packed/) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B es un transformer Mixture-of-Experts con 26B parametros totales y unos 4B activos por token, disenado para tareas de imagen y texto (pipeline image-text-to-text). Esta variante no reentrena el modelo: aplica cuantizacion post-entrenamiento en bloque (block floating point) mediante la herramienta tensix-bfp-gptq del autor, que empaqueta pesos bfloat4_b o bfloat8_b para atencion, capas MLP y expertos enrutados, dejando el resto de tensores en bf16.

La innovacion tecnica destacable es el formato empaquetado especifico para el motor Tensix de Tenstorrent, junto con el runtime tensix-runner y los kernels tensix-kernels. El autor reporta verificacion numerica frente a transformers: coincidencia 32/32 en decodificacion greedy de 32 tokens y PCC por capa >= 0,999977, ademas de soporte de entrada de imagen y texto con versiones recientes de tensix-runner. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en el modelo base, ejecutada aqui sobre NPU Tenstorrent.
- Procesamiento multimodal image-text-to-text: soporte de entrada de imagen junto a texto (flag --image en tensix-runner).
- Ejecucion de un MoE con expertos enrutados cuantizados en bfloat4_b o bfloat8_b.
- Decodificacion autoregresiva con verificacion de fidelidad frente a transformers (greedy-32).
- Soporte multi-chip con tensor parallelism (TP2 y TP4) en Blackhole.
- Desempaquetado a bf16 mediante tensix-bfp-gptq para inspeccion o reutilizacion.
- Tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: desplegar un modelo VLM de 26B en Wormhole o Blackhole sin GPU, usando tensix-runner y los kernels oficiales del proyecto.
- Evaluacion de cuantizacion en produccion: comparar BFP4 (17,9 GB, KL 0,04541) frente a BFP8 (30,2 GB, KL 0,00268) para elegir el punto de equilibrio entre memoria y fidelidad.
- Servicio de chat con imagen en entornos con restricciones de memoria: el paquete BFP4 cabe en un solo chip Blackhole con 62,4 W y 0,612 J/token, adecuado para despliegues de bajo consumo.
- Escalado horizontal con tensor parallelism: usar TP2 o TP4 en TT-QuietBox 2 para aumentar throughput (de 89,28 a 105,24 tokens/s en tg128) en cargas concurrentes.
- Investigacion en formatos block floating point: reutilizar los pesos empaquetados y el codigo de tensix-bfp-gptq como referencia para estudiar cuantizacion en bloque en MoE.
- Validacion de portabilidad de modelos: servir como caso de estudio de portar un modelo de Google a un stack NPU alternativo manteniendo fidelidad numerica verificada.
- Desempaquetado a bf16 para pipelines de evaluacion: convertir bfp4-packed o bfp8-packed a bf16 y ejecutar benchmarks propios en transformers.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W, batch 1, decodificacion trazada simple, MTP desactivado):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed/ | 1 | 2.519,67 | 89,28 | 80,54 | 101,85 | 62,4 | 0,612 |
| bfp4-packed/ | 2 (TP2) | 3.098,96 | 103,71 | 98,58 | 122,14 | 112,5 | 0,921 |
| bfp4-packed/ | 4 (TP4) | 3.338,33 | 105,24 | 99,80 | 123,21 | 199,6 | 1,620 |
| bfp8-packed/ | 2 (TP2) | 2.639,21 | 87,51 | 83,47 | 101,87 | 120,4 | 1,181 |

Metricas de cuantizacion (KL sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | Mean KL |
|---|---|---:|---:|
| bfp4-packed/ | Atencion, MLP y expertos enrutados bfloat4_b; resto bf16 | 17,926 | 0,04541 |
| bfp8-packed/ | Atencion, MLP y expertos enrutados bfloat8_b; resto bf16 | 30,168 | 0,00268 |

Fidelidad: coincidencia greedy-32 de 32/32 frente a transformers en todas las filas, con PCC por capa >= 0,999977. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: no aplica GPU; requiere NPU Tenstorrent Wormhole o Blackhole. El paquete BFP4 ocupa 17,926 GB y el BFP8 30,168 GB (repo completo 44,0 GB).
- GPU recomendadas: no disponible; el modelo esta empaquetado para Tensix, no para CUDA.
- Compatibilidad con GPU de consumo: no disponible en el formato empaquetado; seria necesario desempaquetar a bf16 con tensix-bfp-gptq y disponer de memoria suficiente para un MoE de 26B en bf16.
- Despliegue: tensix-runner (runtime del autor) con tensix-kernels sobre TT-NN 0.83.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en un chip Blackhole con BFP4 se obtienen 89,28 tokens/s en tg128 y 101,85 tokens/s en modo steady, con 62,4 W y 0,612 J/token.
- Multi-chip: soporte TP2 y TP4 en Blackhole (TT-QuietBox 2).
- Entrada de imagen: soportada en Blackhole con tensix-runner 75a66da o posterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix (BFP4) | 26B totales, ~4B activos | no disponible | 101,85 tok/s steady en 1 chip Blackhole; KL 0,04541 | Apache 2.0 | Hugging Face, 129 descargas |
| Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix (BFP8) | 26B totales, ~4B activos | no disponible | 101,87 tok/s steady en 2 chips TP2; KL 0,00268 | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B (base) | 26B totales, ~4B activos | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa con alternativas de otros fabricantes (por ejemplo, otros MoE multimodales de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta empaquetado exclusivamente para NPU Tenstorrent (Wormhole y Blackhole); no es ejecutable directamente en GPU o CPU sin desempaquetar a bf16.
- La cuantizacion BFP4 introduce una divergencia KL de 0,04541, aproximadamente 17 veces mayor que BFP8 (0,00268); para tareas sensibles a precision conviene BFP8.
- El rendimiento publicado es con batch 1 y decodificacion trazada simple (MTP desactivado); no hay datos de cargas concurrentes ni de latencia de primera respuesta.
- No se dispone de datos de sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- Idiomas soportados no disponibles; la evaluacion KL solo cubre ingles y coreano.
- La licencia Apache 2.0 corresponde al modelo base y a esta distribucion, pero el uso comercial debe verificar tambien los terminos del modelo google/gemma-4-26B-A4B original.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El soporte de imagen requiere versiones concretas de tensix-runner (75a66da o posterior) y puede no estar disponible en versiones anteriores.
- Dependencia de versiones especificas del stack: TT-NN 0.83.0, tensix-runner ce67aea/61c7a31 y tensix-kernels 02d7470/2dae43e para reproducir las cifras publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion/desempaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
