# qleap/Irodori-TTS-v5-Small-PDD-4step-CUDA-oQ4e

## Resumen

Irodori-TTS-v5-Small-PDD-4step-CUDA-oQ4e es una cuantizacion de precision mixta (W4/W6/W8 con GPTQ y Flip) del modelo de sintesis de voz dena-ai/Irodori-TTS-v5-Small-PDD-4step, publicado por el usuario qleap. El modelo base es una variante destilada con decodificacion paralela en 4 pasos (PDD, Parallel Decoding Distillation) de Aratako/Irodori-TTS-v5-Small, un sistema text-to-speech en japones con arquitectura DiT (Diffusion Transformer) y 851 millones de parametros totales.

El objetivo de esta version es reducir el consumo de VRAM y acelerar la inferencia en GPUs NVIDIA CUDA sin degradar de forma apreciable la calidad del audio. Segun la model card, el peso del modelo pasa de 2.374,22 MB en BF16 a 950,84 MB (-60,0%) y el pico de VRAM de 4.175,95 MB a 2.705,93 MB (-35,2%), con un RTF de 0,0407 (unas 24,6 veces mas rapido que tiempo real) usando torch.compile con Inductor en una A100-SXM4-80GB.

Es relevante porque permite desplegar un TTS japones de calidad en GPUs de consumo o en entornos con VRAM limitada, manteniendo una fidelidad alta respecto al modelo original (MR-LSD medio de 4,091 dB, similitud coseno latente de 0,96912 y MAE relativo de duracion del 0,453%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con decodificacion paralela en 4 pasos (PDD); cuantizacion oQ4e-CUDA v1 |
| Parametros totales | 851.285.761 (metadatos del Hub); 1.119.441.920 parametros cuantizados a 5,828 bpw |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e-CUDA v1: precision mixta W4/W6/W8 por grupos, GPTQ + Flip (flip_shrink = 0.3); 560 capas lineales cuantizadas, 21 capas protegidas por sensibilidad y 147 capas AdaLN/cond_module en BF16 |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) + oq4e_quant_config.json + quant_report.json + tokenizer/ |

## Arquitectura y entrenamiento

El modelo base es un TTS basado en Diffusion Transformer (DiT) con destilacion de decodificacion paralela en 4 pasos (PDD), lo que reduce el numero de pasos de muestreo respecto a un modelo de difusion estandar. La variante aqui publicada no reentrena el modelo: aplica una cuantizacion de precision mixta oQ4e-CUDA v1 sobre 560 capas lineales (W4/W6/W8 con cuantizacion afin por grupos), refinada con GPTQ y Flip (flip_shrink = 0.3) calibrada sobre trayectorias RF/PDD. Se preservan en BF16 21 capas protegidas por sensibilidad y 147 capas dinamicas AdaLN/cond_module del modulo PDD.

La verificacion de exportacion reporta 560/560 capas cuantizadas bit-exactas (max_abs_err = 0.0), un kernel Triton BF16 W4/W6/W8 que pasa el kernel_check (worst_rel_l2 = 2,824e-4, tolerancia 1,0e-3) y un runtime_gate en torch.bfloat16 con 560 modulos oQ4e activos. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Sintesis de voz (text-to-speech) en japones a partir de texto.
- Generacion de audio en 4 pasos de muestreo gracias a la destilacion PDD.
- Inferencia acelerada en GPUs NVIDIA CUDA mediante kernels Triton y torch.compile (Inductor, reduce-overhead).
- Ejecucion con precision mixta BF16 en las capas preservadas.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento (thinking) en la informacion disponible.

## Casos de uso

- Narracion de contenido en japones en produccion: el modelo genera audio con un RTF de 0,0407 (~24,6x tiempo real) en A100, lo que permite sintetizar locuciones largas en segundos y encaja en pipelines de generacion de audiolibros o podcasts.
- Asistentes de voz embebidos en GPUs de consumo: con 950,84 MB de pesos y un pico de VRAM de 2.705,93 MB, cabe en GPUs consumer de gama alta, lo que habilita TTS local en aplicaciones de escritorio o edge.
- Prototipado rapido de interfaces conversacionales en japones: la carga del modelo tarda 0,918 s con Inductor, lo que facilita ciclos de iteracion cortos en desarrollo.
- Servicios de atencion al cliente con respuestas habladas: el modelo sintetiza respuestas en japones a baja latencia (4 pasos de muestreo, 141,83 ms de media en A100), adecuado para respuestas casi en tiempo real.
- Generacion de voces para videojuegos o contenido multimedia: la licencia MIT permite uso comercial, y la fidelidad respecto al BF16 (MR-LSD medio 4,091 dB) mantiene calidad suficiente para doblaje y locuciones.
- Despliegue en entornos con VRAM limitada: la reduccion del 60,0% en peso y del 35,2% en pico de VRAM permite ejecutar el TTS en instancias cloud mas pequenas o en GPUs con 4-8 GB.
- Evaluacion comparativa de tecnicas de cuantizacion: el repo incluye quant_report.json y configuracion por capa, util para investigar precision mixta en modelos de difusion.

