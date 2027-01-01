# Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix es una exportación cuantizada de Qwen/Qwen3-0.6B preparada específicamente para los aceleradores NPU Tensix de Tenstorrent (hardware Wormhole y Blackhole). El modelo mantiene la arquitectura del Qwen3-0.6B original (transformer denso de 0,6 mil millones de parámetros con 32.768 tokens de contexto) pero empaqueta los pesos en formato `bfloat4_b` (block-floating-point de 4 bits) organizados en "tiles" compatibles con `tt-metal`/`ttnn`, de modo que puedan ejecutarse directamente en el silicio Tensix sin recompilación de kernels.

Es un proyecto de la comunidad Xylolabs, independiente de Tenstorrent Inc., y resuelve un problema práctico: hasta ahora el soporte de modelos Qwen3 en NPUs Tenstorrent requería retrabajo manual, mientras que este export viene acompañado de `tensix-runner` v0.4.0 o superior, `tensix-kernels` y herramientas de unpack a `bf16` para Transformers. Es relevante porque demuestra que un modelo de 0,6B puede ejecutarse en un solo chip Blackhole p300c con un consumo medido de ~54 W y un throughput de hasta 250 tok/s en decode, lo que lo convierte en una alternativa energéticamente eficiente frente a GPU convencionales en despliegues de inferencia de borde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-0.6B) con pesos aunque cuantizados en bloques `bfloat4_b` y empaquetados en tiles Tensix |
| Parámetros totales | 0,6 mil millones (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen3-0.6B declara 32.768 tokens) |
| Tipos de cuantización | Block-floating-point `bfloat4_b` en atención y MLP; resto de componentes en `bf16` |
| Idiomas soportados | No disponibles explícitamente; los benchmarks del export cubren inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en carpetas `bfp4-packed/`, con opción de unpack a `bf16` |

## Arquitectura y entrenamiento

El export parte de Qwen/Qwen3-0.6B, un transformer denso de la familia Qwen3 (arquitectura de decoder-only con atención causal). El cambio técnico clave es la cuantización BFP4 de Xylolabs: se aplica `bfloat4_b` (block-floating-point de 4 bits) a los bloques de atención y MLP, dejando el resto de parámetros en `bf16`, y se empaquetan los tensores en tiles alineados al layout nativo de Tensix. El resultado es una carpeta `bfp4-packed/` de 0,882 GB que puede ejecutarse directamente sobre `ttnn` 0.83.0.

La calidad de la cuantización se midió sobre 16.240 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano), obteniendo un KL medio de 0,135 y un top-1 de 79,74 % frente al modelo `bf16` de referencia. Además, se reporta una paridad greedy 32/32 con Transformers, lo que indica que la cuantización es funcionalmente fiel para decodificación determinista. Los datos de entrenamiento del modelo base son los de Qwen3-0.6B (no se documentan en la información disponible).

## Capacidades

- Generación de texto en inglés y, según los benchmarks del export, también coreano.
- Razonamiento básico y resolución de preguntas abiertas (ejemplo del card: "What is the capital of France?").
- Decodificación greedy determinista con paridad 32/32 frente a Transformers, lo que la hace apta para pipelines que requieran reproducibilidad.
- Inferencia de baja latencia en hardware Tensix (hasta 250 tok/s de decode en Blackhole p300c con kernels trazados).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada para este export.
- Capacidades de visión, audio o modo "thinking": no disponibles en la información proporcionada.

## Casos de uso

- Inferencia de bajo consumo en el borde: ejecutar un asistente de texto de 0,6B en un Blackhole p300c con ~54 W y ~0,18 J/tok. Es adecuado porque el chip es de bajo TDP y el modelo cabe en un único die.
- Chat de baja latencia con throughput alto: con 250 tok/s en decode (batch 1, kernels trazados), encaja en asistentes interactivos donde la latencia percibida importa más que el tamaño del modelo.
- Prototipado de aplicaciones sobre Tenstorrent: usar `tensix-runner` y `tensix-kernels` para validar un pipeline completo end-to-end en NPU antes de portar modelos mayores. Es adecuado porque el repo incluye Quickstart y comandos reproducibles.
- Investigación de cuantización BFP4: el export ofrece métricas de KL y top-1 y una herramienta de unpack a `bf16` (`tensix_bfp.packed unpack`), lo que permite comparar directamente el comportamiento cuantizado frente al original.
- Pipelines de CI/CD con salida determinista: la paridad greedy 32/32 con Transformers permite usar el modelo como referencia golden en tests de regresión numérica.
- Despliegue integrado en oTensix: el modelo aparece bajo el alias `qwen3:0.6b`, por lo que puede servirse desde ese stack sin renombrar tensores ni reempaquetar.
- Evaluación comparativa de energía por token: la tabla `BENCHMARKS.md` expone J/tok en dos modos (trazado y stock), útil para estudios de eficiencia de centros de datos en NPUs Tensix.

