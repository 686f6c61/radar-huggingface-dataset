# Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix` es una exportación cuantizada del modelo multimodal `google/gemma-4-26B-A4B-it` preparada específicamente para las NPU Tensix de Tenstorrent. El paquete lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y contiene dos variantes en formato "tile-packed": `bfp4-packed` (pesos en `bfloat4_b` para atención, MLP y expertos enrutados) y `bfp8-packed` (pesos en `bfloat8_b`), manteniendo en `bf16` los routers, la cabeza de salida y el codificador de visión.

El interés del modelo radica en que permite ejecutar un modelo MoE multimodal de 26.000 millones de parámetros totales sobre hardware Tensix (Blackhole y Wormhole) mediante el runtime `tensix-runner` y la librería `tt-metal`/`ttnn`. La variante `bfp4-packed` ocupa 17,926 GB en disco y la `bfp8-packed` 30,168 GB, frente a los 44 GB del repositorio completo. El pipeline declarado es `image-text-to-text`, es decir, acepta entradas de imagen y texto y genera texto.

La relevancia actual es doble: por un lado, ofrece una alternativa de despliegue en NPU de bajo consumo (65,2 W medidos en un Blackhole p300c a 1 chip, con 98,52 tok/s sostenidos); por otro, demuestra que el formato block-floating-point (`bfloat4_b`/`bfloat8_b`) de Tensix permite cuantizar MoE grandes con una degradación de calidad medible y acotada (KL media de 0,14638 para 4 bits y 0,00804 para 8 bits sobre 8.048 posiciones de chat en inglés y coreano).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), exportado en tiles Tensix; arquitectura interna exacta del modelo base no disponible |
| Parametros totales | 26B (según el identificador del modelo base) |
| Parametros activos | 4B (según el identificador A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (bfp4-packed) y `bfloat8_b` (bfp8-packed) en formato block-floating-point tile-packed; routers, cabeza de salida, visión y resto en `bf16` |
| Idiomas soportados | no disponible en la model card; la evaluación de calidad cubre inglés y coreano |
| Licencia | Apache 2.0 (con cambios listados en `NOTICE`) |
| Formato de pesos | safetensors en tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) multimodal de Google con 26.000 millones de parámetros totales y 4.000 millones activos por token, capaz de procesar imagen y texto. La exportación de Xylolabs no modifica la topología: reempaqueta los pesos en el layout de tiles que espera la NPU Tensix y aplica cuantización block-floating-point con GPTQ (`tensix-bfp-gptq`) a las capas de atención, MLP y expertos enrutados, dejando en `bf16` los routers, la cabeza de salida, el codificador de visión y el resto de módulos sensibles.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La innovación técnica destacable de esta ficha es el propio formato de cuantización: Tensix usa bloques de coma flotante con exponente compartido (`bfloat4_b` y `bfloat8_b`) que se mapean de forma nativa al hardware, y la exportación incluye un comando de desempaquetado a `bf16` (`python -m tensix_bfp.packed unpack`) para depuración o reutilización fuera de la NPU. Las métricas de fidelidad publicadas (KL media y top-1 frente al modelo en `bf16`) permiten cuantificar el coste de cada nivel de cuantización.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline es `image-text-to-text`, por lo que acepta imágenes y texto como entrada.
- Conversación multi-turno con plantilla instruct (`-it` en el nombre del modelo base).
- Capacidades de código, matemáticas y razonamiento general heredadas del modelo base Gemma 4 (nivel concreto no disponible).
- Soporte multilingüe: la evaluación de calidad incluye inglés y coreano; la lista completa de idiomas no está publicada.
- Ejecución en NPU Tensix mediante `tensix-runner` (versión `e4361257` o superior), con soporte de modo trazado (`--kernels`) y ejecución con imagen (`--image`).
- Soporte de paralelismo de tensor (TP2) en configuraciones de 2 chips.
- No se documenta en la información disponible soporte de tool calling, function calling ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Inferencia multimodal en el borde con NPU de bajo consumo: desplegar un modelo de 26B en un TT-QuietBox 2 (Blackhole p300c, 180 W TDP) con 65,2 W medidos a 1 chip y 98,52 tok/s sostenidos, adecuado para entornos con restricciones térmicas o de alimentación.
- Servicio de chat con imagen en local: usar el modo `--image` de `tensix-runner` para responder preguntas sobre capturas, documentos escaneados o fotografías sin salir de la infraestructura propia.
- Evaluación de cuantización en producción: comparar `bfp4-packed` (KL 0,14638, top-1 87,24 %) frente a `bfp8-packed` (KL 0,00804, top-1 96,97 %) para decidir el equilibrio entre huella de memoria (17,9 GB frente a 30,2 GB) y fidelidad.
- Investigación en formatos block-floating-point: usar los pesos tile-packed y el desempaquetado a `bf16` para estudiar el impacto de `bfloat4_b`/`bfloat8_b` en capas MoE y en el router.
- Despliegue con paralelismo de tensor en 2 chips: escalar a TP2 para obtener 115,86 tok/s sostenidos (frente a 98,52 a 1 chip) en cargas de generación larga, con un coste energético de 0,948 J/tok frente a 0,662 J/tok.
- Benchmarking de hardware Tensix: reproducir las métricas de `pp512` (2.676 tok/s a 1 chip) y `tg128` (88,67 tok/s en d0, 79,07 tok/s en d4096) como referencia para validar nuevas versiones de `ttnn` o `tensix-runner`.
- Prototipado de asistentes técnicos en inglés y coreano: la evaluación de calidad cubre ambos idiomas, por lo que es una opción razonable para pruebas en esos mercados.

