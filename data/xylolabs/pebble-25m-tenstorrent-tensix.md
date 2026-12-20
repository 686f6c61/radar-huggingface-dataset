# Xylolabs/Pebble-25M-Tenstorrent-Tensix

## Resumen

Pebble-25M-Tenstorrent-Tensix es una exportación cuantizada del modelo base basically-ai/Pebble-25M, un modelo de lenguaje autorregresivo híbrido de arquitectura Mamba2/Transformer de aproximadamente 25 millones de parámetros. Lo publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent, y su propósito es empaquetar los pesos en formatos de bloque (`bfloat8_b` y `bfloat4_b`) alineados con tiles para su uso en aceleradores Tenstorrent Tensix (Wormhole, Blackhole).

El modelo original combina bloques Mamba2 (modelos de espacio de estados) con bloques de atención en un patrón repetido 3:1, con 8 capas totales (6 Mamba2 y 2 de atención), dimensión oculta de 608 y una ventana de contexto de 2048 tokens. Se entrenó sobre unos 25.000 millones de tokens procedentes de FineWeb-Edu, DCLM, Cosmopedia-v2, FineMath-4+, FinePhrase y NPset, usando un optimizador dividido Muon + AdamW.

La relevancia de esta variante reside en que permite desplegar un modelo compacto de espacio de estados sobre hardware Tensix con cuantización de baja precisión (8 y 4,5 bits por peso en formato empaquetado), manteniendo una paridad de pesos muy alta con el checkpoint original (PCC medio de 0,999970 en bfp8 y 0,993770 en bfp4). Es un artefacto orientado a investigación y experimentación con hardware emergente, más que a producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 / Transformer (patrón 3 bloques Mamba2 : 1 bloque de atención), 8 capas (6 Mamba2, 2 atención) |
| Parametros totales | ~24.500.000 (25M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | `bfloat8_b` (bfp8-packed) y `bfloat4_b` (bfp4-packed), empaquetado por tiles; 14 matrices lineales cuantizadas |
| Idiomas soportados | No disponible (vocabulario BPE a nivel de byte de 2048 tokens, sin lista de idiomas declarada) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados (carpetas `bfp8-packed/` y `bfp4-packed/`), más pesos sin cuantizar para embeddings, normas, conv1d e `in_proj` no alineados a 32 |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido con bloques Mamba2 (SSM) y bloques de atención estándar en proporción 3:1, con dimensión oculta de 608, 8 capas y vocabulario de 2048 tokens mediante BPE a nivel de byte personalizado. El entrenamiento cubrió aproximadamente 25.000 millones de tokens con la siguiente composición: FineWeb-Edu (7,5B, 30%), DCLM (5B, 20%), Cosmopedia-v2 (3,75B, 15%), FineMath-4+ (3,75B, 15%), FinePhrase (3B, 12%) y NPset (2B, 8%). Se empleó un optimizador Muon para los pesos ocultos bidimensionales y AdamW para embeddings, normas y escalares, con pesos maestros en fp32 y autocast en bf16.

La contribución específica de esta variante es la cuantización tile-packed para Tensix: se cuantizan 14 matrices lineales (las de Mamba2 y atención alineadas a tiles de 32), mientras que embeddings (`wte`, `lm_head`), normas, pesos de conv1d y las capas `in_proj` de Mamba2 no alineadas a 32 permanecen sin cuantizar. La paridad en espacio de pesos frente al checkpoint original, medida en CPU con PyTorch 2.15.0, es de PCC mínimo 0,999926 y medio 0,999970 con error relativo L2 medio de 0,00770 para bfp8, y PCC mínimo 0,992845 y medio 0,993770 con error relativo L2 medio de 0,11131 para bfp4. El repositorio incluye herramientas de verificación y desempaquetado (`tensix-bfp-gptq`).

## Capacidades

- Generación de texto autorregresiva en inglés (el corpus de entrenamiento es mayoritariamente anglófono).
- Razonamiento básico de sentido común y comprensión lectora elemental, limitado por el tamaño de 25M de parámetros.
- Aritmética simple (evaluada en ArithMark-2.0 y ArithMark-3.0).
- Modelado de secuencias con ventana de contexto de 2048 tokens.
- Capacidad de ejecución sobre aceleradores Tenstorrent Tensix mediante pesos empaquetados en bfloat8_b y bfloat4_b.
- No dispone de soporte declarado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües no declaradas; el vocabulario de 2048 tokens y el dataset sugieren un alcance muy restringido fuera del inglés.

## Casos de uso

- Investigación en cuantización para hardware Tensix: el modelo sirve como banco de pruebas para validar el pipeline `tensix-bfp-gptq` (verificación, desempaquetado y comparación de paridad de pesos) antes de aplicar la técnica a modelos mayores.
- Prototipado de inferencia híbrida SSM/atención en entornos académicos: permite estudiar el comportamiento de bloques Mamba2 combinados con atención en un modelo pequeño y entrenable en recursos modestos.
- Experimentos de destilación o fine-tuning sobre modelos compactos: con 25M de parámetros y licencia Apache-2.0, es viable reentrenarlo o adaptarlo en una única GPU consumer para tareas de dominio muy acotado.
- Evaluación comparativa de formatos bfp8 frente a bfp4: el repositorio publica métricas de paridad por subsistema que permiten medir el impacto de la precisión de 4,5 bits en la calidad de representación.
- Educación y demostraciones sobre modelos de espacio de estados: su tamaño reducido y su código de arquitectura personalizado lo hacen adecuado para explicar el funcionamiento interno de Mamba2 y la atención híbrida.
- Generación de texto de baja latencia en dispositivos con aceleradores Tenstorrent: el empaquetado por tiles está pensado para ejecutarse directamente en Wormhole o Blackhole en escenarios de prototipo.
- Base para modelos de chat o ajuste instruccional: existe una variante "Pebble-25M Chat" en los benchmarks del modelo original, lo que indica que el checkpoint base puede adaptarse a conversación con recursos limitados.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al modelo base Pebble-25M (evaluación zero-shot de opción múltiple, sin fine-tuning específico de tarea). No se han publicado resultados de benchmarks específicos para la variante cuantizada Tenstorrent; solo métricas de paridad en espacio de pesos.

| Benchmark | Pebble-25M | Pebble-25M Chat | Pebble-10M | BananaMind-2-Mini | Random |
|---|---:|---:|---:|---:|---:|
| PIQA | 59,25% | 53,37% | 58,43% | 59,63% | 50,00% |
| ARC-Easy | 38,17% | 26,68% | 37,29% | 39,86% | 25,00% |
| ARC-Challenge | 18,60% | 19,62% | 18,60% | 25,68% | 25,00% |
| HellaSwag | 27,62% | 25,63% | 26,81% | 29,72% | 25,00% |
| ArithMark-2.0 | 27,60% | 26,20% | 27,64% | 27,52% | 25,00% |
| ArithMark-3.0 | 33,80% | 28,80% | 32,80% | 34,90% | 25,00% |

Notas de evaluación: PIQA, ARC-Easy, ARC-Challenge y HellaSwag se evaluaron en sus splits de test; ArithMark-2.0 y ArithMark-3.0 se evaluaron en train por falta de test adecuado.

Paridad de pesos de la variante cuantizada frente al checkpoint original (CPU, PyTorch 2.15.0):

| Carpeta | Tamano | Matrices empaquetadas | PCC minimo | PCC medio | Rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| bfp8-packed | 63,98 MB | 14 | 0,999926 | 0,999970 | 0,00770 |
| bfp4-packed | 57,32 MB | 14 | 0,992845 | 0,993770 | 0,11131 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint original en fp32 ocupa aproximadamente 100 MB (25M parámetros × 4 bytes); en bf16 unos 50 MB. Los pesos empaquetados ocupan 63,98 MB (bfp8) y 57,32 MB (bfp4). La VRAM total necesaria en GPU es inferior a 1 GB incluyendo activaciones y caché.
- GPU recomendadas: el modelo original requiere CUDA/Triton para los kernels de Mamba2 y recomienda GPU Ampere o superior (por ejemplo RTX 30/40, A100, H100). La variante Tensix está destinada a aceleradores Tenstorrent Wormhole y Blackhole.
- Cabe en cualquier GPU consumer con más de 1 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.) para la versión original; la variante empaquetada requiere el runtime de Tenstorrent o el desempaquetado previo con `tensix-bfp-gptq`.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y las dependencias `causal-conv1d` y `mamba-ssm`; para los pesos empaquetados, el CLI `python -m tensix_bfp.packed verify/unpack` del repositorio `tensix-bfp-gptq`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pebble-25M-Tenstorrent-Tensix | ~25M | 2048 | Híbrida Mamba2/Transformer | Apache-2.0 | Hugging Face (repo comunitario) |
| Pebble-25M (base) | ~25M | 2048 | Híbrida Mamba2/Transformer | Apache-2.0 | Hugging Face (basically-ai) |
| Pebble-10M | ~10M | No disponible | Híbrida Mamba2/Transformer | No disponible | Hugging Face (basically-ai) |
| BananaMind-2-Mini | No disponible | No disponible | No disponible | No disponible | No disponible |

