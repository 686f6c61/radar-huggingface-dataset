# Xylolabs/Qwen3.5-4B-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.5-4B-Tensix-BFP4 es una cuantizacion empaquetada de Qwen/Qwen3.5-4B preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole y Wormhole). El modelo emplea formatos de coma flotante por bloques propietarios de Tenstorrent (`bfloat4_b` y `bfloat8_b`) aplicados a las capas de atencion, DeltaNet y MLP, mientras el resto de tensores permanece en BF16 o FP32. Se distribuye en dos carpetas empaquetadas, `bfp4-packed` (5,474 GB) y `bfp8-packed` (7,258 GB), con pesos almacenados como tiles Tensix.

La relevancia de esta ficha reside en que es un ejemplo de cuantizacion especifica para hardware no-GPU, orientada a reducir la huella de memoria y el consumo energetico en chips Blackhole `p300c` de 180 W TDP. El autor publica metricas de calidad (KL medio de 0,04447 para BFP4 y 0,00084 para BFP8 sobre 16.312 posiciones en ingles y coreano) y de rendimiento (hasta 178 tok/s en modo steady con 4 chips en BFP4), lo que permite evaluar el compromiso entre precision y velocidad en despliegues de borde o en clústeres Tenstorrent.

El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base Qwen3.5-4B incorpora capacidades multimodales de vision. La licencia es Apache 2.0, heredada del modelo base, y el proyecto se declara independiente y sin afiliacion con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y capas DeltaNet (hibrida, segun la model card) |
| Parametros totales | No disponible (el recuento de parametros de la ficha de HF no esta verificado y no debe inferirse) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en atencion, DeltaNet y MLP; resto en BF16/FP32 |
| Idiomas soportados | No disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados dentro de safetensors; desempaquetables a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-4B es un transformer multimodal de la familia Qwen3.5 con pipeline `image-text-to-text`. La model card de la cuantizacion menciona explicitamente capas de atencion, DeltaNet y MLP, lo que sugiere una arquitectura hibrida que combina atencion clasica con mecanismos DeltaNet (una variante de atencion lineal con estado recurrente) para reducir el coste computacional en contextos largos. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion tecnica de esta ficha es la cuantizacion por bloques especifica para Tensix: los pesos de las capas de atencion, DeltaNet y MLP se almacenan en formato `bfloat4_b` o `bfloat8_b` (block floating point con exponente compartido por bloque), mientras que el resto de tensores se mantienen en BF16 o FP32. Los pesos se empaquetan como tiles Tensix para su carga directa en el acelerador mediante `tensix-runner`. El autor reporta una divergencia KL media de 0,04447 para BFP4 y 0,00084 para BFP8 sobre 16.312 posiciones en ingles y coreano, evaluadas con plantilla plana y de chat. No se menciona decodificacion especulativa ni MTP en la configuracion de referencia (MTP aparece desactivado en las pruebas de rendimiento).

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.5-4B.
- Capacidades multimodales de imagen a texto, segun el pipeline `image-text-to-text` declarado.
- Procesamiento de conversaciones multi-turno con plantilla de chat (la evaluacion KL incluye plantilla de chat).
- Soporte multilingue limitado al menos a ingles y coreano en las pruebas publicadas; el resto de idiomas no esta documentado.
- Ejecucion en aceleradores Tenstorrent Tensix (Blackhole `p300c` y, presumiblemente, Wormhole) mediante `tensix-runner`.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia de borde en chips Tenstorrent Blackhole: el modelo cabe en una sola tarjeta `p300c` de 180 W TDP con la variante BFP4 (5,474 GB empaquetados), lo que permite desplegar un modelo multimodal de 4B en equipos con restricciones termicas y de espacio.
- Servicio de generacion de texto de baja latencia en clústeres Tenstorrent: con 4 chips en BFP4 se alcanzan 178 tok/s en modo steady, adecuado para aplicaciones interactivas con varios usuarios concurrentes.
- Procesamiento de imagenes y texto en entornos industriales: el pipeline `image-text-to-text` permite describir imagenes, extraer informacion de documentos escaneados o generar subtitulos en entornos donde no se dispone de GPU.
- Evaluacion de cuantizacion BFP4 frente a BFP8: el autor publica metricas KL y de rendimiento que permiten decidir entre precision (BFP8, KL 0,00084) y velocidad (BFP4, hasta 178 tok/s en 4 chips) segun el caso de uso.
- Prototipado de modelos multimodales en hardware no-GPU: util para investigadores que quieran validar arquitecturas Qwen3.5 sobre Tensix antes de invertir en infraestructura GPU.
- Despliegue en entornos con requisitos de eficiencia energetica: el consumo reportado es de 0,752 J/tok en BFP4 con 1 chip y 1,163 J/tok con 4 chips, cifras relevantes para centros de datos con limites de potencia.
- Generacion de codigo y asistencia tecnica en ingles y coreano: aunque no se documenta tool calling, el modelo base Qwen3.5-4B esta orientado a tareas de codigo y matematicas, y la evaluacion KL cubre ambos idiomas.

