# Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts

## Resumen

`Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts` es una cuantización empaquetada del modelo `openai/gpt-oss-20b` desarrollada por Xylolabs para el acelerador Tensix de Tenstorrent (en concreto, Blackhole). El modelo base es un transformer MoE de OpenAI con 21B parámetros totales y 3,6B activos, publicado originalmente con licencia Apache 2.0 y orientado a razonamiento, tareas agénticas y uso general.

La aportación de esta variante no está en el entrenamiento, sino en el formato de pesos: los expertos enrutados se almacenan en `bfloat4_b` (block floating point de 4 bits) y la atención y la cabeza LM en `bfloat8_b`, mientras el resto permanece en BF16. El paquete `bfp4-packed/` ocupa 13,246 GB y el `bfp8-packed/` 22,802 GB, frente a los 34,2 GB del repositorio completo.

Es relevante porque demuestra que un MoE de 21B puede ejecutarse en hardware Tenstorrent con una degradación de calidad medida (KL media de 0,0636 para BFP4 y 0,0488 para BFP8 sobre 8.188 posiciones de texto en inglés y coreano) y con throughput de decodificación de entre 119 y 186 tokens/s según el número de chips. Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `openai/gpt-oss-20b`) |
| Parametros totales | 21B (según model card del modelo base) |
| Parametros activos | 3,6B (según model card del modelo base) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (expertos enrutados) y `bfloat8_b` (atención y LM head); resto en BF16; empaquetado BFP |
| Idiomas soportados | no disponibles en los metadatos; la evaluación KL cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados (`bfp4-packed/`, `bfp8-packed/`); desempaquetado a BF16 con `tensix_bfp.packed unpack` |
| Tamano del repositorio | 34,2 GB (completo); 13,246 GB `bfp4-packed`; 22,802 GB `bfp8-packed` |
| Modelo base | `openai/gpt-oss-20b` (relación: quantized) |
| Runtime | `tensix-runner` v0.4.0 o superior, `ttnn 0.83.0`, `tt-metal`, `tt-forge` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de 21B parámetros totales y 3,6B activos, entrenado por OpenAI y publicado en agosto de 2025 (arXiv:2508.10925). OpenAI indica que ambos modelos de la serie se entrenaron con el formato de respuesta "harmony", y que deben usarse exclusivamente con ese formato porque, de lo contrario, no funcionan correctamente. Incluye un modo de razonamiento configurable (bajo, medio, alto) y expone la cadena de pensamiento completa mediante etiquetas think.

Esta variante de Xylolabs no modifica el entrenamiento: aplica cuantización post-entrenamiento en formato block floating point (BFP) adaptada al bloque Tensix. La cuantización se aplica de forma selectiva: en `bfp4-packed` solo los expertos enrutados bajan a 4 bits, mientras atención y LM head quedan en 8 bits y el resto en BF16; en `bfp8-packed` atención, expertos y LM head van todos a 8 bits. El pipeline de cuantización está en el repositorio `tensix-bfp-gptq` y el de ejecución en `tensix-runner`. La decodificación se ejecuta con traza activada (`--trace`) y MTP desactivado en las mediciones publicadas.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (bajo, medio, alto).
- Cadena de pensamiento completa accesible mediante etiquetas think, pensada para depuración y no para mostrarse al usuario final.
- Capacidades agénticas nativas: function calling, navegación web y ejecución de código Python según la documentación del modelo base.
- Formato de respuesta "harmony" obligatorio para el funcionamiento correcto.
- Ajuste fino permitido por la licencia Apache 2.0 y por el diseño del modelo base.
- Capacidades multilingües: no detalladas en la información disponible; la evaluación de calidad cubre inglés y coreano.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en aceleradores Tenstorrent: el paquete `bfp4-packed` (13,246 GB) se ejecuta en un solo chip Blackhole p300c con 123,60 tokens/s en `tg128`, lo que permite desplegar un MoE de 21B en un dispositivo de borde con 180 W de TDP por chip.
- Servicio de decodificación de baja latencia en un TT-QuietBox 2: con dos chips en TP2 se alcanzan 183,63 tokens/s en `tg128` y 186,39 tokens/s en régimen estable, adecuado para asistentes interactivos con presupuesto de latencia ajustado.
- Atención al cliente automatizada: el modelo base soporta conversaciones multi-turno y tool calling; la ventana de contexto concreta no está publicada en esta ficha, por lo que debe consultarse en la model card de `openai/gpt-oss-20b`.
- Agentes de código en pipelines: las capacidades nativas de ejecución de código Python y function calling permiten integrar el modelo en flujos de CI/CD o en asistentes de programación que invocan herramientas.
- Evaluación comparativa de cuantización: los dos paquetes permiten medir el compromiso calidad/memoria (KL 0,0636 frente a 0,0488) y rendimiento (138,46 frente a 86,61 tokens/s en régimen estable con un chip) antes de fijar una configuración de producción.
- Investigación en formatos block floating point: el repositorio `tensix-bfp-gptq` y las métricas publicadas sirven para estudiar la degradación de un MoE bajo cuantización selectiva por tipo de capa.
- Despliegue con escalado por tensor parallelism: las configuraciones TP2 y TP4 publicadas permiten planificar el reparto de un modelo de 21B entre 1, 2 o 4 chips según el objetivo de throughput o de eficiencia energética (0,569 J/token con un chip en BFP4).

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP por chip, relojes de fábrica, batch 1, decodificación con traza, MTP desactivado, `ttnn 0.83.0`):

