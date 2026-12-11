# Rotanak168/VoxPocket-V6

## Resumen

VoxPocket V6 (etiquetado en la model card como v6.3) es un modelo de síntesis de voz (text-to-speech) especializado en jemer (khmer) e inglés, desarrollado por Ing Muyleang y distribuido en Hugging Face bajo el identificador Rotanak168/VoxPocket-V6, que actúa como espejo de seguridad del repositorio original muyleanging/VoxPocket-TTS-Khmer. Se trata de un ajuste fino (fine-tune) del modelo VoxCPM 1.5 de OpenBMB, con 801.729.856 parámetros reales en safetensors (la model card redondea a 0,89B) y una frecuencia de muestreo de salida de 44,1 kHz.

El modelo resuelve el problema de la síntesis de voz de alta calidad en jemer, un idioma con escasa cobertura en sistemas TTS comerciales, y añade soporte para code-mixing jemer-inglés, clonación de voz sin transcripción (basta con subir un clip de referencia) y generación de texto largo en una sola llamada mediante la función auxiliar `generate_long()`. La model card reporta 11 estilos de voz y un rendimiento competitivo frente a VoxCPM2 (2,4B) en métricas de error de letra medidas con su propio reconocedor Sota.

Es relevante ahora porque demuestra que un modelo de menos de mil millones de parámetros, entrenado con 1.256 horas de audio, puede igualar o superar en precisión de transcripción a alternativas casi tres veces mayores, con un consumo de VRAM mucho menor (5,0 GB de pico frente a 24,1 GB) y una licencia Apache-2.0 permisiva, lo que lo hace viable en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de VoxCPM 1.5 (no se detalla la topología interna en la informacion disponible) |
| Parametros totales | 801.729.856 (0,89B segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card limita a ~600 letras por llamada; texto mayor via `generate_long()`) |
| Tipos de cuantizacion | No disponible (pesos en bf16 en los benchmarks) |
| Idiomas soportados | Jemer (km) e ingles (en), incluido code-mixing jemer-ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), mas `audiovae.pth` y tokenizer/config.json |

## Arquitectura y entrenamiento

La informacion disponible indica que VoxPocket V6 es un fine-tune de VoxCPM 1.5 de OpenBMB, con pesos en `model.safetensors` y un VAE de audio separado (`audiovae.pth`). No se detalla en la model card la topologia interna (transformer, difusion, etc.) ni los mecanismos de atencion. La salida es audio a 44,1 kHz y el paquete incluye codigo propio (`code/`) que implementa el modo de clonacion basado solo en clip de referencia, sin transcripcion.

El entrenamiento utilizo 1.256 horas de audio en jemer, ingles y habla mixta jemer-ingles, publicado como dataset VoxPocket-TTS-Khmer-Data. No se especifica el numero de tokens, la composicion exacta del dataset ni si hubo RLHF o DPO. La model card menciona 11 estilos de voz y una funcion `generate_long()` para trocear y sintetizar textos largos manteniendo la coherencia entre parrafos.

## Capacidades

- Sintesis de voz (text-to-speech) en jemer, ingles y mezcla de ambos idiomas en una misma frase.
- Clonacion de voz zero-shot a partir de un clip de audio de referencia sin necesidad de transcripcion.
- Once estilos de voz distintos segun la model card.
- Generacion de texto largo en una sola llamada mediante `generate_long()`, con parrafos de 320-475 letras.
- Salida de audio a 44,1 kHz.
- Control de generacion mediante parametros como `cfg` (2.0 en los benchmarks) y numero de pasos (10 en los benchmarks).
- No se documenta soporte de tool calling, function calling, agentes ni vision o audio de entrada mas alla del clip de referencia.

## Casos de uso

- Locucion automatizada de contenido en jemer: el modelo sintetiza articulos o guiones completos con `generate_long()`, adecuado para medios digitales que necesitan audio en un idioma con poca cobertura TTS.
- Doblaje y subtitulado accesible: conversion de textos en jemer e ingles a voz con 11 estilos, util para producir versiones en audio de material educativo o divulgativo.
- Asistentes de voz para hablantes de jemer: integracion en aplicaciones de atención al cliente o kioscos donde el code-mixing jemer-ingles es habitual en el habla real.
- Preservacion y clonacion de voces autorizadas: la clonacion sin transcripcion permite recrear la voz de un locutor con permiso a partir de un clip corto, por ejemplo para audiolibros.
- Prototipado rapido en GPU de consumo: con 5,0 GB de pico en bf16 y un factor de tiempo real de 0,28, cabe en tarjetas como la RTX 5090 y permite iterar en local sin infraestructura dedicada.
- Generacion de audio para aplicaciones de accesibilidad: lectura en voz alta de documentos largos en jemer o ingles para usuarios con discapacidad visual, aprovechando el procesamiento por parrafos.
- Investigacion en TTS de bajos recursos: el modelo y su dataset de 1.256 horas sirven como base para experimentos de fine-tuning en otras lenguas de escasa representacion.

## Benchmarks y rendimiento

Resultados reportados en la model card (error de letra medido con el reconocedor Sota; menor es mejor):

