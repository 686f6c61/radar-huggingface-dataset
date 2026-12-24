# Xylolabs/gemma-4-26B-A4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix

## Resumen

Este repositorio contiene una adaptación para hardware Tenstorrent del modelo google/gemma-4-26B-A4B-it-qat-q4_0-unquantized, publicada por Xylolabs. Se trata de un modelo multimodal de imagen y texto con arquitectura Mixture of Experts (26B de parámetros totales y 4B activos, según la nomenclatura A4B del identificador) que ha sido cuantizado específicamente para la arquitectura Tensix de Tenstorrent, usando formatos de coma flotante en bloque bfloat4_b y bfloat8_b (block floating point).

El valor del paquete es su preparación para ejecutarse en aceleradores Tenstorrent Blackhole (TT-QuietBox 2) a través de la herramienta tensix-runner, con pesos empaquetados que reducen el espacio en disco a 18,48 GB (bfp4-mlp-packed) o 30,17 GB (bfp8-packed) frente a los 44,5 GB del repositorio completo. Los autores reportan mediciones reales de throughput, consumo energético y precisión (KL divergence y top-1), lo que lo convierte en una opción relevante para quienes despliegan modelos grandes sobre silicio Tenstorrent en lugar de GPUs convencionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), inferida de la nomenclatura A4B; detalles internos no disponibles |
| Parámetros totales | 26B (según el identificador del modelo) |
| Parámetros activos | 4B (según la nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat4_b (MLP y expertos enrutados), bfloat8_b (atención o MLP), BF16 (router, escalas, embeddings, norms y visión); formatos block floating point Tensix |
| Idiomas soportados | Evaluado con posiciones de chat en inglés y coreano; lista oficial de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en los directorios bfp4-mlp-packed/ y bfp8-packed/ |

## Arquitectura y entrenamiento

El modelo base es una versión QAT (quantization-aware training) de Gemma 4 26B-A4B-it, un modelo Mixture of Experts de Google con capacidades de imagen y texto. Sobre él, Xylolabs aplica una cuantización GPTQ adaptada a los formatos de coma flotante en bloque propietarios de Tenstorrent (bfloat4_b y bfloat8_b), donde los pesos se agrupan en bloques con una escala compartida. En la variante bfp4-mlp-packed, las capas MLP y los expertos enrutados usan 4 bits (bfloat4_b) mientras la atención usa 8 bits; en bfp8-packed, atención, MLP y expertos usan 8 bits.

Dos estadísticas de precisión respecto a la referencia BF16 en 8.048 posiciones de plantilla de chat (inglés y coreano) constan en la model card: bfp4-mlp-packed obtiene KL media 0,06233 y top-1 del 90,87 %; bfp8-packed obtiene KL media 0,00567 y top-1 del 97,39 %. Las capas 0, 15 y 29 alcanzan PCC ≥ 0,999935 y coincidencia greedy-32 de 32/32 con Transformers en 1, 2 y 4 chips Blackhole. La decodificación especulativa (MTP) está desactivada en las mediciones.

## Capacidades

- Generación de texto y razonamiento multilingüe (inglés y coreano evaluados explícitamente).
- Procesamiento de imagen y texto, dado el pipeline image-text-to-text.
- Conversaciones siguiendo plantilla de chat (requiere soporte de chat template).
- Capacidades específicas de Gemma 4 (tool calling, agentes, modo pensamiento) no confirmadas en este paquete; heredadas potencialmente del modelo base, pero no disponibles.
- Ejecución en 1, 2 o 4 chips Tenstorrent Blackhole con paralelismo tensorial (TP4 usa FABRIC_1D_RING).
- Decodificación de texto trazada (traced) y soporte de prompts con imagen (--image) desde la versión del runner del 15-12-2026.

## Casos de uso

- Despliegue de un MoE de 26B/4B activos en silicio Tenstorrent Blackhole: usar el runner sobre TT-QuietBox 2 permite servir texto con 80-117 tokens por segundo según número de chips (ocho veces más rápido que no usar el chip en este hardware, pero relevante frente a alternativas compartidas en el mismo nodo).
- Investigación de formatos block floating point: el paquete permite validar bfloat4_b y bfloat8_b frente a BF16 comparando KL y top-1 sobre idiomas concretos.
- Aplicaciones multilingües inglés-coreano: es la pareja de idiomas evaluada con métricas explícitas, por lo que es la más segura para probar antes de extenderse a otros idiomas.
- Cuantificación de referencia para otros proyectos: sirve como baseline de calidad al degradar pesos MLP a 4 bits (KL 0,062 es bajo pero no despreciable).
- Evaluación de eficiencia energética en producción: las tablas de W y J/token permiten presupuestar costes eléctricos con cifras medidas en vez de estimadas.
- Prompt con imagen en hardware Tenstorrent: los prompts con imagen funcionan con el runner desde versiones recientes, útil para prototipar productos multimodales fuera de GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos son las métricas de fidelidad respecto a la referencia y las del runner en Blackhole:

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-mlp-packed | 1 | 2.323,85 | 80,96 | 73,83 | 88,35 | 63,3 | 0,716 |
| bfp4-mlp-packed | 2 | 2.957,32 | 105,46 | 98,88 | 116,52 | 115,1 | 0,988 |
| bfp4-mlp-packed | 4 | 3.211,33 | 102,83 | 98,01 | 116,97 | 197,3 | 1,687 |
| bfp8-packed | 2 | 2.669,18 | 93,47 | 88,12 | 101,91 | 119,7 | 1,174 |
| bfp8-packed | 4 | 3.009,82 | 96,13 | 91,19 | 108,67 | 206,3 | 1,899 |

Mediciones en Blackhole p300c (180 W TDP, reloj base, batch 1, MTP desactivado, ttnn 0.83.0).

## Requisitos de hardware

- Diseñado para Tenstorrent Blackhole (TT-QuietBox 2), con configuraciones validadas de 1, 2 y 4 chips.
- VRAM GPU convencional: no disponible; el paquete está pensado para el formato Tensix.
- GPU recomendadas: no disponible; el modelo no está pensado para CUDA.
- Consumo energético medido: entre 63,3 W (1 chip bfp4) y 206,3 W (4 chips bfp8) en decodificación.
- Opciones de despliegue: tensix-runner (v0.2.0 o posterior) sobre tt-metal/ttnn, y descompresión a BF16 con tensix_bfp.packed unpack. Requiere herramientas Xylolabs.
- Latencia/throughput: 73,83-116,97 tokens por segundo en decodificación (dependiendo de chips y carpeta); prefill pp512 entre 2.323 y 3.211 tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Gemma 4 26B-A4B QAT (referencia BF16) | 26B / 4B activos | no disponible | Apache 2.0 | Hugging Face |
| Este paquete Tenstorrent (bfp4/bfp8) | 26B / 4B activos | no disponible | Apache 2.0 | Hugging Face (44,5 GB) |
| Otros MoE comparables | no disponible | no disponible | no disponible | no disponible |

Los modelos cuantizados equivalentes (Gemma 4 26B QAT en otros backends tipo GGUF) no están documentados en la información disponible, por lo que no se puede comparar rendimiento numéricamente.

## Limitaciones y advertencias

- Exclusivo para hardware Tenstorrent Tensix; no funciona en GPUs CUDA ni con llama.cpp, vLLM u Ollama convencionales.
- Dependencia de tensix-runner (v0.2.0+) y de herramientas del proyecto Xylolabs; sin ellas los pesos no pueden leerse.
- La cuantización a bfloat4_b degrada la calidad: KL 0,06233 y top-1 90,87 %, con posible aumento de alucinaciones en tareas sensibles.
- Evaluación limitada a inglés y coreano (8.048 posiciones), sin validación multilingüe amplia.
- MTP (decodificación especulativa) desactivada en las mediciones, por lo que los números de throughput son conservadores.
- Rendimiento apenas mejora de 2 a 4 chips en decodificación (105,46 → 102,83 tok/s), lo que sugiere cuellos de botella de comunicación.
- Proyecto comunitario no afiliado a Tenstorrent; uso de marcas sujeto a sus propietarios.
- Licencia Apache 2.0 del paquete, pero conviene consultar las condiciones del modelo base Gemma 4 de Google.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-it-qat-q4_0-unquantized-tenstorrent-tensix/
- Runner tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Utilidades tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
