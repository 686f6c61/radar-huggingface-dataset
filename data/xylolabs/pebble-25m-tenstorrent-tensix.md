# Xylolabs/Pebble-25M-Tenstorrent-Tensix

## Resumen

Pebble-25M-Tenstorrent-Tensix es una exportación cuantizada en formato *tile-packed* para la arquitectura Tensix de Tenstorrent del modelo base basically-ai/Pebble-25M, un modelo de lenguaje autorregresivo híbrido de tipo Mamba2/Transformer de aproximadamente 25 millones de parámetros. Lo publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y su propósito es ofrecer pesos empaquetados en `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4) listos para su uso en aceleradores Tensix (Wormhole/Blackhole), además de servir como referencia de cuantización de bajo nivel para modelos pequeños.

El modelo base combina bloques Mamba2 con bloques de atención en un patrón repetitivo 3:1 (6 bloques Mamba2 y 2 de atención, 8 capas en total, dimensión oculta 608) y una longitud de contexto de 2048 tokens. Se entrenó sobre unos 25.000 millones de tokens de un subconjunto de FineWeb-Edu, DCLM, Cosmopedia-v2, FineMath-4+, FinePhrase y NPset, con un esquema de optimización mixto Muon + AdamW.

Su relevancia radica en dos factores: por un lado, es un ejemplo práctico de cuantización específica para hardware (formatos bfp8/bfp4 alineados a *tiles* de Tensix, con matrices no cuantizadas cuando no están alineadas a 32); por otro, permite validar flujos de despliegue en aceleradores Tenstorrent con un modelo de huella mínima (63,98 MB en bfp8 y 57,32 MB en bfp4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 / Transformer (patrón 3:1, 6 bloques Mamba2 y 2 de atención) |
| Parametros totales | ~24.500.000 (25M); el export reporta 26M en la descripción del repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | bfp8 (`bfloat8_b`, tile-packed) y bfp4 (`bfloat4_b`, tile-packed, ~4,5 bits); pesos no cuantizados para embeddings, norms, conv1d e `in_proj` no alineados a 32 |
| Idiomas soportados | No disponible (vocabulario BPE a nivel de byte de 2.048 tokens, sin lista de idiomas declarada) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp8-packed/` y `bfp4-packed/`; el repo ocupa 0,1 GB |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida que intercala bloques Mamba2 (state-space model) con bloques de atención Transformer en proporción 3:1. Consta de 8 capas (6 Mamba2 y 2 de atención), dimensión oculta de 608 y un vocabulario de 2.048 tokens mediante un BPE a nivel de byte personalizado. El entrenamiento se realizó con pesos maestros en fp32 y autocast en bf16, usando Muon para las matrices ocultas 2D y AdamW para embeddings, normas y escalares. Se procesaron aproximadamente 25.000 millones de tokens distribuidos así: FineWeb-Edu (30%, 7,5B), DCLM (20%, 5B), Cosmopedia-v2 (15%, 3,75B), FineMath-4+ (15%, 3,75B), FinePhrase (12%, 3B) y NPset (8%, 2B). No se menciona RLHF ni DPO en la información disponible.

La exportación de Xylolabs aplica cuantización post-entrenamiento específica para Tensix sobre 14 matrices lineales alineadas a *tiles* (las correspondientes a Mamba2 y atención). Las matrices que no cumplen la alineación de 32 (como ciertas `in_proj` de Mamba2), junto con embeddings (`wte`, `lm_head`), normas y pesos de `conv1d`, permanecen sin cuantizar. La verificación de paridad en espacio de pesos frente al checkpoint original se midió en CPU con PyTorch 2.15.0: en bfp8, PCC mínimo de 0,999926 y rel-L2 medio de 0,00770; en bfp4, PCC mínimo de 0,992845 y rel-L2 medio de 0,11131.

## Capacidades

