# Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Este repositorio contiene una cuantización del modelo Qwen2.5-7B-Instruct-1M (desarrollado originalmente por Alibaba Qwen) realizada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole). Los pesos se almacenan como teselas empaquetadas de 32x32 en formato block floating point (BFP), con precisión bfloat4_b en las capas MLP y bfloat8_b en la atención, lo que reduce el tamaño empaquetado a 6,269 GB en la variante BFP4 y 9,121 GB en la BFP8.

El modelo base es un transformer denso de 7B parámetros con una ventana de contexto de 1M tokens, orientado a generación de texto e instrucciones en inglés. La relevancia de esta variante radica en que permite desplegar un modelo de contexto largo sobre hardware NPU no-GPU con un consumo medido de 75,9 W en un chip Blackhole p300c y una degradación de calidad cuantificada (KL medio de 0,03451 frente a BF16 en BFP4).

La ficha describe las especificaciones del paquete cuantizado, sus requisitos de hardware específicos para Tensix y las limitaciones derivadas de una cuantización agresiva a 4 bits en las capas MLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-7B-Instruct-1M) |
| Parametros totales | No disponible en la información proporcionada (el recuento de parámetros del repo no está verificado y no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens (según el nombre del modelo base) |
| Tipos de cuantizacion | Block floating point: bfloat4_b (MLP), bfloat8_b (atención), bf16 (resto); variantes BFP4 y BFP8 |
| Idiomas soportados | Inglés (etiqueta `language: en`); los benchmarks de KL incluyen también coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como teselas 32x32 (`tensix_pack.json`, `quant4.json`); desembalables a BF16 mediante tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct-1M es un transformer denso con ajuste por instrucciones y ventana de contexto de 1M tokens. Esta variante no se ha reentrenado: es una cuantización post-entrenamiento de los pesos originales mediante block floating point, con las capas MLP en bfloat4_b y las capas de atención en bfloat8_b (variante BFP4) o ambas en bfloat8_b (variante BFP8). El resto de los componentes permanecen en bf16.

Los pesos se empaquetan en teselas de 32x32 compatibles con el formato nativo de los núcleos Tensix de Tenstorrent, y se cargan con el runtime `tensix-runner` (v0.2.0 o superior, con Dual-Chunk Attention) o se desembalan a BF16 con `tensix-bfp-gptq`. La precisión de la cuantización se evalúa mediante KL divergence frente a BF16 sobre 16.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,03451 para BFP4 y 0,00154 para BFP8.

## Capacidades

- Generación de texto e instrucciones en inglés.
- Ventana de contexto de hasta 1M tokens en el modelo base, lo que permite procesar documentos extensos en una sola pasada.
- Razonamiento de múltiples pasos y conversación multi-turno, heredados del ajuste por instrucciones del modelo base.
- Ejecución sobre NPUs Tenstorrent Tensix mediante `tensix-runner`, con decodificación trazada y coincidencia exacta greedy eager-to-traced (32/32 en las pruebas reportadas).
- Desembalado a BF16 para su uso con otras herramientas si se requiere.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos en entornos de borde: con 1M tokens de contexto, el modelo puede resumir o extraer información de manuales, contratos o expedientes completos sin fragmentación, ejecutándose en un chip Blackhole p300c con 75,9 W de consumo.
- Inferencia en servidores con NPU Tenstorrent: despliegue en QuietBox 2 o sistemas con chips Blackhole/Wormhole para cargas de generación de texto donde no se dispone de GPU y se prioriza eficiencia energética (1,273 J/token en BFP4 con un chip).
- Asistente de código y texto técnico en inglés: el modelo base Qwen2.5-7B-Instruct-1M está ajustado por instrucciones y puede generar y explicar código en inglés, aunque la cuantización BFP4 introduce cierta degradación (KL 0,03451).
- Chat multi-turno con contexto extenso: conversaciones que acumulan historial largo aprovechando la ventana de 1M tokens, con throughput de 59,07 tok/s en decodificación de un solo usuario (d0) y 54,72 tok/s con contexto de 4096 (d4096) en un chip.
- Evaluación de cuantización en investigación: comparar BFP4 frente a BFP8 (KL 0,03451 vs 0,00154) para estudiar el impacto de la precisión en capas MLP sobre modelos de 7B.
- Prototipado en hardware abierto: usar `tensix-runner` y `tensix-bfp-gptq` para experimentar con formatos block floating point en NPUs Tensix sin depender de GPU.
- Escalado horizontal con dos chips: la configuración de 2 chips alcanza 7.087,96 tok/s en pp512 y 77,72 tok/s en tg128 d0, adecuada para servir a varios usuarios concurrentes.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (QuietBox 2, `tensix-runner` del 2026-12-21, decodificación trazada de un solo usuario, mediana de 3 ejecuciones, coincidencia greedy exacta 32/32):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Potencia | Energía |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.309,19 | 59,07 | 54,72 | 59,61 | 75,9 W | 1,273 J/tok |
| `bfp4-packed/` | 2 | 7.087,96 | 77,72 | 70,91 | - | - | - |

Calidad de cuantización (KL divergence media frente a BF16 sobre 16.184 posiciones de inglés y coreano):

| Carpeta | Formatos | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP bfloat4_b; atención bfloat8_b; resto bf16 | 6,269 | 0,03451 |
| `bfp8-packed/` | Atención y MLP bfloat8_b; resto bf16 | 9,121 | 0,00154 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c, Wormhole), no GPU convencional.
- VRAM estimada: no aplica; los pesos empaquetados ocupan 6,269 GB (BFP4) o 9,121 GB (BFP8) en memoria del dispositivo Tensix.
- GPU recomendadas: no aplica para el formato empaquetado; si se desembala a BF16 con `tensix-bfp-gptq`, se necesitaría hardware compatible con transformers y VRAM suficiente para un modelo de 7B en BF16 (no cuantificado en la información disponible).
- Cabe en consumer GPU: no aplica al formato Tensix; la versión desembalada a BF16 no está cuantificada para GPUs de consumo en esta información.
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior (Dual-Chunk Attention), con descarga vía `hf download` de la carpeta `bfp4-packed/`; desembalado a BF16 con `tensix-bfp-gptq`.
- Latencia y throughput: 4.309,19 tok/s en prefill (pp512) y 59,07 tok/s en decodificación (tg128 d0) con un chip Blackhole p300c; 7.087,96 tok/s en pp512 y 77,72 tok/s en tg128 d0 con dos chips; 59,61 tok/s en tg512 con un chip.
- Consumo: 75,9 W de potencia de placa y 1,273 J/token en BFP4 con un chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Instruct-1M Tensix BFP4 (este) | 7B (base) | 1M | Tensix BFP4 empaquetado | Apache 2.0 | Hugging Face, 43 descargas |
| Xylolabs Qwen2.5-7B-Instruct-1M Tensix BFP8 | 7B (base) | 1M | Tensix BFP8 empaquetado | Apache 2.0 | Mismo repositorio, carpeta `bfp8-packed/` |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7B | 1M | safetensors BF16 | Apache 2.0 | Hugging Face |

La variante BFP8 ofrece una KL de 0,00154 frente a 0,03451 de BFP4, a cambio de un tamaño empaquetado mayor (9,121 GB frente a 6,269 GB). El modelo base en BF16 no está cuantizado y no está optimizado para Tensix.

## Limitaciones y advertencias

- La cuantización BFP4 en las capas MLP introduce una degradación medible (KL media de 0,03451 frente a BF16), mayor que la de BFP8 (0,00154); para tareas sensibles a la precisión conviene evaluar BFP8.
- El modelo está etiquetado únicamente para inglés; aunque los benchmarks de KL incluyen coreano, no se garantiza un rendimiento multilingüe equivalente.
- Los pesos están empaquetados en formato específico de Tensix (teselas 32x32, `tensix_pack.json`, `quant4.json`) y requieren `tensix-runner` v0.2.0 o superior; no son cargables directamente con transformers estándar sin desembalado.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible, por lo que no se puede comparar el rendimiento funcional frente a otras variantes.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Riesgo de alucinación inherente a los modelos de lenguaje de 7B ajustados por instrucciones; no se documentan mitigaciones específicas en esta variante.
- El número de descargas (43) y likes (0) indica una adopción muy limitada, con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-1m-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
