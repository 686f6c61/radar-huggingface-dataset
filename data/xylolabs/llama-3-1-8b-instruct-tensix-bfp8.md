# Xylolabs/Llama-3.1-8B-Instruct-Tensix-BFP8

## Resumen

Llama-3.1-8B-Instruct-Tensix-BFP8 es una exportación cuantizada de meta-llama/Llama-3.1-8B-Instruct preparada por Xylolabs para aceleradores Tenstorrent Tensix. El modelo mantiene la arquitectura original de Llama 3.1 8B (transformer denso, 8.000 millones de parámetros, contexto de 128.000 tokens) pero empaqueta los pesos en formatos de coma flotante por bloques propietarios de Tenstorrent: `bfloat8_b` y `bfloat4_b`, junto con capas en `bf16`.

El propósito es ejecutar el modelo sobre NPUs Tenstorrent (Wormhole y Blackhole) mediante el runtime `tensix-runner`, en lugar de GPU convencionales. El repositorio incluye dos variantes: `bfp8-packed/` (9,535 GB, atencion y MLP en `bfloat8_b`, resto en `bf16`, KL media de 0,00085) y `bfp4-packed/` (7,163 GB, gate/up del MLP en `bfloat4_b`, atencion, MLP down y LM head en `bfloat8_b`, resto en `bf16`, KL media de 0,02282). La variante `bfp4-packed` reduce el peso en aproximadamente un 25 % respecto a `bfp8-packed` a cambio de un aumento medible en la divergencia respecto al modelo original.

Es relevante porque demuestra la portabilidad de Llama 3.1 8B a hardware no-GPU con formatos de cuantización específicos para la arquitectura Tensix, y publica mediciones de throughput y consumo energético sobre Blackhole p300c, un dato poco frecuente en el ecosistema open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1 8B Instruct) |
| Parametros totales | 8.000 millones (modelo base Llama 3.1 8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredado de Llama 3.1 8B) |
| Tipos de cuantizacion | Block floating point: `bfloat8_b`, `bfloat4_b`, con capas en `bf16` |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th (los ocho idiomas oficiales de Llama 3.1) |
| Licencia | Llama 3.1 Community License + Acceptable Use Policy |
| Formato de pesos | safetensors empaquetados (tile-packed BFP); requiere `tensix-runner` o desempaquetado a `bf16` para Transformers |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint oficial `meta-llama/Llama-3.1-8B-Instruct`, que emplea un transformer denso con atención agrupada por consultas (GQA) y 128.000 tokens de contexto. Xylolabs no ha reentrenado el modelo: aplica una cuantización de coma flotante por bloques (block floating point) optimizada para los bloques Tensix de Tenstorrent, con dos niveles de precisión (`bfloat8_b` y `bfloat4_b`) y capas sensibles mantenidas en `bf16` (atención, MLP down y LM head en la variante 4-bit; atención y MLP completos en la variante 8-bit).

La cuantización se realiza mediante el proyecto `tensix-bfp-gptq` de Xylolabs, que produce pesos empaquetados en tiles compatibles con el runtime `tensix-runner` (versión `e4361257` o posterior). El proceso no altera el entrenamiento original de Llama 3.1 (preentrenamiento masivo, ajuste supervisado y RLHF/DPO de Meta), sino que aproxima los pesos por bloques. La fidelidad se mide con KL divergence sobre 16.056 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano): 0,00085 para `bfp8-packed` y 0,02282 para `bfp4-packed`.

## Capacidades

