# Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix

## Resumen

Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix es una exportacion cuantizada y empaquetada en tiles del modelo google/gemma-4-26B-A4B-it, preparada especificamente para aceleradores NPU Tenstorrent de arquitectura Tensix (familia Blackhole, con soporte de Wormhole mencionado en las marcas). El trabajo lo realiza Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y publica dos variantes: bfp4-packed (mayor compresion, menor fidelidad) y bfp8-packed (mayor fidelidad, mayor tamano). No es un modelo nuevo: hereda arquitectura MoE, contexto, capacidades y tokenizador del modelo base de Google.

Su relevancia actual es de infraestructura. El modelo base es un MoE multimodal de 26.000 millones de parametros totales con 4.000 millones activos por token (de ahi "26B-A4B"), y este export permite ejecutarlo en hardware Tenstorrent con cuantizacion en bloque de punto flotante (bfloat4_b y bfloat8_b) en lugar de las rutas habituales CUDA o CPU. El repo ocupa 44,0 GB en total y separa los pesos en carpetas de 17,926 GB (bfp4) y 30,168 GB (bfp8). Requiere tensix-runner v0.2.0 o superior y, para bfp8-packed, tensix-kernels v0.2.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, heredada de google/gemma-4-26B-A4B-it |
| Parametros totales | 26B (segun nombre del modelo base) |
| Parametros activos | 4B (segun nombre del modelo base; MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b y bfloat8_b (block floating point, empaquetado en tiles Tensix); routers, head, vision y resto de capas en bf16 |
| Idiomas soportados | no disponibles en la information proporcionada; los benchmarks de KL y top-1 cubren posiciones de chat en ingles y coreano |
| Licencia | Apache 2.0 (cambios listados en NOTICE) |
| Formato de pesos | safetensors, empaquetado en tiles Tensix (bfp4-packed/ y bfp8-packed/) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos con 26B de parametros totales y aproximadamente 4B activos por token. Esta exportacion no entrena un modelo nuevo: toma los pesos de google/gemma-4-26B-A4B-it y los transforma mediante cuantizacion en bloque de punto flotante. En bfp4-packed/, las capas de atencion, MLP y expertos enrutados usan bfloat4_b; en bfp8-packed/ usan bfloat8_b. En ambas variantes, routers, cabeza de salida, vision y el resto de capas permanecen en bf16, lo que protege los componentes mas sensibles a la cuantizacion. Los pesos se empaquetan en tiles Tensix aptos para las NPU de Tenstorrent.

La model card no detalla datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO), porque ese entrenamiento corresponde a Google y no a esta exportacion. La innovacion tecnica propia de este repo es la cuantizacion block floating point empaquetada, disenada para ejecutarse con tensix-runner y tensix-kernels sobre TT-QuietBox 2 y Blackhole p300c. Segun la model card, los kernels traced y eager producen coincidencia 32/32 en 2c/4c, con PCC minimo por capa entre 0,999774 y 0,999984.

## Capacidades

- Generacion de texto y conversacion multirrol en formato instruct (sufijo -it del modelo base).
- Entrada de imagen y texto, segun pipeline image-text-to-text y los flags --image de tensix-runner.
- Razonamiento con mezcla de expertos: 4B parametros activos por token, adecuado para inferencia con latencia controlada.
- Soporte multilingue heredado del modelo base; los benchmarks de fidelidad cubren ingles y coreano.
- Capacidades de codigo, matematicas y tool calling no estan verificadas en la informacion proporcionada; deben validarse contra el modelo base.
- Ejecucion sobre NPU Tenstorrent con empaquetado de tiles y kernels propietarios.

## Casos de uso

- Despliegue en hardware Tenstorrent Blackhole: usar tensix-runner v0.2.0 o superior con bfp8-packed/ para servir chat con mayor fidelidad (mean KL 0,00804, top-1 96,97%) en GPUs no CUDA.
- Despliegue de bajo consumo en TT-QuietBox 2: la variante bfp4-packed/ con 1 chip consume 65,2 W con 88,67 tok/s en tg128 d0, util para entornos con restricciones termicas y energeticas de 90 W o menos.
- Servicio multimodal con imagen y texto: usar --image con tensix-runner v0.2.0 o superior para aplicaciones de captura, alt-text y analisis de imagenes en borde.
- Escalado por tensor parallelism: TP2 y TP4 sobre 2 y 4 chips de Blackhole elevan el throughput sostenido de 98,52 tok/s (1 chip) a 122,82 tok/s (4 chips) en bfp4-packed/, para atender mayor concurrencia.
- Evaluacion comparativa de cuantizaciones: cargar ambas carpetas y comparar las metricas de KL y top-1 sobre WikiText-2 y Wikipedia coreana recogidas en BENCHMARKS.md.
- Conversacion multilingue en ingles y coreano: la exportacion reporta top-1 de 87,24% (bfp4) y 96,97% (bfp8) sobre 8.048 posiciones de chat en ambos idiomas.
- Integracion en pipelines de investigacion: descomprimir a bf16 con python -m tensix_bfp.packed unpack (tensix-bfp-gptq) para analisis offline o conversiones adicionales.

