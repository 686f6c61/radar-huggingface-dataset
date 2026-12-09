# samurai-hps/Cyber-Frost-35B-MLfix-v3.1-Basalt

## Resumen

Cyber-Frost-35B-MLfix-v3.1-Basalt es una conversión comunitaria no oficial del fine-tune Cyber-Frost-35B de Blackfrost-AI (a su vez derivado de Qwen4-35B-A3B) empaquetada en formato Basalt 0.7.1. El pack integra el adaptador Multilingual Fix LoRA v3.1 de LPFchan fusionado en la cabeza de salida, con el objetivo de mitigar fugas de caracteres chinos (hanzi), mezcla de escrituras y filtraciones de inglés en más de 60 idiomas. Se distribuye como un único fichero de 41,6 GiB con cuantización NVFP4 en los expertos enrutados y int8 por filas en las proyecciones densas.

El modelo es un MoE de 35B parámetros totales con 3B activos (top-8 de 256 expertos sobre 40 capas), y admite entrada de texto, imagen y vídeo. Incorpora dos mecanismos de decodificación especulativa: la cabeza MTP propia del modelo y un drafter de bloques DFlash 2 entrenado específicamente sobre Cyber-Frost. Cada token redactado se verifica con el modelo completo, de modo que los drafters afectan a la velocidad y no a la salida.

