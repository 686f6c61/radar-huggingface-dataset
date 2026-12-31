# Xylolabs/Pebble-25M-Chat-Tenstorrent-Tensix

## Resumen

Pebble-25M-Chat-Tenstorrent-Tensix es una distribucion cuantizada y empaquetada en tiles de los pesos del modelo basically-ai/Pebble-25M-Chat, publicada por Xylolabs para su uso en aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo original es un LM conversacional hibrido Mamba2/Transformer de 25 millones de parametros con 8 capas (6 Mamba2 y 2 de atencion, patron 3:1), dimension oculta de 608 y ventana de contexto de 2048 tokens. Esta variante no modifica la arquitectura: reempaqueta 14 matrices lineales alineadas a tile en formatos bfloat8_b (bfp8-packed) y bfloat4_b (bfp4-packed) para que puedan ejecutarse directamente sobre el silicio Tensix.

La relevancia de esta publicacion es de nicho pero muy concreta: permite desplegar un modelo de chat extremadamente pequeno (59 MB en BFP8, 52 MB en BFP4) en hardware de inferencia de bajo consumo, y publica metricas de paridad en espacio de pesos frente al checkpoint original (PCC minimo de 0,999925 en BFP8 y 0,992846 en BFP4 sobre las 14 matrices empaquetadas). Es un ejemplo de flujo de cuantizacion especifico para hardware (tile packing + formatos de bloque) en lugar de una cuantizacion generica de proposito general.