| Paquete | Chips | pp512 | tg128 d0 | d4096 | Estable | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 721,02 | 123,60 | 119,00 | 138,46 | 78,7 | 0,569 |
| `bfp8-packed/` | 1 | 686,97 | 91,05 | 90,63 | 86,61 | 70,5 | 0,814 |
| `bfp4-packed/` | 2 (TP2) | 1.146,40 | 183,63 | 162,62 | 186,39 | 117,7 | 0,631 |
| `bfp8-packed/` | 2 (TP2) | 1.050,40 | 147,56 | 137,43 | 155,79 | 132,4 | 0,850 |
| `bfp4-packed/` | 4 (TP4) | 670,45 | 171,65 | 162,62 | 176,43 | 187,9 | 1,065 |
| `bfp8-packed/` | 4 (TP4) | 996,60 | 180,24 | 164,77 | 177,84 | 197,8 | 1,112 |

Calidad de la cuantización (KL media sobre 8.188 posiciones de texto plano en inglés y coreano):

| Paquete | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| Xylolabs BFP4 | Expertos enrutados `bfloat4_b`; atención y LM head `bfloat8_b`; resto BF16 | 13,246 | 0,0636 |
| Xylolabs BFP8 | Atención, expertos enrutados y LM head `bfloat8_b`; resto BF16 | 22,802 | 0,0488 |

Se reporta además paridad greedy 32/32 y PCC completos en `BENCHMARKS.md`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para esta variante cuantizada.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole p300c, en configuraciones de 1, 2 (TP2) y 4 (TP4) chips; el caso de referencia es un TT-QuietBox 2.
- Memoria: el paquete BFP4 ocupa 13,246 GB y el BFP8 22,802 GB; el repositorio completo, 34,2 GB. No se dispone de cifras de VRAM para GPU NVIDIA o AMD en la información proporcionada.
- GPU consumer: no disponible; este formato está pensado para el bloque Tensix y no se documenta ejecución en RTX 4090 u otras GPU de consumo.
- Despliegue: `tensix-runner` v0.4.0 o superior con `--kernels` y `tensix-kernels` v0.4.0; en `oTensix` el nombre corto es `gpt-oss:20b`. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Desempaquetado: `tensix_bfp.packed unpack` (repositorio `tensix-bfp-gptq`) para convertir a BF16.
- Latencia y throughput: 123,60 tokens/s en `tg128` con un chip en BFP4 y 183,63 tokens/s con dos chips en TP2; el primer arranque compila los kernels y tarda más.
- Eficiencia energética: 0,569 J/token con un chip en BFP4, frente a 0,814 J/token en BFP8; en TP4 la eficiencia empeora (1,065 y 1,112 J/token).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts` | 21B totales / 3,6B activos | no disponible | Apache 2.0 | Hugging Face, 22 descargas, 0 likes | Cuantización BFP4/BFP8 para Tensix; 13,246 GB empaquetado |
| `openai/gpt-oss-20b` | 21B totales / 3,6B activos | no disponible | Apache 2.0 | Hugging Face (modelo base) | Pesos originales en BF16; referencia de calidad |
| `openai/gpt-oss-120b` | 117B totales / 5,1B activos | no disponible | Apache 2.0 | Hugging Face | Pensado para producción en una GPU de 80 GB (H100, MI300X) |
| Otras cuantizaciones de `gpt-oss-20b` (GGUF, AWQ, etc.) | 21B totales / 3,6B activos | no disponible | Apache 2.0 | no disponible en la información proporcionada | No se documentan en esta búsqueda |

## Limitaciones y advertencias

- El modelo solo funciona correctamente con el formato de respuesta "harmony"; usarlo con otro formato produce resultados incorrectos.
- La cadena de pensamiento completa no debe mostrarse al usuario final.
- La cuantización introduce una degradación medible: KL media de 0,0636 en BFP4 y 0,0488 en BFP8 sobre 8.188 posiciones; no se han publicado evaluaciones en benchmarks estándar para esta variante.
- La evaluación de calidad cubre únicamente inglés y coreano; no hay datos de otros idiomas.
- La licencia Apache 2.0 se hereda del modelo base, con los ficheros `LICENSE`, `USAGE_POLICY` y los cambios en `NOTICE`; deben revisarse antes de uso comercial.
- El soporte está limitado a hardware Tenstorrent Tensix (Blackhole); no se documenta ejecución en GPU NVIDIA, AMD ni CPU.
- El primer arranque compila kernels y presenta latencia adicional.
- El repositorio tiene 22 descargas y 0 likes, por lo que la validación comunitaria es escasa.
- El recuento de parámetros en los metadatos de Hugging Face no está verificado; las cifras de 21B/3,6B proceden de la model card del modelo base.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo base (120b): https://huggingface.co/openai/gpt-oss-120b
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/gpt-oss-20b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Paper: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Guías: https://cookbook.openai.com/topic/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Sitio del modelo: https://gpt-oss.com
