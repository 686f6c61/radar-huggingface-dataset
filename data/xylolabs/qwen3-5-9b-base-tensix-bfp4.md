# Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4

## Resumen

Qwen3.5-9B-Base-Tensix-BFP4 es una version cuantizada del modelo base Qwen/Qwen3.5-9B-Base, preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole/Wormhole) mediante los formatos de bloque `bfloat4_b` y `bfloat8_b` propios de tt-metal/ttnn. El objetivo no es servir como checkpoint general en GPU, sino como artefacto listo para `tensix-runner` y el stack `tt-forge`, con tiles empaquetados y trazado de decodificacion de texto.

El modelo subyacente es un transformer causal multimodal (language model con vision encoder) de 9.000 millones de parametros, dimension oculta 4096 y vocabulario de 24.832 tokens, con arquitectura hibrida que combina Gated Delta Networks y Mixture-of-Experts disperso, segun la model card del modelo base. La cuantizacion se aplica a atencion, MLP y DeltaNet, dejando el resto de tensores en BF16/FP32, con dos carpetas de distribucion: `bfp4-packed/` (9,377 GB empaquetados, KL medio 0,02453 frente a BF16) y `bfp8-packed/` (12,833 GB, KL medio 0,00064).

Su relevancia es acotada pero concreta: permite desplegar un modelo de 9B con capacidades multimodales sobre hardware no-GPU con presupuesto de energia bajo (70,6 W por chip en bfp4 con un solo chip Blackhole p300c) y throughput de decodificacion sostenida de 63,78 tok/s por chip. Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated Delta Networks + Mixture-of-Experts disperso, con vision encoder (early fusion multimodal) |
| Parametros totales | 9B (segun model card del modelo base); numero de parametros activos no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point, formato Tensix); resto de tensores en BF16/FP32 |
| Idiomas soportados | 201 idiomas y dialectos segun el modelo base; la evaluacion KL cubre 8.188 posiciones en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; descompresion a BF16 con `tensix_bfp.packed unpack` |

Datos adicionales: dimension oculta 4096, embedding de tokens 24.832, tamano del repo 16,7 GB, pipeline declarado `image-text-to-text`.

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base emplea una arquitectura hibrida que combina Gated Delta Networks (una forma de attention lineal con estado recurrente) con capas de Mixture-of-Experts disperso. El entrenamiento del base incluye pre-entrenamiento y post-entrenamiento con fusion temprana de tokens multimodales (texto e imagen en el mismo flujo de pre-entrenamiento), lo que le permite alcanzar paridad con Qwen3 en razonamiento, codigo, agentes y comprension visual, segun la model card upstream. Tambien se menciona RL escalado en entornos de millones de agentes con distribuciones de tarea progresivamente complejas, y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100% respecto a texto puro.

Sobre esa base, Xylolabs aplica cuantizacion de bloque a los tensores de atencion, MLP y DeltaNet, mapeandolos a los formatos nativos de Tenstorrent: `bfloat4_b` para atencion, MLP y la mayor parte de DeltaNet en la variante bfp4, con las matrices `a`/`b` de DeltaNet en `bfloat8_b`; y `bfloat8_b` para atencion, DeltaNet y MLP en la variante bfp8. El resto de tensores permanece en BF16/FP32. La calidad se mide con divergencia KL frente a BF16 sobre 8.188 posiciones de texto plano en ingles y coreano: 0,02453 para bfp4 y 0,00064 para bfp8. En Blackhole p300c, las capas 0, 16 y 31 alcanzan PCC >= 0,999993 y la decodificacion greedy coincide con Transformers en 32/32 tokens en todas las filas medidas.

## Capacidades

- Generacion de texto y modelado de lenguaje causal en modo base (pre-entrenado, no instruido).
- Razonamiento, codigo, matematicas y tareas de agentes heredados del modelo base Qwen3.5.
- Comprension visual: pipeline `image-text-to-text`, con ejecucion de imagen + texto (`--image`) soportada en Blackhole con `tensix-runner` `75a66da` o posterior.
- Capacidades multilingues amplias (201 idiomas y dialectos declarados por el modelo base).
- Fine-tuning y LoRA/PEFT: los tokens de control (`<|im_start|>`, `<|im_end|>`) estan entrenados para permitir PEFT estilo LoRA con la plantilla de chat oficial sin reentrenar embeddings.
- Soporte de tool calling y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada para este checkpoint base.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia sobre aceleradores Tenstorrent: despliegue en Blackhole p300c (TT-QuietBox 2) con `tensix-runner`, usando `bfp4-packed/` para maximizar throughput (63,78 tok/s sostenidos por chip) o `bfp8-packed/` cuando se prioriza fidelidad (KL 0,00064).
- Prototipado de pipelines multimodales en hardware no-GPU: ejecucion de tareas image-text-to-text con `--image` en Blackhole, util para equipos que evaluan alternativas a GPU en entornos de borde o con restricciones de consumo.
- Fine-tuning de dominio: al ser un checkpoint base y no instruido, es adecuado como punto de partida para LoRA/PEFT con la plantilla de chat oficial, aprovechando que los tokens de control ya estan entrenados.
- Experimentos de investigacion en cuantizacion de bloque: las dos variantes permiten comparar el impacto de bfloat4_b frente a bfloat8_b con una metrica reproducible (KL sobre 8.188 posiciones) y verificar convergencia de capas concretas (0, 16, 31 con PCC >= 0,999993).
- Despliegue con presupuesto energetico ajustado: 70,6 W y 1,108 J/tok en bfp4 con un chip, 134,4 W y 1,421 J/tok con dos chips, 234,9 W y 1,789 J/tok con cuatro chips, relevante para escenarios donde la eficiencia energetica es criterio de seleccion.
- Evaluacion de escalado multi-chip: el modelo escala de 56,03 a 120,18 tok/s en tg128 d=0 al pasar de 1 a 4 chips, lo que permite medir rendimiento y coste de comunicacion en configuraciones Tensix multi-chip.
- Conversión y analisis de pesos: descompresion de tiles empaquetados a BF16 con `python -m tensix_bfp.packed unpack` para inspeccionar o reutilizar los pesos fuera del stack Tensix.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion de texto trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.772,18 | 56,03 | 56,25 | 63,78 | 70,6 | 1,108 |
| `bfp4-packed/` | 2 | 4.510,68 | 87,98 | 86,00 | 94,57 | 134,4 | 1,421 |
| `bfp4-packed/` | 4 | 5.064,60 | 120,18 | 117,64 | 131,32 | 234,9 | 1,789 |
| `bfp8-packed/` | 1 | 1.602,25 | 40,95 | 42,34 | 45,62 | 74,0 | 1,622 |

