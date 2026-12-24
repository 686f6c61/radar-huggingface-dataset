# Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8

## Resumen

Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8 es una cuantizacion en formato block floating point (BFP) creada por Xylolabs del modelo base Qwen/Qwen3.5-4B-Base de Alibaba, orientada especificamente al acelerador Tensix de Tenstorrent. El repositorio distribuye los pesos en dos carpetas segun la precision: `bfp4-packed/` (5,476 GB empaquetados) y `bfp8-packed/` (7,258 GB empaquetados), empleando los formatos nativos `bfloat4_b` y `bfloat8_b` de las tiles Tensix en lugar de cuantizacion estandar de tipo entero o GPTQ para GPU.

El modelo hereda de Qwen3.5-4B-Base una arquitectura hibrida que combina Gated Delta Networks con un backbone de atencion y MLP, entrenada por Alibaba con fusion temprana de tokens multimodales y soporte declarado de 201 idiomas. La cuantizacion de Xylolabs permite ejecutar estas capacidades sobre hardware Tenstorrent Blackhole (TT-QuietBox 2), con un throughput de generacion de hasta 177,85 tokens/s estables en configuracion de 4 chips con `bfp4-packed/`.

Su relevancia actual estriba en que demuestra una via practica de despliegue de modelos Qwen3.5 en silicio no NVIDIA, con perdidas medidas muy contenidas frente a BF16 (KL media de 0,00072 para `bfp8-packed/` y 0,03398 para `bfp4-packed/`). La licencia Apache 2.0 del modelo base permite uso comercial, y el proyecto incluye herramientas propias (`tensix-runner` y `tensix-bfp-gptq`) para carga y desempaquetado de tiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated Delta Networks (DeltaNet) + atencion + MLP; base multimodal con fusion temprana |
| Parametros totales | No disponible (el repo indica un recuento sin verificar; no se debe inferir tamano de pesos) |
| Parametros activos | No disponible (la model card de Qwen3.5 menciona MoE disperso en la familia, pero no se confirma para esta variante 4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` y `bfloat8_b` (tiles Tensix); tensores restantes en BF16/FP32 |
| Idiomas soportados | No disponibles en el repo; la model card de Qwen3.5 declara soporte de 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4-packed/` y `bfp8-packed/`); compatible con `tensix-runner` y desempaquetable a BF16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-4B-Base, descrita por Alibaba como una combinacion de Gated Delta Networks con un esquema hibrido de capas de atencion y MLP, orientada a reducir latencia y coste de inferencia frente a transformers densos. La model card upstream menciona tambien MoE disperso en la familia Qwen3.5, sin que este repositorio concrete si esta variante de 4B lo emplea. El modelo base fue entrenado con fusion temprana de tokens multimodales (texto e imagen) y con un pipeline de RL a gran escala (entornos de millones de agentes), ademas de cubrir 201 idiomas.

El trabajo especifico de Xylolabs consiste en cuantizar los tensores de atencion, MLP y DeltaNet a tiles `bfloat4_b` o `bfloat8_b` nativas de Tensix, dejando los tensores de DeltaNet `a`/`b` en `bfloat8_b` dentro del paquete `bfp4-packed/` y el resto en BF16/FP32. La fidelidad frente a BF16 se midio con KL media sobre 8.188 posiciones de texto plano en ingles y coreano, obteniendo 0,03398 en `bfp4-packed/` y 0,00072 en `bfp8-packed/`. En decodificacion greedy sobre Blackhole p300c, la coincidencia con Transformers fue de 32/32 tokens en TP2/TP4 para `bfp4-packed/` y de 31+1/32 en un solo chip para `bfp8-packed/`, con un PCC minimo por capa de al menos 0,999962.

## Capacidades