- Generación de texto autorregresiva en inglés y otros idiomas presentes en los datasets de entrenamiento (no se declara lista oficial de idiomas).
- Razonamiento básico y tareas de sentido común a escala de modelo pequeño (PIQA, ARC, HellaSwag evaluados en zero-shot multiple-choice).
- Aritmética elemental evaluada con ArithMark-2.0 y ArithMark-3.0.
- Modelado de secuencias largas hasta 2048 tokens gracias a los bloques Mamba2, con coste de atención reducido.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.
- Compatible con la librería `transformers` mediante `trust_remote_code=True` (código de arquitectura personalizado).
- Exportación con pesos empaquetados para el formato Tensix `bfloat8_b` y `bfloat4_b`.

## Casos de uso

- Investigación en cuantización específica para hardware: usar las carpetas `bfp8-packed/` y `bfp4-packed/` como referencia reproducible para validar pipelines de cuantización Tensix con métricas de paridad en espacio de pesos (PCC y rel-L2) frente al checkpoint original.
- Despliegue en aceleradores Tenstorrent (Wormhole/Blackhole): cargar los pesos empaquetados directamente en el runtime de Tensix para ejecutar inferencia de texto con un modelo de 25M parámetros y huella inferior a 65 MB.
- Pruebas de extremo a extremo en pipelines de CI para kernels Mamba2 y atención: el modelo, al ser pequeño y tener una arquitectura híbrida, sirve para validar kernels CUDA/Triton y kernels Tensix sin necesidad de GPUs de gran memoria.
- Prototipado educativo de modelos híbridos SSM/Transformer: estudiar cómo se comporta un patrón 3:1 Mamba2:atención con 8 capas y vocabulario reducido en tareas de lenguaje acotadas.
- Evaluación comparativa de precisión numérica: medir el impacto de bf8 frente a bf4 en tareas de generación y en benchmarks como PIQA o ARC-Easy, usando los informes `BENCHMARKS.md` y `quant_report.json` como base.
- Generación de texto en entornos con restricciones fuertes de memoria (edge, dispositivos embebidos con runtime compatible): el modelo cabe en menos de 65 MB en bfp8 y 57 MB en bfp4, lo que permite ejecutarlo en dispositivos con muy poca RAM.
- Base para experimentos de ajuste fino ligero: al estar bajo licencia Apache-2.0 y con pesos abiertos, se puede partir de él para tareas específicas de dominio muy acotadas.

## Benchmarks y rendimiento

Resultados publicados para el modelo base Pebble-25M (evaluación zero-shot multiple-choice, sin fine-tuning específico de tarea):

| Benchmark | Pebble-25M | Pebble-25M Chat | Pebble-10M | BananaMind-2-Mini | Random |
|---|---:|---:|---:|---:|---:|
| PIQA | 59,25% | 53,37% | 58,43% | 59,63% | 50,00% |
| ARC-Easy | 38,17% | 26,68% | 37,29% | 39,86% | 25,00% |
| ARC-Challenge | 18,60% | 19,62% | 18,60% | 25,68% | 25,00% |
| HellaSwag | 27,62% | 25,63% | 26,81% | 29,72% | 25,00% |
| ArithMark-2.0 | 27,60% | 26,20% | 27,64% | 27,52% | 25,00% |
| ArithMark-3.0 | 33,80% | 28,80% | 32,80% | 34,90% | 25,00% |

Notas de evaluación: PIQA, ARC-Easy, ARC-Challenge y HellaSwag se evaluaron en sus respectivos splits de test; ArithMark-2.0 y ArithMark-3.0 se evaluaron en el split de entrenamiento por falta de un split de test adecuado.

Paridad de pesos de la exportación cuantizada (CPU, PyTorch 2.15.0, frente al checkpoint upstream, 14 matrices empaquetadas):

| Carpeta | Tamano | Matrices empaquetadas | Min weight PCC | Mean weight PCC | Mean rel-L2 |
|---|---:|---:|---:|---:|---:|
| Xylolabs BFP8 `bfp8-packed/` | 63,98 MB | 14 | 0,999926 | 0,999970 | 0,00770 |
| Xylolabs BFP4 `bfp4-packed/` | 57,32 MB | 14 | 0,992845 | 0,993770 | 0,11131 |

