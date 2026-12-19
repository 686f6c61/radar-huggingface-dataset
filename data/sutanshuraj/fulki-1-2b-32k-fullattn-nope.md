# SutanshuRaj/Fulki-1.2B-32K-FullAttn-NoPE

## Resumen

Fulki-1.2B-32K-FullAttn-NoPE es un checkpoint de investigacion de 1.185.355.136 parametros desarrollado por Sutanshu Saksena Raj, disenado como control experimental para estudiar el efecto de eliminar la codificacion posicional en capas globales de atencion completa dentro de modelos de contexto largo. La arquitectura es decoder-only con 24 capas, anchura 2.048, atencion de consultas agrupadas (16 cabezas de consulta y 4 grupos de clave-valor) y una ventana de contexto de 32.768 tokens. Seis capas (3, 7, ..., 23) operan sin codificacion posicional (NoPE) mientras que las 18 restantes usan RoPE con base 500.000.

El modelo forma parte del estudio "What Fair Baselines Do to Long-Context Claims: Position-Free Global Layers in KV-Cache Hybrids" y su proposito es separar el efecto del recorte de cache KV del cambio en la codificacion posicional, manteniendo la cache KV completa. Es un modelo base, no ajustado para chat ni instrucciones, entrenado sobre FineWeb-Edu (24.000 millones de tokens a 8K de contexto) y extendido a 32K con 1.500 millones de tokens adicionales de una mezcla derivada de ProLong. Su relevancia radica en que proporciona una linea base reproducible para evaluar afirmaciones sobre tecnicas hibridas de cache en contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 24 capas, anchura 2.048, GQA (16 cabezas de consulta, 4 grupos KV), 6 capas NoPE y 18 con RoPE |
| Parametros totales | 1.185.355.136 (1,185.355.232 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (entrenado y evaluado a 32K) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en float32) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (pesos y codigo) |
| Formato de pesos | safetensors (model.safetensors), repositorio de 4,7 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 24 capas con anchura 2.048 y atencion de consultas agrupadas: 16 cabezas de consulta y 4 grupos de clave-valor. La innovacion principal es la combinacion de capas con RoPE y capas sin codificacion posicional: las capas 3, 7, ..., 23 (seis en total) son NoPE, mientras que las otras 18 aplican RoPE con base 500.000 tras la extension de contexto. Ademas, las capas 0-7 incorporan una convolucion causal de 4 taps sobre consultas, claves y valores. El tokenizador es GPT-2 con vocabulario de 50.304 entradas.

El entrenamiento se realizo en dos fases. La preetrenamiento base uso FineWeb-Edu con 24.000 millones de tokens a 8K de contexto, tasa de aprendizaje pico de 1e-3 y 45.777 pasos de 524.288 tokens, con enmascaramiento de documento. La extension a 32K consumio 1.500 millones de tokens de una mezcla derivada de ProLong (30% codigo, 30% libros, 3% libros de texto y 37% documentos cortos de FineWeb-Edu) con tasa de aprendizaje de 3e-4 y 2.862 pasos. El checkpoint corresponde a la semilla 1 de inicializacion, con orden de datos fijo.

## Capacidades