La relevancia de este pack radica en su empaquetado para despliegue en una sola GPU consumer de 32 GB, con soporte de contexto declarado de hasta 1.048.576 tokens y un rendimiento medido de 371 tok/s en salida estructurada con DFlash 2. Es, sin embargo, un artefacto de comunidad sin evaluación formal de calidad frente al checkpoint BF16, por lo que debe tratarse como material experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención, GDN, QSA, shared-expert, hyper-connections y cabeza MTP; tower de visión |
| Parametros totales | 35B (aproximado, según nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (aproximado, top-8 de 256 expertos en 40 capas) |
| Longitud de contexto | 524.288 tokens en la configuración de ejemplo; la guía de Basalt indica hasta 1.048.576 |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 por filas con escala FP32 (atención, GDN, QSA, shared-expert, indexer, cabeza de salida), FP8 E4M3 (hyper-connections), BF16 (router, GDN alpha/beta, vision tower), Q8_0 (tabla n-gram por capa, token embedding, MTP denso), Q2_0 (expertos del MTP) |
| Idiomas soportados | No disponible (el pack aplica MLfix v3.1 orientado a más de 60 idiomas, sin listado explícito) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (fichero único `.basalt`, 44.624.659.363 bytes / 41,6 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos de 35B totales y 3B activos, con 40 capas y 256 expertos enrutados por capa seleccionando top-8. La arquitectura incluye proyecciones de atención, GDN, QSA, shared-expert e indexer, además de hyper-connections y una cabeza MTP (multi-token prediction) propia del modelo. El pack incorpora además un tower de visión en BF16 tomado del checkpoint original, que habilita entrada image-text-to-text y vídeo.

La conversión parte del checkpoint FP8 oficial de Blackfrost-AI (commit `dd99f578ab0e88d2e55eed13ee297dd5662b9953`, incluida su carpeta `dflash2/`) y del adaptador MLfix v3.1 de LPFchan (commit `1ae19f23ff965c646e8b751315ee23dc52221f7a`). El LoRA MLfix es de rango 37 sobre `lm_head` únicamente, con `alpha / r = 1`; se fusiona en FP32 y se redondea a BF16 antes de la conversión, alterando el 89,4% de los valores de la cabeza. Los expertos se cuantizan a NVFP4 redondeando una sola vez desde el FP8 en bloques, con escala UE4M3 de mínimo error cuadrático por cada 16 valores y sin conjunto de calibración. La tabla n-gram por capa se mantiene en Q8_0, lo que añade unos 10 GB en disco y requiere unos 20 GiB de RAM con `ple-io ram`. No se documenta el volumen de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto y razonamiento general sobre una base Qwen4-35B-A3B.
- Generación de código: validado con una función Python de números primos correcta y salida estructurada a 371 tok/s con DFlash 2.
- Comprensión de imágenes: el pack describe correctamente una imagen de prueba con un círculo rojo y el número 7391.
- Comprensión de vídeo: requiere bibliotecas compartidas de FFmpeg 6 a 9 junto al ejecutable o en `PATH`.
- Multilingüismo reforzado: MLfix v3.1 amortigua fugas de hanzi, mezcla de escrituras y filtraciones de inglés en lenguas de script latino; verificado en portugués con una respuesta técnica sobre inyección SQL sin fugas.
- Decodificación especulativa con dos drafters: MTP propio y DFlash 2, con verificación por el modelo completo.
- Contexto largo: configuración de ejemplo con 524.288 tokens y KV en int8.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Asistencia técnica multilingüe: el pack está pensado para responder en más de 60 idiomas sin fugas de caracteres chinos ni mezcla de escrituras, lo que lo hace adecuado para soporte en portugués, español u otras lenguas latinas donde el modelo base filtraba términos en inglés.
- Generación de código en producción: la salida estructurada a 371 tok/s con DFlash 2 permite integrarlo en pipelines que requieren JSON o formatos estrictos, con verificación de cada token por el modelo completo.
- Análisis de imágenes en flujos documentales: con `"vision": "1"` o `"dynamic"` puede describir y procesar imágenes en la misma GPU o en una segunda tarjeta, útil para moderación de contenido o extracción de información visual.
- Procesamiento de vídeo: con FFmpeg 6-9 disponible, puede analizar clips cortos para tareas de descripción o clasificación, aunque el coste de VRAM del encoder debe planificarse.
- Procesamiento de documentos largos: con 524.288 tokens de contexto y KV int8, encaja en resumen y extracción sobre corpus extensos que no caben en ventanas de 32K-128K.
- Despliegue en una sola GPU consumer: los expertos ocupan 16,9 GiB y el modelo completo cabe en una tarjeta de 32 GB, lo que permite servir localmente sin clúster.
- Prototipado de investigación sobre MoE cuantizado: útil para estudiar el impacto de NVFP4 e int8 en calidad frente a BF16, dado que el pack documenta el proceso reproducible en `repro/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las comprobaciones realizadas son "quick checks, not an eval" y que no se midió la calidad del pack frente a BF16 (KLD, top-1), el efecto de MLfix tras el redondeo int8 de la cabeza ni la tasa de aceptación de DFlash 2.

| Metrica | Valor | Contexto |
|---|---|---|
| Throughput en salida estructurada | 371 tok/s | Python, con DFlash 2, una tarjeta |
| Tiempo de carga | 30-40 s | 512K contexto, KV int8, visión en segunda tarjeta |
| VRAM en carga | 23,7 GB | Tarjeta de 32 GB, 512K contexto, KV int8 |
| VRAM de expertos | 16,9 GiB | Pesos NVFP4 |
| VRAM del encoder visual | ~1,9 GB | Segunda tarjeta |

## Requisitos de hardware

- VRAM estimada: 16,9 GiB solo para expertos; 23,7 GB medidos con 512K de contexto, KV int8 y visión en segunda tarjeta.
- GPU recomendadas: una tarjeta de 32 GB (por ejemplo, RTX 5090 o similar) aloja el modelo completo; con varias tarjetas, Basalt usa MTP como drafter en lugar de DFlash 2.
- Cabe en GPU consumer: sí, en tarjetas de 32 GB; no se documenta su funcionamiento en tarjetas de 24 GB o menos.
- Opciones de despliegue: exclusivamente Basalt 0.7.1 o superior mediante `bin/basalt serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Memoria del sistema: unos 20 GiB de RAM con `ple-io ram` para mantener la tabla n-gram; el modo `direct` lee sus filas del SSD.
- Latencia y throughput: 371 tok/s en salida estructurada con DFlash 2 en una tarjeta; carga en 30-40 s con 512K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cyber-Frost-35B-MLfix-v3.1-Basalt | 35B totales / 3B activos | 524K en config; hasta 1.048.576 según Basalt | Apache 2.0 | Basalt NVFP4/int8 | Pack comunitario con MLfix v3.1 y DFlash 2 |
| johnlockejrr/Cyber-Frost-35B-MLfix-Basalt | 35B totales / 3B activos | No disponible | Apache 2.0 | Basalt | Usa MLfix v3.0, tabla n-gram en IQ4_NL (unos 10 GB menos) y conversión desde BF16 |
| Blackfrost-AI/Cyber-Frost-35B-FP8 | 35B totales / 3B activos | No disponible | No disponible | FP8 | Checkpoint fuente, sin MLfix fusionado ni empaquetado Basalt |
| Blackfrost-AI/Cyber-Frost-35B-DFlash2 | 35B totales / 3B activos | No disponible | No disponible | No disponible | Drafter DFlash 2 entrenado sobre Cyber-Frost, incluido en este pack |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento entre estas variantes.

## Limitaciones y advertencias

- Conversión comunitaria no oficial: el autor la califica explícitamente como "unofficial community conversion", sin respaldo de Blackfrost-AI ni de LPFchan.
- Calidad no evaluada: no se midió KLD ni top-1 frente al checkpoint BF16, ni el efecto de MLfix tras el redondeo int8 de la cabeza, ni la tasa de aceptación de DFlash 2.
- Las cifras del adaptador MLfix fueron medidas por su autora sobre Qwen4 estándar en llama.cpp, no sobre este pack.
- Solo funciona con Basalt 0.7.1 o superior; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- El vídeo requiere bibliotecas compartidas de FFmpeg 6 a 9 junto al ejecutable o en `PATH`; sin ellas la entrada de vídeo no funcionará.
- El modo por defecto `ple-io direct` lee la tabla n-gram del SSD, lo que puede degradar la latencia; `ple-io ram` exige unos 20 GiB de RAM adicionales.
- Con varias GPU, Basalt cambia el drafter a MTP, de modo que el rendimiento de DFlash 2 solo aplica en configuración de una tarjeta.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni listado de idiomas soportados; debe asumirse el comportamiento del modelo base Qwen4.
- Licencia Apache 2.0 declarada, pero al derivar de checkpoints de terceros conviene verificar las condiciones de los modelos base antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samurai-hps/Cyber-Frost-35B-MLfix-v3.1-Basalt
- Modelo base FP8: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-FP8
- Drafter DFlash 2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Adaptador MLfix v3.1: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Pack alternativo con MLfix v3.0: https://huggingface.co/johnlockejrr/Cyber-Frost-35B-MLfix-Basalt
