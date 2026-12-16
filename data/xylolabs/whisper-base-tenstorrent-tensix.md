# Xylolabs/whisper-base-Tenstorrent-Tensix

## Resumen

whisper-base-Tenstorrent-Tensix es una versión cuantizada de openai/whisper-base (74 millones de parámetros) empaquetada específicamente para las NPU Tensix de Tenstorrent, en concreto para el chip Blackhole. El modelo realiza reconocimiento automático del habla (ASR) y ha sido adaptado por Xylolabs para ejecutarse sobre el stack tt-metal/ttnn, empleando bloques de formato block-floating-point `bfloat8_b` en las proyecciones lineales del encoder y del decoder, mientras que los embeddings, convoluciones y normalizaciones se mantienen en `bf16`.

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR de referencia sobre hardware no convencional (NPUs Tensix) con un consumo medido de 38,3 W y un factor de tiempo real (RTF) de 0,0182 en el conjunto de prueba LibriSpeech test-clean de 40 clips, con un WER de 3,70 %. El repositorio ocupa 0,1 GB y se distribuye bajo licencia MIT, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base) |
| Parametros totales | 74 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block-floating-point `bfloat8_b` en lineales; `bf16` en embeddings, convoluciones y normalizaciones |
| Idiomas soportados | no disponibles (la model card muestra ejemplo en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados como Tensix tiles (`bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/whisper-base: un transformer encoder-decoder con 74 millones de parámetros, orientado a tareas de reconocimiento automático del habla y traducción de voz. Xylolabs no ha reentrenado el modelo, sino que ha cuantizado los pesos del modelo base para adaptarlos al formato de tiles de Tensix, aplicando cuantización block-floating-point `bfloat8_b` a las proyecciones lineales del encoder y del decoder.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) corresponden al modelo original openai/whisper-base y no se documentan en la model card de esta versión cuantizada. La innovación técnica destacable es el empaquetado en tiles Tensix con soporte de ejecución trazada (`--trace`) mediante las herramientas tensix-runner y tensix-kernels sobre TT-NN 0.83.0.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, con decodificación greedy.
- Generación de transcripciones a partir de audio de entrada.
- Ejecución sobre NPU Tensix (Blackhole) mediante el stack tt-metal/ttnn.
- Soporte de ejecución trazada (`--trace`) con kernels precompilados.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de tool calling, agentes, visión ni audio adicional.

## Casos de uso

- Transcripción de audio en entornos de borde: el modelo puede ejecutarse en un chip Blackhole p300c con 38,3 W de consumo, lo que lo hace adecuado para despliegues con restricciones energéticas.
- Procesamiento por lotes de LibriSpeech o datasets similares: con un RTF de 0,0182 en 40 clips de LibriSpeech test-clean, puede transcribir audio más rápido que en tiempo real en una sola NPU.
- Integración en pipelines de ASR sobre hardware Tenstorrent: mediante tensix-runner, se puede invocar la transcripción desde scripts de línea de comandos.
- Evaluación de cuantización block-floating-point: sirve como referencia para medir el impacto de `bfloat8_b` frente al modelo base en WER (3,70 % en LibriSpeech test-clean).
- Prototipado de aplicaciones de voz con presupuesto de memoria reducido: el repositorio empaquetado ocupa 108,4 MB en la carpeta `bfp8-packed/`, lo que facilita su despliegue en dispositivos con almacenamiento limitado.
- Benchmarking de kernels Tensix: el modelo se puede usar para validar el rendimiento de tensix-kernels y tensix-runner en tareas de ASR.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Warm 30 s RTF (1 chip Blackhole p300c) | 0,0112 |
| 40-clip LibriSpeech RTF | 0,0182 |
| LibriSpeech WER (test-clean, greedy English) | 3,70 % |
| Consumo | 38,3 W (limite de placa 180 W) |
| Tiempo total 40 clips (362,0 s, 945 palabras) | 6,58 s |

Medido en un chip Blackhole p300c con tensix-runner `b4c11bd` y tensix-kernels `02d7470` sobre TT-NN 0.83.0. La ventana warm de 30 s corresponde a 0,336 s (89 tokens, coincidencia exacta de tokens entre eager y trazado).

## Requisitos de hardware

- NPU Tensix de Tenstorrent, en concreto chip Blackhole p300c (probado en TT-QuietBox 2).
- Tamaño empaquetado de la carpeta `bfp8-packed/`: 108,4 MB.
- Consumo medido: 38,3 W con límite de placa de 180 W.
- No cabe en GPU consumer: el modelo está empaquetado para Tensix, no para CUDA.
- Despliegue mediante tensix-runner y tensix-kernels sobre TT-NN 0.83.0.
- Latencia y throughput: RTF de 0,0112 en ventana warm de 30 s y 0,0182 en 40 clips de LibriSpeech.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-base-Tenstorrent-Tensix | 74 M | no disponible | WER 3,70 % LibriSpeech test-clean; RTF 0,0182 | MIT | Hugging Face (Xylolabs) |
| openai/whisper-base | 74 M | no disponible | no disponible en esta ficha | MIT | Hugging Face (OpenAI) |
| Otras variantes cuantizadas de whisper-base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Solo se documenta un ejemplo en inglés; no se confirman capacidades multilingües en esta versión.
- El WER de 3,70 % corresponde a LibriSpeech test-clean con decodificación greedy en inglés; el rendimiento en otros dominios o acentos no está documentado.
- El modelo está empaquetado exclusivamente para NPU Tensix (Blackhole); no es ejecutable en GPU convencional sin reconversión.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- Riesgo de alucinación en transcripciones: no se documentan métricas de hallucination en la model card.
- La licencia MIT permite uso comercial, pero se recomienda revisar el archivo NOTICE por las modificaciones indicadas.
- No se documentan sesgos conocidos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/whisper-base
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
