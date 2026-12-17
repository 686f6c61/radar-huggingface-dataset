# Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-Tenstorrent-Tensix es una version cuantizada del modelo de sintesis de voz Qwen3-TTS-12Hz-1.7B-CustomVoice de Qwen, adaptada especificamente para ejecutarse en aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El modelo original es un sistema text-to-speech de 1.7B parametros que genera audio a 12 Hz, con soporte para voces personalizadas y seleccion de hablante integrado.

La relevancia de esta version radica en que permite desplegar TTS de alta calidad sobre hardware NPU de Tenstorrent en lugar de GPUs convencionales, con formatos de cuantizacion block-floating-point (bfloat4_b y bfloat8_b) disenados para las tiles Tensix. El repositorio ofrece dos variantes empaquetadas (`bfp4-packed` y `bfp8-packed`) con pesos en formato safetensors y metadatos TT-NN, cargables mediante la herramienta tensix-runner.

Al tratarse de un proyecto comunitario independiente (no afiliado a Tenstorrent Inc.), su interes principal es para desarrolladores que ya trabajan con el stack tt-metal/ttnn/tt-forge y buscan inferencia de voz en hardware Tensix con bajo consumo energetico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de sintesis de voz (text-to-speech) basado en el Qwen3-TTS-12Hz-1.7B-CustomVoice original; pesos cuantizados en formato block-floating-point para tiles Tensix |
| Parametros totales | 1.7B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8); cabezas, proyeccion de texto y resto en bf16 |
| Idiomas soportados | no disponible (la model card menciona seleccion de idioma con `--language`, por defecto auto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles TT-NN Tensix (`tensix_pack.json`, `quant4.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-1.7B-CustomVoice es un sistema de sintesis de voz de Qwen que opera a una tasa de 12 Hz y soporta voces personalizadas. La version de Xylolabs no reentrena el modelo, sino que cuantiza los pesos para el acelerador Tensix usando block-floating-point: en la variante `bfp4-packed` la atencion y MLP del modulo Talker usan bfloat4_b mientras que el predictor de codigos y el decoder de voz usan bfloat8_b; en `bfp8-packed` todo el Talker, predictor de codigos y decoder usan bfloat8_b. Las cabezas, la proyeccion de texto y el resto de capas permanecen en bf16.

Los pesos se empaquetan como tiles Tensix mediante tensix-bfp-gptq y se cargan con tensix-runner. El proceso de calibracion GPTQ para `bfp4-packed` utiliza texto en ingles. La model card indica que `check --host` verifica la lectura de los 900 tensores de cada carpeta sobre sus rejillas BFP/bf16. No se detallan datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto de entrada, con salida en fichero WAV.
- Seleccion de hablante integrado mediante el parametro `--speaker` (la model card menciona el hablante "Ryan" en los benchmarks).
- Seleccion de idioma mediante `--language` (por defecto auto).
- Soporte de voces personalizadas heredado del modelo base CustomVoice.
- Ejecucion en hardware Tenstorrent Tensix (Blackhole p300c) mediante tensix-runner.
- Modo eager y modo traced dual-stack (`--kernels`) con resultados bit-exactos respecto a eager en equivalentes desempaquetados.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es un modelo especifico de TTS.

## Casos de uso

- Sintesis de voz en dispositivos con NPU Tenstorrent: el modelo permite generar audio localmente en chips Blackhole o Wormhole sin depender de GPU, con consumo de 35-46 W segun variante y modo, adecuado para entornos embebidos o de borde.
- Generacion de locuciones para contenido en ingles: con la variante `bfp4` en modo traced se alcanza un RTF de 0.421 (mas rapido que tiempo real) y 2.63 s hasta el primer audio, util para narracion de videos o audiolibros en pipelines batch.
- Asistentes de voz con hablante fijo: el parametro `--speaker` permite fijar una voz consistente (por ejemplo "Ryan") en aplicaciones de atencion al cliente o interfaces conversacionales.
- Prototipado de TTS multilingue: el parametro `--language` con valor auto permite experimentar con distintos idiomas, aunque la model card no detalla la lista soportada.
- Evaluacion de cuantizacion BFP en produccion de audio: las dos variantes (`bfp4-packed` y `bfp8-packed`) permiten comparar calidad y rendimiento entre 4 y 8 bits de bloque sobre el mismo modelo base.
- Integracion en pipelines tt-metal/ttnn: al estar empaquetado como tiles TT-NN, el modelo se puede cargar directamente con tensix-runner o desempaquetar con tensix-bfp-gptq para integrarlo en flujos existentes de inferencia Tensix.
- Investigacion en eficiencia energetica de TTS: los datos de potencia (35.2-45.9 W) y RTF publicados permiten comparar el coste energetico por segundo de audio frente a alternativas en GPU.

## Benchmarks y rendimiento

La model card publica resultados en un unico chip Tenstorrent Blackhole p300c mediante `tensix-runner speak` (modo eager: 4 frases en ingles, hablante Ryan, seed 0; modo traced dual-stack `--kernels`: greedy bit-exacto frente a eager en equivalentes desempaquetados).

| Variante | Modo | Warm RTF | Wall / First audio (s) | Audio (s) | Chip power (W) |
|---|---|---:|---:|---:|---:|
| bfp4 | traced `--kernels` | 0.421 | 2.63 | 6.24 | 45.9 |
| bfp8 | traced `--kernels` | 0.499 | 3.39 | 6.80 | 41.1 |
| bfp4-packed | eager | 2.0024 | 10.36 | 20.72 | 35.2 |
| bfp8-packed | eager | 2.0894 | 11.11 | 21.28 | 36.8 |

No se han publicado resultados de benchmarks de calidad de audio (MOS, WER, etc.) ni comparativas con otros modelos TTS en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c; la model card menciona tambien Wormhole como marca de Tenstorrent Inc.).
- VRAM estimada: no aplica en el sentido tradicional; el modelo se ejecuta sobre la memoria del chip Tensix. El tamano de cada carpeta es 1967.99 MiB (`bfp4-packed`) y 2639.99 MiB (`bfp8-packed`).
- GPU recomendadas: no aplica; este repositorio esta cuantizado especificamente para Tensix. Para GPU habria que usar el modelo base Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice.
- Cabe en consumer GPU: no es el objetivo de esta version; no se documenta soporte para GPU consumer.
- Opciones de despliegue: tensix-runner (`e4361257`+) para carga directa; tensix-bfp-gptq para desempaquetar; stack tt-metal/ttnn/tt-forge.
- Latencia y throughput: segun la tabla de benchmarks, en modo traced `--kernels` el RTF es 0.421 (bfp4) y 0.499 (bfp8), con 2.63 s y 3.39 s hasta el primer audio respectivamente; en modo eager el RTF sube a ~2.0-2.09.
- Consumo: 35.2-45.9 W en chip segun variante y modo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-Tenstorrent-Tensix | 1.7B | no disponible | Tenstorrent Tensix (Blackhole/Wormhole) | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (base) | 1.7B | no disponible | GPU/CPU generico | Apache 2.0 (segun este repo) | Hugging Face (modelo base oficial) |
| Otros modelos TTS open source de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque la informacion disponible no incluye datos de otros modelos TTS comparables. La diferencia clave frente al base es el hardware objetivo (Tensix en lugar de GPU) y la cuantizacion BFP4/BFP8.

## Limitaciones y advertencias

- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Solo ejecutable en hardware Tensix: no es un modelo para GPU o CPU convencionales; requiere tensix-runner o desempaquetado con tensix-bfp-gptq.
- La calibracion GPTQ de `bfp4-packed` se realizo con texto en ingles, lo que puede degradar la calidad en otros idiomas.
- No se publican metricas de calidad de audio (MOS, WER, similitud de hablante) ni evaluaciones multilingues.
- La lista de idiomas soportados no esta disponible; el parametro `--language` por defecto es auto.
- No se detallan sesgos conocidos ni riesgos de alucinacion especificos del modelo TTS en la informacion disponible.
- El modelo base puede tener restricciones adicionales no reflejadas en la licencia Apache 2.0 de esta cuantizacion; conviene revisar la model card del base y el fichero NOTICE.
- El repositorio tenia 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria amplia.
- Los benchmarks publicados son de un unico chip Blackhole p300c y un unico conjunto de 4 frases en ingles; no son representativos de todos los escenarios.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Revision del modelo base citada: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice/tree/0c0e3051f131929182e2c023b9537f8b1c68adfe
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
