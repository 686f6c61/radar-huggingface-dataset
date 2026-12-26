# Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix-BFP4

## Resumen

GLM-4.7-Flash-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo zai-org/GLM-4.7-Flash publicada por Xylolabs, preparada especificamente para ejecutarse sobre el acelerador Tensix de Tenstorrent (chips Blackhole p300c) mediante la pila tt-metal/ttnn y el runner propietario tensix-runner. Empaqueta los pesos en formato de coma flotante por bloques de 4 bits (`bfloat4_b`, tag `bfp4`) con disposicion en tiles, lo que reduce el repositorio a 20,691 GB empaquetados y permite la descarga e inferencia en tarjetas Tenstorrent en lugar de GPUs NVIDIA.

El modelo base es un transformer de tipo MoE identificado por su arquitectura `glm4_moe_lite` (etiqueta del repositorio), orientado a generacion de texto en ingles y chino, con el modelo original de Z.ai como origen. La cuantizacion afecta a MLA, MLP denso, MLP enrutado y MLP compartido, manteniendo el resto en `bf16`/`float32`; la degradacion medida frente a BF16 es una KL media de 0,093059 sobre 16.288 posiciones de WikiText-2 e Wikipedia en coreano.

Es relevante ahora porque demuestra una ruta viable de despliegue de un MoE grande en hardware no-NVIDIA con decodificacion trazada (traced) que multiplica por mas de seis el throughput respecto al modo eager: hasta 44,23 tok/s en un solo chip y 56,52 tok/s en TP4. El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`glm4_moe_lite`), con MLA, MLP denso, MLP enrutado y MLP compartido |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo usa arquitectura MoE) |
| Longitud de contexto | no disponible (`max_seq=4224` en las mediciones de referencia) |
| Tipos de cuantizacion | Block floating point 4 bits (`bfloat4_b`, etiqueta `bfp4`); resto de pesos en `bf16`/`float32` |
| Idiomas soportados | en, zh |
| Licencia | MIT (declarada por el modelo upstream; `NOTICE` lista revision de origen y cambios) |
| Formato de pesos | safetensors, empaquetado en tiles Tenstorrent (`bfp4-packed/`); desemnpaquetado a BF16 para Transformers |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-4.7-Flash presenta una arquitectura MoE de transformer codificada bajo el identificador `glm4_moe_lite`, con atencion de tipo MLA (Multi-head Latent Attention) y un bloque FFN que separa expertos enrutados, MLP denso y MLP compartido. No se ha publicado en la informacion disponible el numero de capas, dimensiones ocultas, numero de expertos, volumen de tokens de entrenamiento, composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La aportacion de esta variante es la cuantizacion desarrollada por Xylolabs: los pesos de MLA, del MLP denso, del MLP enrutado y del MLP compartido se almacenan como `bfloat4_b` (block floating point de 4 bits) y se empaquetan en tiles con la disposicion nativa de Tensix, mientras que el resto de parametros permanecen en `bf16` o `float32`. El repositorio incluye herramientas para desemnpaquetar los tiles a BF16 y cargarlos en Transformers (version 5.22.2 o superior). Las medidas de calidad reportadas indican una KL media de 0,093059 frente al modelo BF16 evaluada sobre 16.288 posiciones de texto en ingles (WikiText-2 test) y en coreano (Wikipedia en coreano).

## Capacidades

- Generacion de texto en ingles y chino, con el pipeline `text-generation`.
- Inferencia cuantizada en hardware Tenstorrent Tensix (Blackhole p300c) mediante tt-metal, ttnn y tensix-runner.
- Ejecucion con kernels optimizados (`--kernels`) y decodificacion trazada (traced decode), ademas de modo eager.
- Soporte de paralelismo por tensor (TP2 y TP4) para distribuir el modelo entre varios chips.
- Despliegue multi-chip escalable: mediciones con 1, 2 y 4 chips.
- Desempaquetado a BF16 para su uso con Transformers (>= 5.22.2) como via alternativa.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Inferencia en aceleradores Tenstorrent on-premise: despliegue en TT-QuietBox 2 con chips Blackhole p300c a 180 W TDP, obteniendo 44,23 tok/s de generacion en un chip y 56,52 tok/s en configuracion TP4, adecuado para entornos que evitan GPUs NVIDIA.
- Servicio de chat en ingles y chino de baja latencia: el modelo soporta ambos idiomas y, con decodificacion trazada y kernels optimizados, mantiene 38,67-46,78 tok/s incluso con contexto de 4096 tokens.
- Evaluacion de eficiencia energetica en produccion: los datos medidos de energia por token (2,926 J/tok en TP4 trazado frente a 18,341 J/tok en TP4 eager) permiten planificar costes y politicas de refrigeracion por despliegue.
- Prototipado de MoE sobre arquitecturas novedosas: util para investigadores que quieran estudiar el comportamiento de MLA y MLP enrutado en hardware no-CUDA y comparar precision `bfloat4_b` frente a BF16.
- Pipeline de generacion de texto por lotes con punto de salida BF16: descargar `bfp4-packed/`, desempaquetar con `tensix_bfp.packed unpack` y ejecutar en Transformers cuando no se disponga de hardware Tensix.
- Validacion de cuantizaciones: comparar la KL media (0,093059) y la correlacion (PCC minima 0,999957 en 1 chip y 0,999934 en TP4) para calibrar garantias de precision en despliegues 4 bits.
- Despliegue multi-chip con TP4 en una maquina de cuatro chips: permite servir un modelo mayor en memoria al repartir los pesos, con hasta 56,52 tok/s de generacion y 616,40 tok/s de prefill (pp512).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Se incluyen las mediciones de rendimiento y precision del propio autor:

