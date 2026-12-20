# Xylolabs/Pebble-25M-Chat-Tenstorrent-Tensix

## Resumen

Pebble-25M-Chat-Tenstorrent-Tensix es una exportacion cuantizada en formato tile-packed para aceleradores Tenstorrent Tensix del modelo de chat Pebble-25M-Chat, desarrollado originalmente por basically-ai y empaquetado por Xylolabs. Se trata de un modelo autoregresivo hibrido Mamba2/Transformer de aproximadamente 25 millones de parametros, con 8 capas (6 bloques Mamba2 y 2 de atencion) y dimension oculta de 608, pensado para entornos de computo muy limitado.

El repositorio no contiene un modelo nuevo, sino los pesos del checkpoint base (`a0ab3a2ea0b8`) reorganizados en tiles y cuantizados a `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4) para su ejecucion sobre hardware Tensix (Blackhole y Wormhole). Cubre 14 matrices lineales alineadas a tile de las capas Mamba2 y de atencion; embeddings (`wte`, `lm_head`), normalizaciones, pesos conv1d y las capas `in_proj` de Mamba2 no alineadas a 32 quedan sin cuantizar.

Su relevancia es doble: por un lado, demuestra un flujo de cuantizacion especifico para Tensix con verificacion de paridad en espacio de pesos; por otro, sirve como referencia para ejecutar modelos hibridos SSM/atencion de muy bajo parametraje en hardware no-GPU. La licencia es Apache-2.0, igual que el modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 / Transformer (patron 3 bloques Mamba2 : 1 bloque de atencion) |
| Parametros totales | ~25 M (la model card indica 26 M en la descripcion del export) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | `bfloat8_b` (bfp8-packed) y `bfloat4_b` (bfp4-packed), formato tile-packed para Tensix |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors tile-packed (carpetas `bfp8-packed/` y `bfp4-packed/`), requiere `tensix-bfp-gptq` para verificar y desempaquetar |
| Capas | 8 (6 Mamba2, 2 atencion) |
| Dimension oculta | 608 |
| Vocabulario | 2048 (BPE a nivel de byte, personalizado) |
| Tamano del repo | 0.1 GB (bfp8-packed: 59,00 MB; bfp4-packed: 52,34 MB) |
| Modelo base | basically-ai/Pebble-25M-Chat (revision `a0ab3a2ea0b8`) |

## Arquitectura y entrenamiento

El modelo base combina bloques de espacio de estados Mamba2 con bloques de atencion en una proporcion 3:1 repetida, con 608 dimensiones ocultas y 8 capas totales. El entrenamiento previo se realizo sobre aproximadamente 25 000 millones de tokens extraidos de FineWeb-Edu (30%), DCLM (20%), Cosmopedia-v2 (15%), FineMath-4+ (15%), FinePhrase (12%) y NPset (8%). El optimizador empleado fue una division personalizada de Muon (para pesos bidimensionales ocultos) y AdamW (para embeddings, normalizaciones y escalares), con pesos maestros en fp32 y autocast en bf16.

Sobre el modelo base se aplico un ajuste supervisado (SFT) con aproximadamente 250 millones de tokens procedentes del dataset smol-smoltalk de HuggingFaceTB, dando lugar a la variante Chat. La innovacion de este repositorio concreto no esta en la arquitectura sino en el empaquetado: Xylolabs reorganiza 14 matrices lineales en tiles compatibles con Tensix y las cuantiza a formatos de bloque bfp8 y bfp4, manteniendo sin cuantizar las capas no alineadas a 32 y los componentes de embedding y normalizacion. La verificacion de paridad en espacio de pesos frente al checkpoint original reporta un PCC minimo de 0,999925 y rel-L2 medio de 0,00770 para bfp8, y un PCC minimo de 0,992846 y rel-L2 medio de 0,11131 para bfp4.

## Capacidades

- Generacion de texto autoregresiva en modo chat (tras el SFT sobre smol-smoltalk).
- Razonamiento de baja complejidad y respuesta a instrucciones basicas, limitado por el tamano de 25 M de parametros.
- Aritmetica elemental y tareas de sentido comun evaluadas en benchmarks de opcion multiple (ArithMark, PIQA, ARC, HellaSwag).
- Procesamiento de contexto de hasta 2048 tokens, adecuado para conversaciones cortas o tareas de un solo turno.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de modo de razonamiento explicito ni de etiquetas think.
- No tiene capacidades de vision, audio ni multimodalidad.
- Capacidades multilingues: no disponibles (no se declaran idiomas soportados; el vocabulario de 2048 tokens con BPE a nivel de byte sugiere un alcance muy restringido, probablemente centrado en ingles).

## Casos de uso

- Prototipado de inferencia en aceleradores Tenstorrent: el export permite validar pipelines de ejecucion sobre Blackhole o Wormhole con pesos bfp8/bfp4 sin necesidad de reentrenar, usando `tensix-bfp-gptq` para verificar y desempaquetar antes de desplegar.
- Pruebas de cuantizacion y paridad numerica: util como banco de pruebas para medir el impacto de bfp8 frente a bfp4 en un modelo hibrido SSM/atencion, comparando PCC y rel-L2 en espacio de pesos con el checkpoint original.
- Educacion e investigacion sobre arquitecturas hibridas Mamba2/Transformer: con 25 M de parametros y 8 capas, el modelo es lo bastante pequeno para estudiar el comportamiento de bloques SSM frente a atencion en un entorno controlado.
- Generacion de texto en dispositivos de recursos muy limitados: el modelo cabe en menos de 60 MB en bfp8 y 52 MB en bfp4, lo que permite ejecutarlo en memoria reducida siempre que se disponga de soporte para el formato tile-packed.
- Evaluacion de pipelines de chat con SFT: sirve para comprobar el efecto de un ajuste supervisado de 250 M de tokens sobre un modelo base de 25 M, comparando las metricas de Pebble-25M frente a Pebble-25M Chat.
- Integracion en flujos de CI para validacion de exports: el repositorio incluye scripts de verificacion (`python -m tensix_bfp.packed verify`) que pueden incorporarse a un pipeline para asegurar que los pesos empaquetados mantienen la paridad esperada tras cambios en el proceso de cuantizacion.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base y a la variante Chat en evaluacion zero-shot de opcion multiple. No se han publicado resultados especificos del export Tensix en la informacion disponible.

| Benchmark | Pebble-25M | Pebble-25M Chat | Pebble-10M | BananaMind-2-Mini | Random |
|---|---:|---:|---:|---:|---:|
| PIQA | 59,25% | 53,37% | 58,43% | 59,63% | 50,00% |
| ARC-Easy | 38,17% | 26,68% | 37,29% | 39,86% | 25,00% |
| ARC-Challenge | 18,60% | 19,62% | 18,60% | 25,68% | 25,00% |
| HellaSwag | 27,62% | 25,63% | 26,81% | 29,72% | 25,00% |
| ArithMark-2.0 | 27,60% | 26,20% | 27,64% | 27,52% | 25,00% |
| ArithMark-3.0 | 33,80% | 28,80% | 32,80% | 34,90% | 25,00% |

Notas de evaluacion: PIQA, ARC-Easy, ARC-Challenge y HellaSwag se evaluaron en sus splits de test; ArithMark-2.0 y ArithMark-3.0 se evaluaron en train por falta de split de test adecuado. Los resultados son de opcion multiple zero-shot.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo ocupa 59,00 MB en bfp8-packed y 52,34 MB en bfp4-packed; el checkpoint sin cuantizar ronda los 50-100 MB en bf16, por lo que la huella de memoria es minima.
- GPU recomendadas: la model card del modelo base indica que la implementacion de Mamba2 depende de kernels CUDA/Triton y recomienda GPU Ampere o superior (por ejemplo, A100, H100, RTX 3090/4090) para ejecutar el checkpoint original.
- Hardware especifico del export: los pesos tile-packed estan pensados para aceleradores Tenstorrent Tensix (Blackhole y Wormhole), no para GPU convencionales; para usarlos en GPU seria necesario desempaquetar y reconstruir el checkpoint.
- Cabe en GPU consumer: si, cualquier GPU con al menos 1 GB de VRAM puede alojar el modelo base en bf16; el cuello de botella es el soporte de kernels Mamba2, no la memoria.
- Opciones de despliegue: `tensix-bfp-gptq` (verificacion y desempaquetado), `transformers` con `trust_remote_code=True`, y dependencias `causal-conv1d` y `mamba-ssm` para el checkpoint original. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Pebble-25M-Chat-Tenstorrent-Tensix | ~25 M | 2048 | Hibrida Mamba2/Transformer, cuantizada bfp8/bfp4 | Apache-2.0 | Hugging Face (Xylolabs) |
| basically-ai/Pebble-25M-Chat | ~25 M | 2048 | Hibrida Mamba2/Transformer | Apache-2.0 | Hugging Face |
| basically-ai/Pebble-10M | ~10 M | no disponible | Hibrida Mamba2/Transformer | no disponible | Hugging Face |
| BananaMind-2-Mini | no disponible | no disponible | no disponible | no disponible | Hugging Face |

En rendimiento zero-shot, BananaMind-2-Mini supera a Pebble-25M y Pebble-25M Chat en PIQA, ARC-Easy, ARC-Challenge, HellaSwag y ArithMark-3.0, mientras que Pebble-10M obtiene el mejor resultado en ArithMark-2.0. La diferencia principal del export Tensix frente al checkpoint base es el formato de pesos y el hardware objetivo, no las capacidades del modelo.

## Limitaciones y advertencias

- Tamano muy reducido (25 M de parametros) y vocabulario de solo 2048 tokens: el modelo presenta un rendimiento cercano al azar en varios benchmarks (ARC-Challenge 19,62% frente al 25% aleatorio; HellaSwag 25,63% frente al 25% aleatorio), por lo que no es adecuado para tareas de produccion que requieran calidad.
- Riesgo alto de alucinacion y de generar texto incoherente, especialmente en contextos largos o conversaciones multi-turno.
- El SFT sobre smol-smoltalk reduce algunas metricas respecto al modelo base (por ejemplo, PIQA baja de 59,25% a 53,37% y ARC-Easy de 38,17% a 26,68%), lo que sugiere un compromiso entre capacidad de chat y rendimiento en tareas de conocimiento.
- Idiomas soportados no disponibles: no hay garantia de calidad fuera del idioma de entrenamiento, y el vocabulario limitado restringe la cobertura linguistica.
- Los pesos tile-packed estan disenados para hardware Tensix; ejecutarlos en GPU requiere desempaquetado previo con `tensix-bfp-gptq`. El export bfp4 introduce un error rel-L2 medio de 0,11131, notablemente superior al de bfp8 (0,00770).
- La licencia Apache-2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El modelo base requiere `trust_remote_code=True` y kernels CUDA/Triton (`causal-conv1d`, `mamba-ssm`), lo que anade dependencias fragiles en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Pebble-25M-Chat-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/basically-ai/Pebble-25M-Chat
- Revision del checkpoint base: https://huggingface.co/basically-ai/Pebble-25M-Chat/tree/a0ab3a2ea0b8bc1b3fa9ea3bf113ae2f40d5b79e
- Repositorio de herramientas tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Dataset SFT smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Documentacion de benchmarks del export (referenciada en la model card): BENCHMARKS.md, quant_report.json y MANIFEST dentro del repositorio.
