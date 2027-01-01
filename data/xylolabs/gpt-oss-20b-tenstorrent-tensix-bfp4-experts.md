# Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4-Experts

## Resumen
Repositorio comunitario que empaqueta una cuantización en bloque de punto flotante (block floating point, BFP) del modelo open-weight `gpt-oss-20b` de OpenAI, preparada específicamente para aceleradores Tenstorrent Tensix. Lo publica Xylolabs y su interés radica en que reduce el peso en disco de los pesos originales a 13,246 GB (carpeta `bfp4-packed/`) o 22,802 GB (`bfp8-packed/`), frente a un repo de 34,2 GB, manteniendo formatos nativos de la arquitectura `tt-metal`/`ttnn`.

El modelo subyacente `gpt-oss-20b` es un transformer de mezcla de expertos (MoE) con 21 mil millones de parámetros totales y 3,6 mil millones activos por token, orientado a razonamiento, tareas agénticas y ejecución local. Esta versión no cambia la arquitectura: solo sustituye el formato de los pesos (expertos enrutados en `bfloat4_b`, atención y cabeza LM en `bfloat8_b`) para que puedan ejecutarse en silicio Blackhole de Tenstorrent mediante `tensix-runner` y los kernels `tensix-kernels`.

Es relevante ahora por dos razones: la licencia Apache 2.0 del modelo base permite uso comercial sin copyleft, y esta cuantización demuestra inferencia a 720 tok/s en prefill y 123-138 tok/s en decodificación sobre una única unidad p300c de 180 W. No obstante, es un proyecto independiente, con 21 descargas y sin validación de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados), según el modelo base `gpt-oss-20b` |
| Parametros totales | 21B (según la model card del modelo base) |
| Parametros activos | 3,6B (según la model card del modelo base) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (expertos enrutados) y `bfloat8_b` (atención y cabeza LM); resto en BF16 |
| Idiomas soportados | no disponible (el KL y la validación mencionan inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, empaquetados para Tensix (`bfp4-packed/`, `bfp8-packed/`) |
| Tamaño del repositorio | 34,2 GB |
| Descargas / likes | 21 / 0 |

## Arquitectura y entrenamiento
Arquitectura heredada íntegramente de `openai/gpt-oss-20b`: mezcla de expertos con 21B parámetros totales y 3,6B activos. El empaquetado de Xylolabs aplica cuantización en bloque de punto flotante a los expertos enrutados (formato `bfloat4_b`) y deja atención, LM head y resto de capas en `bfloat8_b` o BF16 según la carpeta. No se ha realizado entrenamiento ni ajuste fino adicional en este repositorio: es una transformación de pesos con `tensix-bfp-gptq`, y la cadena de conversión se documenta en `tensix-bfp-gptq` y se ejecuta con `tensix-runner` (requiere v0.4.0 o posterior) y los kernels `tensix-kernels` (etiqueta v0.4.0).

La fidelidad de la cuantización se cuantifica con divergencia KL sobre 8.188 posiciones de texto plano en inglés y coreano: 0,0636 para el paquete BFP4 y 0,0488 para el paquete BFP8 (los detalles están en `BENCHMARKS.md` del repo). Como el modelo base se entrenó con el formato de respuesta harmony de OpenAI, cualquier uso correcto debe respetar dicho formato de plantilla; la model card no aporta información sobre composición del dataset ni sobre etapas de RLHF/DPO. Tampoco se indica si se aprovecha la decodificación especulativa/MTP del modelo base: las cifras se reportan explícitamente con MTP desactivado.

## Capacidades
- Generación de texto y razonamiento con esfuerzo configurable (bajo, medio, alto) heredado de `gpt-oss-20b`.
- Cadena de pensamiento completa accesible para depuración; la model card advierte que no está pensada para mostrarse al usuario final.
- Capacidades agénticas: llamada a funciones (function calling), navegación web y ejecución de código Python, según el modelo base.
- Ajuste fino admitido sobre el modelo base; la cuantización se limita a la inferencia en Tensorrent.
- Ejecución nativa en Tenstorrent Tensix mediante `ttnn`/`tt-metal`, con kernels compilados en la primera ejecución.
- Soporte de paralelismo de tensor (TP2, TP4) para repartir el modelo entre varios chips.
- Capacidades multilingües: no documentadas para este paquete; solo se confirman inglés y coreano en la validación de KL.

## Casos de uso
- Prototipado de agentes en hardware Tenstorrent: desplegar `gpt-oss-20b` en una unidad Blackhole p300c encajando en 13,246 GB de pesos empaquetados, sin depender de GPU NVIDIA.
- Investigación sobre cuantización en bloque: usar el paquete BFP4 únicamente para expertos enrutados y medir el impacto en KL (0,0636 frente a 0,0488 del BFP8) en tareas propias.
- Evaluación de eficiencia energética: las cifras de 0,569 J/token en BFP4 con 1 chip y 78,7 W permiten estudios de consumo en inferencia de expertos dispersos.
- Inferencia de baja latencia para asistente de código: con 123,60 tok/s en decodificación y tool calling nativo, puede alimentar complementos que ejecutan Python o interactúan con APIs.
- Razonamiento local con privacidad: el modelo corre en hardware local (1 a 4 chips) sin envío de datos a la nube, apto para análisis de documentos internos.
- Pruebas de escalado multi-chip: comparar TP2 (1.146,40 tok/s de prefill) frente a TP4 (670,45 tok/s) para ajustar despliegue según latencia y consumo.

## Benchmarks y rendimiento
Datos de la model card del repositorio. Entorno: Blackhole `p300c` (180 W TDP por chip, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`, `--kernels`, `tensix-runner` de 2026-12-15). Paridad greedy 32/32; PCC completos en `BENCHMARKS.md`.

| Carpeta | Chips | pp512 tok/s | tg128 d0 tok/s | d4096 tok/s | Steady tok/s | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 721,02 | 123,60 | 119,00 | 138,46 | 78,7 | 0,569 |
| `bfp8-packed/` | 1 | 686,97 | 91,05 | 90,63 | 86,61 | 70,5 | 0,814 |
| `bfp4-packed/` | 2 (TP2) | 1.146,40 | 183,63 | 162,62 | 186,39 | 117,7 | 0,631 |
| `bfp8-packed/` | 2 (TP2) | 1.050,40 | 147,56 | 137,43 | 155,79 | 132,4 | 0,850 |
| `bfp4-packed/` | 4 (TP4) | 670,45 | 171,65 | 162,62 | 176,43 | 187,9 | 1,065 |
| `bfp8-packed/` | 4 (TP4) | 996,60 | 180,24 | 164,77 | 177,84 | 197,8 | 1,112 |

Métricas de calidad de la cuantización (divergencia KL sobre 8.188 posiciones en inglés y coreano):

| Carpeta | Formato | Tamaño empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Expertos `bfloat4_b`, atención y LM head `bfloat8_b`, resto BF16 | 13,246 | 0,0636 |
| `bfp8-packed/` | Atención, expertos y LM head `bfloat8_b`, resto BF16 | 22,802 | 0,0488 |

No se han publicado resultados de benchmarks de tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- Hardware objetivo: Tenstorrent Blackhole `p300c` (TT-QuietBox 2, 180 W TDP por chip) con `ttnn 0.83.0`. El soporte en Wormhole no está documentado en la model card.
- Memoria: BFP4 requiere 13,246 GB de pesos empaquetados por dispositivo; BFP8, 22,802 GB. El repo completo ocupa 34,2 GB en disco.
- Escalado: TP2 y TP4 soportados; TP4 no mejora la decodificación frente a TP2 en BFP4 (171,65 frente a 183,63 tok/s) y aumenta el consumo a 187,9 W.
- No aplica a GPU de consumo: las configuraciones de VRAM para RTX 4090, A100 o H100 no están documentadas en esta información.
- Despliegue: `tensix-runner` v0.4.0 o posterior, `tensix-kernels` v0.4.0 y `tensix-bfp-gptq` para desempaquetar a BF16 (`tensix_bfp.packed unpack`). En `oTensix` el nombre corto es `gpt-oss:20b`.
- Latencia y rendimiento: la primera ejecución compila kernels y tarda más; después, 721,02 tok/s de prefill y 123,60 tok/s de decodificación en un chip con BFP4.
- Modo de ejecución: batch 1, decodificación trazada y MTP desactivado en todas las cifras publicadas.

## Comparativa con modelos similares

| Modelo | Arquitectura y parámetros | Contexto | Licencia | Formatos / hardware | Validación |
|---|---|---|---|---|---|
| Xylolabs `gpt-oss-20b` Tenstorrent Tensix (BFP4) | MoE 21B (3,6B activos) | no disponible | Apache 2.0 | safetensors Tensix, Blackhole | KL 0,0636; 123,60 tok/s tg128 (1 chip) |
| `openai/gpt-oss-20b` | MoE 21B (3,6B activos) | no disponible en esta información | Apache 2.0 | safetensors BF16, GPU convencional | modelo de referencia upstream |
| `openai/gpt-oss-120b` | MoE 117B (5,1B activos) | no disponible en esta información | Apache 2.0 | safetensors BF16, una GPU de 80 GB (H100/MI300X) | familia gpt-oss de OpenAI |
| Paquete BFP8 del mismo repo | MoE 21B (3,6B activos) | no disponible | Apache 2.0 | safetensors Tensix, 22,802 GB | KL 0,0488; 91,05 tok/s tg128 (1 chip) |

La comparación con modelos de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Cifras de rendimiento medidas sobre batch 1, decodificación trazada, relojes de fábrica y MTP desactivado; no extrapolables a cargas concurrentes ni a otros recuentos de batch.
- La precisión `bfloat4_b` introduce un error de KL de 0,0636 frente a 0,0488 del BFP8; para tareas muy sensibles a la precisión, el paquete BFP8 es preferible a costa de 9,556 GB adicionales.
- Solo hay validación en inglés y coreano (8.188 posiciones); el comportamiento en castellano no está evaluado.
- La model card no documenta longitud de contexto, sesgos, tasas de alucinación ni casos de fallo.
- El proyecto es independiente y declara no tener afiliación ni respaldo de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Firmas de software acopladas: `tensix-runner` v0.4.0+, `tensix-kernels` v0.4.0 y `ttnn` 0.83.0; la primera ejecución exige compilación de kernels.
- Licencia Apache 2.0 con el `USAGE_POLICY` del modelo base heredado; conviene revisar `LICENSE`, `NOTICE` y la política de uso antes de producción.
- El formato de respuesta harmony es obligatorio según el modelo base: usarlo con otra plantilla produce resultados incorrectos.
- La cadena de pensamiento del modelo no está destinada a mostrarse al usuario final.
- Adopción mínima: 21 descargas y 0 likes, sin validación externa publicada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix
- Repositorio alternativo (`instruct`): https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-instruct
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo base (versión de referencia): https://huggingface.co/openai/gpt-oss-20b/blob/6cee5e81ee83917806bbde320786a8fb61efebee/README.md
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/gpt-oss-20b-tenstorrent-tensix/
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- `oTensix`: https://github.com/XylolabsInc/oTensix
- Paper: https://arxiv.org/abs/2508.10925
- Formato harmony: https://github.com/openai/harmony
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Sitio del modelo: https://gpt-oss.com
- Guías: https://cookbook.openai.com/topic/gpt-oss
- Repositorio `gpt-oss`: https://github.com/openai/gpt-oss
- Página de modelos abiertos: https://openai.com/open-models