Conviene tener claro el alcance: no es un modelo para tareas de razonamiento complejo ni para produccion en dominios exigentes, sino una pieza de referencia para validar pipelines de cuantizacion BFP en Tenstorrent y para experimentar con modelos hibridos de estado-espacio a escala minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 / Transformer (patron 3 bloques Mamba2 : 1 bloque de atencion), 8 capas |
| Parametros totales | ~25M (el repo indica 26M en la descripcion de la variante empaquetada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | BFP8 (bfloat8_b, tile-packed) y BFP4 (bfloat4_b, tile-packed); pesos originales en bf16/fp32 |
| Idiomas soportados | no disponible (vocabulario de 2048 tokens con BPE a nivel de byte personalizado) |
| Licencia | Apache-2.0 |
| Formato de pesos | Carpetas `bfp8-packed/` y `bfp4-packed/` con pesos empaquetados en tiles Tensix; se descomprimen a safetensors/bf16 mediante `tensix-bfp-gptq` |
| Dimension oculta | 608 |
| Vocabulario | 2048 (Byte-Level BPE personalizado) |
| Tamano del repo | ~0,1 GB |
| Modelo base | basically-ai/Pebble-25M-Chat (revision a0ab3a2ea0b8) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un hibrido Mamba2/Transformer con 8 capas en patron repetido 3:1 (6 bloques Mamba2 y 2 bloques de atencion), dimension oculta 608 y vocabulario de 2048 tokens. El modelo base se entreno con ~25.000 millones de tokens de preentrenamiento y posteriormente se ajusto con ~250 millones de tokens de SFT procedentes del dataset smol-smoltalk. El optimizador empleado fue una combinacion de Muon para pesos bidimensionales ocultos y AdamW para embeddings, normalizaciones y escalares, con pesos maestros en fp32 y autocast en bf16.

La composicion del dataset de preentrenamiento es: FineWeb-Edu (7,50B tokens, 30%), DCLM (5,00B, 20%), Cosmopedia-v2 (3,75B, 15%), FineMath-4+ (3,75B, 15%), FinePhrase (3,00B, 12%) y NPset (2,00B, 8%). La innovacion tecnica de esta variante concreta no esta en el entrenamiento sino en el empaquetado: 14 matrices lineales alineadas a tile (Mamba2 y atencion) se cuantizan a formatos de bloque BFP8/BFP4 y se empaquetan en tiles Tensix; los embeddings (`wte`, `lm_head`), normalizaciones, pesos de conv1d y las capas `in_proj` de Mamba2 no alineadas a 32 permanecen sin cuantizar.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de 2048 tokens.
- Modelo ajustado con SFT para formato conversacional (chat), aunque con calidad muy limitada por su escala.
- Razonamiento aritmetico basico y tareas de sentido comun de baja dificultad (evaluado en ArithMark, PIQA, ARC, HellaSwag).
- Capacidad multilingue: no disponible; el vocabulario de 2048 tokens con BPE a nivel de byte sugiere un alcance linguistico muy restringido.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Validacion de pipelines de cuantizacion BFP en Tenstorrent: el caso de uso principal es verificar que el flujo `tensix-bfp-gptq` (verify + unpack) reproduce los pesos originales con la paridad declarada, sirviendo como test de integracion para el toolchain.
- Pruebas de humo (smoke tests) en nuevas placas Wormhole o Blackhole: un modelo de 59 MB permite comprobar la cadena completa de compilacion, carga de pesos y ejecucion en hardware Tensix sin consumir presupuesto de memoria ni tiempo de compilacion significativos.
- Investigacion sobre modelos hibridos de estado-espacio: al ser un Mamba2/Transformer de 8 capas y 25M de parametros, es util como banco de pruebas barato para estudiar el comportamiento de mezclas 3:1 frente a transformers puros.
- Experimentos de cuantizacion extrema (4,5 bits por peso): la variante BFP4 (52,34 MB, PCC medio 0,993769) permite medir el impacto de la cuantizacion agresiva en un modelo pequeno donde el efecto es observable y las iteraciones son rapidas.
- Despliegue en entornos embebidos con presupuesto de memoria minimo: 59 MB de pesos en BFP8 hacen viable ejecutar generacion de texto en dispositivos con menos de 100 MB de memoria disponible, siempre que el backend soporte los kernels Mamba2.
- Educacion y demostraciones: sirve para explicar en formacion tecnica como se empaquetan pesos alineados a tile y como se mide la paridad en espacio de pesos (PCC, rel-L2) frente a un checkpoint de referencia.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al modelo base y a la version chat original (evaluacion zero-shot de opcion multiple). La variante cuantizada no publica benchmarks de tarea, solo metricas de paridad en espacio de pesos.

| Benchmark | Pebble-25M | Pebble-25M Chat | Pebble-10M | BananaMind-2-Mini | Random |
|---|---:|---:|---:|---:|---:|
| PIQA | 59,25% | 53,37% | 58,43% | 59,63% | 50,00% |
| ARC-Easy | 38,17% | 26,68% | 37,29% | 39,86% | 25,00% |
| ARC-Challenge | 18,60% | 19,62% | 18,60% | 25,68% | 25,00% |
| HellaSwag | 27,62% | 25,63% | 26,81% | 29,72% | 25,00% |
| ArithMark-2.0 | 27,60% | 26,20% | 27,64% | 27,52% | 25,00% |
| ArithMark-3.0 | 33,80% | 28,80% | 32,80% | 34,90% | 25,00% |

Metricas de paridad de la cuantizacion frente al checkpoint original (14 matrices lineales empaquetadas, medido en CPU con PyTorch 2.15.0):

| Carpeta | Tamano | Matrices empaquetadas | PCC minimo | PCC medio | rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| BFP8 (`bfp8-packed/`) | 59,00 MB | 14 | 0,999925 | 0,999970 | 0,00770 |
| BFP4 (`bfp4-packed/`) | 52,34 MB | 14 | 0,992846 | 0,993769 | 0,11131 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint empaquetado ocupa 59,00 MB (BFP8) o 52,34 MB (BFP4); descomprimido a bf16 el modelo de 25M de parametros ronda los 50 MB de pesos, mas estados de Mamba2 y cache de atencion para 2048 tokens, lo que mantiene el pico muy por debajo de 1 GB.
- GPU recomendadas: el modelo original depende de kernels CUDA/Triton para su implementacion de Mamba2; en GPU consumer cualquier tarjeta con soporte CUDA moderno es sobrada en memoria (RTX 3060, RTX 4090). En el caso de esta variante, el destino es hardware Tenstorrent Tensix (Wormhole, Blackhole).
- Cabe en GPU consumer: si, con margen amplio; el cuello de botella no es la memoria sino la disponibilidad de kernels Mamba2 eficientes.
- Opciones de despliegue: el paquete se verifica y desempaqueta con `tensix-bfp-gptq` (`python -m tensix_bfp.packed verify/unpack`); tras el desempaquetado a bf16 se puede cargar con la libreria `transformers`. No hay soporte declarado para llama.cpp, Ollama, vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pebble-25M-Chat (Tensix BFP8/BFP4) | ~25M | 2048 | Paridad de pesos PCC 0,9999 (BFP8) / 0,9938 (BFP4); sin benchmarks de tarea propios | Apache-2.0 | Hugging Face, formato tile-packed Tensix |
| basically-ai/Pebble-25M-Chat | ~25M | 2048 | PIQA 53,37%, ARC-Easy 26,68%, HellaSwag 25,63% | Apache-2.0 | Hugging Face, bf16/fp32 |
| basically-ai/Pebble-10M | ~10M | no disponible | PIQA 58,43%, ARC-Easy 37,29%, ArithMark-2.0 27,64% | no disponible | Hugging Face |
| BananaMind-2-Mini | no disponible | no disponible | PIQA 59,63%, ARC-Easy 39,86%, HellaSwag 29,72% | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo en tareas de conocimiento: ARC-Challenge (19,62%) y HellaSwag (25,63%) estan en el entorno del azar (25%), lo que indica que el modelo no adquiere conocimiento factual ni sentido comun fiable a esta escala.
- La version chat rinde peor que el modelo base en la mayoria de benchmarks (PIQA 53,37% frente a 59,25%; ARC-Easy 26,68% frente a 38,17%), un efecto tipico del SFT con modelos muy pequenos que conviene tener en cuenta antes de elegirlo para tareas de evaluacion.
- Riesgo alto de alucinacion: con 25M de parametros y un vocabulario de 2048 tokens, la generacion es incoherente fuera de patrones muy simples; no debe usarse en produccion orientada a usuario final.
- Contexto limitado a 2048 tokens: insuficiente para documentos largos, conversaciones extensas o tareas de recuperacion.
- Idiomas: no hay declaracion de idiomas soportados; el vocabulario minusculo restringe severamente la cobertura linguistica, especialmente fuera del ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La cuantizacion BFP4 introduce un error relativo L2 medio de 0,11131, notablemente superior al 0,00770 de BFP8; para aplicaciones sensibles a la precision conviene usar BFP8.
- El checkpoint no es directamente ejecutable en GPU o CPU sin el paso previo de desempaquetado con `tensix-bfp-gptq`; el flujo de carga no es el estandar de `transformers`.
- No hay datos de latencia, throughput ni consumo energetico publicados, por lo que no se pueden hacer estimaciones de coste operativo.
- El modelo original requiere kernels CUDA/Triton para Mamba2; la portabilidad a otros backends no esta garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Pebble-25M-Chat-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/basically-ai/Pebble-25M-Chat
- Revision del modelo base referenciada: https://huggingface.co/basically-ai/Pebble-25M-Chat/tree/a0ab3a2ea0b8bc1b3fa9ea3bf113ae2f40d5b79e
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/pebble-25m-chat-tenstorrent-tensix/
- Dataset SFT smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Archivos de referencia en el repo: BENCHMARKS.md, quant_report.json, MANIFEST, NOTICE, LICENSE
