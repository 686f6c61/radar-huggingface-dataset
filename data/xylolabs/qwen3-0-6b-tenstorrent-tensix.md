# Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix

## Resumen

Qwen3-0.6B-Tenstorrent-Tensix es una exportación cuantizada del modelo Qwen/Qwen3-0.6B de Alibaba, publicada por Xylolabs (proyecto comunitario independiente, no afiliado a Tenstorrent Inc.). Convierte los pesos del transformer de 0,6 mil millones de parámetros a un formato empaquetado en mosaicos (*tiles*) de precisión `bfloat4_b` (block floating point de 4 bits por bloque) para ejecutar inferencia sobre aceleradores NPU Tensix de Tenstorrent (arquitecturas Blackhole y Wormhole).

El modelo resuelve un problema concreto de despliegue: llevar un LLM pequeño de generación de texto al ecosistema de software `tt-metal`/`ttnn` mediante el formato `bfp4-packed`, con atención y capas MLP en `bfloat4_b` y el resto en `bf16`. El repositorio ocupa 0,9 GB y reporta una pérdida de calidad moderada (KL medio de 0,135 y top-1 del 79,74 % sobre 16.240 posiciones de texto en inglés y coreano) frente al modelo base en `bf16`.

Es relevante porque demuestra una ruta de cuantización de 4 bits específica para hardware Tensix y publica cifras reproducibles de rendimiento y consumo energético en una Blackhole p300c (hasta 23.761 tok/s en prefill y 250,23 tok/s en decodificación con kernel optimizado), un dato poco habitual en el ecosistema open source de NPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), exportado a formato Tensix con cuantizacion block floating point |
| Parametros totales | 0,6 mil millones (heredados de Qwen/Qwen3-0.6B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (4 bits block floating point) en atencion y MLP; resto en `bf16` |
| Idiomas soportados | no disponible (el calculo de KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en mosaicos Tensix (`bfp4-packed/`), descomprimibles a `bf16` para Transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3-0.6B: un transformer decoder-only denso de 0,6 mil millones de parámetros, con pesos post-cuantizados (GPTQ/BFP, segun el nombre del repositorio `tensix-bfp-gptq`) a formato `bfloat4_b`. La cuantización cubre las capas de atención y MLP; el resto de los tensores permanece en `bf16`. Los pesos se almacenan empaquetados en mosaicos (`tiles`) compatibles con la pila `tt-metal`/`ttnn` y `tt-forge` de Tenstorrent, lo que permite ejecutarlos directamente en la NPU Tensix sin desempaquetado previo.

No se detalla en la información proporcionada el dataset de entrenamiento del modelo base, ni si hubo fases de RLHF o DPO; estos datos corresponden al modelo original Qwen/Qwen3-0.6B y no se reproducen en esta ficha. La innovación del repositorio es el proceso de empaquetado y cuantización a `bfloat4_b` específico para Tensix, junto con la herramienta `tensix-bfp-gptq` que permite desempaquetar a `bf16` para uso con Transformers.

## Capacidades

- Generación de texto autoregresiva, con paradigma de decodificación normal (la model card menciona decodificación "*plain decode*").
- Inferencia por lotes de tamaño 1 (batch 1) en las mediciones publicadas; no se reportan resultados batcheados.
- Empaquetado en mosaicos Tensix para ejecución en NPUs Blackhole/Wormhole mediante `tensix-runner` (>= v0.2.0).
- Existe una ruta de desempaquetado a `bf16` para usar con Transformers (`python -m tensix_bfp.packed unpack`).
- Paridad greedy 32/32 con Transformers según la model card.
- No se reportan capacidades específicas de tool calling, agentes, visión o audio en la información disponible.

## Casos de uso

- **Inferencia local en sobremesa con NPU Tenstorrent**: cargar el modelo con `tensix-runner` para generar texto en una TT-QuietBox 2 o equivalente, aprovechando el consumo medido de 47–54 W por chip en una Blackhole p300c.
- **Punto de partida para pipelines con vLLM/Transformers**: desempaquetar los pesos a `bf16` con `tensix-bfp-gptq` y usarlos como sustituto de Qwen3-0.6B en flujos existentes de Hugging Face cuando se necesita el modelo base para el mismo modelo en entorno CPU/GPU.
- **Prototipos de cuantización block floating point**: emplear el export como referencia para validar la pérdida de calidad (KL 0,135 / top-1 79,74 %) frente a `bf16` antes de aplicar la misma técnica a modelos mayores.
- **Generación de texto en inglés o coreano sobre hardware Tensix**: usar el modelo para tareas de resumen, preguntas y respuestas o generación corta, dado que los benchmarks de fidelidad cubren exactamente esas dos lenguas.
- **Medición de eficiencia energética en pipelines de inferencia**: comparar J/tok entre modos `traced stock` (0,400 J/tok) y `traced --kernels` (0,176 J/tok) para justificar decisiones de despliegue.
- **Integración en entornos de agentes automatizados**: la propia model card propone un "quickstart con agentes" para levantar el modelo, útil como ejemplo de scripting reproducible en `tensix-runner`.

## Benchmarks y rendimiento

Fidelidad frente al modelo base (16.240 posiciones en inglés y coreano, WikiText-2 y Wikipedia en coreano):

| Carpeta | Precision | Tam. (GB) | KL medio | Top-1 (%) |
| --- | --- | ---: | ---: | ---: |
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`; resto `bf16` | 0,882 | 0,135 | 79,74 |

Rendimiento en una Blackhole p300c (TT-QuietBox 2, batch 1, `ttnn 0.83.0`, paridad greedy 32/32 con Transformers):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| `bfp4-packed/` | 1c traced (`--kernels`) | 6.951 | 250,23 | 192,24 | 54,1 | 0,176 |
| `bfp4-packed/` | 1c traced (stock) | 23.761 | 115,6 | 99,8 | 47,2 | 0,400 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **NPU objetivo**: Tenstorrent Tensix (Blackhole y Wormhole; las cifras publicadas corresponden a una Blackhole p300c en TT-QuietBox 2).
- **Tamaño en disco**: 0,882 GB para la carpeta `bfp4-packed/`.
- **VRAM en GPU**: no disponible; el modelo está orientado a NPU Tensix y no se documentan requisitos de GPU.
- **GPU compatibles**: no disponibles.
- **Encaje en GPU de consumo**: no disponible; la ruta para GPU/CPU sería desempaquetar a `bf16` (aproximadamente 1,2 GB de pesos en `bf16`) y usar Transformers.
- **Software de despliegue**: `tensix-runner` >= v0.2.0 (CLI), `tt-metal`/`ttnn 0.83.0`, `tt-forge`; Transformers tras desempaquetado con `tensix_bfp.packed`.
- **Latencia y throughput**: 6.951–23.761 tok/s en `pp512` y 99,8–250,23 tok/s en `tg128` (dependiendo del modo y de la longitud de prompt), sobre la Blackhole p300c ya citada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-0.6B-Tenstorrent-Tensix (este) | 0,6 B | no disponible | `bfloat4_b` empaquetado Tensix | Apache 2.0 | NPU Tenstorrent Tensix |
| Qwen/Qwen3-0.6B (base) | 0,6 B | no disponible en esta ficha | `bf16` original | Apache 2.0 | GPU/CPU estandar |
| Otros exports cuantizados de Qwen3-0.6B | 0,6 B | no disponible | GGUF / otros | Apache 2.0 | GPU/CPU |

No se dispone en la información provided de cifras de rendimiento de alternativas para una comparativa cuantitativa (MMLU, throughput en A100, etc.).

## Limitaciones y advertencias

- Diseñado específicamente para NPUs Tenstorrent Tensix; no funciona en GPU de consumo sin desempaquetado previo a `bf16`.
- La cuantización a `bfloat4_b` induce pérdida de calidad: top-1 del 79,74 % frente al modelo base y KL promedio de 0,135 medido solo sobre inglés y coreano; en otras lenguas no hay datos.
- Solo se han publicado mediciones con batch 1; no hay datos de throughput batcheado ni de contextos largos más allá de 4096 tokens.
- Proyecto comunitario independiente, no afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0, compatible con uso comercial, pero sujeta a las condiciones del modelo base; los cambios del export se documentan en `NOTICE`.
- No se documentan sesgos, política de alucinación ni idiomas soportados por el modelo base en la información disponible; como cualquier LLM de 0,6 B, cabe esperar razonamiento limitado y mayor propensión a errores en tareas de varias etapas.
- La cuantización reduce la precisión numérica: en aplicaciones sensibles a la exactitud (cálculo, código crítico) conviene validar contra el modelo base en `bf16`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-0.6b-tenstorrent-tensix/
- Tabla completa de benchmarks: `BENCHMARKS.md` en el repositorio del modelo
