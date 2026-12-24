# Xylolabs/Qwen3-4B-Tenstorrent-Tensix

## Resumen

Qwen3-4B-Tenstorrent-Tensix es una cuantizacion empaquetada del modelo Qwen3-4B de Qwen (Alibaba), publicada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent de arquitectura Tensix (en concreto Blackhole) mediante el stack tt-metal/ttnn. El modelo original es un transformer causal denso de 4.000 millones de parametros (3.600 millones sin contar embeddings) con 36 capas, atencion GQA (32 cabezas de consulta y 8 de clave/valor) y una ventana nativa de 32.768 tokens ampliable a 131.072 con YaRN.

El problema que resuelve esta publicacion es la brecha de despliegue: Qwen3-4B se distribuye normalmente en BF16/FP16 para GPU convencionales, mientras que las tarjetas Tensix consumen formatos de bloque propietarios (`bfloat4_b` y `bfloat8_b`). Xylolabs ofrece tres variantes empaquetadas (`bfp4-packed`, `bfp4-mlp-packed` y `bfp8-packed`) que reducen el peso del repositorio de 10 GB a entre 3,6 GB y 5,4 GB, con metricas de degradacion medidas sobre 16.240 posiciones de evaluacion.

Su relevancia actual es doble: por un lado, Qwen3-4B es una de las referencias abiertas mas usadas en el rango de 4B por su soporte de modo razonamiento (etiquetas think) conmutable y su cobertura de mas de 100 idiomas; por otro, este paquete ejemplifica el camino de portar modelos hibridos de atencion densos a hardware no-GPU con resultados de rendimiento medidos (hasta 131 tokens/s en decodificacion con un chip Blackhole p300c).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), atencion GQA con 32 cabezas Q y 8 cabezas KV, 36 capas |
| Parametros totales | 4.000 millones (3.600 millones sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 tokens con YaRN |
| Tipos de cuantizacion | `bfloat4_b` (block floating point 4 bits) y `bfloat8_b` (block floating point 8 bits), en tres combinaciones empaquetadas; resto de pesos en BF16 |
| Idiomas soportados | No disponible en esta ficha; la model card del modelo base declara soporte de mas de 100 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados para Tensix; unpack a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer causal denso de 36 capas con Grouped Query Attention (32 cabezas de consulta, 8 de clave/valor) y 4.000 millones de parametros totales. El contexto nativo es de 32.768 tokens, ampliable a 131.072 tokens mediante escalado YaRN. El modelo base fue entrenado en dos fases (preentrenamiento y postentrenamiento) y soporta cambio sin coste entre modo razonamiento (etiquetas think) y modo no razonamiento dentro del mismo modelo.

Esta publicacion no modifica la arquitectura: aplica cuantizacion de bloque con GPTQ sobre los modulos de atencion y MLP, generando pesos `bfloat4_b` y `bfloat8_b` compatibles con Tensix. Se ofrecen tres variantes con distintos compromisos entre tamano y fidelidad: `bfp4-packed` (atencion y MLP en `bfloat4_b`, 3,612 GB), `bfp4-mlp-packed` (MLP en `bfloat4_b`, atencion en `bfloat8_b`, 4,083 GB) y `bfp8-packed` (atencion y MLP en `bfloat8_b`, 5,428 GB). Las metricas de fidelidad se calcularon sobre 16.240 posiciones en ingles y coreano, con plantilla simple y de chat.

No se incorporan en esta ficha datos sobre el numero exacto de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO; los detalles de entrenamiento del modelo base no estan incluidos en la informacion proporcionada. Como innovacion tecnica destacable, el paquete usa decodificacion trazada (`traced decode`) sobre el backend `ttnn 0.83.0` y kernels especificos de `tensix-runner`, y desactiva MTP (multi-token prediction) en las mediciones publicadas.

## Capacidades

- Generacion de texto en modo conversacional y plantillas de chat.
- Razonamiento de varios pasos con conmutacion entre modo razonamiento (etiquetas think) y modo directo.
- Generacion de codigo, matematicas y razonamiento logico-comun, segun las mejoras declaradas por Qwen3 frente a Qwen2.5 y QwQ.
- Capacidades de agente: integracion con herramientas externas y tareas de agente complejas, segun el modelo base.
- Soporte multilingue amplio (mas de 100 idiomas y dialectos declarados en la model card del base, aunque la ficha no los confirma de forma independiente para la variante cuantizada).
- Alineacion con preferencias humanas y seguimiento de instrucciones multi-turno.
- Ejecucion en aceleradores Tensix (Blackhole p300c) con `tensix-runner` v0.2.0 o superior.

## Casos de uso

- Inferencia local sobre aceleradores Tenstorrent: ejecucion de conversaciones de chat con `tensix-runner run` sobre una o varias tarjetas Blackhole p300c, aprovechando la variante `bfp4-packed` para minimizar huella y consumo (78,7 W medidos en un chip).
- Servicio de atencion al cliente multi-turno en ingles y coreano: el modelo cuantizado mantiene una fidelidad reportada del 89,30% de top-1 en `bfp4-packed` y del 98,63% en `bfp8-packed` sobre 16.240 posiciones evaluadas, lo que sirve para sustituir el modelo BF16 cuando el coste energetico importa.
- Despliegue en entornos con restricciones de memoria: la variante `bfp4-packed` ocupa 3,612 GB empaquetada, lo que permite alojarla en una sola tarjeta Blackhole y en sistemas de 10 GB de repositorio, en lugar de los ~8 GB necesarios en BF16.
- Procesamiento por lotes en hardware de borde o de baja potencia: la medicion de 0,600 J/token en `bfp4-packed` a un chip hace viable tareas de generacion mantenida donde el presupuesto energetico es un cuello de botella.
- Evaluacion comparativa de cuantizacion: los paquetes `bfp4-mlp-packed` y `bfp8-packed` permiten a investigadores medir el impacto de cuantizar atencion frente a MLP con metricas KL y top-1 ya reportadas.
- Investigacion sobre stacks no-GPU: uso de `ttnn` y `tt-metal` como backend para reproducir experimentos de cuantizacion y comparar con implementaciones en vLLM o llama.cpp.
- Aplicaciones de agente y llamada a herramientas: aunque la ficha no valida el tool calling de la variante cuantizada, las capacidades del modelo base incluyen integracion con herramientas en ambos modos, lo que habilita prototipos de agente en Tenstorrent.

## Benchmarks y rendimiento

Fidelidad respecto al modelo Qwen3-4B original (16.240 posiciones en ingles y coreano, plantilla simple y de chat):

| Carpeta | Formato | Tamano (GB) | KL media | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-packed/` | Atencion y MLP en `bfloat4_b`, resto BF16 | 3,612 | 0,0711 | 89,30 |
| `bfp4-mlp-packed/` | MLP en `bfloat4_b`, atencion en `bfloat8_b`, resto BF16 | 4,083 | 0,0513 | 90,78 |
| `bfp8-packed/` | Atencion y MLP en `bfloat8_b`, resto BF16 | 5,428 | 0,00120 | 98,63 |

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP, frecuencias de stock, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 6.016,70 | 116,60 | 95,22 | 131,09 | 78,7 | 0,600 |
| `bfp4-mlp-packed/` | 1 | 5.927,99 | 105,03 | 85,92 | 118,06 | 77,8 | 0,659 |
| `bfp4-packed/` | 2 | 8.440,11 | 151,93 | 126,96 | 163,65 | 120,2 | 0,735 |
| `bfp4-mlp-packed/` | 2 | 8.484,96 | 146,73 | 121,95 | no disponible | no disponible | no disponible |
| `bfp4-packed/` | 4 | 7.816,14 | 146,50 | 124,83 | 160,19 | 199,4 | 1,245 |
| `bfp8-packed/` | 1 | 5.070,12 | 85,68 | 72,58 | 93,22 | 75,1 | 0,806 |
| `bfp8-packed/` | 2 | 6.503,71 | 121,06 | 102,84 | 126,31 | 129,6 | 1,026 |
| `bfp8-packed/` | 4 | 5.263,68 | 117,23 | 104,75 | 136,24 | 216,6 | 1,590 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta variante cuantizada. La model card remite a la documentacion de Qwen3-4B para las cifras del modelo base.

## Requisitos de hardware

- Inferencia sobre Tenstorrent Blackhole p300c (TT-QuietBox 2); la model card reporta mediciones con 1, 2 y 4 chips.
- Huella de pesos empaquetados: 3,612 GB (`bfp4-packed`), 4,083 GB (`bfp4-mlp-packed`) y 5,428 GB (`bfp8-packed`); tamano del repositorio completo 10,0 GB.
- VRAM estimada en GPU convencional: no disponible para esta variante; no se han reportado mediciones en CUDA.
- GPU recomendadas: no disponible; el paquete esta orientado a Tensix, no a A100, H100 ni RTX 4090.
- Encaje en GPU consumer: no disponible; el formato `bfloat4_b`/`bfloat8_b` no es compatible con backends CUDA estandar sin descompactar a BF16.
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior (ejecucion directa del paquete), `tensix_bfp.packed unpack` desde el repositorio `tensix-bfp-gptq` para recuperar BF16, backend `ttnn 0.83.0`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: con `bfp4-packed` en 1 chip, prefill pp512 de 6.016,70 tokens/s y decodificacion tg128 d0 de 116,60 tokens/s (131,09 en regimen estable); con 2 chips, 151,93 tokens/s en tg128 d0 y 163,65 sostenidos. En 4 chips el throughput de decodificacion no mejora de forma monotona (146,50 en tg128 d0) y el consumo sube a 199,4 W.
- Consumo: entre 75,1 W y 216,6 W en las configuraciones medidas sobre un TDP de 180 W por chip; eficiencia de 0,600 J/token en el mejor caso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B (original) | 4,0 B | 32.768 nativos, 131.072 con YaRN | Apache 2.0 | GPU CUDA y CPU | Hugging Face |
| Qwen3-4B-Tenstorrent-Tensix (esta ficha) | 4,0 B (3,6 B sin embeddings) | 32.768 nativos, 131.072 con YaRN | Apache 2.0 | Tenstorrent Blackhole (Tensix) | Hugging Face, 0 descargas |
| Variantes cuantizadas GGUF de Qwen3-4B | 4,0 B | Igual que base | Apache 2.0 | CPU y GPU consumer | No disponible en esta ficha |
| Otros modelos de 4B comparables (p. ej. familia Llama 3) | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparativa con modelos de distinta arquitectura o tamano: no disponible en la informacion proporcionada. No se han publicado cifras de benchmarks estandar para esta variante que permitan comparar el rendimiento en tareas con modelos de la misma categoria.

## Limitaciones y advertencias

- Degradacion de fidelidad: `bfp4-packed` reduce el top-1 al 89,30% y presenta una KL media de 0,0711; para tareas sensibles a la precision conviene usar `bfp8-packed` (top-1 98,63%, KL 0,00120).
- Riesgo de alucinacion inherente al modelo Qwen3-4B; la cuantizacion puede acentuarlo en modos de razonamiento largo.
- La evaluacion de fidelidad solo cubre ingles y coreano (16.240 posiciones), por lo que el comportamiento en castellano no esta validado empiricamente en esta publicacion.
- Ecosistema de ejecucion restringido: depende de `tensix-runner` v0.2.0 o superior y de `ttnn 0.83.0`; no hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI.
- El paquete se distribuye para Tenstorrent; no es un sustituto directo de los pesos GGUF o safetensors unicamente de cuantizacion, aunque se puede descompactar a BF16.
- Escalado no monotono: pasar de 2 a 4 chips no mejora el throughput de decodificacion y aumenta el consumo hasta 199,4 W en `bfp4-packed`.
- Requisitos de memoria en automated: el repositorio descarga 10 GB completos si no se filtra por `--include "bfp4-packed/*"`.
- Sin afiliacion con Tenstorrent Inc.: la model card declara que es un proyecto comunitario independiente; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base; no se han incluido restricciones adicionales en la informacion disponible, pero conviene revisar el `NOTICE` del repositorio.
- Estado del proyecto: 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Tenstorrent-Tensix
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-tenstorrent-tensix/
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks del paquete: BENCHMARKS.md en el repositorio de Hugging Face
- Papers referenciados en las etiquetas: arxiv:2309.00071 y arxiv:2505.09388
