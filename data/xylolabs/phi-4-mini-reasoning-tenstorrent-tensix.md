# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix es una exportación cuantizada de microsoft/Phi-4-mini-reasoning empaquetada en formato "tile-packed block-floating-point" para aceleradores NPU de Tenstorrent con arquitectura Tensix. La publica el usuario comunitario Xylolabs (proyecto independiente, no afiliado a Tenstorrent Inc.) y se distribuye bajo licencia MIT.

El modelo resuelve un problema muy concreto: ejecutar el modelo razonador Phi-4-mini sobre silicio Tensix (Blackhole/Wormhole) con precisión reducida en tiles nativos, en lugar de bfloat16 estándar. La carpeta principal `bfp4-packed/` ocupa 4.689 GB y usa `bfloat4_b` en las capas MLP, `bfloat8_b` en atención y `bf16` en el resto, con un KL medio de 1,1629 medido sobre 16.192 posiciones en inglés y coreano.

Es relevante ahora porque ofrece métricas reales de rendimiento y consumo energético en Blackhole p300c (hasta 5.876 tok/s en pp512 con un solo chip y 0,653 J/token a lotes 1), y porque requiere el runner específico `tensix-runner` v0.2.0 o superior para cargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base: microsoft/Phi-4-mini-reasoning), cuantizacion block-floating-point empaquetada en tiles Tensix |
| Parametros totales | No disponible en la informacion proporcionada (inferidos del repo: ~4,7 GB en bfp4-packed) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block-floating-point: `bfloat4_b` (MLP), `bfloat8_b` (atencion), `bf16` (resto) |
| Idiomas soportados | Ingles (segun el campo `language` del repo y dividido de evaluacion con WikiText-2 y Wikipedia en coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors tile-packed (`bfp4-packed/`); unpack a `bf16` para Transformers con `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base es microsoft/Phi-4-mini-reasoning, un transformer denso orientado a razonamiento con etiquetas think. Esta ficha no contiene información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO: no disponible.

La aportación de esta versión es exclusivamente de cuantización e integración de plataforma. Los pesos se reorganizan en tiles de Tensix y se aplica block-floating-point con `bfloat4_b` en las capas MLP y `bfloat8_b` en las capas de atención, dejando el resto en `bf16`. La calidad se mide con KL medio de 1,1629 sobre 16.192 posiciones (WikiText-2 y Wikipedia en coreano) y, en la inferencia en Blackhole, con paridad greedy 32/32 en 1 chip y correlación PCC mínima por capa de 0,999986 en configuraciones de 2 y 4 chips. No se describe ninguna archivación tipo decodificación especulativa o atención lineal propia.

## Capacidades

- Generación de texto en inglés con razonamiento de múltiples pasos propio del modelo base Phi-4-mini-reasoning (etiquetas think).
- Ejecución nativa en NPU Tenstorrent Tensix mediante `tensix-runner` v0.2.0 o superior.
- Soporte de paralelismo de tensores en 2 (TP2) y 4 (TP4) chips Blackhole, con trazas `--kernels`.
- Conversión reversible a `bf16` para su uso en Transformers mediante `tensix_bfp.packed unpack`.
- No se documentan capacidades de visión, audio, tool calling, agentes ni multilingüismo más allá del inglés.

## Casos de uso

- Inferencia de razonamiento en hardware Tenstorrent: ejecutar Phi-4-mini-reasoning sobre TT-QuietBox 2 con `bfp4-packed/` permite obtener 117,64 tok/s de generación (tg128, un chip) con 77,2 W de consumo.
- Asistentes de razonamiento en inglés de baja latencia: con 5.876 tok/s en pp512 y decodificación a 117-135 tok/s se pueden atender peticiones interactivas con contexto corto en un solo chip.
- Evaluación de precisión reducida: el par KL (1,1629) y la paridad greedy 32/32 permiten usar esta exportación como banco de pruebas de cuantización block-floating-point frente al modelo original en bf16.
- Despliegue con paralelismo de tensores: en configuraciones de 2 y 4 chips Blackhole p300c se alcanzan 123,62 y 135,20 tok/s en tg128, útiles para servir varias peticiones en paralelo de un modelo razonador pequeño.
- Rendimiento ajustado por energía: con 0,653 J/token en un chip y 0,736 J/token en dos chips, es adecuado para entornos con límite térmico o presupuesto energético donde no se puede desplegar una GPU.
- Prototipado en Transformers: descargar `bfp4-packed/`, desempaquetar a `bf16` y ejecutar en CPU/GPU para validar prompts y salidas antes de pasar al NPU.

## Benchmarks y rendimiento

Mediciones en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, trazas `--kernels`, ttnn 0.83.0). Carpeta `bfp4-packed/`.

| Chips | pp512 (tok/s) | tg128 d0 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|
| 1 | 5.876 | 117,64 | 77,2 | 0,653 |
| 2 | 2.732 | 123,62 | 130,7 | 0,736 |
| 4 | 5.149 | 135,20 | 209,9 | 1,242 |

Calidad de cuantización:

| Metrica | Valor |
|---|---|
| KL medio (16.192 posiciones: WikiText-2 + Wikipedia en coreano) | 1,1629 |
| Paridad greedy 32/32 en 1 chip | Si |
| Eager == traced en 32/32 (2 y 4 chips) | Si |
| PCC minima por capa en 2 y 4 chips | 0,999986 |

No hay resultados de MMLU, HumanEval, GSM8K ni comparativas con modelos similares en la información proporcionada.

## Requisitos de hardware

- NPU Tenstorrent Tensix (Blackhole, p. ej. p300c en TT-QuietBox 2; también se citan Wormhole en las marcas registradas). Requiere `tensix-runner` v0.2.0 o superior.
- Tamaño en disco: 4.689 GB para `bfp4-packed/`; el repositorio completo ocupa 4,7 GB.
- Configuraciones probadas: 1, 2 (TP2) y 4 (TP4) chips Blackhole p300c, con 180 W TDP por plataforma.
- No se documenta ejecución directa en GPU consumer (RTX 4090, etc.); para Transformers hay que desempaquetar a `bf16` y no se da el tamaño resultante ni la VRAM necesaria (no disponible).
- Opciones de despliegue: `tensix-runner` (incluye `run <carpeta> "<prompt>"`), y `tensix_bfp.packed unpack` para Transformers. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: pp512 entre 2.732 y 5.876 tok/s; tg128 entre 117,64 y 135,20 tok/s según chips; 0,653-1,242 J/tok.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Plataforma | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta ficha (Xylolabs Phi-4-mini-reasoning-Tenstorrent-Tensix) | Block-FP (`bfloat4_b`/`bfloat8_b`/`bf16`) | NPU Tenstorrent Tensix | 4,689 GB (`bfp4-packed/`) | MIT | Hugging Face + tensix-runner v0.2.0+ |
| microsoft/Phi-4-mini-reasoning | bf16 original | GPU/CPU (Transformers) | No disponible en la informacion proporcionada | MIT (base) | Hugging Face |
| Otras alternativas de razonamiento pequeño | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está declarado solo en inglés; la evaluación de KL incluye wikipedia en coreano, lo que no equivale a soporte oficial multilingüe.
- La KL media de 1,1629 indica degradación medible respecto al modelo base en `bf16`; conviene validar por tarea antes de producción.
- Depende de `tensix-runner` v0.2.0+ y de la plataforma Tensix; no es directamente cargable en Transformers sin desempaquetar a `bf16`.
- No hay resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K) publicados en la información disponible.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinación inherente al modelo base y a la cuantización agresiva a 4 bits en MLP (no se da evidencia específica en la información proporcionada).
- Sin datos de longitud de contexto, sesgos conocidos ni throughput en lotes mayores a 1.
- Licencia MIT permite uso comercial con atribución correspondiente (LGPL no, ADVERTENCIA: se recomienda citar microsoft/Phi-4-mini-reasoning y revisar NOTICE y LICENSE del repo).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia en Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-tenstorrent-tensix/
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio
