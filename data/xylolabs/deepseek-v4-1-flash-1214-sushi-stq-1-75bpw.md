# Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw es un empaquetado cuantizado a 1,75 bits por peso (bpw) del modelo DeepSeek-V4.1-Flash-1214, publicado por Xylolabs para su motor de inferencia `sushi` sobre Apple Silicon. El modelo base lo desarrolla DeepSeek AI y la cuantizacion se apoya en el metodo STQ (Sushi Trellis Quantization), con pesos en formato safetensors y arquitectura DeepSeek V4.1, que en el paquete ocupa 331,71 GB en disco con dos shards adicionales de tipo Engram (203,07 GB) que se mantienen en SSD.

El paquete reduce la exigencia de memoria a 119,8 GiB de RAM frente a los 183,1 GiB del empaquetado a 2,7 bpw del mismo autor, lo que permite ejecutar un modelo de este tamano en Macs de 128 a 192 GB, una clase de maquina donde hasta ahora no era viable. La relevancia presente esta en que demuestra que la cuantizacion extrema por debajo de 2 bits con almacenamiento Trellis mantiene una acuerdo Top-1 medio del 83,3 % respecto al modelo FP8/MXFP4 de referencia, con una divergencia KL media de 0,2068.

Las cifras de descarga (48.630) y la licencia MIT lo sitúan como una opcion practica para investigación y despliegue local en entornos Apple Silicon, con modelos alternativos del mismo autor en GGUF, NVFP4, MLX y otros niveles de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek V4.1 (transformer; detalles internos de la arquitectura no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ a 1,75 bpw (Sushi Trellis Quantization); empaquetados alternativos del mismo autor en GGUF, NVFP4, MLX 4-bit, MLX 3-bit, Sushi-STQ-2.7bpw y Basalt |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria trellis); shards Engram adicionales desde el repo del modelo base |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1214, una revision de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017 publicada por DeepSeek AI. La model card del paquete cuantizado no expone detalles sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo pasos de RLHF o DPO. Si se indica que el modelo base esta orientado a la modalidad image-text-to-text (pipeline `image-text-to-text`) y que el autor lo describe como una version que logra un rendimiento global a la par de modelos de codigo abierto de varios multiples de su tamano, aunque por detras de los principales modelos propietarios.

La aportacion tecnica concreta del paquete de Xylolabs es la cuantizacion STQ a 1,75 bpw basada en almacenamiento Trellis. La model card reporta que el paquete incluye dos shards "Engram" (203,07 GB) que se descargan por separado desde el repositorio del modelo base y se colocan junto a los pesos cuantizados, manteniéndose en SSD. La inferencia se ejecuta con `sushi serve`, motor del autor orientado a Apple Silicon. La libreria de carga declarada es `trellis`.

## Capacidades

- Generacion de texto multimodal: la pipeline declarada es image-text-to-text.
- Conversacional en modo imagen-texto (tag `conversational`).
- Razonamiento y generacion de codigo: el modelo base se presenta comparado con otros modelos abiertos en benchmarks generales, aunque los resultados completos no estan disponibles en la informacion proporcionada.
- Soporte de agentes: la model card incluye una seccion "Quickstart with agents" con una instruccion para dar a un agente de programacion, orientada a ejecutar el modelo con `sushi`.
- Ejecucion en Apple Silicon: soporte explicito mediante el tag `apple-silicon` y el motor `sushi`.
- Capacidades multilingues: no disponibles.
- Modo thinking u otras capacidades especiales: no disponibles.

## Casos de uso

- Despliegue local en Mac de 128 a 192 GB: el paquete requiere 119,8 GiB de RAM, lo que permite ejecutar el modelo en un Mac Studio o MacBook Pro de gama alta sin GPU dedicada, usando `sushi serve`.
- Inferencia de un modelo de codigo abierto de gran tamano en investigacion con presupuesto de memoria ajustado: comparado con el paquete a 2,7 bpw (183,1 GiB), reduce en 63 GiB el requisito de RAM y permite usar maquinas mas pequenas.
- Tareas image-text-to-text: al declarar pipeline `image-text-to-text`, el modelo admite entradas de imagen y texto, por ejemplo analisis de documentos visuales o descripcion de capturas.
- Prototipado de agentes de programacion: la card incluye una instruccion lista para agentes que arranca `sushi` sobre el directorio local del paquete.
- Evaluacion de cuantizacion extrema: los ficheros de accuracy en la model card (KL media y Top-1) permiten usar el paquete como referencia para comparar metodos de cuantizacion por debajo de 2 bits.
- Uso en entornos donde no hay GPU NVIDIA: al estar optimizado para Apple Silicon con `sushi`, evita depender de CUDA para modelos de esta escala.
- Integracion en pipelines de chat conversacional: el tag `conversational` indica idoneidad para dialogos multi-turno, aunque la longitud de contexto no esta publicada en esta informacion.

