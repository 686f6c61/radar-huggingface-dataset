# Xylolabs/Qwen3.5-27B-MLX-8bit

## Resumen

Qwen3.5-27B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen3.5-27B, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo base es un modelo multimodal de Qwen con 27.000 millones de parametros, orientado a tareas de imagen-texto-a-texto y conversacion, distribuido bajo licencia Apache 2.0.

La relevancia de esta version radica en que permite ejecutar un modelo de 27B en equipos Mac con memoria unificada de 48 GB o superior, manteniendo una fidelidad muy alta respecto a la referencia BF16: la divergencia KL media en WikiText-2 es de 0,002319 con un 98,41% de acuerdo top-1. El repositorio ocupa 29,1 GB y se distribuye en safetensors para la libreria mlx.

Xylolabs publica ademas variantes de 6, 4 y 3 bits del mismo modelo, lo que permite ajustar el equilibrio entre calidad y huella de memoria segun el hardware disponible. La version de 8 bits es la de mayor fidelidad de la familia y la recomendada para equipos con 48 GB o mas de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5; transformer multimodal segun pipeline image-text-to-text) |
| Parametros totales | 27.000 millones (segun denominacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (MLX); variantes hermanas en 6, 4 y 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen3.5-27B en la informacion proporcionada. El pipeline declarado es image-text-to-text, lo que indica que el modelo acepta entradas de imagen y texto y genera texto, por lo que incorpora algun componente de vision ademas del backbone de lenguaje. El tag qwen3_5 y el nombre del modelo base confirman que se trata de la generacion 3.5 de la familia Qwen.

Esta version concreta es una cuantizacion post-entrenamiento de 8 bits realizada por Xylolabs con su herramienta tensix-bfp-gptq, orientada a MLX. La model card reporta metricas de fidelidad frente a la referencia BF16 en tres conjuntos: WikiText-2 (KL 0,002319, top-1 98,41%), chat (KL 0,000775, top-1 98,69%) y prosa reservada (KL 0,000902, top-1 98,64%), con una verificacion de respuestas de 7/7. No se detallan los datos de entrenamiento del modelo base ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text): el modelo acepta imagenes y texto como entrada.
- Razonamiento y conversacion multi-turno, segun el tag conversational.
- Decodificacion especulativa MTP: la model card indica soporte para MTP speculative decoding en oMLX >= 0.8.6rc1 mediante la opcion mtp_enabled = true.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local en Mac con Apple Silicon: el modelo esta cuantizado en MLX y cabe en equipos con 48 GB de memoria unificada con contexto de 32K, lo que permite desplegar un modelo de 27B en un MacBook Pro o Mac mini sin GPU dedicada.
- Asistentes conversacionales multimodales en local: al aceptar entradas de imagen y texto, puede usarse para responder preguntas sobre imagenes en entornos donde los datos no deben salir del equipo.
- Prototipado de aplicaciones de vision-lenguaje: desarrolladores que necesiten evaluar un modelo image-text-to-text de 27B en un Mac pueden usar esta version sin depender de servicios en la nube.
- Investigacion con requisitos de privacidad: al ejecutarse en local con licencia Apache 2.0, es adecuado para experimentos con datos sensibles que no pueden enviarse a APIs externas.
- Generacion de texto de alta fidelidad respecto al modelo original: con un 98,41% de acuerdo top-1 frente a BF16 en WikiText-2, sirve para tareas donde la calidad de la cuantizacion es critica y no se quiere recurrir a versiones de 4 o 3 bits.
- Despliegue con decodificacion especulativa: en oMLX >= 0.8.6rc1 se puede activar MTP para reducir la latencia de generacion en inferencia interactiva.
- Evaluacion comparativa de cuantizaciones: la familia de Xylolabs (8, 6, 4 y 3 bits) permite medir el impacto de la cuantizacion en calidad y memoria para elegir el punto de operacion adecuado.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 29,080 | 0,002319 | 98,41% | 0,000775 | 98,69% | 0,000902 | 98,64% | 7/7 |
| Xylolabs MLX 6-bit | 22,998 | 0,003230 | 97,97% | 0,001296 | 98,42% | 0,001827 | 98,24% | 7/7 |
| Xylolabs MLX 4-bit | 15,995 | 0,017967 | 93,84% | 0,013345 | 95,18% | 0,019931 | 94,05% | 7/7 |
| Xylolabs MLX 3-bit | 11,990 | 0,072723 | 88,45% | 0,059633 | 90,39% | 0,089828 | 88,05% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB o mas en Apple Silicon. La model card indica compatibilidad con MacBook Pro y Mac mini de 48 GB, MacBook Pro y Mac Studio de 64 GB, Mac Studio de 128 GB y Mac Studio Ultra de 256 GB, todos con contexto de 32K.
- Tamano en disco: 29,1 GB (tamano del repositorio).
- GPU: el modelo esta disenado para Apple Silicon con MLX; no se proporcionan requisitos para GPUs NVIDIA (A100, H100, RTX 4090).
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 48 GB o mas de memoria unificada; no aplica a GPUs de consumo convencionales en el formato MLX.
- Opciones de despliegue: mlx_lm (por ejemplo, mlx_lm.generate --model Xylolabs/Qwen3.5-27B-MLX-8bit) y oMLX >= 0.8.6rc1 para servir con decodificacion especulativa MTP.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-MLX-8bit | 27B | 32K | MLX 8-bit (safetensors) | Apache 2.0 | Fidelidad top-1 98,41% en WikiText-2 |
| Xylolabs/Qwen3.5-27B-MLX-6bit | 27B | no disponible | MLX 6-bit | Apache 2.0 | 23,0 GB, top-1 97,97% |
| Xylolabs/Qwen3.5-27B-MLX-4bit | 27B | no disponible | MLX 4-bit | Apache 2.0 | 16,0 GB, top-1 93,84% |
| Xylolabs/Qwen3.5-27B-MLX-3bit | 27B | no disponible | MLX 3-bit | Apache 2.0 | 12,0 GB, top-1 88,45% |
| Qwen/Qwen3.5-27B (base) | 27B | no disponible | safetensors | Apache 2.0 | Referencia BF16 sin cuantizar |

No se dispone de datos de rendimiento en tareas de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 8 bits introduce una divergencia pequena pero no nula frente al modelo BF16; las metricas KL y top-1 reportadas son la unica referencia de fidelidad disponible.
- El recuento de parametros del repositorio no esta verificado; el tamano de 27B procede de la denominacion del modelo base.
- No se especifican los idiomas soportados, por lo que no se puede garantizar el rendimiento multilingue.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto mas alla de los 32K indicados en la tabla de hardware.
- El formato MLX esta orientado a Apple Silicon; su uso en otros entornos requiere conversion o herramientas adicionales no documentadas en la ficha.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen3.5-27B.
- La model card no detalla datos de entrenamiento, etapas de alineacion (RLHF/DPO) ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-3bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen3.5-27b-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