No se han publicado resultados de benchmarks de tarea (PIQA, ARC, etc.) específicamente para las versiones cuantizadas bfp8/bfp4 en la información disponible; solo se reportan métricas de paridad en espacio de pesos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~25M parámetros; en bf16 ocupa ~50 MB de pesos, en bfp8 ~64 MB y en bfp4 ~57 MB empaquetados. Sumando estados de Mamba2, caché y overhead del runtime, la inferencia cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: para ejecutar la implementación de referencia (CUDA/Triton) se recomiendan GPUs Ampere o superiores (RTX 30xx, RTX 40xx, A100, H100). Para la versión Tensix, aceleradores Tenstorrent Wormhole o Blackhole.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~1 GB de VRAM, incluidas GTX 16xx, RTX 20xx, RTX 30xx y RTX 40xx.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y dependencias `causal-conv1d` y `mamba-ssm`; para Tensix, el runtime de Tenstorrent más el flujo `tensix-bfp-gptq` para verificar y desempaquetar. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Pebble-25M (base) | ~24,5M | 2048 | Híbrida Mamba2/Transformer 3:1 | Apache-2.0 | Hugging Face |
| Pebble-25M-Tenstorrent-Tensix (este) | ~24,5M (26M según repo) | 2048 | Híbrida Mamba2/Transformer, pesos bfp8/bfp4 | Apache-2.0 | Hugging Face |
| Pebble-10M | ~10M | No disponible | Híbrida Mamba2/Transformer | No disponible | Hugging Face (referenciado en benchmarks) |
| BananaMind-2-Mini | No disponible | No disponible | No disponible | No disponible | Referenciado en benchmarks |

En los benchmarks publicados, Pebble-25M supera a Pebble-10M en PIQA (59,25% frente a 58,43%) y en ArithMark-3.0 (33,80% frente a 32,80%), mientras que BananaMind-2-Mini obtiene mejores resultados en PIQA, ARC-Easy, ARC-Challenge, HellaSwag y ArithMark-3.0. En ArithMark-2.0 los tres modelos están muy próximos (~27,5%). No se dispone de datos de contexto, licencia ni arquitectura de BananaMind-2-Mini en la información proporcionada.

## Limitaciones y advertencias

- Modelo muy pequeño (25M parámetros): su rendimiento en tareas de sentido común y razonamiento está cerca del azar en varios benchmarks (ARC-Challenge 18,60%, HellaSwag 27,62%), por lo que no es adecuado para aplicaciones de producción que requieran calidad lingüística alta.
- Riesgo elevado de alucinación y de generación incoherente en contextos largos o dominios especializados, dado el tamaño y el vocabulario reducido (2.048 tokens).
- La cuantización bfp4 introduce una degradación notable en paridad de pesos (rel-L2 medio de 0,11131 frente a 0,00770 en bfp8); no se han publicado evaluaciones de tarea para las versiones cuantizadas, por lo que el impacto real en calidad no está medido.
- La implementación de referencia de Mamba2 depende de kernels CUDA/Triton y está pensada para GPU Ampere o superior; no se garantiza su funcionamiento en CPU ni en otras plataformas sin adaptación.
- Requiere `trust_remote_code=True` para cargar tokenizer y modelo, lo que implica ejecutar código personalizado del repositorio; conviene auditar dicho código antes de usarlo en producción.
- La exportación Tensix es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache-2.0: permite uso comercial con atribución y conservación de avisos; no se declara lista de idiomas soportados, por lo que el multilingüismo no está garantizado.
- La model card original aparece truncada en la sección de uso (bloque de código incompleto), por lo que no se dispone del ejemplo completo de generación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Pebble-25M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/basically-ai/Pebble-25M
- Revisión concreta del modelo base: https://huggingface.co/basically-ai/Pebble-25M/tree/9abce57d0017d9eb2f344579edf7bd09a61e6b0f
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/pebble-25m-tenstorrent-tensix/
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks de la exportación: https://huggingface.co/Xylolabs/Pebble-25M-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Informe de cuantización: https://huggingface.co/Xylolabs/Pebble-25M-Tenstorrent-Tensix/blob/main/quant_report.json
- Manifiesto: https://huggingface.co/Xylolabs/Pebble-25M-Tenstorrent-Tensix/blob/main/MANIFEST
- Licencia: https://huggingface.co/Xylolabs/Pebble-25M-Tenstorrent-Tensix/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/Pebble-25M-Tenstorrent-Tensix/blob/main/NOTICE