Calidad de cuantizacion (KL medio frente a BF16 sobre 8.188 posiciones de texto plano en ingles y coreano):

| Carpeta | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 9,377 | 0,02453 |
| `bfp8-packed/` | 12,833 | 0,00064 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el artefacto esta pensado para aceleradores Tenstorrent Tensix, no para GPU NVIDIA/AMD.
- GPU recomendadas: no disponible. El modelo no esta orientado a GPU; la ejecucion documentada es en Blackhole p300c (TT-QuietBox 2) mediante `tensix-runner`.
- Cabe en consumer GPU: no disponible. No hay informacion sobre ejecucion en GPU de consumo; el formato `bfloat4_b`/`bfloat8_b` es especifico de Tensix.
- Opciones de despliegue: `tensix-runner` (`ce67aea` o posterior; imagen + texto requiere `75a66da` o posterior), `tt-metal`/`ttnn` (0.83.0 en las mediciones), `tt-forge`. Descompresion a BF16 con `tensix_bfp.packed unpack` desde `tensix-bfp-gptq`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: 56,03 tok/s (tg128 d=0) con 1 chip en bfp4, 87,98 con 2 chips, 120,18 con 4 chips; 40,95 tok/s con 1 chip en bfp8. Prefill pp512 de 2.772,18 tok/s con 1 chip en bfp4 y 1.602,25 tok/s en bfp8.
- Consumo: 70,6 W (1 chip bfp4), 134,4 W (2 chips), 234,9 W (4 chips), 74,0 W (1 chip bfp8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4 | 9B | no disponible | bfloat4_b / bfloat8_b, Tenstorrent Tensix | Apache 2.0 | Hugging Face, 103 descargas, 0 likes |
| Qwen/Qwen3.5-9B-Base | 9B | no disponible | safetensors BF16, GPU (Transformers, vLLM, SGLang) | Apache 2.0 | Hugging Face (upstream) |
| Qwen3.5-9B-Base en bfp8-packed | 9B | no disponible | bfloat8_b, Tenstorrent Tensix | Apache 2.0 | Incluido en el mismo repo |

La comparativa con otros modelos de 9B fuera de la familia Qwen3.5 no esta disponible en la informacion proporcionada. Frente al checkpoint upstream, la diferencia clave es el formato: el base se sirve en BF16 para GPU, mientras que esta variante entrega tiles Tensix empaquetados con perdida de calidad medida (KL 0,02453 en bfp4, 0,00064 en bfp8).

## Limitaciones y advertencias

- Es un modelo base pre-entrenado, no instruido: no esta pensado para interaccion directa, sino para fine-tuning, in-context learning y experimentacion.
- La cuantizacion bfp4 introduce una divergencia medible frente a BF16 (KL medio 0,02453 sobre texto en ingles y coreano); para tareas sensibles a fidelidad conviene bfp8 (KL 0,00064) a costa de menor throughput (40,95 frente a 56,03 tok/s con 1 chip).
- La evaluacion de calidad KL solo cubre 8.188 posiciones de texto plano en ingles y coreano; no hay datos publicados para otros idiomas ni para modalidad visual.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo base sin post-entrenamiento de alineamiento instructivo, la tendencia a generar contenido no verificado es mayor que en variantes chat.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el proyecto es comunitario e independiente, sin afiliacion ni respaldo de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Dependencia fuerte de hardware y software especificos: requiere `tensix-runner` (`ce67aea` o posterior), `ttnn 0.83.0` y kernels en revisiones concretas (`02d7470`); la ejecucion de imagen + texto exige `75a66da` o posterior.
- El comando de descarga de la model card referencia el repo `Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix`, distinto del ID `Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4`; conviene verificar la ruta antes de automatizar descargas.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones o documentos largos sin consultar la configuracion del modelo base.
- El recuento de parametros del repo no esta verificado; no debe inferirse VRAM ni tamano de pesos a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- README upstream (referencia): https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/68c46c4b3498877f3ef123c856ecfde50c39f404/README.md
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4/blob/main/BENCHMARKS.md
