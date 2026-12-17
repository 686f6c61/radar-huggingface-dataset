# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen2.5-7B-Instruct-Tenstorrent-Tensix es una version cuantizada de Qwen/Qwen2.5-7B-Instruct, publicada por Xylolabs, empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo no introduce cambios en la arquitectura del original: es un transformer decoder-only de 7.000 millones de parametros con 128.000 tokens de contexto, adaptado a los formatos de bloque de coma flotante (block-floating-point) que consumen los nucleos Tensix via TT-NN y tt-metal.

La relevancia de esta publicacion es practica: permite ejecutar un modelo instructivo de 7B sobre aceleradores Tenstorrent en lugar de GPU, con dos niveles de precision (BFP4 y BFP8) que reducen el peso empaquetado a 6,269 GB y 9,121 GB respectivamente. El autor reporta metricas de divergencia KL frente a BF16 y cifras de prefill y decode sobre un Blackhole p300c, lo que facilita evaluar el compromiso entre calidad y velocidad antes de desplegar.

El modelo esta pensado para desarrolladores que trabajan con hardware Tenstorrent y necesitan un modelo de proposito general con soporte de instrucciones, generacion de codigo y conversacion. La licencia Apache 2.0 se mantiene respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado a block-floating-point Tensix |
| Parametros totales | 7.000 millones (heredados del modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (modelo base); no se especifica en la ficha del cuantizado |
| Tipos de cuantizacion | BFP4 (MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16`) y BFP8 (atencion y MLP `bfloat8_b`, resto `bf16`) |
| Idiomas soportados | Ingles (segun metadatos); el modelo base soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen2.5-7B-Instruct original. No se ha reentrenado: se han convertido los pesos a formatos block-floating-point compatibles con los nucleos Tensix y se han empaquetado en tiles especificos del hardware. La cuantizacion emplea `bfloat4_b` y `bfloat8_b`, formatos de bloque de 4 y 8 bits con exponente compartido, que permiten representar rangos dinamicos con menor coste de memoria que la cuantizacion entera uniforme.

El proceso de cuantizacion se documenta en el repositorio tensix-bfp-gptq, que incluye utilidades para desempaquetar los tiles a BF16. La ficha del autor reporta la divergencia KL media frente a BF16 medida sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0,0470 para BFP4 y 0,00158 para BFP8. No se detallan los datos de entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles con modo instructivo (seguimiento de instrucciones y conversacion multi-turno).
- Razonamiento y resolucion de problemas de complejidad media, heredados del modelo base Qwen2.5-7B-Instruct.
- Generacion de codigo y matematicas, segun las capacidades del modelo base.
- Soporte de tool calling y function calling (capacidad del modelo base; no se verifica de forma especifica en la ficha del cuantizado).
- Capacidades multilingues del modelo base, aunque los metadatos del cuantizado declaran solo ingles.
- Ejecucion nativa sobre NPU Tenstorrent Wormhole y Blackhole mediante TT-NN y tt-metal.
- Desempaquetado a BF16 para inspeccion o uso fuera del hardware Tensix.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue de un modelo instructivo de 7B sobre Blackhole o Wormhole sin depender de GPU, usando `tensix-runner` con los tiles empaquetados.
- Asistentes conversacionales en ingles: el modelo base Qwen2.5-7B-Instruct esta ajustado para seguir instrucciones y mantener dialogos multi-turno; la variante BFP8 conserva una divergencia KL de 0,00158 frente a BF16, adecuada para produccion.
- Generacion de codigo asistida: el modelo base rinde bien en tareas de programacion; la variante cuantizada permite integrarlo en entornos con NPU Tenstorrent para autocompletado o generacion de fragmentos.
- Evaluacion de cuantizacion: el par BFP4/BFP8 con metricas KL publicadas sirve para estudiar el impacto de la precision reducida en tareas reales antes de fijar un despliegue.
- Prototipado de pipelines de inferencia en TT-Forge/TT-NN: util para desarrolladores que compilan modelos para Tensix y necesitan un checkpoint de referencia ya empaquetado.
- Analisis de eficiencia energetica: las cifras de vatios y julios por token publicadas permiten comparar el coste energetico de BFP4 frente a BFP8 en un Blackhole p300c.

## Benchmarks y rendimiento

Rendimiento sobre Tenstorrent Blackhole (TT-QuietBox 2, p300c, limite de placa 180 W, batch 1, decode trazado sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 |
| `bfp8-packed/` | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 |

Calidad de cuantizacion (divergencia KL media frente a BF16 sobre 16.104 posiciones en ingles y coreano):

| Carpeta | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| `bfp4-packed/` | 6,269 | 0,0470 |
| `bfp8-packed/` | 9,121 | 0,00158 |

El autor indica que la decodificacion greedy de 32 tokens coincide con transformers en 31+1/32 casos para BFP4 y 32/32 para BFP8, con PCC por capa >= 0,999817. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole (probado en Blackhole p300c con limite de placa de 180 W).
- Memoria: los pesos empaquetados ocupan 6,269 GB (BFP4) y 9,121 GB (BFP8); el consumo total en dispositivo depende del runtime y de la longitud de contexto.
- GPU consumer: no aplica; el formato de tiles Tensix no es directamente ejecutable en GPU sin desempaquetado previo a BF16.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; desempaquetado a BF16 con `tensix-bfp-gptq`.
- Latencia y throughput: segun la tabla anterior, 57,98 tok/s sostenidos en BFP4 y 44,11 tok/s en BFP8 sobre un Blackhole p300c; prefill pp512 de 4.277,98 y 3.901,02 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---:|---:|---|---|---|
| Xylolabs Qwen2.5-7B-Instruct-Tenstorrent-Tensix (BFP4/BFP8) | 7B | 128.000 (base) | Tiles Tensix empaquetados | Apache 2.0 | NPU Tenstorrent |
| Qwen/Qwen2.5-7B-Instruct | 7B | 128.000 | safetensors BF16 | Apache 2.0 | GPU/CPU |
| Cuantizaciones GGUF de Qwen2.5-7B-Instruct (Q4/Q8) | 7B | 128.000 | GGUF | Apache 2.0 | CPU/GPU consumer |

La diferencia principal frente a las alternativas es el formato: las variantes GGUF y el checkpoint original no se ejecutan de forma nativa en Tensix sin conversion. El modelo de Xylolabs ofrece un compromiso calidad/velocidad documentado (KL de 0,0470 en BFP4 y 0,00158 en BFP8) especifico para ese hardware. No se dispone en la informacion proporcionada de comparativas con otras cuantizaciones Tensix de terceros.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,0470 frente a BF16, apreciable en tareas sensibles a la precision; BFP8 reduce esa divergencia a 0,00158.
- Los metadatos declaran solo ingles como idioma soportado, aunque el modelo base es multilingue; el uso en otros idiomas no esta validado en la ficha.
- El formato de pesos esta empaquetado para Tensix; usarlo en GPU o CPU requiere desempaquetar a BF16, lo que elimina la ventaja de compresion.
- Riesgo de alucinacion inherente al modelo base de 7B, no mitigado por la cuantizacion.
- Sesgos heredados del modelo base Qwen2.5-7B-Instruct; no se documentan analisis de sesgo especificos en la informacion disponible.
- La ficha no detalla el comportamiento con contextos cercanos a los 128.000 tokens tras la cuantizacion.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas mencionadas pertenecen a sus titulares.
- Licencia Apache 2.0 con modificaciones anotadas en el fichero NOTICE; conviene revisarlo antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Detalles de benchmarks (BENCHMARKS.md en el repo del modelo): https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
