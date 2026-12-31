# Xylolabs/Pebble-10M-Chat-Tenstorrent-Tensix

## Resumen

Pebble-10M-Chat-Tenstorrent-Tensix es una exportación cuantizada del modelo de chat basically-ai/Pebble-10M-Chat, publicada por Xylolabs. No es un modelo nuevo: es un empaquetado de los pesos en formatos `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4) con disposición en mosaicos (tile packing) pensada para los aceleradores Tensix de Tenstorrent. El modelo subyacente es un híbrido Mamba2/Transformer de aproximadamente 10-11 millones de parámetros, con 8 capas, dimensión oculta de 384 y una ventana de contexto de 512 tokens.

El interés de esta ficha radica en que muestra un caso de cuantización extrema (hasta 4,5 bits por peso) sobre un modelo muy pequeño, orientado a hardware de inferencia de bajo consumo. El repositorio ocupa apenas 0,1 GB y las carpetas empaquetadas pesan entre 26 y 29 MB, lo que permite ejecutar el modelo en entornos muy restringidos. Es relevante como ejemplo de flujo de cuantización específico para hardware y de cómo se documenta la paridad de pesos frente al checkpoint original.

La licencia es Apache-2.0, heredada del modelo base, y el proyecto se declara independiente, sin afiliación con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 / Transformer (patrón 3 bloques Mamba2 : 1 bloque de atención) |
| Parametros totales | ~10-11 millones (10M según el modelo base; 11M según la model card de la exportación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | `bfloat8_b` (bfp8-packed) y `bfloat4_b` (bfp4-packed, ~4,5 bits); pesos no cuantizados en embeddings, normas, conv1d e `in_proj` no alineados a 32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors empaquetados en mosaicos Tensix (carpetas `bfp8-packed/` y `bfp4-packed/`), desempacables a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base es un híbrido autoregresivo que alterna bloques de espacio de estados (Mamba2) y bloques de atención con un patrón repetido de 3:1. Consta de 8 capas en total (6 Mamba2 y 2 de atención), dimensión oculta de 384 y un vocabulario de 2.048 tokens con BPE a nivel de byte personalizado. Se entrenó con precisión fp32 en los pesos maestros y autocast en bf16, usando un optimizador dividido: Muon para las matrices ocultas 2D y AdamW para embeddings, normas y escalares.

El preentrenamiento consumió aproximadamente 25.000 millones de tokens procedentes de FineWeb-Edu (30%), DCLM (20%), Cosmopedia-v2 (15%), FineMath-4+ (15%), FinePhrase (12%) y NPset (8%). Después se aplicó un ajuste supervisado (SFT) con 250 millones de tokens procedentes de smol-smoltalk. La model card no menciona RLHF ni DPO.

La exportación de Xylolabs cuantiza 14 matrices lineales alineadas a mosaicos (Mamba2 y atención), dejando sin cuantizar los embeddings (`wte`, `lm_head`), las normas, los pesos de conv1d y las capas `in_proj` de Mamba2 no alineadas a 32. La paridad de pesos frente al checkpoint original, medida en CPU con PyTorch 2.15.0, es de PCC mínimo 0,999930 y rel-L2 medio 0,00773 para bfp8, y PCC mínimo 0,992567 y rel-L2 medio 0,11316 para bfp4.

## Capacidades

- Generación de texto autoregresiva en modo chat, con un modelo ajustado mediante SFT.
- Razonamiento y aritmética básica, aunque con rendimiento cercano al azar según los benchmarks publicados.
- Capacidad multilingüe: no disponible; el vocabulario de 2.048 tokens sugiere un alcance muy limitado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución en hardware Tenstorrent Tensix mediante pesos empaquetados en mosaicos bfp8/bfp4.

## Casos de uso

- Prototipado de pipelines de cuantización para hardware Tenstorrent: el repositorio sirve para validar el flujo `verify`/`unpack` de `tensix-bfp-gptq` y medir la degradación de pesos entre bfp8 y bfp4 antes de portar modelos mayores.
- Experimentación educativa con arquitecturas híbridas Mamba2/Transformer: al tener solo 8 capas y 384 de dimensión oculta, permite inspeccionar el patrón 3:1 y el efecto de la cuantización en un modelo manejable.
- Inferencia en dispositivos de recursos muy limitados: con 26-29 MB empaquetados, cabe en entornos con poca memoria y sin GPU dedicada, siempre que se disponga de soporte para el formato Tensix o se desempaquete a BF16.
- Generación de texto corto y completado de plantillas: la ventana de 512 tokens y el ajuste SFT permiten tareas de continuación breve en aplicaciones de demostración.
- Banco de pruebas de evaluación zero-shot: los benchmarks publicados (PIQA, ARC, HellaSwag, ArithMark) permiten reproducir la evaluación de un modelo de 10M como línea base.
- Investigación sobre vocabularios reducidos: el BPE de 2.048 tokens a nivel de byte es útil para estudiar el compromiso entre tamaño de vocabulario y calidad en modelos pequeños.

## Benchmarks y rendimiento

Resultados publicados en la model card del modelo base (evaluación zero-shot de opción múltiple):

| Benchmark | Precisión | Línea base aleatoria |
|---|---|---|
| PIQA | 51,41% | 50,00% |
| ARC-Easy | 26,09% | 25,00% |
| ARC-Challenge | 20,22% | 25,00% |
| HellaSwag | 25,30% | 25,00% |
| ArithMark-2.0 | 27,28% | 25,00% |
| ArithMark-3.0 | 27,50% | 25,00% |

Notas de evaluación: PIQA, ARC-Easy, ARC-Challenge y HellaSwag se evaluaron en sus splits de test; ArithMark-2.0 y ArithMark-3.0 se evaluaron en train por falta de split de test adecuado. Los resultados son prácticamente indistinguibles del azar, lo que es coherente con un modelo de 10M parámetros.

Paridad de pesos de la exportación cuantizada frente al checkpoint original:

| Carpeta | Tamano | Matrices empaquetadas | PCC minimo | PCC medio | rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| bfp8-packed | 28,82 MB | 14 | 0,999930 | 0,999969 | 0,00773 |
| bfp4-packed | 26,17 MB | 14 | 0,992567 | 0,993568 | 0,11316 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~10-11M parámetros en BF16 el modelo ocupa del orden de decenas de MB, y las carpetas cuantizadas pesan 26-29 MB.
- GPU recomendadas: el modelo base indica que la implementación de Mamba2 usa kernels CUDA/Triton y recomienda GPU Ampere o superior. Para la exportación Tensix se requiere hardware Tenstorrent (Tensix, Blackhole, Wormhole) o desempaquetar a BF16.
- Cabe en GPU de consumo: sí, por tamaño; la model card del base recomienda Ampere o superior por los kernels.
- Opciones de despliegue: `tensix-bfp-gptq` para verificar y desempaquetar; `transformers` con `trust_remote_code` para el modelo base; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. Como referencia interna, la propia exportación ofrece dos variantes:

| Variante | Tamano | Precision efectiva | PCC medio | rel-L2 medio |
|---|---:|---|---:|---:|
| bfp8-packed | 28,82 MB | 8 bits | 0,999969 | 0,00773 |
| bfp4-packed | 26,17 MB | ~4,5 bits | 0,993568 | 0,11316 |

La diferencia de tamaño entre ambas es de solo 2,65 MB, mientras que la degradación de pesos crece de forma notable en bfp4.

## Limitaciones y advertencias

- Rendimiento cercano al azar en todos los benchmarks publicados: no es apto para tareas de razonamiento, conocimiento o generación de calidad en producción.
- Ventana de contexto de solo 512 tokens, insuficiente para conversaciones multi-turno largas o documentos.
- Vocabulario de 2.048 tokens: cobertura lingüística muy limitada; los idiomas soportados no están documentados.
- Riesgo alto de alucinación y de texto incoherente por el tamaño del modelo.
- La cuantización bfp4 introduce un error rel-L2 medio de 0,11316, muy superior al de bfp8 (0,00773); para aplicaciones sensibles conviene usar bfp8 o desempaquetar a BF16.
- Los pesos están empaquetados en formato Tensix: no se cargan directamente en `transformers` sin desempaquetar con `tensix-bfp-gptq`.
- El modelo base requiere `trust_remote_code` por usar código de arquitectura personalizado y kernels CUDA/Triton.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso de licencia y el archivo NOTICE con la revisión de origen y las modificaciones.
- Proyecto independiente sin afiliación con Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que implica poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pebble-10M-Chat-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/basically-ai/Pebble-10M-Chat
- Revisión del modelo base: https://huggingface.co/basically-ai/Pebble-10M-Chat/tree/112b13b067bfeb37cd8d3cb0d108135aa8071bc2
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/pebble-10m-chat-tenstorrent-tensix/
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Documentación de benchmarks de la exportación: BENCHMARKS.md, quant_report.json y MANIFEST (en el repositorio de Hugging Face)