| Metrica | Valor |
|---|---|
| KL media frente a BF16 (16.288 posiciones, WikiText-2 y Wikipedia coreano) | 0,093059 |
| PCC minima (1 chip, eager) | 0,999957 |
| PCC minima (TP4, eager) | 0,999934 |
| Paridad eager vs traced (source 2026-12-21) | 32/32 casos |

Mediciones en Blackhole p300c (180 W TDP, batch 1, `max_seq=4224`):

| Folder | Chips | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | traced, `--kernels` | 350,83 | 44,23 | 38,67 | - | - |
| `bfp4-packed/` | 2 | traced, `--kernels` | 470,90 | 49,89 | 44,38 | - | - |
| `bfp4-packed/` | 1 | eager, `--kernels` | 353,56 | 6,74 | 7,81 | 35,2 | 3,403 |
| `bfp4-packed/` | 2 | eager, `--kernels` | 474,48 | 8,71 | 8,59 | - | - |
| `bfp4-packed/` | 4 | eager, `--kernels` | 531,96 | 8,12 | 8,05 | 149,8 | 18,341 |
| `bfp4` (TP4) | 4 | traced, `--kernels` | 616,40 | 56,52 | 46,78 | 164,3 | 2,926 |

## Requisitos de hardware

- Repositorio de 20,7 GB empaquetado (`bfp4-packed/`), lo que condiciona la memoria necesaria en el dispositivo; no se proporciona desglose por chip ni VRAM equivalente para GPUs NVIDIA.
- Hardware objetivo: chips Tenstorrent Blackhole `p300c` (TT-QuietBox 2), con configuraciones validadas de 1, 2 y 4 chips mediante TP2/TP4; los datos de 180 W TDP corresponden a cada chip.
- No se documenta compatibilidad con GPUs de consumo (RTX 4090, etc.); la unica via alternativa es desempaquetar a BF16 y usar Transformers, pero el requisito de memoria no esta especificado.
- Software necesario: `tensix-runner` v0.2.0 o posterior (decodificacion trazada), pila tt-metal/ttnn, y Transformers >= 5.22.2 si se emplea la ruta BF16.
- Latencia y throughput: prefill de 350,83-616,40 tok/s (pp512) y generacion de 44,23-56,52 tok/s en modo traced; el modo eager apenas alcanza 6,74-8,71 tok/s.
- Opciones de despliegue en la informacion disponible: `tensix-runner` para Tensix/Blackhole y Transformers para BF16 desenpaquetado. No se documentan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Rendimiento |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Tenstorrent-Tensix-BFP4 | no disponible | no disponible (max_seq=4224 medido) | MIT | Tenstorrent Blackhole p300c | 44,23 tok/s (1 chip), 56,52 tok/s (TP4) |
| zai-org/GLM-4.7-Flash (BF16) | no disponible | no disponible | MIT (segun el author) | GPU convencional | no disponible |
| Otras cuantizaciones 4 bits de GLM-4.7-Flash | no disponible | no disponible | no disponible | CCUDA/llama.cpp | no disponible |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma clase (MoE chino/ingles de tamanio equivalente). Comparar de forma cuantitativa con modelos genericos de la misma categoria (por ejemplo, familias Qwen-MoE o MiniMax) careceria de sustento, por lo que se deja como "no disponible".

## Limitaciones y advertencias

- Solo cubre dos idiomas: ingles y chino; no se garantiza cobertura multilingue adicional.
- La cuantizacion introduce una deriva de calidad medible: KL media de 0,093059 frente a BF16, lo que puede afectar tareas sensibles en dominios especializados.
- La ventana de contexto efectiva del modelo no esta declarada; las pruebas solo llegan a 4224 tokens, por lo que no hay garantias por encima de ese rango.
- Requiere hardware Tenstorrent Blackhole; no es un modelo ejecutable en GPUs convencionales sin un paso de desenpaquetado a BF16 y sin los requisitos de memoria publicados.
- El modo eager tiene un throughput de un orden de magnitud inferior (6,74-8,71 tok/s) y un coste energetico mucho mayor (hasta 18,341 J/tok en TP4), por lo que en produccion es obligado el modo traced con kernels optimizados.
- La decodificacion trazada requiere versiones recientes y concretas de `tensix-runner` (v0.2.0 o posterior); las cifras provienen de revisiones fechadas (2026-12-13, 2026-12-19, 2026-12-21), lo que implica sensibilidad a cambios en el runner.
- Licencia MIT con atribucion al modelo upstream; el `NOTICE` recoge la revision de origen y los cambios, y debe conservarse.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Riesgo de alucinacion tipico de los modelos generativos; no se han publicado evaluaciones de robustez ni de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/glm-4.7-flash-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: BENCHMARKS.md (incluido en el repositorio del modelo)
- Archivo de licencia: LICENSE (incluido en el repositorio del modelo)
- Aviso de cambios: NOTICE (incluido en el repositorio del modelo)
