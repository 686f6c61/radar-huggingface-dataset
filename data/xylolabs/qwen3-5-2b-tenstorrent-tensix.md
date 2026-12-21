# Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix

## Resumen

Qwen3.5-2B-Tenstorrent-Tensix es una cuantizacion del modelo multimodal Qwen/Qwen3.5-2B preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El modelo base es un modelo de 2.000 millones de parametros de la familia Qwen3.5 con pipeline `image-text-to-text`, es decir, acepta imagen y texto como entrada y genera texto. Esta version reempaqueta los pesos en el formato nativo de Tenstorrent: tiles `bfloat4_b` (block floating point de 4 bits) para las capas DeltaNet, atencion y MLP, mientras que los tensores restantes se mantienen en BF16/FP32.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo de 2B multimodal sobre hardware no-GPU (ASIC Tensix) con cuantizacion agresiva a 4 bits y perdida de calidad medida (KL medio de 0,0577 frente a BF16). El repositorio ocupa 2,6 GB en formato empaquetado, lo que permite desplegarlo en una sola placa Blackhole p300c con 59,3 W de consumo y 183,68 tok/s sostenidos en decodificacion.

Se trata de un proyecto comunitario independiente, no afiliado a Tenstorrent Inc., con licencia Apache 2.0 heredada del modelo base. Los idiomas declarados son ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con DeltaNet, atencion y MLP (segun carpetas descritas en la model card) |
| Parametros totales | 2.000 millones (modelo base Qwen3.5-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (block floating point de 4 bits) en DeltaNet, atencion y MLP; BF16/FP32 en el resto de tensores |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados en `bfp4-packed/` (safetensors); se pueden desempaquetar a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura hibrida que combina capas DeltaNet (una variante de atencion lineal con estado recurrente) con capas de atencion y MLP convencionales. La cuantizacion de Xylolabs aplica `bfloat4_b`, un formato de bloque de punto flotante de 4 bits, a las tres familias de capas (DeltaNet, atencion y MLP), dejando el resto de tensores en BF16 o FP32. Los pesos resultantes se almacenan como tiles Tensix, el formato nativo del acelerador, y se empaquetan en `bfp4-packed/`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. La model card unicamente reporta la fidelidad de la cuantizacion: KL medio de 0,0577 frente a BF16, y una verificacion por capas (capas 0, 12 y 23) con PCC >= 0,999892 y coincidencia de decodificacion greedy con Transformers en 32/32 tokens para configuraciones de 1, 2 y 4 chips. Las mediciones se realizaron con `ttnn 0.83.0` y `tensix-runner` en los commits `ce67aea`/`61c7a31` con kernels `02d7470`/`2dae43e`.

## Capacidades

- Generacion de texto a partir de entradas de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento multimodal: el modelo base Qwen3.5-2B esta disenado para tareas que combinan vision y lenguaje.
- Soporte multilingue limitado a ingles y coreano segun los metadatos del repositorio.
- Ejecucion en hardware Tenstorrent Tensix mediante `tensix-runner`, con decodificacion trazada (traced decode) y MTP desactivado en las mediciones.
- Compatibilidad con despliegue multi-chip (1, 2 y 4 chips Blackhole) segun los datos de rendimiento publicados.
- Capacidad de desempaquetado a BF16 para inspeccion o reutilizacion fuera del acelerador.
- No se documenta soporte de tool calling, function calling, modo thinking ni capacidades de audio en la informacion disponible.

## Casos de uso

- Inferencia multimodal en el borde con bajo consumo: el modelo corre en una placa Blackhole p300c a 59,3 W y 183,68 tok/s sostenidos, adecuado para despliegues donde la potencia electrica es una restriccion (estaciones de trabajo, laboratorios, dispositivos embebidos con acelerador Tensix).
- Procesamiento de documentos con imagen y texto: al aceptar entradas `image-text-to-text`, puede extraer informacion de capturas, formularios o graficos y generar resumenes en ingles o coreano.
- Prototipado de pipelines de vision-lenguaje sobre hardware no-GPU: util para equipos que evaluan alternativas a CUDA y quieren medir latencia y throughput reales en Tensix antes de comprometerse con la plataforma.
- Servicio de chat multimodal de baja latencia en un solo chip: con 158,64 tok/s en `tg128 d=0` y 159,07 tok/s en `tg128 d=4096`, es viable para asistentes conversacionales con contexto moderado.
- Escalado horizontal en configuraciones multi-chip: con 4 chips se alcanzan 276,49 tok/s sostenidos y 6.923,02 tok/s en `pp512`, util para servir varios usuarios concurrentes en un nodo TT-QuietBox 2.
- Investigacion sobre cuantizacion block floating point: el repositorio incluye el formato `bfloat4_b` y herramientas de empaquetado/desempaquetado, por lo que sirve como referencia para estudiar el impacto de 4 bits en modelos hibridos DeltaNet.
- Evaluacion comparativa de fidelidad de cuantizacion: la metrica KL frente a BF16 (0,0577) y la verificacion por capas permiten reproducir experimentos de degradacion en modelos de 2B.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.417,97 | 158,64 | 159,07 | 183,68 | 59,3 | 0,323 |
| `bfp4-packed/` | 2 | 7.868,39 | 186,36 | 182,89 | 208,11 | 105,1 | 0,505 |
| `bfp4-packed/` | 4 | 6.923,02 | 243,90 | 235,61 | 276,49 | 187,2 | 0,677 |

Calidad de cuantizacion:

| Metrica | Valor |
|---|---|
| KL medio frente a BF16 | 0,0577 |
| PCC en capas 0, 12 y 23 | >= 0,999892 |
| Coincidencia greedy decode vs. Transformers | 32/32 tokens (1c, 2c, 4c) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio en dispositivo: el repositorio empaquetado ocupa 2,6 GB, por lo que el modelo cabe holgadamente en una placa Blackhole p300c individual.
- GPU recomendadas: no aplica; el modelo esta disenado para aceleradores Tenstorrent Tensix (Blackhole p300c, Wormhole). No se documenta ejecucion en GPU NVIDIA o AMD.
- Cabe en GPU consumer: no disponible; el formato de tiles Tensix no es directamente compatible con CUDA.
- Opciones de despliegue: `tensix-runner` (commit `ce67aea` o posterior) para carga directa; `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`) para desempaquetar a BF16.
- Latencia y throughput: 183,68 tok/s sostenidos en 1 chip, 208,11 tok/s en 2 chips y 276,49 tok/s en 4 chips; energia de 0,323, 0,505 y 0,677 J/tok respectivamente.
- Configuracion medida: TT-QuietBox 2 con Blackhole p300c a 180 W TDP, relojes de fabrica, batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Tenstorrent-Tensix (este) | 2B | no disponible | Tiles Tensix `bfloat4_b`, Tenstorrent Blackhole/Wormhole | Apache 2.0 | Hugging Face, 47 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Safetensors BF16, GPU/CPU | Apache 2.0 | Hugging Face |
| Otros modelos de 2B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de alternativas equivalentes en hardware Tensix ni de otros modelos de 2B con pipeline `image-text-to-text`.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una perdida de calidad medible (KL medio de 0,0577 frente a BF16); en tareas sensibles a precision puede ser insuficiente.
- El modelo solo declara soporte para ingles y coreano; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas con ventanas largas.
- El formato de pesos es especifico de Tenstorrent Tensix; no es directamente portable a GPU sin desempaquetar a BF16 y perder la ventaja de la cuantizacion.
- Requiere versiones concretas de software (`ttnn 0.83.0`, `tensix-runner` commit `ce67aea` o posterior, kernels `02d7470`/`2dae43e`); versiones distintas pueden no ser compatibles.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se documentan mitigaciones de sesgo, riesgo de alucinacion ni evaluaciones de seguridad en la model card.
- El numero de descargas (47) y likes (0) es bajo, lo que sugiere poca validacion comunitaria hasta la fecha.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` por los cambios introducidos respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-2b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