## Benchmarks y rendimiento

Resultados de cuantizacion reportados por Xylolabs (KL respecto al modelo FP8/MXFP4; menor es mejor; Top-1 indica acuerdo de token):

| Cuantizacion | Total (GB) | RAM (GiB) | WikiText-2 KL | Wiki Top-1 | Chat KL | Chat Top-1 | Held-out KL | Held-out Top-1 | Mean KL | Mean Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs STQ-1.75bpw | 331,71 | 119,8 | 0,2853 | 84,2 % | 0,1623 | 82,6 % | 0,1729 | 82,9 % | 0,2068 | 83,3 % |

Benchmarks downstream (MMLU, HumanEval, GSM8K u otros) del modelo base: no disponibles en la informacion proporcionada. La model card del modelo base comienza una tabla comparativa con DS-V4.1-Flash-1214, DS-V4.1-Flash-1017, Minimax M4 y Kimi K3.1 Pro, pero los valores no se incluyen en los datos disponibles.

## Requisitos de hardware

- Memoria: 119,8 GiB de RAM para el paquete a 1,75 bpw; 183,1 GiB para el paquete a 2,7 bpw del mismo autor.
- Equipo recomendado por el autor: Mac de 128 a 192 GB.
- Almacenamiento: 331,71 GB de pesos cuantizados mas 203,07 GB de los dos shards Engram, que se mantienen en SSD.
- GPU NVIDIA: no se documenta soporte en esta informacion; el paquete esta orientado a Apple Silicon.
- Opciones de despliegue: motor `sushi` (`sushi serve --model "$PWD"`). Para otras plataformas, el autor publica variantes en GGUF, NVFP4, MLX (4-bit y 3-bit) y Basalt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | RAM requerida | Licencia |
|---|---|---|---|---|---|
| Xylolabs DeepSeek-V4.1-Flash-1214 Sushi-STQ-1.75bpw | no disponible | no disponible | 1,75 bpw | 119,8 GiB | MIT |
| Xylolabs DeepSeek-V4.1-Flash-1214 Sushi-STQ-2.7bpw | no disponible | no disponible | 2,7 bpw | 183,1 GiB | MIT |
| Xylolabs DeepSeek-V4.1-Flash-1214 GGUF | no disponible | no disponible | GGUF | no disponible | MIT |
| Xylolabs DeepSeek-V4.1-Flash-1214 MLX-4bit / MLX-3bit | no disponible | no disponible | MLX 4/3-bit | no disponible | MIT |
| Xylolabs DeepSeek-V4.1-Flash-1214 NVFP4 | no disponible | no disponible | NVFP4 | no disponible | MIT |

Modelos comparables de otros autores: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,75 bpw introduce perdida medible de calidad: frente al modelo FP8/MXFP4, la KL media es 0,2068 y el acuerdo Top-1 del 83,3 %, es decir, aproximadamente 1 de cada 6 tokens difiere del modelo de referencia.
- Requiere gestion manual de los dos shards Engram (203,07 GB) descargados del repo del modelo base y verificados con SHA-256; si se omiten o no coinciden, la ejecucion con `sushi` puede fallar.
- Reporta un requisito elevado de almacenamiento: 331,71 GB de pesos y 203,07 GB adicionales en SSD.
- La api de compilacion es `trellis` con `sushi`; no se documenta compatibilidad con vLLM, llama.cpp o TGI para este paquete concreto.
- No hay datos publicados de idiomas soportados ni de longitud de contexto en la model card del paquete cuantizado.
- No se publican resultados de benchmarks downstream del modelo base en la informacion disponible; las cifras de rendimiento solo cubren fidelidad de cuantizacion.
- Licencia MIT: sin restricciones conocidas de uso comercial, pero no sustituye a las condiciones del modelo base, que por la informacion disponible tambien es MIT.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante GGUF: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4
- Variante MLX-4bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit
- Variante Sushi-STQ-2.7bpw: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Variante Basalt: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Basalt
- Repositorio sushi: https://github.com/beamivalice/sushi
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-sushi-stq-1.75bpw/
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
