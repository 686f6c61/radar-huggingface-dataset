# Xylolabs/GigaAM-Multilingual-v2-Tenstorrent-Tensix

## Resumen

GigaAM-Multilingual-v2-Tenstorrent-Tensix es una exportación cuantizada en formato tile-packed para hardware Tenstorrent (arquitectura Tensix) del modelo de reconocimiento automático del habla ai-sage/GigaAM-Multilingual-v2. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliación con Tenstorrent Inc., y ofrece los pesos del encoder Conformer y las cabezas conjuntas RNNT empaquetados en bloques `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4). El modelo base cubre reconocimiento de voz en 21 idiomas, con una WER media de 3,96 % en modo full-context y 5,58 % en streaming de 640 ms.

La relevancia del artefacto es de despliegue: permite ejecutar un ASR multilingüe de 776 M de parámetros en aceleradores Tensix de Tenstorrent con pesos comprimidos a 852,3 MB (bfp8) o 469,5 MB (bfp4), en lugar de los 1,3 GB del repositorio completo. La cuantización se aplica solo a las 240 matrices lineales alineadas a tiles del Conformer y las cabezas RNNT; embeddings, convoluciones depthwise, normalizaciones, sesgos y el detector de actividad de voz (`vad.safetensors`) se mantienen sin cuantizar.

Se distribuye bajo licencia MIT, la misma del modelo base, y requiere herramientas específicas (`tensix-bfp-gptq`) para verificar y desempaquetar los pesos antes de convertirlos a BF16 para su uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) con doble cabeza RNNT (raw y e2e); cuantización tile-packed para Tensix |
| Parámetros totales | 776 M (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (soporta inferencia full-context y streaming de 160 ms, 320 ms y 640 ms) |
| Tipos de cuantización | bfp8 (bfloat8_b) y bfp4 (bfloat4_b) tile-packed |
| Idiomas soportados | 21 idiomas: ruso, inglés, alemán, español, francés, italiano, neerlandés, polaco, portugués, rumano, azerbaiyano, bashkir, bielorruso, armenio, georgiano, kirguís, kazajo, tayiko, turcomano, tártaro y uzbeko |
| Licencia | MIT |
| Formato de pesos | safetensors tile-packed (`bfp8-packed/`, `bfp4-packed/`), desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo base es un encoder Conformer con dos cabezas RNN-T: una para transcripciones crudas (sin formato) y otra para transcripciones con formato de extremo a extremo. Admite reconocimiento con contexto completo y en streaming con ventanas de 160 ms, 320 ms y 640 ms, además de condicionamiento opcional por idioma y modo `auto`. El modelo se preentrenó con 10 millones de horas de audio sin etiquetar y se entrenó con 155 000 horas de voz supervisada. Incluye tokenizadores SentencePiece emparejados para cada cabeza. No se detallan en la información disponible los métodos de alineación (RLHF/DPO no aplican a un ASR) ni la composición exacta del dataset.

La versión de Xylolabs aplica cuantización de bloques `bfloat8_b` y `bfloat4_b` sobre las 240 matrices lineales alineadas a tiles del encoder Conformer y las cabezas RNNT. La paridad en espacio de pesos frente al checkpoint original (`c9d7aee4afe9`) se midió en CPU con PyTorch 2.15.0: para bfp8, PCC mínimo 0,999964, PCC medio 0,999973 y error relativo L2 medio 0,00733; para bfp4, PCC mínimo 0,991665, PCC medio 0,993638 y error relativo L2 medio 0,11260. El proceso de empaquetado/desempaquetado se implementa en el repositorio `tensix-bfp-gptq`.

## Capacidades

- Reconocimiento automático del habla multilingüe en 21 idiomas con detección automática de idioma (`auto`) o selección explícita.
- Dos modos de salida: transcripción cruda y transcripción con formato de extremo a extremo.
- Inferencia full-context y en streaming con latencias de ventana de 160 ms, 320 ms y 640 ms.
- Condicionamiento opcional por idioma para mejorar la precisión en el idioma seleccionado.
- Detector de actividad de voz incluido (`vad.safetensors`), sin cuantizar.
- Exportación específica para aceleradores Tensix de Tenstorrent en dos niveles de precisión (bfp8 y bfp4).
- No soporta tool calling, agentes, visión ni generación de texto: es un modelo exclusivamente de ASR.

## Casos de uso

- Transcripción de reuniones y llamadas multilingües: el modelo cubre 21 idiomas con detección automática y salida formateada (e2e), lo que facilita generar actas legibles sin postprocesado adicional.
- Subtitulado en streaming: las ventanas de 160/320/640 ms permiten emitir subtítulos en tiempo casi real en aplicaciones de vídeo o retransmisiones en directo.
- Atención al cliente en centros de contacto: transcripción de llamadas con WER media del 3,96 % en full-context y 5,58 % en streaming de 640 ms, adecuada para análisis de calidad y cumplimiento.
- Despliegue en hardware Tenstorrent: los pesos bfp8 (852,3 MB) o bfp4 (469,5 MB) permiten ejecutar ASR en aceleradores Tensix/Wormhole/Blackhole con menor huella de memoria que el checkpoint BF16.
- Procesamiento por lotes de archivos de audio en servidores: la inferencia full-context maximiza precisión para transcripciones offline de podcasts, entrevistas o archivos de archivo.
- Sistemas de voz para mercados de Europa del Este y Asia Central: el modelo destaca en idiomas con escasa cobertura en ASR comercial (bashkir 2,74 %, bielorruso 2,50 %, kazajo 3,95 %, uzbeko 3,70 %), útil para servicios públicos o productos locales.
- Investigación y evaluación comparativa: el artefacto permite reproducir y comparar la degradación por cuantización (bfp8 frente a bfp4) sin reentrenar el modelo base.

## Benchmarks y rendimiento

Resultados de WER (%) del modelo base GigaAM-Multilingual-v2 (776 M) frente a alternativas, en modo `auto`, full-context y streaming de 640 ms. Menor es mejor.

| Idioma | GigaAM (776 M) | GigaAM (776 M, 640 ms) | Omni LLM (7B) | Whisper large-v3 (1,55 B) | Qwen3-ASR (1,7 B) | Rumble-2-Flash (0,5 B) | Parakeet Ultra (0,6 B) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Media | **3,96** | 5,58 | 14,10 | 44,09 | 59,80 | 52,77 | 55,64 |
| Ruso | **2,30** | 3,38 | 6,75 | 4,81 | 6,05 | 8,12 | 4,83 |
| Inglés | 5,42 | 7,48 | 7,86 | 11,04 | **4,55** | 6,23 | 5,62 |
| Español | **3,06** | 3,80 | 3,73 | 3,55 | 3,49 | 3,91 | 3,21 |
| Francés | **5,36** | 7,11 | 7,13 | 7,80 | 6,04 | 7,97 | 5,70 |
| Alemán | **3,16** | 4,54 | 4,92 | 4,42 | 4,16 | 5,49 | 3,93 |
| Italiano | **2,28** | 3,13 | 3,38 | 3,68 | 3,54 | 3,80 | 2,65 |
| Neerlandés | **2,72** | 4,23 | 4,63 | 4,54 | 5,64 | 5,00 | 4,69 |
| Polaco | **3,40** | 5,25 | 6,04 | 5,51 | 12,92 | 6,56 | 3,69 |
| Portugués | **4,32** | 5,75 | 6,09 | 5,24 | 5,49 | 5,43 | 5,75 |
| Rumano | **4,90** | 7,28 | 17,20 | 16,73 | 45,62 | 12,25 | 14,76 |
| Azerbaiyano | **5,31** | 8,14 | 24,85 | 26,58 | 80,15 | 17,64 | 100,51 |
| Bashkir | **2,74** | 4,58 | 12,83 | 96,49 | 107,49 | 108,88 | 101,80 |
| Bielorruso | **2,50** | 3,71 | 7,25 | 74,02 | 85,09 | 15,58 | 81,70 |
| Armenio | **3,06** | 3,96 | 7,97 | 47,86 | 114,44 | 122,29 | 105,97 |
| Georgiano | **4,52** | 6,04 | 10,34 | 68,64 | 127,93 | 136,58 | 113,51 |
| Kirguís | **4,32** | 5,71 | 17,51 | 87,32 | 107,44 | 107,04 | 103,25 |
| Kazajo | **3,95** | 5,75 | 14,20 | 35,82 | 105,95 | 107,72 | 101,27 |
| Tayiko | **4,98** | 6,05 | 29,82 | 111,82 | 106,55 | 106,69 | 102,65 |
| Turcomano | **6,85** | 10,18 | 30,97 | 108,65 | 108,65 | 106,96 | 101,98 |
| Tártaro | **4,31** | 6,08 | 50,72 | 96,66 | 106,94 | 107,15 | 103,49 |
| Uzbeko | **3,70** | 5,08 | 21,82 | 104,79 | 107,61 | 106,88 | 97,57 |

Paridad de pesos de la cuantización frente al upstream (medida en CPU con PyTorch 2.15.0 sobre las 240 matrices):

| Carpeta | Tamaño | Matrices empaquetadas | PCC mínimo | PCC medio | Rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| bfp8-packed | 852,3 MB | 240 | 0,999964 | 0,999973 | 0,00733 |
| bfp4-packed | 469,5 MB | 240 | 0,991665 | 0,993638 | 0,11260 |

No se han publicado resultados de WER directamente sobre los pesos cuantizados; la única métrica de calidad publicada para la exportación es la paridad en espacio de pesos.

## Requisitos de hardware

- VRAM o memoria de acelerador: 852,3 MB para pesos bfp8 y 469,5 MB para bfp4, más el espacio temporal de embeddings, convoluciones, normalizaciones, sesgos y VAD sin cuantizar. El repositorio completo ocupa 1,3 GB.
- Hardware objetivo principal: aceleradores Tenstorrent con núcleos Tensix (Wormhole, Blackhole).
- GPU convencionales: no se documenta una ruta de ejecución directa de los tensores tile-packed en GPU; es necesario desempaquetar y convertir a BF16, tras lo cual el modelo de 776 M puede ejecutarse en GPU de consumo (por ejemplo, RTX 4090) o incluso en CPU, aunque no se proporcionan cifras de VRAM exactas.
- Opciones de despliegue: las herramientas propias `tensix-bfp-gptq` (`python -m tensix_bfp.packed verify` y `unpack`) para verificar y desempaquetar; el modelo base se carga con Transformers (`AutoModel.from_pretrained(..., revision="rnnt", trust_remote_code=True)`) y se invoca `transcribe`. No se mencionan integraciones con vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; solo se documentan las ventanas de streaming de 160 ms, 320 ms y 640 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER medio (%) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| GigaAM-Multilingual-v2 (este, bfp8/bfp4 para Tensix) | 776 M | 21 | 3,96 (full) / 5,58 (640 ms) | MIT | HF, pesos tile-packed para Tensix |
| Whisper large-v3 | 1,55 B | Multilingüe | 44,09 | no disponible en la información | HF / OpenAI |
| Qwen3-ASR | 1,7 B | no disponible | 59,80 | no disponible | HF |
| Parakeet Ultra | 0,6 B | no disponible | 55,64 | no disponible | HF |
| Rumble-2-Flash | 0,5 B | no disponible | 52,77 | no disponible | HF |

Las cifras de WER medio corresponden a la tabla publicada por el autor del modelo base. La principal diferencia del artefacto de Xylolabs respecto al resto es la exportación específica para Tensix, no la precisión: el WER de los pesos tile-packed no está publicado.

## Limitaciones y advertencias

- Es una exportación cuantizada en espacio de pesos: no hay evaluación de WER sobre los tensores bfp8 o bfp4, por lo que la degradación real en producción es desconocida. bfp4 presenta un error relativo L2 medio del 11,26 % frente a BF16, apreciablemente mayor que el 0,73 % de bfp8.
- Los pesos no se cargan directamente en Transformers ni vLLM: requieren desarrollo previo con `tensix-bfp-gptq`, verificación y desempaquetado a BF16; solo entonces son compatibles con el flujo habitual del modelo base.
- El modelo es exclusivamente ASR: no genera texto libre, no tiene modo thinking, tool calling ni capacidades multimodales de visión.
- Riesgo de alucinación típico de ASR: con audio ruidoso, acentos no representados o idiomas distintos de los 21 soportados, puede producir transcripciones plausibles pero incorrectas.
- El rendimiento depende del idioma: en inglés la WER (5,42 %) queda por detrás de Qwen3-ASR (4,55 %) y en varios idiomas de Europa Oriental el streaming degrada la precisión (turcomano pasa de 6,85 % a 10,18 %).
- Licencia MIT, sin restricciones conocidas para uso comercial, pero debe conservarse el aviso de copyright y el fichero `NOTICE` con la revisión fuente y las modificaciones.
- Proyecto comunitario: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent. No hay garantías de mantenimiento ni soporte.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que sugiere una validación comunitaria escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GigaAM-Multilingual-v2-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Revisión fuente del modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2/tree/c9d7aee4afe99fcc50064ac3ebab35d7db6fbc36
- Herramienta de cuantización/empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de benchmarks del repositorio: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/BENCHMARKS.md (ruta citada en la model card como `BENCHMARKS.md`)