## Benchmarks y rendimiento

Calidad de la cuantizacion (8.048 posiciones de chat en ingles y coreano; WikiText-2 test y Wikipedia coreana):

| Carpeta | Formato | Tamano (GB) | Mean KL | Top-1 (%) |
|---|---|---:|---:|---:|
| bfp4-packed/ | Atencion, MLP y expertos enrutados bfloat4_b; routers, head, vision y resto en bf16 | 17,926 | 0,14638 | 87,24 |
| bfp8-packed/ | Atencion, MLP y expertos enrutados bfloat8_b; routers, head, vision y resto en bf16 | 30,168 | 0,00804 | 96,97 |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, TDP 180 W, batch 1, decodificacion simple, kernels traced, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed/ | 1 | 2.676 | 88,67 | 79,07 | 98,52 | 65,2 | 0,662 |
| bfp4-packed/ | 2 (TP2) | 2.611 | 92,74 | 87,29 | 115,86 | 109,8 | 0,948 |
| bfp4-packed/ | 4 (TP4) | 3.004 | 94,99 | 95,76 | 122,82 | 200,6 | 1,633 |
| bfp8-packed/ | 2 (TP2) | 2.874 | 93,38 | 88,02 | 102,04 | 118,6 | 1,162 |
| bfp8-packed/ | 4 (TP4) | 3.219 | 96,00 | 92,03 | 108,94 | 205,5 | 1,887 |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, concretamente Blackhole p300c en TT-QuietBox 2; Wormhole aparece como marca de Tenstorrent, pero no se especifican requisitos.
- Memoria de pesos: bfp4-packed/ ocupa 17,926 GB y bfp8-packed/ 30,168 GB, distribuibles en 1, 2 o 4 chips segun la configuracion (TP1, TP2, TP4).
- Potencia medida: 65,2 W con 1 chip, 109,8-118,6 W con 2 chips y 200,6-205,5 W con 4 chips; la placa declara TDP de 180 W.
- Consumo energetico: 0,662 J/tok (1 chip bfp4) hasta 1,887 J/tok (4 chips bfp8).
- Throughput: 2.611-3.219 tok/s en pp512 y 79,07-96,00 tok/s en tg128 segun carpeta y chips; sostenido de 98,52 a 122,82 tok/s.
- Despliegue: tensix-runner v0.2.0 o superior y tensix-kernels v0.2.0 o superior (este ultimo para bfp8-packed/); ttnn 0.83.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- No cabe en GPU de consumo: no hay soporte CUDA indicado y el repo esta formateado en tiles Tensix, no en GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix (bfp4/bfp8) | 26B totales, 4B activos (modelo base) | no disponible | top-1 87,24% / 96,97%; 88-122 tok/s en Blackhole | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| google/gemma-4-26B-A4B-it | 26B totales, 4B activos | no disponible | referencia de calidad y estandar de comparacion | no disponible en esta ficha | Hugging Face (modelo base) |
| Alternativas GGUF/CUDA de gemma-4-26B-A4B-it | 26B totales, 4B activos | no disponible | no disponible | dependiente del conversor | no citadas en la informacion disponible |

La unica comparacion cuantificada disponible es frente al modelo base; no se citan alternativas especificas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion bfp4 introduce perdida de calidad apreciable: mean KL 0,14638 y top-1 87,24%, frente a 0,00804 y 96,97% en bfp8.
- No hay datos de contexto, idiomas completos, sesgos ni alucinacion; cualquier evaluacion de seguridad debe hacerse sobre el modelo base.
- La licencia Apache 2.0 aplica a esta exportacion; el uso comercial de google/gemma-4-26B-A4B-it puede tener terminos adicionales no recogidos en esta ficha.
- Dependencia de versiones exactas: tensix-runner v0.2.0+ y tensix-kernels v0.2.0+ (bfp8); versiones anteriores no estan soportadas.
- El repo no es oficial de Tenstorrent Inc. ni de Google; Xylolabs se declara proyecto comunitario independiente.
- El pipeline Hugging Face figurado es image-text-to-text, pero el soporte de imagen requiere tensix-runner v0.2.0 o superior con la flag --image.
- Los benchmarks de generacion corresponden a batch 1 y decodificacion simple con kernels traced; no hay datos de concurrencia ni de batches mayores.
- Repositorio sin descargas ni likes registrados en la fecha de consulta (0 y 0), lo que sugiere poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-it-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