## Benchmarks y rendimiento

Los datos disponibles comparan la version cuantizada con el modelo upstream en BF16 sobre NVIDIA A100-SXM4-80GB (4 pasos, 4 utterances x 10,0 s = 40,0 s de audio).

| Metrica | B0-BF16 (upstream) | C1-oQ4e-Triton | C2-oQ4e-Inductor (recomendado) |
|---|---|---|---|
| VRAM de pesos | 2.374,22 MB | 950,84 MB (-60,0%) | 950,84 MB (-60,0%) |
| Pico de VRAM | 4.175,95 MB | 2.706,99 MB (-35,2%) | 2.705,93 MB (-35,2%) |
| Tiempo de carga | 3,820 s | 0,846 s | 0,918 s |
| DiT 1-step (B=1 / B=4) | 29,79 ms / 30,15 ms | 35,08 ms / 45,60 ms | 16,73 ms / 36,96 ms |
| Muestreo 4 pasos / decode medio | 133,79 ms / 56,43 ms | 168,02 ms / 29,71 ms | 141,83 ms / 30,54 ms |
| Wall time (40 s audio) / RTF | 1,389 s / 0,0347 | 7,819 s / 0,1955 | 1,628 s / 0,0407 |

| Error frente al upstream BF16 | C2-oQ4e-Inductor | C1-oQ4e-Triton |
|---|---|---|
| MR-LSD medio | 4,091 dB | 4,692 dB |
| MR-LSD maximo | 5,396 dB | 6,563 dB |
| Latent relative L2 | 0,2601 | 0,2931 |
| Similitud coseno latente | 0,96912 | 0,95828 |
| MAE relativo de duracion | 0,453% | 0,453% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al tratarse de un modelo TTS.

## Requisitos de hardware

- VRAM de pesos: 950,84 MB en oQ4e-CUDA (frente a 2.374,22 MB en BF16).
- Pico de VRAM en inferencia: 2.705,93 MB con Inductor (frente a 4.175,95 MB en BF16).
- GPU de referencia: NVIDIA A100-SXM4-80GB (todos los datos publicados se midieron en ella).
- Cabe en GPU consumer: si, con un pico de ~2,7 GB cabe en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, RTX 4080 y RTX 4090; tambien en GPUs con 4 GB o mas si se reduce el batch.
- Opciones de despliegue: el repo esta orientado a CUDA con kernels Triton y torch.compile (Inductor); para Apple Silicon existe una variante MLX separada (qleap/Irodori-TTS-v5-Small-PDD-4step-MLX-oQ4e). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: DiT 1-step de 16,73 ms (B=1) y 36,96 ms (B=4); muestreo de 4 pasos de 141,83 ms; RTF de 0,0407 (~24,6x tiempo real) en A100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qleap/Irodori-TTS-v5-Small-PDD-4step-CUDA-oQ4e | 851.285.761 | no disponible | RTF 0,0407, pico 2.705,93 MB (A100) | MIT | Hugging Face |
| dena-ai/Irodori-TTS-v5-Small-PDD-4step | no disponible | no disponible | RTF 0,0347, pico 4.175,95 MB (A100) | MIT | Hugging Face |
| Aratako/Irodori-TTS-v5-Small | no disponible | no disponible | no disponible | MIT | Hugging Face |
| qleap/Irodori-TTS-v5-Small-PDD-4step-MLX-oQ4e | no disponible | no disponible | no disponible | MIT | Hugging Face (Apple Silicon) |

## Limitaciones y advertencias

- Solo soporta japones (ja); no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion y artefactos de audio: la cuantizacion introduce un error medible frente al BF16 (MR-LSD medio de 4,091 dB, maximo de 5,396 dB), que puede degradar la naturalidad en algunos enunciados.
- Restricciones eticas del modelo upstream: no clonar ni suplantar la voz de personas sin consentimiento explicito, no generar deepfakes ni voz sintetica para enganar o desinformar, y no usar el modelo de forma ilegal o que vulnere derechos de terceros.
- Licencia MIT: permite uso comercial, pero las restricciones eticas del upstream siguen aplicando segun la model card.
- Dependencia de CUDA y Triton: el despliegue esta orientado a GPUs NVIDIA; para Apple Silicon hay que usar la variante MLX.
- No se documenta soporte para frameworks de despliegue estandar como vLLM, llama.cpp, Ollama o TGI.
- No hay informacion sobre el dataset de entrenamiento, sesgos conocidos ni longitud de contexto del modelo base.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qleap/Irodori-TTS-v5-Small-PDD-4step-CUDA-oQ4e
- Modelo base: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-4step
- Modelo original: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Variante MLX para Apple Silicon: https://huggingface.co/qleap/Irodori-TTS-v5-Small-PDD-4step-MLX-oQ4e