- Generacion de texto autoregresiva en ingles, en modo modelo base (sin ajuste de instrucciones ni chat).
- Razonamiento y conocimiento general evaluados mediante tareas de cinco tareas (HellaSwag, WinoGrande, OpenBookQA, ARC-Easy, ARC-Challenge).
- Recuperacion en contexto largo hasta 32.768 tokens, evaluada mediante ranking en RULER (no mediante generacion).
- Procesamiento de documentos largos con enmascaramiento de documento: la atencion no cruza el token de fin de texto (50256), lo que permite concatenar documentos independientes.
- Capacidad de copia y recuperacion de informacion en posiciones profundas del contexto (copy loss de 0,505 a 30K en el resultado a nivel de diseno).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre codificacion posicional: el modelo sirve como control experimental para comparar el efecto de capas NoPE frente a capas con RoPE en tareas de recuperacion a 32K, manteniendo la cache KV completa.
- Evaluacion de tecnicas de cache KV hibrida: al conservar la cache completa, permite aislar el efecto del recorte de cache del efecto del cambio posicional en experimentos reproducibles.
- Analisis de recuperacion de informacion en documentos largos: con 32K de contexto y enmascaramiento de documento, se puede usar para medir ranking de pasajes relevantes en corpus concatenados.
- Estudio de escalado de contexto: la extension de 8K a 32K con 1.500 millones de tokens adicionales permite analizar curvas de aprendizaje de contexto largo en modelos de ~1.2B.
- Linea base para comparativas academicas: util como referencia en articulos que propongan arquitecturas hibridas de atencion o esquemas alternativos de cache.
- Pruebas de perdida en libros mantenidos fuera de entrenamiento: el checkpoint reporta una perdida de 2,684 en libros held-out, util para validar pipelines de evaluacion de modelado de lenguaje.
- Generacion de texto en ingles para tareas de continuacion y perplejidad en entornos de investigacion, no para produccion conversacional.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| RULER con ranking a 32K | 84,95 |
| Precision media en cinco tareas (HellaSwag, WinoGrande, OpenBookQA, ARC-Easy, ARC-Challenge) | 47,01 |
| Perdida en libros held-out | 2,684 |
| Resultado a nivel de diseno (3 semillas, solo a 1.2B): RULER con ranking en tareas de needle contadas | 88,47 |
| Resultado a nivel de diseno: copy loss a 30K | 0,505 |

Nota del autor: el resultado a nivel de diseno se reporta solo a 1.2B y la comprobacion de ruido registrada no permitio un veredicto de aprobado o suspenso. La semilla 3 obtuvo 83,20 en RULER con ranking a 32K frente a 84,95 de esta semilla.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 4,7 GB solo para pesos, mas cache KV y activaciones; en float16 o bfloat16 se reduce a unos 2,4 GB de pesos.
- La cache KV completa a 32K con 4 grupos KV y 24 capas es pequena en comparacion con modelos mayores, pero no se han publicado mediciones de VRAM especificas.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo cabe en GPU de consumo con al menos 8 GB de VRAM en precision reducida.
- Cabe en GPU de consumo (por ejemplo, RTX 3060 de 12 GB o superiores) en float16; en float32 requiere al menos 8 GB solo para pesos.
- Opciones de despliegue: el modelo no es compatible con transformers; se carga con `torch` y `safetensors` mediante el script `load.py` incluido en el repositorio. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Fulki-1.2B-32K-FullAttn-NoPE | 1,19B | 32K | Apache 2.0 | Checkpoint de investigacion, modelo base, no transformers |
| Alternativas de ~1.2B con contexto largo | no disponible | no disponible | no disponible | No se proporcionan modelos comparables en la informacion disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigacion y un modelo base: no esta ajustado para chat ni para seguir instrucciones.
- Solo se publica una semilla (la semilla 1, la de mayor puntuacion de dos semillas conservadas); las diferencias entre semillas son mayoritariamente ruido, y el autor recomienda leer el resultado a nivel de diseno en lugar de la puntuacion de este checkpoint.
- Entrenado y probado hasta 32K tokens; no hay garantia de comportamiento mas alla de esa longitud.
- Solo soporta ingles.
- Parte del texto held-out y de relleno aparece tambien en el flujo de entrenamiento; el autor indica que repetir las pruebas de copia con relleno limpio no cambio ninguna lectura registrada a 350M.
- Los benchmarks de contexto largo puntuados por generacion estan por debajo del suelo a este tamano, por lo que la recuperacion se evalua mediante ranking.
- La semilla varia solo la inicializacion; el orden de datos es fijo.
- La licencia Apache 2.0 cubre pesos y codigo, pero los datos de entrenamiento conservan sus propios terminos (FineWeb-Edu y una mezcla derivada de ProLong con libros, codigo y libros de texto).
- No es compatible con la libreria transformers; requiere cargar el codigo del repositorio manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/SutanshuRaj/Fulki-1.2B-32K-FullAttn-NoPE
- Articulo asociado (preprint en preparacion): "What Fair Baselines Do to Long-Context Claims: Position-Free Global Layers in KV-Cache Hybrids", Sutanshu Saksena Raj, 2026.
