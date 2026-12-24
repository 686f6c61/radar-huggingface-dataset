# Xylolabs/LFM3-1.7B-Tenstorrent-Tensix

## Resumen
LFM3-1.7B-Tenstorrent-Tensix es una exportación cuantizada del modelo LiquidAI/LFM3-1.7B, realizada por Xylolabs para ejecutarse en aceleradores Tenstorrent (microarquitectura Tensix, chips Blackhole y Wormhole). El modelo original de 1.700 millones de parámetros se redistribuye en dos variantes (BFP8 y BFP4) empaquetadas en tiles nativos de 32x32, con embeddings y capas de normalización en BF16. Resuelve el problema de llevar un LLM de 1.7B a hardware de aceleración no-GPU con formatos de cuantización bloqueados (block floating point) específicos de Tensix.

La relevancia inmediata es que abre la inferencia local de un modelo multilingüe (17 idiomas) sobre una única chip Blackhole p300c con tasas de 86-103 tokens/s y consumos de 45-52 W. El repositorio ocupa 2,9 GB y se publica bajo la licencia LFM Open License v1.0 heredada del modelo base.

La cuantización viene acompañada de métricas de fidelidad frente al BF16 original (KL media y acuerdo top-1) y de un runner asociado (`tensix-runner`) que requiere `transformers >= 5.25.0`, lo que convierte esta ficha en una referencia útil para quien evalúa despliegues sobre infraestructura Tenstorrent.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer cuantizado (derivado de LiquidAI/LFM3-1.7B), exportado en tiles 32x32 para Tensix; embeddings y normalización en BF16 |
| Parámetros totales | 1.700 millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | BFP8 (9,64 bits/peso) y BFP4 (6,25 bits/peso); pesos empaquetados en tiles 32x32 |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (17 idiomas) |
| Licencia | LFM Open License v1.0 (etiqueta `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors empaquetados para Blackhole/Wormhole; BF16 en embeddings y normalización |

## Arquitectura y entrenamiento
El artefacto es una exportación de cuantización sobre LiquidAI/LFM3-1.7B, un transformer denso de 1.700 millones de parámetros. La cuantización se realiza con el pipeline `tensix-bfp-gptq` de Xylolabs (block floating point + GPTQ) y produce dos carpetas: `bfp8/` y `bfp4/`. Los pesos se almacenan en tiles nativos de 32x32 para que el kernel de Tensix los consuma sin reempaquetado en tiempo de ejecución; el embedding de tokens y las capas de normalización permanecen en BF16.

No hay información sobre datos de entrenamiento, uso de RLHF/DPO ni innovaciones de atención en la fuente. Sí se reportan métricas de fidelidad de la cuantización frente al BF16 de referencia: KL media de 0,001276 y acuerdo top-1 del 97,7% para BFP8; KL media de 0,084742 y acuerdo top-1 del 84,5% para BFP4. En la batería de 40 ítems, BFP8 iguala al BF16 (34/40) y BFP4 obtiene 33/40.

## Capacidades
- Generación de texto en 17 idiomas (inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso, polaco y árabe).
- Inferencia eficiente en hardware Tenstorrent Blackhole y Wormhole mediante tiles 32x32 nativos.
- Dos niveles de fidelidad: BFP8 (acuerdo top-1 97,7% frente a BF16) y BFP4 (acuerdo top-1 84,5%) para elegir entre calidad y huella.
- Compatibilidad con el stack `transformers >= 5.25.0` y con `tensix-runner`.
- Soporte de prompts y decodificación autoregresiva (batch 1 en las mediciones publicadas).
- Capacidades de tool calling, razonamiento, matemáticas o visión: no disponibles en la información proporcionada (el pipeline declarado es `text-generation`).

## Casos de uso
- Inferencia local en edge con baja potencia: con 44,6-52,0 W y 0,43-0,58 J/token, el modelo es apto para despliegues alimentados por PoE o energía solar donde no se puede instalar una GPU.
- Prototipado de aplicaciones multilingües sobre una sola chip Blackhole: los 17 idiomas soportados permiten cubrir mercados europeos y asiáticos con un único binario de pesos.
- Investigación sobre cuantización block floating point: las métricas KL y acuerdo top-1 permiten comparar fidelidad de BFP8 vs BFP4 frente a BF16 en un caso reproducible.
- Servicios de chat de baja concurrencia: con throughput de 84-103 tokens/s en batch 1 y contexto 4096 tokens observado en las pruebas, encaja en asistentes personales o intranet.
- Evaluación de la pila `tensix-runner` en pipelines de I+D: sirve como banco de pruebas para validar kernels de Tensix ilegales (en el sentido de no nativos) antes de portar modelos mayores.
- Prototipos con presupuesto de memoria limitado: el repo completo ocupa 2,9 GB y la variante BFP4 empaquetada pesa 1,350 GB, encajando en dispositivos de 4 GB de DRAM.
- Automatización de clasificación/extracción de texto en dominios multilingües, siempre que la tarea tolere la pérdida de fidelidad de BFP4 o se escoja BFP8.
- Formación técnica sobre despliegue en aceleradores no-GPU: el flujo documentado (`hf download` + `tensix-runner run`) sirve como ejemplo de onboarding reproducible.

## Benchmarks y rendimiento

Métricas de fidelidad de cuantización frente al BF16 original:

| Variante | Bits/peso | Tamaño empaquetado (GB) | KL media | Acuerdo top-1 | Aciertos (40 ítems) |
|---|---:|---:|---:|---:|---:|
| BFP8 | 9,64 | 2,083 | 0,001276 | 97,7% | 34/40 |
| BFP4 | 6,25 | 1,350 | 0,084742 | 84,5% | 33/40 |
| BF16 (referencia) | — | — | — | — | 34/40 |

Rendimiento en una chip Tenstorrent Blackhole p300c (batch 1, decodificación trazada, `--kernels`, reloj nominal, `ttnn 0.83.0`, media de 3 ejecuciones):

| Variante | Chips | pp512 (tokens/s) | tg128 d0 | d4096 | Sostenido | Consumo (W) | J/token | Greedy-32 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `bfp8` | 1 | 8.048 | 86,17 | 84,47 | 90,33 | 52,0 | 0,576 | 31+1/32 |
| `bfp4` | 1 | 8.384 | 97,79 | 95,65 | 103,47 | 44,6 | 0,431 | 31+1/32 |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- Inferencia en Tenstorrent Blackhole p300c: una chip por variante (BFP8 y BFP4), con ~52 W y ~44,6 W respectivamente en decodificación sostenida.
- Inferencia en Tenstorrent Wormhole: soportado según el empaquetado de tiles (32x32), sin métricas publicadas.
- VRAM/host: no aplica directamente; los pesos residen en DRAM de la chip Tensix. Tamaño del repo en disco: 2,9 GB.
- GPU consumer: no hay soporte documentado; el formato BFP/tile 32x32 no es compatible con kernels CUDA estándar. En una RTX 4090 habría que reconvertir a BF16 o GGUF, no cubierto en la fuente.
- Opciones de despliegue: `tensix-runner` (ejecución directa) y `transformers >= 5.25.0` para cargas auxiliares. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: pp512 entre 8.048 y 8.384 tokens/s; tg128 entre 86,17 y 97,79 tokens/s; contexto de 4.096 tokens entre 84,47 y 95,65 tokens/s; sostenido entre 90,33 y 103,47 tokens/s.
- Eficiencia energética: 0,576 J/token en BFP8 y 0,431 J/token en BFP4.

## Comparativa con modelos similares

| Modelo | Tipo / parámetros | Contexto | Rendimiento / fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Tenstorrent-Tensix (BFP8) | Transformer cuantizado, 1,7B | no disponible | KL 0,001276; acuerdo top-1 97,7% | LFM 1.0 | solo hardware Tenstorrent |
| LFM3-1.7B-Tenstorrent-Tensix (BFP4) | Transformer cuantizado, 1,7B | no disponible | KL 0,084742; acuerdo top-1 84,5% | LFM 1.0 | solo hardware Tenstorrent |
| LiquidAI/LFM3-1.7B (base) | Transformer denso, 1,7B | no disponible | referencia BF16 | LFM 1.0 | Hugging Face, amplia |
| Otros modelos de 1,7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de tamaño comparable (Gemma 2 2B, Qwen 2.5 1.5B, Llama 3.2 1B) no está disponible en la información proporcionada; no se conocen resultados empíricos de esta exportación frente a ellas.

## Limitaciones y advertencias
- La variante BFP4 pierde fidelidad de forma apreciable: KL media 0,084742 y acuerdo top-1 84,5%, frente a 0,001276 y 97,7% en BFP8. No es apta para tareas donde un único token incorrecto sea crítico.
- Solo se ejecuta en hardware Tenstorrent (Blackhole/Wormhole), lo que limita portabilidad y despliegue en clústeres GPU convencionales.
- No se dispone de datos sobre sesgos, tasas de alucinación ni evaluación de seguridad en la fuente.
- La licencia LFM Open License v1.0 se hereda sin cambios; las condiciones exactas para uso comercial no se detallan en la información proporcionada.
- El pipeline está declarado como `text-generation`; no hay evidencia de soporte documentado de tool calling, vision, audio o modo razonamiento en esta exportación.
- Requiere `transformers >= 5.25.0` y las versiones de `tensix-runner`/`tensix-kernels` del 17 de diciembre de 2026, lo que introduce fragilidad en pipelines reproducibles.
- El autor declara que es un proyecto comunitario no afiliado a Tenstorrent Inc.; la disponibilidad futura de kernels o runners no está garantizada por la marca.
- El contexto máximo no está documentado; las mediciones llegan hasta 4.096 tokens y no se puede inferir el límite real.
- El modelo es una cuantización sobre LFM3-1.7B; cualquier limitación del base (datos de entrenamiento, idiomas poco representados) se traslada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/lfm3-1.7b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: ./BENCHMARKS.md (en el repositorio)
- CSV de precisión por tamaño: ./accuracy-by-size.csv (en el repositorio)
- Licencia: ./LICENSE (en el repositorio)
- Aviso: ./NOTICE (en el repositorio)
- Página del modelo en Liquid: https://www.liquid.ai/blog/lfm3
- Documentación Liquid: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground Liquid: https://playground.liquid.ai/
- Consola Liquid: https://console.liquid.ai/dashboard
- Referencia arXiv: 2612.00514 (citada en las etiquetas)
