# sakurasui/Qwen3-ASR-0.6B-sherpa-onnx-int8

## Resumen

`Qwen3-ASR-0.6B-sherpa-onnx-int8` es una exportación cuantizada a ONNX del modelo de reconocimiento automático del habla Qwen3-ASR-0.6B, desarrollado por el equipo Qwen (Alibaba Cloud) sobre la base de Qwen3-Omni. El modelo original realiza identificación de idioma y transcripción de voz para 30 idiomas y 22 dialectos chinos. Esta versión, publicada por el usuario `sakurasui`, no es un lanzamiento oficial de Qwen: se limita a modificar la cuantización del export int8 para inferencia en CPU con sherpa-onnx.

Los dos cambios introducidos son un escalado de activaciones por fila en los cuantizadores de la feed-forward del decodificador (56 cuantizadores) y la recuantización de la `lm_head` a 4 bits con MatMulNBits (simétrica, bloque 128, `accuracy_level` 4). Según las mediciones del autor en japonés, el resultado mejora el CER respecto al export int8 original (20,36 frente a 22,02 en segmentos de 6 s) con una latencia un 4 % menor y un uso de RAM de 1,90 GB frente a 2,09 GB. El repositorio ocupa 0,9 GB y se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento del habla multimodal derivado de Qwen3-Omni (frontend convolucional + encoder + decoder transformer) |
| Parametros totales | 0,6 B (modelo base Qwen3-ASR-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (encoder y decoder), int4 MatMulNBits en `lm_head` (bloque 128) |
| Idiomas soportados | 30 idiomas (zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, hu, mk, ro) y 22 dialectos chinos |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`conv_frontend.onnx`, `encoder.int8.onnx`, `decoder.int8.onnx` + `.data`, tokenizer) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo original Qwen3-ASR-0.6B, construido sobre Qwen3-Omni: un frontend convolucional que procesa el audio, un encoder y un decoder con proyección de salida (`lm_head`). Esta ficha no tiene acceso a los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos se consideran no disponibles.

La innovación de esta versión es exclusivamente de cuantización. En el export int8 original, cada tensor de activación del decodificador se cuantiza con una única escala dinámica int8; durante el prefill, ese tensor mezcla filas de características de audio y filas de tokens de texto con rangos muy distintos. Aquí cada fila se divide por su propio máximo absoluto antes de la cuantización y la salida del GEMM se multiplica de vuelta (operación exacta en coma flotante). Además, la `lm_head` se recuantiza desde los pesos bf16 originales a MatMulNBits 4 bits, mientras que la tabla de embeddings int8 compartida permanece intacta. `conv_frontend.onnx`, `encoder.int8.onnx` y `tokenizer/` son idénticos byte a byte al release `sherpa-onnx-qwen3-asr-0.6B-int8-2026-03-25` de k2-fsa.

## Capacidades

- Reconocimiento automático del habla (ASR) en 30 idiomas y 22 dialectos chinos.
- Identificación automática de idioma.
- Procesamiento de audio de 16 kHz mono en float32 mediante sherpa-onnx `OfflineRecognizer`.
- Ejecución en CPU con cuantización int8/int4.
- Soporte multilingüe amplio, incluidos japonés, coreano, chino, inglés, español, francés, alemán, árabe, hindi y vietnamita.
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o audio generativo: es un modelo especializado en transcripción.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo procesa audio de 16 kHz y devuelve texto con identificación de idioma, adecuado para generar actas automáticas en entornos multilingües.
- Subtitulado de vídeo y streaming: el autor lo evaluó sobre ventanas de directos en japonés cortadas por VAD en segmentos de 6 s y 15 s, con una latencia mediana de 293 ms por segmento de 6 s en CPU, lo que lo hace apto para subtitulado casi en tiempo real.
- Atención al cliente por voz: al soportar 30 idiomas y 22 dialectos chinos, permite transcribir llamadas de usuarios en distintos idiomas antes de pasarlas a un sistema de análisis o a un LLM.
- Despliegue en dispositivos sin GPU: el formato ONNX int8 con `lm_head` en 4 bits y un pico de RAM de 1,90 GB permite ejecutar ASR en servidores CPU o equipos de borde con sherpa-onnx.
- Archivado y búsqueda de contenido audiovisual: transcripción por lotes de grabaciones para indexar y buscar por texto.
- Accesibilidad: generación de transcripciones y subtítulos para personas con discapacidad auditiva en contenidos multilingües.
- Análisis de llamadas y control de calidad: transcripción de grabaciones para extraer métricas y detectar incidencias en centros de contacto.