- Generacion de texto autoregresiva en modo base (sin plantilla de chat aplicada por defecto); el modelo base incluye tokens de control (`<|im_start|>`, `<|im_end|>`) pensados para ajuste fino tipo PEFT/LoRA.
- Capacidad multimodal imagen-texto, segun `pipeline_tag: image-text-to-text` y el entrenamiento con fusion temprana de tokens multimodales descrito para Qwen3.5.
- Razonamiento, generacion de codigo y comprension visual, capacidades declaradas por la familia Qwen3.5 en su model card.
- Soporte multilingue amplio (201 idiomas y dialectos segun la model card upstream), aunque el propio repositorio no detalla la lista por variante.
- Alineacion mediante RL sobre entornos multiagente a escala, segun la documentacion upstream de Qwen3.5.
- Modo de pensamiento (etiquetas think) y tool calling no se documentan en este repositorio; corresponden a variantes instruct/chat de la familia y no se confirman aqui.
- Despliegue en hardware Tenstorrent Blackhole (single-chip, TP2 y TP4 con `FABRIC_1D_RING`) mediante `tensix-runner` v0.2.0 o superior, y desempaquetado a BF16 con `python -m tensix_bfp.packed unpack`.

## Casos de uso

- Investigacion de cuantizacion BFP en silicio no NVIDIA: comparar `bfloat4_b` y `bfloat8_b` frente a BF16 en un modelo real usando la metrica KL y la coincidencia greedy que publica el repositorio, sobre hardware Blackhole.
- Punto de partida para ajuste fino LoRA/PEFT: la model card base indica que los tokens de control fueron entrenados para permitir LoRA sin reentrenar embeddings, aprovechando el vocabulario amplio de Qwen3.5. Los pesos empaquetados pueden desempaquetarse a BF16 antes del ajuste.
- Despliegue en entornos Tenstorrent TT-QuietBox 2 con 1, 2 o 4 chips: elegir `bfp4-packed/` cuando prime el throughput (hasta 177,85 tokens/s estables con 4 chips) o `bfp8-packed/` cuando prime la fidelidad numerica (KL 0,00072).
- Experimentos de aprendizaje en contexto y evaluacion de capacidades base: el repositorio se distribuye como modelo preentrenado (no instruct), adecuado para estudiar el comportamiento en pocas tomas antes de aplicar plantillas de chat.
- Prototipado multimodal en la nube Tensix: usando `pipeline_tag: image-text-to-text` y el soporte de imagen-texto heredado de Qwen3.5 para tareas simples de descripcion o VQA en investigacion, con la cautela de que este repo no documenta el preprocesador de vision.
- Benchmarking de eficiencia energetica: el repo publica consumo en vatios y J/tok (0,764 J/tok en `bfp4-packed/` 1 chip hasta 1,488 J/tok en `bfp8-packed/` 4 chips), util para comparar eficiencia frente a GPUs.
- Reproduccion de inferencia en `tensix-runner`: ejecutar `tensix-runner run <carpeta> "<prompt>"` como linea base para portar el modelo a nuevas configuraciones de chips (Wormhole, Blackhole, agregaciones TP mayores).

## Benchmarks y rendimiento