## Benchmarks y rendimiento

El autor publica metricas de rendimiento en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.759,64 | 87,10 | 83,13 | 92,52 | 69,6 | 0,752 |
| `bfp4-packed/` | 2 | 5.591,09 | 118,94 | 116,12 | 131,61 | 119,4 | 0,907 |
| `bfp4-packed/` | 4 | 5.188,80 | 160,00 | 156,02 | 178,04 | 207,0 | 1,163 |
| `bfp8-packed/` | 1 | 2.408,79 | 62,07 | 62,98 | 73,94 | 68,9 | 0,933 |
| `bfp8-packed/` | 2 | 4.652,04 | 97,05 | 96,27 | 109,86 | 124,3 | 1,131 |
| `bfp8-packed/` | 4 | 3.520,26 | 132,74 | 134,11 | 152,71 | 227,6 | 1,490 |

Metricas de calidad (KL media sobre 16.312 posiciones en ingles y coreano):

| Carpeta | Tamano empaquetado (GB) | KL medio |
|---|---:|---:|
| `bfp4-packed/` | 5,474 | 0,04447 |
| `bfp8-packed/` | 7,258 | 0,00084 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo se ejecuta en memoria de los chips Tenstorrent Tensix. El tamano empaquetado es de 5,474 GB (BFP4) y 7,258 GB (BFP8).
- GPU recomendadas: no aplica; el modelo esta disenado para Tenstorrent Blackhole `p300c` (180 W TDP) y, presumiblemente, Wormhole. No se documenta ejecucion en GPU NVIDIA o AMD.
- Cabe en consumer GPU: no disponible; el formato de pesos son tiles Tensix, no tensores estandar, por lo que no es directamente cargable en GPUs convencionales sin desempaquetar a BF16.
- Opciones de despliegue: `tensix-runner` (>= ce67aea) y `tensix-bfp-gptq` para desempaquetar a BF16. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: segun la tabla anterior, entre 62 y 178 tok/s en modo steady segun chips y formato, con consumo de 0,752 a 1,490 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Tensix-BFP4 | No disponible (base 4B) | No disponible | Tiles Tensix BFP4/BFP8 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | 4B (segun nombre) | No disponible | Safetensors BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GPTQ/AWQ de Qwen3.5-4B | 4B | No disponible | Safetensors int4/int8 | Apache 2.0 | Hugging Face (no verificadas en la informacion disponible) |

La comparativa se limita al modelo base y a cuantizaciones genericas, ya que no se dispone de datos de otros modelos cuantizados especificamente para Tensix en la informacion proporcionada. La diferencia clave frente al modelo base es el formato de pesos (tiles Tensix BFP4/BFP8 frente a BF16 estandar) y el hardware objetivo (Tensix frente a GPU).

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,04447, notablemente superior a la de BFP8 (0,00084); para tareas sensibles a la precision conviene usar BFP8.
- Los pesos estan en formato de tiles Tensix y no son directamente cargables en GPUs convencionales; requieren `tensix-runner` o desempaquetado previo a BF16 con `tensix_bfp.packed unpack`.
- El pipeline declarado es `image-text-to-text`, pero no se documentan detalles sobre el codificador de vision ni sobre el rendimiento multimodal en la informacion disponible.
- No se documenta soporte de tool calling, function calling ni agentes; si el caso de uso los requiere, debe verificarse en el modelo base.
- Los idiomas soportados no estan documentados; la evaluacion KL solo cubre ingles y coreano, por lo que el rendimiento en castellano u otros idiomas es desconocido.
- El proyecto es independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole son propiedad de Tenstorrent.
- La licencia Apache 2.0 permite uso comercial, pero debe citarse el modelo base Qwen/Qwen3.5-4B y respetarse las condiciones de `NOTICE`.
- El recuento de parametros de la ficha de Hugging Face no esta verificado y no debe usarse para estimar VRAM ni tamano de pesos.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar la calidad del modelo cuantizado frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tensix-BFP4/blob/main/BENCHMARKS.md