## Benchmarks y rendimiento

El autor publica resultados en un conjunto de prueba de directos en japonés (10 ventanas, cortadas por VAD en segmentos de 6 s y 15 s; CER sobre texto NFKC sin puntuación; CPU AMD Ryzen 9 9950X, 4 hilos, sherpa-onnx 2.0.4):

| Build | CER 6 s / 15 s | Speech CER 6 s / 15 s | Latencia | RAM pico | Ruido | Archivos |
|---|---|---|---|---|---|---|
| Export int8 original | 22,02 / 21,10 | 20,37 / 19,53 | 306 ms | 2,09 GB | 2/24 | 983 MB |
| Este repositorio | 20,36 / 18,87 | 18,81 / 17,22 | 293 ms (-4 %) | 1,90 GB | 1/24 | 909 MB |

Solo se evaluó japonés; el conjunto es pequeño (10 ventanas) y la velocidad se midió en una única CPU. No se han publicado resultados de benchmarks del modelo base en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia está pensada para CPU con ONNX Runtime.
- RAM pico medida: 1,90 GB en el conjunto de prueba del autor (2,09 GB en el export int8 original).
- GPU recomendadas: no disponibles ni necesarias para este export; el modelo está optimizado para CPU.
- Cabe en cualquier equipo con al menos 2 GB de RAM libre; no requiere GPU de consumo.
- Opciones de despliegue: sherpa-onnx >= 1.13.4 (probado con 2.0.4) mediante `OfflineRecognizer.from_qwen3_asr`.
- Latencia medida: 293 ms medianos por segmento de 6 s con 4 hilos en un Ryzen 9 9950X. Throughput no disponible.
- Tamaño del repositorio: 0,9 GB (909 MB de archivos de modelo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B (int8 sherpa-onnx original) | 0,6 B | No disponible | CER japonés 22,02 / 21,10 (6 s / 15 s) | Apache-2.0 | Release k2-fsa sherpa-onnx |
| Este repositorio (int8 + lm_head int4) | 0,6 B | No disponible | CER japonés 20,36 / 18,87 (6 s / 15 s) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-ASR-0.6B (bf16 original) | 0,6 B | No disponible | No disponible en la información proporcionada | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo se ha evaluado el japonés; el autor advierte de que la precisión en los demás idiomas y dialectos no se ha medido y recomienda comparar con el export int8 original antes de usarlo en otro idioma.
- El conjunto de evaluación es pequeño (10 ventanas) y la medición de velocidad se hizo en una única CPU.
- Es una modificación no oficial de Qwen; no cuenta con el respaldo del equipo Qwen.
- El modelo es exclusivamente de transcripción: no genera texto libre, no hace tool calling ni razonamiento.
- Riesgo de alucinación en audio no vocal: en la prueba del autor, 1 de 24 clips sin voz produjo texto.
- El modelo base no tiene datos públicos de entrenamiento en esta ficha, por lo que no se pueden evaluar sesgos conocidos.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar la atribución indicada en el archivo NOTICE.
- Requiere sherpa-onnx >= 1.13.4; versiones anteriores no son compatibles con el formato de este export.

## Enlaces

- Hugging Face: https://huggingface.co/sakurasui/Qwen3-ASR-0.6B-sherpa-onnx-int8
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Repositorio GitHub de Qwen3-ASR: https://github.com/QwenLM/Qwen3-ASR
- Informe técnico (arXiv:2601.21337): https://arxiv.org/abs/2601.21337
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