En los benchmarks publicados, BananaMind-2-Mini supera ligeramente a Pebble-25M en PIQA, ARC-Easy, ARC-Challenge, HellaSwag y ArithMark-3.0, mientras que Pebble-25M y Pebble-10M obtienen resultados muy próximos entre sí en ArithMark-2.0. La variante Tensix se distingue del resto por su empaquetado específico para hardware Tenstorrent y por la licencia Apache-2.0 heredada del modelo base.

## Limitaciones y advertencias

- Tamaño muy reducido (25M de parámetros): la calidad de generación es propia de un modelo de investigación, con resultados en benchmarks apenas por encima del azar en varias tareas (ARC-Challenge 18,60% frente a 25% aleatorio; HellaSwag 27,62% frente a 25%).
- Riesgo alto de alucinación y de texto incoherente en generaciones largas, especialmente fuera de dominios vistos en el entrenamiento.
- Ventana de contexto limitada a 2048 tokens, insuficiente para documentos extensos o conversaciones multi-turno largas.
- Vocabulario de solo 2048 tokens (BPE a nivel de byte): la tokenización es ineficiente y el soporte multilingüe no está garantizado ni documentado.
- La variante empaquetada requiere herramientas específicas (`tensix-bfp-gptq`) y, para su uso en GPU, el desempaquetado previo; no es un checkpoint directamente cargable en `transformers` sin ese paso.
- El modelo base exige `trust_remote_code=True` y kernels CUDA/Triton (`causal-conv1d`, `mamba-ssm`), lo que introduce dependencias de compilación y limita su portabilidad.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha empresa.
- Aunque la licencia Apache-2.0 permite uso comercial, la calidad del modelo lo hace inadecuado para aplicaciones en producción sin validación exhaustiva.
- No hay información sobre sesgos específicos, datos de evaluación de seguridad ni resultados de benchmarks de la versión cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Pebble-25M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/basically-ai/Pebble-25M
- Revisión del checkpoint base citada: https://huggingface.co/basically-ai/Pebble-25M/tree/9abce57d0017d9eb2f344579edf7bd09a61e6b0f
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks del repositorio: https://github.com/XylolabsInc/tensix-bfp-gptq/blob/main/BENCHMARKS.md (referenciado como BENCHMARKS.md)
- Informe de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq/blob/main/quant_report.json (referenciado como quant_report.json)
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
