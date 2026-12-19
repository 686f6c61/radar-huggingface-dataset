# Xylolabs/parakeet-tdt-0.6b-v3-Tenstorrent-Tensix

## Resumen

Parakeet TDT 0.6B v3 para Tenstorrent Tensix es una exportación cuantizada del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-tdt-0.6b-v3`, publicada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent (arquitectura Tensix, en concreto Blackhole). El modelo original de NVIDIA emplea una arquitectura FastConformer con decodificación TDT (Token-and-Duration Transducer) y 0,6 mil millones de parámetros, orientada a transcripción multilingüe en 25 idiomas europeos.

Esta variante mantiene los 271 pesos de multiplicación de matrices redondeados a 9 bits de mantisa en formato `fp32-rne9`, mientras que el resto de tensores (submuestreo, convoluciones depthwise, normalizaciones, sesgos y embeddings del predictor) permanecen en float32. El resultado es un paquete de 2,5 GB con nombres y formas idénticos al modelo original, pensado para inferencia de bajo consumo en hardware Tenstorrent mediante `tensix-runner`.

Su relevancia radica en que demuestra que un modelo ASR de producción puede ejecutarse en un único chip Blackhole p300c con un factor de tiempo real de 104x y un consumo de 46,7 W, con una tasa de error de palabra (WER) del 2,00 % en LibriSpeech test-clean, lo que abre la puerta a transcripción local de alta eficiencia energética.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificación TDT (Token-and-Duration Transducer) |
| Parámetros totales | 0,6 mil millones (600 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en la medición de memoria) |
| Tipos de cuantización | `fp32-rne9` (9 bits de mantisa en pesos matmul, float32 en el resto) |
| Idiomas soportados | 25: en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (float32, empaquetado para Tenstorrent Tensix) |

## Arquitectura y entrenamiento

El modelo base es un FastConformer de NVIDIA con decodificación TDT, un esquema de transducer que predice conjuntamente tokens y duraciones, lo que permite alinear audio y texto sin necesidad de modelos externos de alineamiento. La exportación de Xylolabs no reentrena el modelo: toma los pesos de `nvidia/parakeet-tdt-0.6b-v3` y aplica un redondeo a 9 bits de mantisa (`fp32-rne9`) sobre los 271 tensores de multiplicación de matrices, dejando el resto en float32 para preservar precisión en capas sensibles (convoluciones depthwise, normalizaciones y sesgos).

Los nombres y formas de los tensores coinciden con el modelo upstream, según se documenta en `EXPORT-FORMAT.md`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original dentro de la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 25 idiomas europeos.
- Decodificación TDT greedy con alineamiento implícito de tokens y duraciones.
- Transcripción de audio mono a 16 kHz (las mediciones se realizan con audio de 16 kHz mono).
- Ejecución sobre aceleradores Tenstorrent Tensix (Blackhole p300c) mediante `tensix-runner`.
- Exportación compatible con nombres y formas del modelo original de NVIDIA.
- No se documentan capacidades de visión, audio generativo, tool calling ni agentes; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción local de reuniones y llamadas: el modelo procesa audio de 16 kHz mono con un RTF en régimen estable de 0,0096 (104x tiempo real) en un solo chip Blackhole, lo que permite transcribir horas de audio en minutos sin depender de la nube.
- Subtitulado y accesibilidad en tiempo real: con 46,7 W de consumo por chip y decodificación greedy, es viable integrarlo en dispositivos de borde para generar subtítulos en 25 idiomas europeos.
- Procesamiento por lotes de archivos de voz en servidores con aceleradores Tenstorrent: el paquete de 2,5 GB y la carga de 5,7 s permiten desplegar múltiples instancias por chip para pipelines de transcripción masiva.
- Transcripción multilingüe de contenidos audiovisuales: al cubrir 25 idiomas (incluidos es, fr, de, it, pl, ru, uk), sirve para indexar y buscar contenido en plataformas europeas.
- Integración en sistemas de atención al cliente con grabaciones: el modelo transcribe conversaciones para análisis posterior de calidad y cumplimiento, ejecutándose en hardware de bajo consumo.
- Investigación en eficiencia energética de ASR: el paquete permite reproducir las mediciones de WER (2,00 % en 40 clips de test-clean) y de potencia (46,7 W) para comparar estrategias de cuantización en Tensix.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| WER LibriSpeech dev-clean (13 clips, fp32-rne9) | 2,27 % (4/176) |
| WER LibriSpeech test-clean (200 clips, fp32-rne9) | 2,03 % (94/4.634) |
| WER LibriSpeech test-clean (40 clips, Blackhole p300c) | 2,00 % |
| RTF régimen estable (1 chip Blackhole p300c) | 0,0096 (104,2x tiempo real) |
| RTF en frío (pass 1, caché de programa variable) | 0,87 |
| Potencia de chip (hwmon TT-KMD) | 46,7 W |
| Tiempo de carga | 5,7 s |
| Memoria a 30 s de audio | 2,705 GB |

Las mediciones en Blackhole se realizaron con batch 1, decodificación TDT greedy, relojes de fábrica, `ttnn 0.83.0` y `tensix-runner` commit `61c7a31`, sobre 361,96 s de audio de 16 kHz mono normalizado con `BasicTextNormalizer`. La referencia en CPU float32 se obtuvo con `transformers 5.27.0`.

## Requisitos de hardware

- VRAM/memoria: 2,705 GB a 30 s de audio (según la tabla del autor); el paquete en disco ocupa 2,508 GB.
- GPU/acelerador recomendado: un chip Tenstorrent Blackhole p300c (medido). No se documenta compatibilidad con Wormhole ni con GPUs NVIDIA/AMD en esta exportación.
- GPU de consumo: no disponible; el formato está empaquetado para Tensix y no se indica que funcione en GPUs consumer.
- Opciones de despliegue: `tensix-runner` (transcribe CLI) sobre Tenstorrent; descarga con `hf download`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: RTF 0,0096 en régimen estable (104,2x tiempo real); RTF 0,87 en la primera pasada por la caché de programa variable; carga de 5,7 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs parakeet-tdt-0.6b-v3-Tenstorrent-Tensix | 0,6 B | audio 30 s (medido) | WER 2,00-2,03 % en LibriSpeech test-clean | CC BY 4.0 | Hugging Face, para Tenstorrent |
| nvidia/parakeet-tdt-0.6b-v3 (base) | 0,6 B | no disponible | no disponible en esta ficha | CC BY 4.0 | Hugging Face |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparativa se limita al modelo base y a esta exportación cuantizada.

## Limitaciones y advertencias

- Es una exportación cuantizada a 9 bits de mantisa en pesos matmul; el WER puede degradarse ligeramente frente al modelo original en dominios distintos de LibriSpeech.
- Solo se han publicado mediciones en LibriSpeech (inglés); no hay datos de WER para los otros 24 idiomas.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero se hereda del modelo de NVIDIA y debe respetarse el aviso de atribución.
- El paquete está orientado exclusivamente a Tenstorrent Tensix; no se garantiza su funcionamiento en GPUs convencionales ni en otras plataformas.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El RTF en frío (0,87) es mucho peor que el de régimen estable (0,0096) por la compilación de la caché de programa variable; en producción conviene precalentar.
- No se documentan sesgos específicos, pero al ser un modelo ASR multilingüe puede presentar disparidades de precisión entre idiomas.
- No se dispone de información sobre alucinaciones en ASR (inserciones de texto no presentes en el audio) ni sobre robustez frente a ruido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/parakeet-tdt-0.6b-v3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Herramienta tensix-runner: https://github.com/XylolabsInc/tensix-runner