## Benchmarks y rendimiento

Calidad de la cuantización (KL media y top-1 sobre 8.048 posiciones de chat en inglés y coreano; WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formatos | Tamano (GB) | KL media | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-packed/` | Atención, MLP y expertos enrutados `bfloat4_b`; routers, cabeza, visión y resto `bf16` | 17,926 | 0,14638 | 87,24 |
| `bfp8-packed/` | Atención, MLP y expertos enrutados `bfloat8_b`; routers, cabeza, visión y resto `bf16` | 30,168 | 0,00804 | 96,97 |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, `--kernels` trazado, `ttnn 0.83.0`; PCC mínimo de capa 0,999984 a 1 chip y 0,999534 a 2 chips):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.676 | 88,67 | 79,07 | 98,52 | 65,2 | 0,662 |
| `bfp4-packed/` | 2 (TP2) | 2.611 | 92,74 | 87,29 | 115,86 | 109,8 | 0,948 |

No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 17,926 GB para `bfp4-packed` y 30,168 GB para `bfp8-packed` (tamaño en disco de los pesos; el repositorio completo ocupa 44,0 GB).
- Hardware objetivo: NPU Tenstorrent Tensix, con benchmarks medidos en Blackhole p300c (TT-QuietBox 2). La model card menciona también Wormhole como marca de Tenstorrent, pero no aporta mediciones para esa plataforma.
- Configuraciones: 1 chip o 2 chips con paralelismo de tensor (TP2).
- Consumo medido: 65,2 W a 1 chip y 109,8 W a 2 chips en el caso `bfp4-packed`.
- No cabe en GPU consumer: el formato de pesos es específico de Tensix y requiere `tensix-runner`; no se documenta ejecución en CUDA, ROCm ni Metal.
- Opciones de despliegue: `tensix-runner` (requiere `e4361257` o superior; `75a66da` o superior para ejecución con imagen) y `ttnn 0.83.0`; desempaquetado a `bf16` con `tensix_bfp.packed unpack` de `tensix-bfp-gptq`.
- Throughput y latencia: ver la tabla de benchmarks (pp512 de 2.676 tok/s a 1 chip; tg128 sostenido de 98,52 tok/s a 1 chip y 115,86 tok/s a 2 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix` (bfp4) | 26B totales, 4B activos | no disponible | KL 0,14638, top-1 87,24 %; 98,52 tok/s sostenidos en Blackhole p300c | Apache 2.0 | Hugging Face, ejecución solo en Tensix |
| `Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix` (bfp8) | 26B totales, 4B activos | no disponible | KL 0,00804, top-1 96,97 %; sin mediciones de throughput publicadas | Apache 2.0 | Hugging Face, ejecución solo en Tensix |
| `google/gemma-4-26B-A4B-it` (modelo base) | 26B totales, 4B activos | no disponible | Referencia de calidad en `bf16` | no disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoría (otros MoE multimodal de ~26B) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización a `bfloat4_b` degrada la calidad de forma apreciable: top-1 del 87,24 % frente al 96,97 % de `bfloat8_b`, con KL media 18 veces mayor. Para tareas sensibles conviene usar `bfp8-packed` o desempaquetar a `bf16`.
- El formato de pesos es propietario de la plataforma Tensix: no es directamente utilizable en GPU ni en CPU sin desempaquetar a `bf16`, y el desempaquetado multiplica el espacio en disco.
- Dependencia estricta de versiones: `tensix-runner` `e4361257`+ (y `75a66da`+ para imagen) y `ttnn 0.83.0`; versiones distintas pueden romper la compatibilidad.
- La evaluación de calidad se limita a 8.048 posiciones de chat en inglés y coreano; no hay datos publicados para otros idiomas ni para tareas de código o matemáticas.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito, lo que limita su uso en pipelines de agentes.
- No se dispone de longitud de contexto publicada, lo que impide planificar cargas con ventanas largas.
- Riesgo de alucinación y sesgos del modelo base no evaluados en la información disponible.
- Licencia Apache 2.0 con cambios listados en `NOTICE`; conviene revisar ese fichero antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización y desempaquetado `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: `BENCHMARKS.md` dentro del repositorio del modelo
- Ficheros de licencia y cambios: `LICENSE` y `NOTICE` dentro del repositorio del modelo
