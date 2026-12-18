# Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-2B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen/Qwen3.5-2B preparada por Xylolabs para su ejecucion en hardware Tenstorrent Tensix (arquitectura Blackhole). La cuantizacion convierte los tensores de DeltaNet, atencion y MLP al formato de bloque flotante `bfloat4_b` empaquetado en tiles Tensix, mientras que el resto de tensores permanecen en BF16/FP32. El resultado es un repositorio de 2,6 GB con pesos listos para cargar mediante `tensix-runner` o para desempaquetar a BF16 con `tensix_bfp.packed unpack`.

El modelo base es un Qwen3.5 de 2B parametros con pipeline image-text-to-text, por lo que hereda capacidades multimodales (texto e imagen) y una ventana de contexto propia de la familia Qwen3.5. La relevancia de esta ficha radica en que demuestra una ruta de despliegue de bajo consumo en aceleradores Tenstorrent: en un chip Blackhole p300c con TDP de 180 W se miden 5.417,97 tok/s en pp512, 158,64-159,07 tok/s en tg128 y un consumo sostenido de 59,3 W con 0,323 J/token.

La ficha se centra en los datos verificables de la model card y del repositorio; los detalles no documentados (numero exacto de parametros activos, composicion del dataset de entrenamiento, benchmarks de calidad del modelo base) se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con modulos DeltaNet, atencion y MLP; cuantizacion en tiles Tensix |
| Parametros totales | 2B (segun el nombre del modelo base Qwen/Qwen3.5-2B; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (block floating point) en DeltaNet, atencion y MLP; resto de tensores en BF16/FP32 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`); posibilidad de desempaquetar a BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B es un transformer multimodal de la familia Qwen3.5 con soporte image-text-to-text. La model card de esta version cuantizada no detalla la arquitectura interna mas alla de mencionar que los tensores cuantizados corresponden a DeltaNet, atencion y MLP, lo que sugiere una arquitectura hibrida con capas DeltaNet (atención lineal/SSM) combinadas con atencion estandar. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica de esta publicacion es la cuantizacion a `bfloat4_b` en formato de tiles Tensix, con una perdida medida de KL media de 0,0577 frente a BF16. El proceso de cuantizacion se realiza con la herramienta `tensix-bfp-gptq` de Xylolabs. La inferencia se ejecuta con `tensix-runner` sobre `ttnn 0.83.0`; en el chip Blackhole p300c, las capas 0, 12 y 23 alcanzan un PCC de al menos 0,999974 y la decodificacion greedy coincide con Transformers en 32 de 32 tokens.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.5-2B.
- Procesamiento image-text-to-text (entrada de imagen y texto, salida de texto).
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos del repositorio.
- Ejecucion en hardware Tenstorrent Tensix mediante `tensix-runner`, con decodificacion trazada y soporte de batch 1.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking ni audio.

## Casos de uso

- Inferencia de bajo consumo en aceleradores Tenstorrent: el modelo esta disenado para ejecutarse en un chip Blackhole p300c con 59,3 W medidos y 0,323 J/token, lo que lo hace adecuado para despliegues con restricciones termicas o de energia.
- Procesamiento multimodal en el borde: al ser un modelo image-text-to-text de 2B, puede emplearse para descripcion de imagenes o respuesta a preguntas visuales en entornos donde no hay GPU convencional.
- Servicio de chat en ingles y coreano: la ventana de contexto y el tamano compacto permiten atender conversaciones multi-turno en esos dos idiomas.
- Prototipado de pipelines de cuantizacion: el repositorio sirve como referencia para evaluar la perdida de calidad de `bfloat4_b` (KL 0,0577 frente a BF16) antes de aplicar la misma tecnica a modelos mayores.
- Validacion de kernels Tensix: las metricas de pp512 y tg128 permiten comparar versiones de `ttnn` y `tensix-runner` en tareas de regresion de rendimiento.
- Despliegue en entornos con `tensix-runner`: la carga directa de `bfp4-packed/` simplifica la integracion en aplicaciones que ya usan el stack de Xylolabs.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`, `tensix-runner ce67aea`):

| Metrica | Valor |
|---|---|
| pp512 (tok/s) | 5.417,97 |
| tg128 d=0 (tok/s) | 158,64 |
| tg128 d=4096 (tok/s) | 159,07 |
| Decodificacion sostenida (tok/s) | 183,68 |
| Potencia (W) | 59,3 |
| Energia (J/tok) | 0,323 |
| KL media frente a BF16 | 0,0577 |
| PCC capas 0, 12 y 23 | >= 0,999974 |
| Coincidencia greedy con Transformers | 32/32 tokens |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: chip Tenstorrent Blackhole p300c (TT-QuietBox 2), con 180 W TDP.
- VRAM estimada: no disponible; el modelo se ejecuta en memoria del acelerador Tenstorrent, no en GPU convencional.
- GPU recomendadas: no aplica; el formato de pesos es especifico de Tensix.
- Opciones de despliegue: `tensix-runner` (version `ce67aea` o posterior) para carga directa de `bfp4-packed/`; desempaquetado a BF16 con `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq` para otros entornos.
- Latencia y throughput: 5.417,97 tok/s en pp512, 158,64-159,07 tok/s en tg128 y 183,68 tok/s en decodificacion sostenida sobre un chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Tenstorrent-Tensix-BFP4 | 2B (sin verificar) | no disponible | Tiles Tensix `bfloat4_b` | apache-2.0 | Hugging Face, 83 descargas |
| Qwen/Qwen3.5-2B (base) | 2B (sin verificar) | no disponible | safetensors BF16 | apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3.5-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de calidad medible: KL media de 0,0577 frente a BF16.
- Los pesos estan empaquetados como tiles Tensix; no son directamente cargables en transformers sin desempaquetar a BF16.
- Idiomas soportados limitados a ingles y coreano segun los metadatos.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- El recuento de parametros de 2B procede del nombre del modelo base y no ha sido verificado.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse los avisos de `LICENSE` y `NOTICE` del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Herramienta tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