## Benchmarks y rendimiento

Calidad (frente al modelo `bf16` de referencia, 16.240 posiciones en WikiText-2 y Wikipedia en coreano):

| Carpeta | Precisión | Tamaño (GB) | KL medio | Top-1 (%) |
|---|---|---:|---:|---:|
| Xylolabs BFP4 `bfp4-packed/` | Atención y MLP `bfloat4_b`; resto `bf16` (tiles Tensix) | 0,882 | 0,135 | 79,74 |

Rendimiento en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decode plano, `ttnn` 0.83.0, paridad greedy 32/32 con Transformers):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c trazado (`--kernels`) | 6.951 | 250,23 | 192,24 | 54,1 | 0,176 |
| `bfp4-packed/` | 1c trazado (stock) | 23.761 | 115,6 | 99,8 | 47,2 | 0,400 |

No se proporcionan cifras de MMLU, HumanEval, GSM8K u otros benchmarks estándar del modelo base en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole y Wormhole). El export está empaquetado en tiles para `ttnn` y requiere `tt-metal`/`ttnn` 0.83.0 o superior.
- Memoria: el repo pesa 0,9 GB y la carpeta `bfp4-packed/` ocupa 0,882 GB, cómoda para un único chip Blackhole p300c.
- GPU convencionales: no aplicable directamente; para ejecutarlo en GPU es necesario descomprimir a `bf16` con `tensix_bfp.packed unpack`, con lo que el modelo vuelve a ~1,2-1,5 GB de pesos.
- Software de despliegue: `tensix-runner` v0.4.0 o superior, `tensix-kernels` (rama v0.4.0), `ttnn`, y `oTensix` (alias `qwen3:0.6b`). Para GPU se usaría un runtime genérico de Transformers tras el unpack.
- Latencia y throughput medidos: 6.951 tok/s (pp512) y 250,23 tok/s (tg128 d0) en modo trazado con kernels; 23.761 tok/s (pp512) y 115,6 tok/s (tg128 d0) en modo stock sobre Blackhole p300c. La primera ejecución compila kernels y es más lenta.
- Consumo: 54,1 W (trazado) y 47,2 W (stock) en las mediciones reportadas.
- Nota de determinismo: se alcanza paridad greedy 32/32 frente a Transformers, pero solo con decodificación greedy; muestreo estocástico no está verificado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix | 0,6B (cuantizado BFP4) | No disponible (base: 32K) | Apache 2.0 | Tensix (Blackhole/Wormhole) | HF + tensix-runner v0.4.0 |
| Qwen/Qwen3-0.6B (original) | 0,6B | 32.768 tok | Apache 2.0 | GPU/CPU (Transformers) | HF |
| Qwen3-0.6B en GGUF (p. ej. llama.cpp) | 0,6B cuantizado | 32.768 tok | Apache 2.0 | CPU/GPU consumer | Comunidad |

Comparativa centrada en despliegue sobre silicio Tensix: el export de Xylolabs es la única variante documentada que permite ejecutar Qwen3-0.6B en Blackhole p300c con kernels trazados y métricas de energía por token publicadas. Frente al Qwen3-0.6B original en `bf16`, el export sacrifica un KL medio de 0,135 y ~20 % de top-1 para reducir el tamaño a 0,882 GB y habilitar la ejecución nativa en NPU.

## Limitaciones y advertencias

- Es una cuantización BFP4 de un modelo de 0,6B: el KL de 0,135 y el top-1 de ~79,7 % implican pérdida de calidad frente al `bf16` original; en tareas sensibles a la precisión numérica conviene validar caso por caso.
- El export está atado a `tensix-runner` v0.4.0 o superior, `tensix-kernels` rama v0.4.0 y `ttnn` 0.83.0; no se garantiza compatibilidad con versiones anteriores.
- Solo se ha verificado paridad greedy (32/32) con Transformers; no hay datos de paridad bajo muestreo estocástico (temperatura/top-p).
- Benchmarks y métricas de calidad están medidos en inglés y coreano; el comportamiento en castellano u otras lenguas no está verificado en la información disponible.
- La primera ejecución compila kernels y añade latencia; en producción hay que precalentar o cachear los kernels.
- Es un proyecto comunitario no afiliado ni patrocinado por Tenstorrent Inc.; "Tenstorrent", "Tensix", "Blackhole" y "Wormhole" son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 se hereda del modelo base; los cambios del export están listados en `NOTICE`, que debe conservarse.
- El modelo base Qwen3-0.6B puede alucinar en consultas factuales y tiene sesgos de sus datos de entrenamiento; no disponibles detalles específicos del export.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-0.6b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Tabla de benchmarks: https://huggingface.co/Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
