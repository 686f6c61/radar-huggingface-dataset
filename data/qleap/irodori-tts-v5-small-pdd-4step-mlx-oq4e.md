# qleap/Irodori-TTS-v5-Small-PDD-4step-MLX-oQ4e

## Resumen

Irodori-TTS-v5-Small-PDD-4step-MLX-oQ4e es una version cuantizada en precision mixta (formato oQ4e-MLX, 6,052 bits por peso) de Irodori-TTS-v5-Small-PDD-4step, un modelo de sintesis de voz en japones desarrollado por DeNA AI sobre la base de Aratako/Irodori-TTS-v5-Small. La ficha corresponde al repositorio publicado por el usuario qleap en Hugging Face, que adapta los pesos para su ejecucion en Apple Silicon mediante la libreria MLX.

El modelo resuelve el problema de desplegar TTS de calidad en memoria limitada: el paquete ocupa 880,02 MB en disco y reduce el pico de memoria un 52,7 % respecto al modelo original en FP16 (de 3.105,79 MB a 1.469,13 MB). La variante 4step incorpora destilacion por decodificacion paralela (Parallel Decoding Distillation), lo que permite generar audio con solo cuatro pasos de muestreo, y vempaquetado con un DACVAE destilado (`w384-24k`) que acelera la decodificacion.

Su relevancia actual radica en que demuestra que la cuantizacion mixta con refinamiento GPTQ y Flip puede mantener errores bajos (MR-LSD de 2,588 dB, similitud coseno latente de 0,97035) y una tasa de tiempo real de 0,0309 (unas 32,4x mas rapido que tiempo real) en hardware Apple, lo que facilita la inferencia local sin GPU dedicada. La informacion publicada no detalla el numero de parametros del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de sintesis de voz basado en arquitectura DiT (Diffusion Transformer) con codificador de audio DACVAE destilado; no se detalla la arquitectura completa en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e-MLX, cuantizacion mixta de 4/5/6/8 bits por grupos (`effective_bpw = 6.052`, `quantized_bpw = 6.036`), refinada con GPTQ + Flip |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); archivos `model.safetensors`, `adaln_tables.safetensors` y `dacvae/` |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna del generador principal mas alla de que se trata de un modelo DiT (Diffusion Transformer) con muestreo de 4 pasos derivado de Parallel Decoding Distillation. El modelo base es dena-ai/Irodori-TTS-v5-Small-PDD-4step, que a su vez destila Aratako/Irodori-TTS-v5-Small. La cuantizacion es mixta de 4, 5, 6 y 8 bits, con 576 capas cuantizadas y 485 capas refinadas mediante Flip (`mean_val_loss_ratio = 0.8016`). La exportacion verifica que las 576 capas son bit-exactas (`max_abs_err = 0.0`).

Ademas de los pesos del generador, el paquete incluye tablas AdaLN precalculadas (`adaln_tables.safetensors`, 1,47 MB) para acelerar la inferencia en 4 pasos y un codec de audio DACVAE destilado de 12,31 MB. No se detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en japones a 24 kHz.
- Generacion de audio con solo 4 pasos de muestreo gracias a la destilacion PDD.
- Condicionamiento por duracion y longitud libre (se reporta duracion total de 58,92 s frente a 59,20 s del modelo original en una prueba de 8 enunciados).
- Inferencia en Apple Silicon mediante MLX.
- Empaquetado con DACVAE destilado que reduce la latencia de decodificacion (59,6 ms frente a 91,0 ms del upstream).
- No se documentan capacidades de tool calling, agentes, vision ni otros idiomas distintos del japones.

## Casos de uso

- Sintesis de voz en aplicaciones locales para macOS: el modelo puede ejecutarse en Apple Silicon sin GPU dedicada y generar voz japonesa en tiempo real con un pico de memoria de 1.469,13 MB, adecuado para apps de escritorio o asistentes locales.
- Generacion de narraciones en japones para audiolibros o contenido editorial: con cuatro pasos de muestreo y una tasa RTF de 0,0309, se pueden sintetizar textos largos en minutos y con latencia media de 127,5 ms por lote de muestreo.
- Prototipado rapido de interfaces conversacionales en japones: el modelo permite integrar respuestas habladas en demos sin depender de servicios en la nube y con licencia MIT.
- Investigacion en destilacion y cuantizacion de modelos TTS: los informes de error y verificacion bit-exacta permiten comparar la fidelidad de la cuantizacion oQ4e frente al modelo FP16 original.
- Evaluacion de codecs de audio destilados: el DACVAE destilado incluido puede analizarse de forma aislada para medir el equilibrio entre latencia y calidad.
- Sistemas de lectura automatica en japones en entornos sin internet: al ser un paquete autocontenido de 880 MB, puede distribuirse en aplicaciones offline para accesibilidad o lectura de noticias.

## Benchmarks y rendimiento

La model card publica metricas de error frente al modelo original en FP16 y de rendimiento en Apple Silicon MLX, aunque **no se han publicado resultados de benchmarks estandar** como MMLU, HumanEval o GSM8K por tratarse de un modelo TTS.

