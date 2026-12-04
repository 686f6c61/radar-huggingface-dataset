# Twu31/Drama-3-Experts-Dense-INT4-CT

## Resumen

Drama-3-Experts-Dense-INT4-CT es una compilacion experimental cuantizada a INT4 del modelo de sintesis de voz Fish Audio Drama 3, un TTS de tipo mezcla de expertos con 35.900 millones de parametros totales y aproximadamente 3.000 millones activos por token. El autor de la cuantizacion es Twu31 y el modelo base es fishaudio/drama-3, publicado por Fish Audio. El objetivo es reducir el peso en disco y acelerar la inferencia manteniendo la calidad de audio del checkpoint FP8 original del 29 de octubre.

Frente a la variante previa que solo cuantizaba los expertos enrutados, esta version cuantiza tambien 130 proyecciones densas de atencion completa y de Gated DeltaNet, lo que rebaja los shards de pesos a 22,10 GB (decimal). El autor reporta 15,34 segundos de audio generados por segundo de reloj en una RTX 6000 Ada con cuatro peticiones de streaming cortas simultaneas, frente a 12,62 de la variante solo-expertos.

Es relevante porque demuestra que un TTS MoE de 35B puede servirse en una GPU profesional de gama alta con cuantizacion W4A16 y kernels Marlin, algo poco habitual en modelos de voz de este tamano. La decodificacion de audio usa un codec DAC externo que produce 44,1 kHz. La licencia es la Fish Audio Community License, no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer con atencion completa y capas Gated DeltaNet, decodificador de audio codebook-MTP y codec DAC externo |
| Parametros totales | 35.899.643.008 (35,9B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16 INT4 simetrico round-to-nearest, group size 128, escalas y activaciones BF16; codec DAC en FP32/FP16 |
| Idiomas soportados | Multilingue (sin listado concreto en la informacion disponible) |
| Licencia | Fish Audio Community License (license: other) |
| Formato de pesos | safetensors con compressed-tensors pack-quantized (29 shards) mas codec.pth, config.json, index, tokenizer y chat template |
| Tamano del repo | 24,0 GB |
| Peso de los shards de pesos | 22,10 GB (decimal), excluyendo codec.pth de 1,87 GB |
| Libreria de inferencia | vllm-omni |
| Revision base | 78e5ab79e49aa9a25abe8799eff2c4d73a1c3216 (checkpoint FP8) |

## Arquitectura y entrenamiento

El modelo base Drama 3 es un TTS de mezcla de expertos de 35B parametros con unos 3B activos, que combina capas de atencion completa con capas Gated DeltaNet (una variante de attention lineal con estado recurrente). La generacion de audio se realiza mediante un decodificador codebook-MTP y un codec DAC cargado por separado que produce 44,1 kHz. El informe tecnico esta en arXiv:2610.18010.

Esta compilacion no entrena nada: es una cuantizacion post-entrenamiento. Los 30.720 matrices de expertos enrutados se reconstruyeron en FP32 a partir de los valores FP8 multiplicados por sus escalas FP32 almacenadas (una escala por bloque de 128x128) y despues se redondearon a INT4 con RTN, sin datos de calibracion ni ajuste fino. Una segunda pasada RTN cuantizo 130 matrices densas desde los pesos BF16 base, incluyendo Q/K/V/O de atencion completa y `in_proj_qkv`, `in_proj_z` y `out_proj` de Gated DeltaNet. Los 675 tensores no expertos restantes se verificaron byte a byte. El experto compartido, los routers, embeddings, cabeza de salida, decodificador de audio, codec, tokenizer y chat template quedan sin cambios.

El empaquetado usa palabras int32 con ocho nibbles en offset binario (codigo con signo + 8), el primer input en el nibble menos significativo. Las escalas de grupo se calculan como el maximo absoluto dividido por 7, redondeado a BF16, y las escalas cero se sustituyen por 1. La verificacion independiente comprobo que las 261.652.480 escalas de grupo eran positivas y finitas, que los 33.491.517.440 nibbles estaban en el rango 1-15 y que las formas de matriz coincidian. Para 360 matrices de expertos enrutados, el error L2 relativo medio de reconstruccion fue de 0,120-0,121; para las 130 proyecciones BF16 convertidas, de 0,134 de media con un maximo de 0,201. Estas cifras describen reconstruccion de pesos, no calidad de audio.

## Capacidades

- Sintesis de voz multilingue con soporte de multiples hablantes (multi-speaker).
- Generacion de audio en streaming con latencia baja: cuatro peticiones cortas simultaneas en la prueba del autor.
- Decodificacion de audio a 44,1 kHz mediante codec DAC externo.
- Capacidad de conversacion multi-turno en el sentido de multiples peticiones de sintesis encadenadas.
- Integracion con vLLM-Omni y kernels Marlin WNA16 para MoE y proyecciones lineales cuantizadas.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Audiolibros y narracion automatizada: el modelo sintetiza voz de alta fidelidad a 44,1 kHz y su naturaleza MoE con 3B activos permite generar horas de audio en una sola GPU profesional, reduciendo coste por minuto frente a un modelo denso de 35B.
- Doblaje multilingue: al ser multilingue y multi-hablante, se puede usar para generar pistas de voz en varios idiomas manteniendo el timbre, con un pipeline por lotes sobre vLLM-Omni.
- Asistentes de voz en produccion: el streaming con cuatro peticiones simultaneas en RTX 6000 Ada (15,34 s de audio por segundo de reloj) encaja en servicios de respuesta por voz donde la latencia importa.
- Generacion de voces para videojuegos: la capacidad multi-hablante permite asignar voces distintas a personajes y regenerar lineas de dialogo rapidamente sin reentrenar.
- Accesibilidad: conversion de texto a voz para lectores de pantalla o contenido educativo, con calidad de 44,1 kHz y despliegue en una sola GPU.
- Prototipado e investigacion en TTS: al ser una compilacion cuantizada reproducible con verificacion de pesos, sirve para estudiar el impacto de INT4 en la calidad de voz frente a FP8 y a la variante solo-expertos.
- Servicios de locucion bajo demanda: integracion en una API interna con vLLM 0.31.0 y kernels Marlin para atender picos de peticiones cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo aporta metricas de rendimiento y de calidad de audio comparativas:

| Metrica | Este build (INT4 denso + expertos) | Build solo-expertos INT4 | FP8 |
|---|---|---|---|
| Audio generado por segundo de reloj (4 peticiones streaming, RTX 6000 Ada) | 15,34 s | 12,62 s | no disponible |
| Tomas multi-hablante con tramo interno de baja energia >= 2 s (de 6 pares) | 5 | 1 | 1 |
| Error L2 relativo medio de reconstruccion (expertos) | 0,120-0,121 | no disponible | referencia |
| Error L2 relativo medio de reconstruccion (130 proyecciones densas) | 0,134 (max. 0,201) | no disponible | referencia |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los shards de pesos ocupan 22,10 GB y el codec 1,87 GB, por lo que se necesita holgura adicional para activaciones BF16 y cache.
- GPU recomendadas: RTX 6000 Ada (probada por el autor con cuatro peticiones simultaneas); se espera compatibilidad con A100 y H100 por memoria, aunque no se documenta en la informacion disponible.
- Cabe en GPU de consumo: no confirmado; el peso de 22,10 GB mas codec y overhead hace inviable una RTX 4090 de 24 GB en la practica salvo con margen muy ajustado, y no hay prueba publicada.
- Despliegue: vLLM 0.31.0 con vLLM-Omni en la revision 9778e52bd1dcdc29d05fdc7d1d3ff776758652e8, compressed-tensors 0.17.0, Transformers 5.14.1, PyTorch 2.13.0+cu130, FlashInfer 0.7.0.post1, CUDA 13.2 y driver 595.91.07. Requiere `nvcc` y `nvidia-cuda-mps-control` en PATH; el servidor gestiona su propia sesion CUDA MPS.
- Latencia y throughput: 15,34 segundos de audio por segundo de reloj con cuatro peticiones cortas de streaming en RTX 6000 Ada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drama-3-Experts-Dense-INT4-CT | 35,9B totales, ~3B activos | no disponible | 15,34 s audio/s reloj (RTX 6000 Ada) | Fish Audio Community License | Hugging Face (Twu31) |
| Drama-3-Experts-INT4-CT | 35,9B totales, ~3B activos | no disponible | 12,62 s audio/s reloj; 1 de 6 tomas con tramo de baja energia | Fish Audio Community License | Hugging Face (Twu31) |
| fishaudio/drama-3 (FP8) | 35,9B totales, ~3B activos | no disponible | Referencia de calidad; 1 de 6 tomas con tramo de baja energia | Fish Audio Community License | Hugging Face (fishaudio) |

## Limitaciones y advertencias

- La cuantizacion INT4 introduce error de reconstruccion de pesos (L2 relativo medio de 0,120-0,134), lo que puede degradar la calidad de voz en casos limite.
- El autor observa artefactos: en 5 de 6 tomas multi-hablante aparece un tramo interno de baja energia de al menos 2 s, frente a 1 de 6 en las variantes solo-expertos y FP8. Es una regresion de calidad a tener en cuenta.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma concretas en la informacion disponible.
- La licencia Fish Audio Community License no es de codigo abierto estandar; hay que revisar sus terminos antes de uso comercial.
- Requiere una pila de software muy concreta (vLLM 0.31.0, compressed-tensors 0.17.0, CUDA 13) y una revision fija de vLLM-Omni; el autor indica que la instalacion limpia no se ejecuto hasta el final.
- El perfil usa una etapa de vocoder V1 que exige un runtime que aun la soporte.
- El codec DAC se carga por separado y no esta cuantizado; hay que conservar codec.pth y los 29 shards con sus nombres originales.
- El modelo es experimental y no tiene descargas ni likes en el momento de la ficha; no hay validacion independiente de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Twu31/Drama-3-Experts-Dense-INT4-CT
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Checkpoint FP8 base (revision): https://huggingface.co/fishaudio/drama-3/tree/78e5ab79e49aa9a25abe8799eff2c4d73a1c3216
- Build solo-expertos INT4: https://huggingface.co/Twu31/Drama-3-Experts-INT4-CT
- Informe tecnico Drama 3: https://arxiv.org/abs/2610.18010
- vLLM-Omni (revision fijada): https://github.com/vllm-project/vllm-omni/commit/9778e52bd1dcdc29d05fdc7d1d3ff776758652e8
- vLLM 0.31.0: https://github.com/vllm-project/vllm/releases/tag/v0.31.0
- Licencia: LICENSE en el repositorio del modelo
