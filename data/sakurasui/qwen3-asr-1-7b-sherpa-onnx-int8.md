# sakurasui/Qwen3-ASR-1.7B-sherpa-onnx-int8

## Resumen

Qwen3-ASR-1.7B-sherpa-onnx-int8 es una exportación cuantizada en ONNX del modelo de reconocimiento automático del habla Qwen3-ASR-1.7B, desarrollado por el equipo Qwen de Alibaba Cloud sobre la base de Qwen3-Omni. El modelo original realiza identificación de idioma y transcripción de voz en 30 idiomas y 22 dialectos chinos. Esta variante, publicada por el usuario sakurasui, no es una versión oficial de Qwen: modifica únicamente el proceso de cuantización del export int8 para inferencia en CPU con sherpa-onnx.

Los dos cambios introducidos son el escalado de activaciones por fila en los cuantizadores de la feed-forward del decodificador (56 cuantizadores) y la recuantización de la proyección de salida (lm_head) a 4 bits con MatMulNBits simétrico, bloque 128 y accuracy_level 4. El resultado declarado es una mejora de precisión y una reducción del 4 % en latencia frente al export int8 original, con un tamaño de repositorio de 2,3 GB.

La relevancia de esta ficha radica en que ofrece una alternativa lista para producción en CPU, sin GPU, para transcripción multilingüe, con licencia Apache-2.0 y compatible con el ecosistema sherpa-onnx. No obstante, la validación publicada se limita a japonés, por lo que el rendimiento en el resto de idiomas no está verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento del habla basado en Qwen3-Omni (transformer multimodal con frontend convolucional, encoder y decoder) |
| Parametros totales | 1,7 mil millones (según el nombre del modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (encoder y decoder), int4 (lm_head, MatMulNBits simétrico, bloque 128, accuracy_level 4) |
| Idiomas soportados | 30 idiomas (zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, hu, mk, ro) y 22 dialectos chinos |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (conv_frontend.onnx, encoder.int8.onnx, decoder.int8.onnx + decoder.int8.onnx.data) y tokenizer |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-1.7B está construido sobre Qwen3-Omni e incluye un frontend convolucional para características de audio, un encoder y un decoder autorregresivo. La exportación a sherpa-onnx mantiene esta estructura en tres grafos ONNX: `conv_frontend.onnx`, `encoder.int8.onnx` y `decoder.int8.onnx`. Los archivos `conv_frontend.onnx`, `encoder.int8.onnx` y `tokenizer/` son idénticos byte a byte a los del export de referencia `thieunv/sherpa-onnx-qwen3-asr-1.7B-int8`.

Las modificaciones de esta variante afectan al decoder. En primer lugar, se aplica escalado de activaciones por fila en 56 cuantizadores de la feed-forward del decoder: cada fila se divide por su máximo absoluto antes de la cuantización y la salida del GEMM se multiplica de vuelta en coma flotante, lo que evita mezclar rangos muy distintos entre filas de características de audio y de tokens de texto durante el prefill. En segundo lugar, el lm_head se recuantiza desde los pesos bf16 originales a 4 bits con MatMulNBits. La tabla de embeddings int8 compartida no se modifica. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en 30 idiomas y 22 dialectos chinos.
- Identificación de idioma integrada en el proceso de transcripción.
- Inferencia en CPU mediante sherpa-onnx, sin necesidad de GPU.
- Procesamiento de audio de 16 kHz mono en formato float32.
- Segmentación por VAD en el flujo de uso documentado (ventanas de 6 s y 15 s en las pruebas).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y notas de voz en CPU: el modelo procesa audio de 16 kHz mono con sherpa-onnx y puede ejecutarse en servidores sin GPU, lo que reduce costes en despliegues de transcripción interna.
- Subtitulado y transcripción de contenido en japonés: es el único idioma con métricas publicadas (CER de 16,82 en segmentos de 15 s), por lo que es el escenario con rendimiento verificado.
- Atención al cliente con voz en varios idiomas: la cobertura de 30 idiomas permite transcribir llamadas o mensajes de voz en un único modelo, aunque el rendimiento fuera del japonés no está medido.
- Pipelines de accesibilidad: generación de transcripciones para vídeos o audios en tiempo casi real, con una latencia mediana de 605 ms por segmento de 6 s en un Ryzen 9 9950X con 4 hilos.
- Procesamiento por lotes de archivos de audio en servidores modestos: el consumo máximo de RAM medido es de 3,03 GB, lo que permite ejecutar varias instancias en una máquina convencional.
- Integración en aplicaciones embebidas o de borde: el formato ONNX con cuantización int8 e int4 y el tamaño de 2,25 GB de archivos facilitan el despliegue en dispositivos con recursos limitados.
- Filtrado de audio no verbal: el modelo redujo los falsos positivos de ruido de 6/24 a 1/24 clips en las pruebas, lo que lo hace útil como etapa de detección de voz antes de otros sistemas.

## Benchmarks y rendimiento

Resultados publicados por el autor en un conjunto de prueba de japonés en directo (10 ventanas de streams reales, cortadas por VAD en segmentos de 6 s y 15 s, CER sobre texto NFKC sin puntuación). CPU: AMD Ryzen 9 9950X, 4 hilos, sherpa-onnx 2.0.4.

| Build | CER 6 s / 15 s | Speech CER 6 s / 15 s | Latencia | RAM pico | Ruido | Archivos |
|---|---|---|---|---|---|---|
| Export int8 original | 19,45 / 19,56 | 17,73 / 17,95 | 637 ms | 3,43 GB | 6/24 | 2,40 GB |
| Este repositorio | 18,53 / 16,82 | 16,83 / 15,15 | 605 ms (-4 %) | 3,03 GB | 1/24 | 2,25 GB |

No se han publicado resultados de benchmarks para otros idiomas ni para dialectos chinos. El conjunto de prueba es pequeño (10 ventanas) y la velocidad se midió en una sola CPU.

## Requisitos de hardware

- VRAM: no aplica para el flujo principal; la inferencia documentada es en CPU. El consumo máximo de RAM medido es de 3,03 GB.
- GPU recomendadas: no se documentan requisitos de GPU para esta exportación ONNX con sherpa-onnx.
- Cabe en hardware de consumo: sí, en CPU; el autor midió con un AMD Ryzen 9 9950X a 4 hilos.
- Opciones de despliegue: sherpa-onnx (versión >= 1.13.4, probada con 2.0.4). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: latencia mediana de 605 ms por segmento de 6 s en el hardware citado; el throughput no está publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-sherpa-onnx-int8 (este) | 1,7 B | No disponible | CER japonés 16,82 (15 s) | Apache-2.0 | Hugging Face |
| thieunv/sherpa-onnx-qwen3-asr-1.7B-int8 | 1,7 B | No disponible | CER japonés 19,56 (15 s) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-ASR-1.7B (modelo base) | 1,7 B | No disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos base en la información proporcionada, por lo que la comparativa de rendimiento se limita a los dos exports int8 medidos por el autor.

## Limitaciones y advertencias

- Solo se ha validado el rendimiento en japonés; la precisión en los otros 29 idiomas y en los 22 dialectos chinos no está medida. El autor recomienda comparar con el export int8 original antes de usar otro idioma.
- El conjunto de prueba es pequeño (10 ventanas) y la medición de velocidad se realizó en una única CPU, por lo que los resultados tienen poca validez estadística.
- No es una versión oficial de Qwen; los cambios de cuantización los ha realizado un tercero (sakurasui).
- Riesgo de alucinación y falsos positivos en audio no verbal: aunque el ruido se redujo a 1/24 clips, sigue produciendo texto en clips sin voz.
- La licencia Apache-2.0 se hereda del modelo base; el repositorio incluye un archivo NOTICE con la atribución y la lista de cambios. No se documentan restricciones adicionales para uso comercial.
- No se dispone de información sobre sesgos del modelo, longitud máxima de audio soportada ni contexto de entrada.
- La dependencia de sherpa-onnx >= 1.13.4 limita la integración a entornos que usen esa librería.

## Enlaces

- Hugging Face: https://huggingface.co/sakurasui/Qwen3-ASR-1.7B-sherpa-onnx-int8
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Export de referencia: https://huggingface.co/thieunv/sherpa-onnx-qwen3-asr-1.7B-int8
- Repositorio GitHub de Qwen3-ASR: https://github.com/QwenLM/Qwen3-ASR
- Informe técnico (arXiv): https://arxiv.org/abs/2601.21337
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
