# Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix

## Resumen

Qwen3.5-9B-Base-Tenstorrent-Tensix es una version cuantizada y empaquetada del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs y optimizada para ejecutarse en aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante la pila `tt-metal`, `ttnn` y el entorno `tensix-runner`. Se distribuye en dos variantes de precision: `bfp4-packed/` (block floating point de 4 bits, 9,377 GB empaquetados) y `bfp8-packed/` (block floating point de 8 bits, 12,833 GB empaquetados), con pesos residuales en BF16/FP32.

El problema que resuelve es la ejecucion eficiente del modelo Qwen3.5-9B multimodal (pipeline `image-text-to-text`) sobre hardware no-GPU de Tenstorrent, permitiendo inferencia de texto e imagen con decodificacion trazada y soporte multi-chip (TP2/TP4 con `FABRIC_1D_RING`). La relevancia actual radica en que ofrece una alternativa cuantizada de bajo coste energetico (medidas de 70,6-250,8 W segun numero de chips) con degradacion controlada (KL media de 0,02453 en BFP4 y 0,00064 en BFP8) frente al modelo original.

El modelo hereda del base Qwen3.5-9B su arquitectura hibrida (Gated Delta Networks combinados con Mixture-of-Experts disperso), soporte de 201 idiomas y entrenamiento multimodal de fusion temprana. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated Delta Networks (DeltaNet) + Mixture-of-Experts disperso; transformer multimodal con fusion temprana |
| Parametros totales | 9B (segun denominacion del modelo base Qwen3.5-9B-Base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` y `bfloat8_b` (variantes `bfp4-packed` y `bfp8-packed`); pesos residuales en BF16/FP32 |
| Idiomas soportados | 201 idiomas y dialectos (segun el modelo base Qwen3.5); el campo `languages` del repo no esta disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados en `bfp4-packed/` y `bfp8-packed/`); desempaquetado a BF16 mediante `tensix_bfp.packed unpack` |

Detalles adicionales del empaquetado:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Attention, MLP y DeltaNet (excepto `a`/`b`) en `bfloat4_b`; DeltaNet `a`/`b` en `bfloat8_b`; resto BF16/FP32 | 9,377 | 0,02453 |
| `bfp8-packed/` | Attention, DeltaNet y MLP en `bfloat8_b`; resto BF16/FP32 | 12,833 | 0,00064 |

La metrica KL se calcula sobre 8.188 posiciones de texto plano en ingles y coreano. El tamano total del repositorio es de 16,7 GB.

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura hibrida que combina Gated Delta Networks (DeltaNet) con un Mixture-of-Experts disperso, disenada para obtener inferencia de alto rendimiento con baja latencia y coste reducido. Integra un fundamento vision-lenguaje unificado mediante fusion temprana sobre tokens multimodales, lo que le permite alcanzar paridad con Qwen3 y superar a los modelos Qwen3-VL en razonamiento, codigo, agentes y comprension visual. El entrenamiento del base incluye RL escalado en entornos multimillonarios de agentes con distribuciones de tareas progresivamente mas complejas. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

La version de Xylolabs aplica un proceso de cuantizacion GPTQ con representacion block floating point (BFP) sobre los pesos del modelo base, orientada a las unidades Tensix. La variante BFP4 cuantiza a 4 bits las matrices de atencion, MLP y DeltaNet (salvo los parametros `a`/`b`, que quedan en 8 bits), mientras que BFP8 cuantiza a 8 bits atencion, DeltaNet y MLP. El resto de tensores permanecen en BF16 o FP32. Como innovacion destacable, la decodificacion de texto se ejecuta trazada (`--trace`), con soporte de compilacion de kernels propia (`tensix-kernels` v0.4.0) y desactivacion de MTP (multi-token prediction) en las mediciones publicadas. Las capas 0, 16 y 31 alcanzan PCC >= 0,999993 y la decodificacion greedy coincide con Transformers en 32/32 tokens.

## Capacidades

- Generacion de texto y decodificacion autoregresiva sobre Tensix (batch 1 con decodificacion trazada en las mediciones publicadas).
- Comprension multimodal imagen-texto: el pipeline declarado es `image-text-to-text` y la ejecucion con `--image` esta soportada en `tensix-runner` v0.4.0 o superior.
- Razonamiento, programacion, agentes y comprension visual heredados del base Qwen3.5-9B (el base supera a Qwen3-VL en estos benchmark segun la model card upstream).
- Cobertura linguistica de 201 idiomas y dialectos (segun el base), con medicion KL sobre ingles y coreano.
- Ejecucion multi-chip con paralelismo de tensor (TP2 y TP4) mediante `FABRIC_1D_RING` en Blackhole `p300c`.
- Desempaquetado a BF16 para interoperabilidad con el ecosistema Transformers (`tensix_bfp.packed unpack`).
- No se menciona soporte de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Inferencia en aceleradores Tenstorrent Blackhole/Wormhole: el modelo esta empaquetado especificamente para `ttnn` y `tt-metal`, de modo que un equipo con TT-QuietBox 2 puede ejecutar Qwen3.5-9B con consumo medido de 70,6 W en un chip (BFP4) y hasta 250,8 W en cuatro chips, con throughput sostenido de 63,78 a 131,32 tokens/s.
- Experimentos de investigacion e in-context learning: al ser un modelo base (no instruct) del linaje Qwen, es adecuado para fine-tuning y LoRA-style PEFT usando su plantilla de chat y tokens de control, reduciendo la necesidad de ajustar embeddings.
- Tareas imagen-texto en entornos de bajo consumo: el soporte `--image` permite aplicaciones de descripcion y analisis visual en despliegues donde no hay GPU, con el ahorro energetico que implican los chips Tensix.
- Prototipado de agentes y razonamiento: el base Qwen3.5 fue entrenado con RL sobre entornos de agentes y supera a Qwen3-VL en razonamiento y agentes, lo que sirve para evaluar agentes multimodales antes de pasarlos a produccion.
- Evaluacion comparativa de cuantizacion: las dos variantes (BFP4 con KL 0,02453 y BFP8 con KL 0,00064) permiten medir el compromiso entre precision, peso (9,377 GB frente a 12,833 GB) y tokens por joule en un mismo hardware.
- Despliegue multilingue: con cobertura de 201 idiomas del base, se pueden realizar pruebas de generacion en idiomas y dialectos regionales sin necesitar GPUs, validando la calidad sobre puestos de trabajo Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para tareas como MMLU, HumanEval o GSM8K. Si se publican metricas de rendimiento de inferencia en Tenstorrent Blackhole `p300c` (180 W TDP, reloj de stock, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0,83,0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Sostenido | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.772,18 | 56,03 | 56,25 | 63,78 | 70,6 | 1,108 |
| `bfp4-packed/` | 2 | 4.510,68 | 87,98 | 86,00 | 94,57 | 134,4 | 1,421 |
| `bfp4-packed/` | 4 | 5.064,60 | 120,18 | 117,64 | 131,32 | 234,9 | 1,789 |
| `bfp8-packed/` | 1 | 1.602,25 | 40,95 | 42,34 | 45,62 | 74,0 | 1,622 |
| `bfp8-packed/` | 2 | 3.036,41 | 66,31 | 61,09 | 72,48 | 142,7 | 1,969 |
| `bfp8-packed/` | 4 | 4.458,74 | 95,14 | 99,72 | 107,84 | 250,8 | 2,326 |

Las metricas de calidad de cuantizacion son KL media de 0,02453 (BFP4) y 0,00064 (BFP8) sobre 8.188 posiciones de ingles y coreano. La decodificacion greedy coincide con Transformers en 32/32 tokens y las capas 0, 16 y 31 alcanzan PCC >= 0,999993.

## Requisitos de hardware

- El modelo NO esta pensado para GPU; requiere aceleradores Tenstorrent Tensix (Blackhole `p300c`, TT-QuietBox 2) con la pila `tt-metal` y `ttnn` 0.83.0 o superior.
- Espacio en disco: repositorio completo de 16,7 GB; la carpeta `bfp4-packed/` ocupa 9,377 GB y `bfp8-packed/` 12,833 GB.
- Configuracion minima: 1 chip Blackhole para BFP4 (70,6 W, 63,78 tok/s sostenido) o 1 chip para BFP8 (74,0 W, 45,62 tok/s sostenido).
- Configuraciones multi-chip: TP2 y TP4 con `FABRIC_1D_RING`, escalando a 131,32 tok/s sostenido en BFP4 a 4 chips.
- No cabe en GPU consumer (RTX 4090, etc.) sin desempaquetar y convertir a BF16, algo fuera del proposito de esta version empaquetada.
- Opciones de despliegue: `tensix-runner` v0.4.0 o superior (repositorio XylolabsInc/tensix-runner) y `tensix-kernels` v0.4.0 para los kernels; el base Qwen3.5-9B-Base sin cuantizar es compatible con Hugging Face Transformers, vLLM y SGLang, pero las versiones BFP empaquetadas requieren el stack Tenstorrent.
- Latencia y throughput: segun la tabla de benchmarks anterior. La primera ejecucion compila los kernels y tarda mas tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix (BFP4) | 9B | No disponible | 63,78 tok/s en 1 chip Blackhole; KL 0,0108 | Apache 2.0 | Hugging Face, repo de 16,7 GB |
| Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix (BFP8) | 9B | No disponible | 45,62 tok/s en 1 chip Blackhole; KL 0,00064 | Apache 2.0 | Hugging Face, repo de 16,7 GB |
| Qwen/Qwen3.5-9B-Base (original) | 9B | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, Transformers, vLLM, SGLang |
| Qwen3-VL (generacion anterior, referenciada) | No disponible | No disponible | Qwen3.5 supera a Qwen3-VL en razonamiento, codigo, agentes y vision | No disponible | No disponible |

## Limitaciones y advertencias

- El model card indica que el modelo base esta pensado para fine-tuning, experimentos de in-context learning e investigacion, no para interaccion directa; es un modelo base (no instruct), por lo que su comportamiento conversacional puede ser limitado sin ajuste.
- No se dispone de informacion sobre sesgos del modelo ni sobre su tasa de alucinacion; al ser un modelo base preentrenado, el riesgo de generar contenido incorrecto en aplicaciones directas es relevante.
- El modelo esta empaquetado para Tenstorrent Tensix; no es directamente ejecutable en GPU/CPU sin procesos de desempaquetado y conversion a BF16, y no esta verificado en esos entornos.
- La cuantizacion BFP4 introduce una degradacion medible (KL media 0,02453) frente a BFP8 (0,00064), por lo que aplicaciones sensibles a la precision deberian preferir BFP8 o el base sin cuantizar.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones se documentan en `NOTICE`; se recomienda revisar los terminos del modelo base upstream.
- El repositorio no es oficial de Tenstorrent: es un proyecto comunitario independiente no afiliado, endorsado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- No se dispone de datos sobre longitud de contexto efectiva, numero de parametros activos del MoE ni cobertura detallada de idiomas en este empaquetado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- README upstream del base: https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/68c46c4b3498877f3ef123c856ecfde50c39f404/README.md
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels (v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (proceso de cuantizacion BFP): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