| Modelo | Error medio (clips cortos) | Clips perfectos | Clips malos | Ingles | Jemer | Mixto |
|---|---|---|---|---|---|---|
| VoxCPM2 (2,4B) | 6,5% | 129 | 16 | 11,3% | 0,8% | 3,1% |
| VoxPocket v6.1 | 2,3% | 160 | 0 | 3,0% | 0,3% | 3,0% |
| VoxPocket v6.2 | 4,0% | 154 | 6 | 6,4% | 0,4% | 3,1% |
| VoxPocket v6.3 | 2,7% | 161 | 3 | 3,8% | 0,3% | 3,1% |

Texto largo en una llamada (10 parrafos de 320-475 letras, 3 voces, 174 frases):

| Modelo | Error medio | Mediana | Frases omitidas |
|---|---|---|---|
| VoxCPM2 | 2,9% | 2,6% | 1 / 174 |
| VoxPocket v6.1 | 15,1% | 13,9% | 26 / 174 |
| VoxPocket v6.2 | 2,8% | 2,4% | 1 / 174 |
| VoxPocket v6.3 | 3,4% | 2,5% | 0 / 174 |

Longitud de texto en una llamada (error por numero de letras, 3 voces, RTX 5090):

| Letras | 50 | 100 | 200 | 400 | 600 | 800 | 1.000 |
|---|---|---|---|---|---|---|---|
| VoxCPM2 | 5,3% | 4,7% | 3,6% | 1,9% | 2,5% | 12,3% | 110% |
| VoxPocket v6.2 | 4,7% | 4,4% | 2,5% | 3,2% | 3,4% | 9,4% | 83% |
| VoxPocket v6.3 | 4,1% | 4,1% | 2,4% | 2,6% | 6,5% | 37,5% | 65% |

Recursos (RTX 5090, PyTorch bf16, mismos ajustes):

| Metrica | VoxPocket v6.3 | VoxCPM2 |
|---|---|---|
| Parametros | 0,89B | 2,38B |
| VRAM tras carga | 2,0 GB | 5,0 GB |
| VRAM pico en generacion | 5,0 GB | 24,1 GB |
| RAM pico | 6,3 GB | 10,7 GB |
| Tiempo de carga | 10 s | 18 s |
| Factor de tiempo real | 0,28 | 0,38 |

## Requisitos de hardware

- VRAM estimada: 2,0 GB tras la carga y 5,0 GB de pico en generacion con bf16 en una RTX 5090.
- RAM pico: 6,3 GB.
- GPU recomendadas: RTX 5090 segun las mediciones publicadas; por el consumo, cualquier GPU con al menos 6 GB de VRAM deberia ser suficiente, aunque no se confirma en la informacion disponible.
- Cabe en GPU de consumo: si, con 5,0 GB de pico en bf16.
- Opciones de despliegue: la libreria oficial `voxcpm` con el codigo incluido en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: factor de tiempo real de 0,28 (un 26% mas rapido que VoxCPM2), tiempo de carga de 10 s.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | VRAM pico (bf16) | Error medio (clips cortos) | Licencia |
|---|---|---|---|---|---|
| VoxPocket v6.3 | 0,89B | km, en | 5,0 GB | 2,7% | Apache-2.0 |
| VoxCPM2 | 2,38B | No disponible | 24,1 GB | 6,5% | No disponible |
| VoxCPM 1.5 (base) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo se degrada con textos superiores a unas 800 letras en una sola llamada; por encima de 600 letras conviene usar `generate_long()`. Con 1.000 letras el error sube al 65%.
- La clonacion de voz exige permiso explicito sobre la voz de referencia; la model card prohibe su uso para suplantacion o audio enganoso.
- Riesgo de alucinacion y omision de frases en textos largos: en v6.3 no se omitieron frases en la prueba de 174 frases, pero versiones anteriores si lo hacian.
- Cobertura limitada a jemer e ingles; no se documenta soporte de otros idiomas.
- El acceso esta condicionado a un formulario (gated) con datos de nombre, afiliacion, pais y uso previsto, aunque la aprobacion es inmediata.
- La model card exige atribucion a "VoxPocket, Ing Muyleang" al usar o compartir el modelo.
- No se detallan sesgos conocidos ni evaluaciones de robustez fuera de los benchmarks propios del autor.
- Este repositorio es un espejo de seguridad; el mantenimiento y las actualizaciones dependen del autor original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rotanak168/VoxPocket-V6
- Repositorio original: https://huggingface.co/muyleanging/VoxPocket-TTS-Khmer
- Modelo base: https://huggingface.co/openbmb/VoxCPM1.5
- Demo en Spaces: https://huggingface.co/spaces/muyleanging/VoxPocket-v6-Demo
- Dataset de entrenamiento: https://huggingface.co/datasets/muyleanging/VoxPocket-TTS-Khmer-Data
- Dataset de benchmark: https://huggingface.co/datasets/muyleanging/VoxPocket-v6-Benchmark
- Pagina del autor y donaciones: https://muyleanging.github.io/sota-web/#donate
