# Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4

## Resumen
Ornith-1.5-9B-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo ornith-ai/Ornith-1.5-9B preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix. La cuantizacion emplea formato de bloque flotante (BFP) empaquetado en tiles propios de Tensix: las entradas de DeltaNet, las proyecciones Q/K/V de atencion y la MLP usan `bfloat4_b`, las salidas de DeltaNet y atencion usan `bfloat8_b`, y el resto de tensores se mantienen en BF16.

El modelo base pertenece a la familia Qwen3.5 (etiquetado como `qwen3_5`), con 9B parametros nominales en el nombre y soporte de ingles y coreano. Su relevancia actual radica en que demuestra inferencia de un LLM de 9B en hardware no-GPU (Blackhole p300c) con metricas publicadas de throughput, consumo y energia por token, y con una divergencia media KL de 0.0545 frente a BF16.

La ficha describe exclusivamente la variante cuantizada para Tensix; no debe confundirse con los pesos originales en safetensors/BF16 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con componentes DeltaNet (hibrida, segun etiqueta `qwen3_5`) |
| Parametros totales | 9B (según nombre del modelo; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`), BFP8 (`bfloat8_b`), BF16, tiles Tensix empaquetados |
| Idiomas soportados | ingles (en), coreano (ko) |
| Licencia | MIT (base); componentes Qwen3.5 heredados bajo Apache 2.0 |
| Formato de pesos | safetensors en tiles Tensix empaquetados (`bfp4-packed/`) |
| Tamano del repo | 9.6 GB |
| Carpeta empaquetada | `bfp4-packed/` (9.652 GB) |
| Divergencia media KL a BF16 | 0.0545 |
| Libreria | transformers (etiqueta); ejecucion nativa via tensix-runner |
| Modelo base | ornith-ai/Ornith-1.5-9B |

## Arquitectura y entrenamiento
La arquitectura del modelo base es un transformer con componentes DeltaNet, coherente con la etiqueta `qwen3_5` y la mencion a "Qwen3.5 components" en la licencia. La model card no detalla el numero de capas, dimensiones ni configuracion exacta del modelo base; unicamente se menciona que las capas 0, 16 y 31 alcanzan PCC >= 0.999974 frente a la referencia, lo que sugiere al menos 32 capas.

El proceso de cuantizacion es propio de Xylolabs (repositorio `tensix-bfp-gptq`) y convierte tensores a formato de bloque flotante empaquetado en tiles Tensix. Los tensores sensibles (entradas de DeltaNet, Q/K/V, MLP) se cuantizan a `bfloat4_b`; salidas de DeltaNet y atencion a `bfloat8_b`; el resto permanece en BF16. No se proporciona informacion sobre datos de entrenamiento, numero de tokens, RLHF/DPO ni innovaciones de decodificacion especulativa en la model card (MTP aparece desactivado en las mediciones).

## Capacidades
- Generacion de texto en ingles y coreano.
- Razonamiento y generacion de codigo: no documentado explicitamente en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: limitadas a los idiomas declarados (en, ko).
- Modo thinking, vision o audio: no disponible.
- Inferencia en hardware Tenstorrent Tensix (Blackhole p300c) mediante `tensix-runner` v0.2.0 o superior.
- Decodificacion greedy verificada coincidente con Transformers (30+2/32 en 1c/2c, 31+1/32 en 4c).
- Desempaquetado a BF16 mediante `python -m tensix_bfp.packed unpack`.

## Casos de uso
- Inferencia en servidores Tenstorrent Blackhole (TT-QuietBox 2): el modelo esta optimizado para ejecutarse en chips p300c con `tensix-runner`, ofreciendo 58-130 tok/s de decodificacion segun configuracion de 1, 2 o 4 chips.
- Despliegue de bajo consumo energetico: con 77.7 W y 1.246 J/token en configuracion monochip, es adecuado para entornos con presupuesto termico o energetico restringido donde una GPU no es viable.
- Evaluacion de cuantizacion BFP4 en produccion: util como caso de estudio para medir el impacto de BFP4/BFP8 sobre calidad (KL 0.0545) en un modelo 9B.
- Prototipado de pipelines de generacion de texto en ingles y coreano: el modelo puede servir como base para asistentes conversacionales en esos dos idiomas en entornos Tenstorrent.
- Benchmarking comparativo de hardware: las metricas publicadas (pp512, tg128 a d=0 y d=4096) permiten comparar throughput y eficiencia energetica entre configuraciones 1c/2c/4c.
- Investigacion en formatos de bloque flotante: el repositorio `tensix-bfp-gptq` y las herramientas de unpack permiten analizar el efecto de la cuantizacion BFP sobre tensores especificos (DeltaNet, atencion, MLP).
- Integracion en entornos de inferencia mixtos: los pesos pueden desempacarse a BF16 para su uso en frameworks estandar si se necesita portabilidad.

## Benchmarks y rendimiento

Cuantizacion (carpeta `bfp4-packed/`, 9.652 GB empaquetados):

| Metrica | Valor |
|---|---|
| Divergencia media KL a BF16 | 0.0545 |

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP, clocks de fabrica, batch 1, decodificacion trazada, MTP off, ttnn 0.83.0):

| Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 2.999,09 | 58,05 | 55,41 | 62,42 | 77,7 | 1,246 |
| 2 | 2.920,03 | 77,74 | 77,68 | 88,70 | 131,7 | 1,485 |
| 4 | 5.554,28 | 119,62 | 118,19 | 130,67 | 236,2 | 1,807 |

Precision numerica: las capas 0, 16 y 31 alcanzan PCC >= 0.999974 frente a la referencia; la decodificacion greedy coincide con Transformers en 30+2/32 (1c/2c) y 31+1/32 (4c) de los tokens.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM: no aplica para la ejecucion nativa; el modelo esta pensado para Tenstorrent Tensix, no para GPU.
- Hardware objetivo: Tenstorrent Blackhole p300c (180 W TDP); configuraciones validadas de 1, 2 y 4 chips (TT-QuietBox 2).
- GPU consumer: no soportado de forma nativa por este formato; seria necesario desempacar a BF16 y usar el modelo base.
- Despliegue: `tensix-runner` v0.2.0 o superior; `tensix-bfp-gptq` para unpack a BF16; etiquetado como compatible con `transformers` pero los pesos estan en tiles Tensix empaquetados.
- Tamano en disco: 9.6 GB (repo); carpeta `bfp4-packed/` 9.652 GB.
- Latencia y throughput: ver tabla de benchmarks (58-131 tok/s de decodificacion segun chips; 2.920-5.554 tok/s en pp512).
- Eficiencia energetica: 1,246-1,807 J/token segun configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Tenstorrent-Tensix-BFP4 | 9B (nominal) | no disponible | Tenstorrent Tensix | MIT (base) | Hugging Face, 62 descargas |
| ornith-ai/Ornith-1.5-9B (base) | 9B | no disponible | GPU/CPU estandar | MIT | Hugging Face |
| Qwen3.5 (componentes upstream) | no disponible | no disponible | GPU/CPU estandar | Apache 2.0 (componentes) | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa de calidad.

## Limitaciones y advertencias
- La cuantizacion BFP4 introduce una divergencia media KL de 0.0545 frente a BF16; no es una copia exacta del modelo base.
- La decodificacion greedy no coincide al 100% con Transformers (30+2/32 en 1c/2c, 31+1/32 en 4c), lo que implica diferencias puntuales en las salidas.
- Idiomas soportados limitados a ingles y coreano; el rendimiento en castellano no esta documentado.
- No hay informacion sobre tool calling, agentes, contexto maximo ni modo thinking; no debe asumirse su disponibilidad.
- El formato de pesos es especifico de Tensix; para uso en GPU/CPU es necesario desempacar a BF16, lo que aumenta el tamano y elimina la ventaja de cuantizacion.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- La licencia MIT del modelo base convive con componentes Qwen3.5 bajo Apache 2.0; revisar `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de uso comercial.
- Riesgo de alucinacion no evaluado en la model card; al ser un modelo 9B cuantizado, cabe esperar el comportamiento tipico de modelos de ese tamano.
- El recuento de parametros (9B) procede del nombre del modelo y no esta verificado.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/ornith-1.5-9b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