| Metrica (vs. upstream FP16) | Valor | IC 95 % / nota |
|---|---|---|
| MR-LSD (error espectral) | 2,588 dB | [1,628; 3,542] dB |
| MSE latente | 0,0795 | - |
| L2 relativo latente | 0,2174 | [0,1376; 0,3038] |
| Similitud coseno latente | 0,97035 | percentil 5: 0,8240 |
| MAE relativo de duracion | 0,438 % | Wilcoxon p = 0,0625 (no significativo) |
| Error absoluto de duracion | 0,875 frames | `dur_log_abs = 0.00373` |
| Duracion total en longitud libre | 58,92 s | frente a 59,20 s del upstream (-0,47 %) |
| Error de velocidad DiT paso 1 | 0,0450 | - |
| Error de velocidad DiT paso 2 | 0,1274 | - |
| Error de velocidad DiT paso 3 | 0,2601 | - |
| Error de velocidad DiT paso 4 | 0,3418 | - |

| Rendimiento en Apple Silicon MLX | B0-FP16 (upstream) | oQ4e (este modelo) |
|---|---|---|
| Tamano de despliegue | - | 880,02 MB (6,052 bpw) |
| Pico de memoria | 3.105,79 MB | 1.469,13 MB (-52,7 %) |
| RTF | 0,0344 (~29,1x tiempo real) | 0,0309 (~32,4x tiempo real) |
| Latencia de condiciones / duracion | 19,8 ms / 18,8 ms | 19,9 ms / 21,4 ms |
| Latencia de muestreo 4 pasos / decodificacion | 125,0 ms / 91,0 ms | 127,5 ms / 59,6 ms |

## Requisitos de hardware

- Inferencia orientada a Apple Silicon (MLX). No se publican requisitos de VRAM para CUDA en esta ficha; existe una variante CUDA separada: qleap/Irodori-TTS-v5-Small-PDD-4step-CUDA-oQ4e.
- Pico de memoria medido en el upstream: 1.469,13 MB para la version cuantizada oQ4e; el tamano del repositorio es de 0,9 GB.
- Cabe en equipos Apple con memoria unificada moderada (el pico reportado es inferior a 2 GB), por lo que es apto para Mac con Apple Silicon.
- Opciones de despliegue: libreria `mlx` (formato safetensors MLX) y el codec DACVAE incluido en el repositorio.
- Latencia y throughput estimados segun la model card: RTF de 0,0309 (~32,4x tiempo real), con 127,5 ms de muestreo en 4 pasos y 59,6 ms de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| qleap/Irodori-TTS-v5-Small-PDD-4step-MLX-oQ4e | no disponible | no disponible | MIT | MLX, Apple Silicon | Cuantizado oQ4e, pico 1.469,13 MB, RTF 0,0309 |
| dena-ai/Irodori-TTS-v5-Small-PDD-4step | no disponible | no disponible | MIT | FP16 (upstream) | Base del cuantizado; pico 3.105,79 MB, RTF 0,0344 |
| Aratako/Irodori-TTS-v5-Small | no disponible | no disponible | MIT | no disponible | Modelo original del que deriva la variante PDD |
| qleap/Irodori-TTS-v5-Small-PDD-4step-CUDA-oQ4e | no disponible | no disponible | no disponible | CUDA / NVIDIA | Variante para GPUs NVIDIA; datos de rendimiento no disponibles en esta informacion |

No se dispone de datos sobre otros modelos comparables de TTS en japones en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones; no se documenta cobertura de otros idiomas.
- Al ser un modelo cuantizado, existe una perdida de fidelidad frente al upstream FP16 (MR-LSD de 2,588 dB y similitud coseno latente de 0,97035, no perfecta).
- El error en la duracion no es estadisticamente significativo en la muestra evaluada (p = 0,0625), pero la evaluacion se limita a 8 enunciados (59,2 s de audio).
- El uso etico restringido del upstream aplica: no clonar ni suplantar voces sin consentimiento explicito, no generar deepfakes ni discurso sintetico enganoso, y no vulnerar derechos o leyes.
- Licencia MIT, permisiva para uso comercial, siempre que se respeten las restricciones eticas heredadas.
- No se documentan datos sobre sesgos, riesgos de alucinacion (en TTS, artefactos o prosodia incorrecta) ni robustez fuera del dominio evaluado.
- La evaluacion de rendimiento y memoria se realizo unicamente en Apple Silicon; en otras plataformas no hay datos publicados para esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qleap/Irodori-TTS-v5-Small-PDD-4step-MLX-oQ4e
- Modelo base: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-4step
- Modelo original: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Variante CUDA: https://huggingface.co/qleap/Irodori-TTS-v5-Small-PDD-4step-CUDA-oQ4e
- Perfil de Aratako: https://huggingface.co/Aratako
- Perfil de DeNA AI: https://huggingface.co/dena-ai
- Perfil de qleap: https://huggingface.co/qleap
