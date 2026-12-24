# Xylolabs/Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4

## Resumen

Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4 es una cuantizacion comunitaria del backbone de texto de nvidia/Cosmos3-Nano, preparada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo base es un modelo multimodal de NVIDIA cuyo backbone de texto se inicializa a partir de Qwen3-VL-8B (Apache 2.0), segun la Tabla 2 del informe Cosmos 3. Esta variante elimina la parte multimodal y empaqueta los pesos en tiles Tensix optimizados para tt-metal/ttnn.

La ficha ofrece dos carpetas: text-bfp4-packed (atencion y MLP en bfloat4_b, resto en bf16; 6,409 GB empaquetados; KL medio de 0,03028) y text-bfp8-packed (atencion y MLP en bfloat8_b; 9,881 GB; KL medio de 0,00078). La cuantizacion block-floating-point reduce el peso del repositorio (13,8 GB en total) y permite inferencia en hardware Tensix sin GPU tradicional, con throughput medido en Blackhole p300c de hasta 126,35 tokens/s en TP2 con BFP4.

Es relevante porque demuestra un flujo completo de cuantizacion de precision reducida (BFP4/BFP8) para NPUs de Tenstorrent, un ecosistema alternativo a CUDA, con metricas de calidad (KL frente al modelo original) y rendimiento (pp512, tg128, d4096, energia por token) publicadas de forma verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone de texto de nvidia/Cosmos3-Nano, inicializado desde Qwen3-VL-8B); no se detalla en la ficha si es denso o MoE |
| Parametros totales | no disponible (el recuento del repo no esta verificado y no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: bfloat4_b (atencion y MLP) y bfloat8_b (atencion y MLP); resto en bf16; pesos empaquetados en tiles Tensix |
| Idiomas soportados | no disponible (la evaluacion KL incluye WikiText-2 y Wikipedia en coreano, pero no se declara la lista de idiomas) |
| Licencia | openmdw-1.1, con terminos heredados Apache 2.0 de Qwen3-VL-8B |
| Formato de pesos | safetensors empaquetados como tiles Tensix (carpetas text-bfp4-packed y text-bfp8-packed); pipeline text-generation en transformers |

## Arquitectura y entrenamiento

La ficha no documenta el entrenamiento del modelo base ni detalles de su arquitectura interna mas alla de que se trata del backbone de texto de nvidia/Cosmos3-Nano, inicializado desde Qwen3-VL-8B. La cuantizacion es block-floating-point sobre atencion y capas MLP, empaquetada para el formato de tiles de Tensix (tt-metal, ttnn, tt-forge). No hay informacion sobre tokens de entrenamiento, composicion del dataset, RLHF ni DPO.

La innovacion destacable es el proceso de cuantizacion y empaquetado para NPUs Tensix: la ficha publica la divergencia KL frente al modelo original (16.272 posiciones de WikiText-2 y Wikipedia en coreano, con y sin plantilla de chat), lo que permite dimensionar la perdida de calidad de cada variante. Ademas, la decodificacion greedy en Blackhole coincide con transformers (32/32 en todas las configuraciones de BFP4 y BFP8 con TP4; 31+1/32 en BFP8 con 1 chip y TP2; PCC minimo >= 0,999987).

## Capacidades

- Generacion de texto en el backbone de texto de Cosmos3-Nano (pipeline text-generation).
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante tensix-runner y tt-metal/ttnn.
- Dos niveles de precision intercambiables: BFP4 (menor huella y mayor throughput) y BFP8 (mayor fidelidad frente al original).
- Desempaquetado a bf16 mediante la herramienta tensix_bfp.packed unpack.
- Despliegue multi-chip (TP2, TP4 con FABRIC_1D_RING) con reparto de tensores en tensix-runner.
- Capacidades multimodales del modelo base: no disponibles en esta ficha, que solo conserva el backbone de texto.
- Tool calling, agentes, razonamiento multi-paso y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia de texto en hardware Tenstorrent: desplegar el modelo en un TT-QuietBox 2 (Blackhole) como servicio de generacion de texto sin GPU CUDA, usando tensix-runner y la carpeta text-bfp4-packed.
- Prototipado de IA de baja precision en NPUs: evaluar la degradacion de calidad de block floating point (KL 0,03028 para BFP4 frente a 0,00078 para BFP8) antes de cuantizar otros modelos.
- Investigacion en eficiencia energetica: comparar consumo y energia por token entre configuraciones (0,981 J/tok en BFP4 1 chip frente a 1,483 J/tok en BFP8 1 chip) para estudios de sostenibilidad.
- Evaluacion de escalado multi-chip: medir el beneficio de TP2 y TP4 en un entorno real (de 84,71 a 126,35 tokens/s en BFP4 entre 1 chip y 2 chips) para dimensionar despliegues.
- Generacion de texto con contexto largo interactivo: los datos d4096 (100,89 tokens/s en BFP4 TP2) permiten valorar el uso en chat o resumen de documentos largos en NPUs.
- Base para research de cuantizacion: usar las carpetas empaquetadas y las herramientas de unpack (tensix_bfp) como referencia para reproducir el esquema BFP4/BFP8 en otros modelos.
- Linea base de comparacion frente a GPU: contrastar el throughput de Blackhole (pp512 4.247 tokens/s en 1 chip BFP4) con implementaciones en transformers u otras plataformas.

## Benchmarks y rendimiento

Rendimiento publicado en Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decodificacion trazada sin MTP, TT-NN 0.83.0:

| Variante | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | Vatios | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| text-bfp4-packed | 1 | 4.247,49 | 80,96 | 69,32 | 84,71 | 83,1 | 0,981 |
| text-bfp4-packed | 2 | 5.872,43 | 118,33 | 100,89 | 126,35 | 149,7 | 1,185 |
| text-bfp4-packed | 4 | 7.570,38 | 114,91 | 101,43 | 123,76 | 228,8 | 1,848 |
| text-bfp8-packed | 1 | 3.492,79 | 51,16 | 44,94 | 53,98 | 80,1 | 1,483 |
| text-bfp8-packed | 2 | 4.918,79 | 83,99 | 74,93 | 89,48 | 154,5 | 1,727 |
| text-bfp8-packed | 4 | 7.020,36 | 97,80 | 87,86 | 102,54 | 249,6 | 2,435 |

Calidad en cuantizacion:

| Variante | Formatos | Tamano empaquetado (GB) | KL medio |
|---|---|---:|---:|
| text-bfp4-packed | bfloat4_b en atencion y MLP; resto bf16 | 6,409 | 0,03028 |
| text-bfp8-packed | bfloat8_b en atencion y MLP; resto bf16 | 9,881 | 0,00078 |

La KL se mide sobre 16.272 posiciones de WikiText-2 test y Wikipedia en coreano, con y sin plantilla de chat. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Hardware de ejecucion: NPUs Tenstorrent Tensix, con soporte declarado para Blackhole (p300c, 180 W TDP) y Wormhole. No es un modelo ejecutable de forma estandar en GPU.
- Huella de pesos empaquetados: 6,409 GB por copia en text-bfp4-packed y 9,881 GB en text-bfp8-packed; el repositorio completo ocupa 13,8 GB.
- Configuraciones validadas: 1 chip (una p300c), 2 chips (TP2) y 4 chips (TP4) en TT-QuietBox 2; el throughput maximo medido en BFP4 se alcanza con 2 chips (126,35 tok/s en regimen estable).
- VRAM en GPU: no aplica ni esta disponible; el modelo esta preparado para NPUs Tensix, no para tarjetas A100, H100 o RTX 4090.
- Opciones de despliegue: tensix-runner (repositorio XylolabsInc/tensix-runner), xykernels precompilados, TT-NN 0.83.0 y la libreria tensix_bfp para desempaquetar a bf16. La model card indica pipeline text-generation con libreria transformers, pero no documenta una ruta GPU concreta.
- Eficiencia: de 0,981 a 2,435 J/tok segun variante y numero de chips; el BFP4 con un solo chip es la configuracion mas eficiente energeticamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4 (esta ficha) | no disponible | no disponible | pp512 4.247,49 tok/s, tg128 80,96 tok/s, KL 0,03028 (1 chip BFP4); KL 0,00078 en BFP8 | openmdw-1.1 + Apache 2.0 heredada | Hugging Face, 35 descargas, 0 likes |
| nvidia/Cosmos3-Nano (base) | no disponible | no disponible | no disponible en esta ficha | openmdw-1.1 | Hugging Face, NVIDIA |
| Qwen3-VL-8B-Instruct (origen de inicializacion) | 8B (segun nombre) | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face, Alibaba Cloud |
| Otras cuantizaciones BFP de Xylolabs para Tensix | no disponible | no disponible | no disponible | openmdw-1.1 | modelzoo.xylolabs.com |

## Limitaciones y advertencias

- Solo cubre el backbone de texto: no incluye las capacidades multimodales del modelo base.
- La precision BFP4 introduce una divergencia medible (KL 0,03028) mayor que BFP8 (0,00078); para tareas sensibles a la fidelidad conviene usar BFP8.
- Requiere hardware Tenstorrent y el stack tt-metal/ttnn/tt-forge; no es ejecutable directamente en GPU con vLLM, llama.cpp u Ollama segun la informacion disponible.
- La coincidencia con transformers en decodificacion greedy es exacta en TP4, pero en BFP8 con 1 chip y TP2 se reporta 31+1/32, es decir, una discrepancia puntual.
- La verificacion de los pesos esta pendiente (el recuento de parametros no esta verificado por Hugging Face); el tamano de pesos no debe usarse para inferir parametros o VRAM.
- No se declara la lista de idiomas soportados ni el sesgo del modelo base.
- Riesgo de alucinacion y limitaciones de contexto: no evaluados en la informacion disponible.
- Licencia: OpenMDW-1.1 con terminos heredados Apache 2.0 de Qwen3-VL-8B; conviene revisar LICENSE, NOTICE y UPSTREAM_QWEN_LICENSE antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Los numeros de rendimiento corresponden a TT-NN 0.83.0, build de tensix-runner del 15-18 de diciembre de 2026 y configuracion concreta; pueden variar en otras versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/cosmos3-nano-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion tensix-bfp-gptq: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/
- Informe Cosmos 3: https://arxiv.org/html/2606.02800v2
- Fuente de inicializacion Qwen3-VL-8B: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Licencia Qwen heredada: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/UPSTREAM_QWEN_LICENSE