El modelo card publica throughput en Blackhole p300c (180 W TDP, reloj de stock, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`) para 1, 2 y 4 chips:

| Carpeta | Chips | pp512 | tg128 | d4096 | Estable | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.666,29 | 70,47 | 87,13 | 95,10 | 72,5 | 0,764 |
| `bfp4-packed/` | 2 | 3.908,79 | 116,80 | 115,53 | 127,38 | 117,2 | 0,920 |
| `bfp4-packed/` | 4 | 5.439,18 | 159,89 | 155,81 | 177,85 | 212,4 | 1,194 |
| `bfp8-packed/` | 1 | 3.022,34 | 69,03 | 67,80 | 69,34 | 73,2 | 1,056 |
| `bfp8-packed/` | 2 | 4.787,49 | 100,29 | 98,40 | 109,26 | 128,1 | 1,173 |
| `bfp8-packed/` | 4 | 4.614,22 | 139,96 | 135,85 | 153,21 | 227,9 | 1,488 |

Fidelidad numerica y otra informacion:

- KL media frente a BF16 sobre 8.188 posiciones (ingles y coreano): 0,03398 para `bfp4-packed/` y 0,00072 para `bfp8-packed/`.
- Coincidencia greedy con Transformers: 32/32 tokens en TP2/TP4 y 1-chip `bfp4-packed/`; 31+1/32 en 1-chip `bfp8-packed/`.
- PCC minimo por capa: al menos 0,999962.
- Tamanos empaquetados: 5,476 GB (`bfp4-packed/`) y 7,258 GB (`bfp8-packed/`).

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: no aplica directamente; el modelo esta orientado a Tensix, no a GPU. A efectos de empaquetado, el repo ocupa 5,476 GB (`bfp4-packed/`) y 7,258 GB (`bfp8-packed/`), y el tamano total del repo es de 9,3 GB.
- GPU recomendadas: no disponibles para este formato; incluido el hardware NVIDIA se declara compatible con Transformers, vLLM y SGLang solo respecto a los pesos BF16 originales de Qwen3.5-4B-Base, no a las tiles BFP.
- Cabe en GPU consumer: no hay datos; la cuantizacion BFP `bfloat4_b`/`bfloat8_b` es especifica de Tensix y no se carga en GPUs estandar sin desempaquetar a BF16.
- Despliegue: `tensix-runner` v0.2.0 o superior, `tensix_bfp.packed unpack` para convertir a BF16, y descarga via `hf download Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8 --include "bfp4-packed/*"`.
- Hardware objetivo medido: TT-QuietBox 2 con chips Blackhole p300c en configuraciones de 1, 2 y 4 chips; agregacion TP2/TP4 con `FABRIC_1D_RING`; `bfp4-packed/` usa 72,5-212,4 W segun numero de chips y `bfp8-packed/` 73,2-227,9 W.
- Latencia y throughput: medidos en la tabla anterior; entre 70,47 y 177,85 tokens/s de generacion estable segun configuracion, y 1.666,29-5.439,18 tokens/s de prefill (pp512) en 1-4 chips.

## Comparativa con modelos similares

| Modelo | Tamano / formato | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Base-Tensix-BFP8 (`bfp4-packed/`) | 5,476 GB empaquetado, `bfloat4_b` | No disponible | 95,10 tok/s estable (1 chip), KL 0,03398 | Apache 2.0 | Hugging Face, tensix-runner |
| Qwen3.5-4B-Base-Tensix-BFP8 (`bfp8-packed/`) | 7,258 GB empaquetado, `bfloat8_b` | No disponible | 69,34 tok/s estable (1 chip), KL 0,00072 | Apache 2.0 | Hugging Face, tensix-runner |
| Qwen/Qwen3.5-4B-Base (BF16 original) | Precisión completa; tamano no indicado | No disponible | No disponible en este repo | Apache 2.0 | Hugging Face, Transformers, vLLM, SGLang |
| Otras cuantizaciones de Qwen3.5 (GPTQ, AWQ, GGUF) | No disponible | No disponible | No disponible | Apache 2.0 (heredada) | No disponibles en esta informacion |

## Limitaciones y advertencias

- El recuento de parametros que aparece en el repositorio esta sin verificar; no debe usarse para estimar VRAM ni tamano real del modelo base.
- Es un modelo preentrenado (base), no instruct: no esta pensado para interaccion directa y no aplica plantilla de chat por defecto.
- El formato `bfloat4_b`/`bfloat8_b` es propietario de Tensix; no es cargable en GPU sin desempaquetar a BF16, lo que anula la compresion y requiere procesar todo el repositorio.
- KL media de 0,03398 en `bfp4-packed/` implica degradacion numerica no trivial frente a BF16; para tareas sensibles conviene `bfp8-packed/` (0,00072) o BF16 nativo.
- `bfp8-packed/` presenta 31+1/32 de coincidencia greedy frente a 32/32 de `bfp4-packed/` en 1-chip, y en 4 chips su pp512 cae respecto a 2 chips (4.614 frente a 4.787), lo que sugiere sobrecoste de comunicacion.
- No se publican context length, vocab size ni idiomas verificados para este repo; cualquier afirmacion sobre 201 idiomas procede de la model card upstream y no ha sido validada sobre estas cuantizaciones.
- Riesgo de sesgos y alucinaciones inherente a un modelo preentrenado de 4B, agravado por la cuantizacion; no hay evaluaciones de seguridad publicadas.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el proyecto es independiente de Tenstorrent: no hay aval ni soporte oficial, y las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Las mediciones de rendimiento y fidelidad corresponden a una version concreta de `ttnn` (0.83.0), `tensix-runner` (fuentes de diciembre de 2026) y relojes de stock; pueden variar en otras combinaciones.
- La model card contiene una discrepancia en el ID de descarga (`Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix` frente al ID real del repo), lo que puede causar errores al copiar el comando.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-tenstorrent-tensix/
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks completos en el repo: `./BENCHMARKS.md`
- Qwen Chat: https://chat.qwen.ai