- Generación de texto en ocho idiomas (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés).
- Razonamiento multi-paso y seguimiento de instrucciones, heredados del ajuste Instruct de Llama 3.1.
- Generación de código y matemáticas (capacidades del modelo base).
- Soporte de tool calling / function calling y uso como agente, según las capacidades de Llama 3.1 Instruct.
- Contexto largo de hasta 128.000 tokens.
- Ejecución sobre NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner`, incluyendo tensor paralelismo (TP2, TP4).
- No incluye visión, audio ni modo de razonamiento explícito (no es un modelo multimodal ni de "thinking").

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar Llama 3.1 8B Instruct en NPUs Wormhole o Blackhole con `tensix-runner`, evitando GPU NVIDIA y aprovechando el bajo consumo por token medido (1,325 J/tok en `bfp4-packed` a 1 chip).
- Inferencia de bajo consumo en edge o centros de datos con restricciones energéticas: la variante `bfp4-packed` en un solo chip Blackhole p300c consume 91,2 W y genera 60,67 tok/s en decode, útil para entornos con presupuesto térmico o eléctrico ajustado.
- Servicio de chat multilingüe: los ocho idiomas soportados y el contexto de 128.000 tokens permiten conversaciones multi-turno con documentos largos en español, alemán, francés, etc.
- Escalado con tensor paralelismo: en configuraciones TP4 sobre Blackhole p300c, `bfp4-packed` alcanza 8.335 tok/s en prefill (pp512) y 114,31 tok/s en decode, adecuado para cargas de generación con varios usuarios concurrentes.
- Evaluación e investigación de cuantización BFP: el par `bfp4-packed`/`bfp8-packed` con KL divergence publicada sirve para estudiar el compromiso precisión-tamaño-energía en formatos de bloque.
- Integración en pipelines de Transformers: desempaquetando a `bf16` con `python -m tensix_bfp.packed unpack`, el modelo puede cargarse en el stack estándar de Hugging Face para pruebas de calidad o fine-tuning ligero.
- Prototipado de agentes con tool calling sobre hardware alternativo a GPU, aprovechando las capacidades Instruct de Llama 3.1.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode plano, kernels trazados, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | d4096 (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.689 | 60,67 | 57,86 | 91,2 | 1,325 |
| `bfp4-packed/` | 2 (TP2) | 3.630 | 83,80 | 80,26 | 148,3 | 1,420 |
| `bfp4-packed/` | 4 (TP4) | 8.335 | 114,31 | 102,41 | 245,8 | 2,019 |
| `bfp8-packed/` | 1 | 3.153 | 49,35 | 49,31 | 88,7 | 1,568 |
| `bfp8-packed/` | 2 (TP2) | 3.848 | 77,30 | 66,96 | 150,6 | 1,710 |
| `bfp8-packed/` | 4 (TP4) | 7.035 | 104,48 | 94,34 | 246,9 | 2,242 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica de fidelidad publicada es la KL divergence media frente al modelo base: 0,00085 (`bfp8-packed`) y 0,02282 (`bfp4-packed`).

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole). Las mediciones publicadas son sobre Blackhole p300c en TT-QuietBox 2.
- Tamaño en disco de los pesos: 9,535 GB (`bfp8-packed`) y 7,163 GB (`bfp4-packed`); el repositorio completo ocupa 15,6 GB.
- No está pensado para GPU NVIDIA/AMD ni para ejecución en consumer GPU en su formato empaquetado; para Transformers debe desempaquetarse a `bf16` (aproximadamente 16 GB de pesos, lo que requiere una GPU con al menos 16-24 GB de VRAM o cuantización adicional).
- Runtime requerido: `tensix-runner` `e4361257` o posterior; `ttnn 0.83.0` para las mediciones publicadas.
- Escalado: soporta TP2 y TP4 sobre varios chips Blackhole p300c.
- Consumo y eficiencia medidos: entre 88,7 W y 246,9 W según configuración; entre 1,325 y 2,242 J/tok.
- Throughput medido: hasta 114,31 tok/s en decode (TP4, `bfp4-packed`) y 8.335 tok/s en prefill pp512 (TP4, `bfp4-packed`).
- Opciones de despliegue: `tensix-runner` (nativo) o desempaquetado a `bf16` para `transformers`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-Tensix-BFP8 (este) | 8B denso | 128K | BFP empaquetado para Tensix | Llama 3.1 Community | Hugging Face, 78 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8B denso | 128K | safetensors bf16, GPU/CPU | Llama 3.1 Community | Hugging Face, oficial |
| Llama-3.1-8B-Instruct cuantizado en GGUF (p. ej. Q4_K_M) | 8B denso | 128K | GGUF, CPU/GPU consumer | Llama 3.1 Community | Múltiples repos comunitarios |
| Llama-3.1-8B-Instruct en AWQ/GPTQ 4-bit | 8B denso | 128K | safetensors 4-bit, GPU | Llama 3.1 Community | Repos comunitarios |

La diferencia clave frente a las alternativas es el hardware objetivo: este checkpoint está optimizado para NPUs Tenstorrent y no para GPU o CPU. En calidad, la KL divergence publicada (0,00085 en 8-bit, 0,02282 en 4-bit) es la referencia disponible; no hay benchmarks de tareas comparables publicados.

## Limitaciones y advertencias

- Requiere hardware Tenstorrent Tensix y el runtime `tensix-runner`; no es ejecutable directamente en GPU sin desempaquetar a `bf16`.
- La variante `bfp4-packed` introduce una divergencia mayor respecto al modelo base (KL 0,02282 frente a 0,00085), con posible degradación en tareas sensibles a precisión.
- Licencia Llama 3.1 Community: uso comercial permitido con condiciones (atribución, política de uso aceptable, umbral de 700 millones de usuarios mensuales para licencia separada de Meta).
- El modelo hereda los sesgos y riesgos de alucinación de Llama 3.1 8B Instruct; no se han publicado evaluaciones de seguridad específicas para esta cuantización.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El repositorio tiene muy poca adopción (78 descargas, 1 like) y las mediciones provienen únicamente del autor; no hay validación independiente.
- El comando de descarga de la model card usa el nombre `Llama-3.1-8B-Instruct-Tenstorrent-Tensix`, que no coincide con el ID del repositorio (`Xylolabs/Llama-3.1-8B-Instruct-Tensix-BFP8`); conviene verificar la ruta antes de usarlo.
- No se documentan soportes para servidores de inferencia estándar (vLLM, TGI, Ollama).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-tenstorrent-tensix/
- Tablas completas de benchmarks: BENCHMARKS.md en el repositorio de Hugging Face
