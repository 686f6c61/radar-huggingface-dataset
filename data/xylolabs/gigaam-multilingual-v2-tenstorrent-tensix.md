# Xylolabs/GigaAM-Multilingual-v2-Tenstorrent-Tensix

## Resumen

GigaAM-Multilingual-v2-Tenstorrent-Tensix es una exportación cuantizada del modelo de reconocimiento automático del habla (ASR) ai-sage/GigaAM-Multilingual-v2, publicada por Xylolabs. El modelo original es un Conformer con cabezales RNN-T duales (transcripción cruda y formateada) que cubre 21 idiomas y fue preentrenado con 10 millones de horas de audio no etiquetado y entrenado con 155.000 horas de voz supervisada.

Esta variante empaqueta en tiles los pesos de 240 matrices lineales del encoder Conformer y de los cabezales RNNT en formatos `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4) orientados a la arquitectura Tensix de Tenstorrent. Las embeddings, convoluciones depthwise, normalizaciones, sesgos y el detector de actividad de voz (VAD) permanecen sin cuantizar. El objetivo es reducir el tamaño del checkpoint para su despliegue en hardware Tenstorrent (Wormhole, Blackhole) manteniendo una paridad de pesos muy alta con el modelo original.

Es relevante porque permite ejecutar un ASR multilingüe de 776 millones de parámetros en aceleradores Tensix con requisitos de memoria reducidos: 852,3 MB en bfp8 y 469,5 MB en bfp4 frente al checkpoint completo. La licencia MIT del modelo base se mantiene.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) con cabezales RNN-T duales (raw y e2e) |
| Parámetros totales | 776 M (modelo base GigaAM-Multilingual-v2) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio; soporta streaming con ventanas de 160, 320 y 640 ms) |
| Tipos de cuantización | bfp8 (bfloat8_b, empaquetado en tiles) y bfp4 (bfloat4_b, empaquetado en tiles) |
| Idiomas soportados | 21 idiomas (ruso, inglés, alemán, español, francés, italiano, neerlandés, polaco, portugués, rumano, azerbaiyano, bashkir, bielorruso, armenio, georgiano, kirguís, kazajo, tayiko, turcomano, tártaro, uzbeko) |
| Licencia | MIT |
| Formato de pesos | safetensors (carpetas `bfp8-packed/` y `bfp4-packed/`); repo de 1,3 GB |
| Modelo base | ai-sage/GigaAM-Multilingual-v2 (revisión `c9d7aee4afe9`) |
| Librería | transformers |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo base es un Conformer para ASR con dos cabezales RNN-T: uno produce transcripciones crudas sin formato y otro transcripciones formateadas de extremo a extremo. Admite inferencia en modo de contexto completo y en streaming con ventanas de 160 ms, 320 ms y 640 ms. El modelo fue preentrenado en 10 millones de horas de audio sin etiquetar y ajustado con 155.000 horas de voz supervisada, con soporte de condicionamiento por idioma y modo `auto`. Incluye tokenizadores SentencePiece emparejados para las dos salidas.

La contribución de esta variante de Xylolabs es la cuantización en tiles de 240 matrices lineales alineadas a tiles (encoder Conformer y cabezales RNNT), usando formatos `bfloat8_b` y `bfloat4_b` propios de Tensix. La paridad de pesos medida en CPU frente al checkpoint original es: bfp8 con PCC mínimo de 0,999964, PCC medio de 0,999973 y error L2 relativo medio de 0,00733; bfp4 con PCC mínimo de 0,991665, PCC medio de 0,993638 y error L2 relativo medio de 0,11260. Las capas no lineales y auxiliares (embeddings, convoluciones depthwise, norms, biases y `vad.safetensors`) no se cuantizan.

## Capacidades

- Reconocimiento automático del habla multilingüe en 21 idiomas, con modo de idioma automático (`auto`) o selección explícita.
- Salida dual: transcripción cruda (`raw`) y transcripción formateada de extremo a extremo (`e2e`).
- ASR en streaming con latencias de 160 ms, 320 ms y 640 ms, mediante un estado de flujo con troceado de audio.
- Condicionamiento opcional por idioma en el cabezal RNN-T.
- Detección de actividad de voz (VAD) incluida en el repo (`vad.safetensors`).
- Inferencia con Transformers (`AutoModel.from_pretrained` con `trust_remote_code=True`).
- No dispone de capacidades de generación de texto, visión, tool calling ni razonamiento multi-paso: es un modelo exclusivamente de ASR.

## Casos de uso

- Transcripción de reuniones y llamadas en entornos multilingües: el modelo cubre 21 idiomas con modo `auto`, lo que permite transcribir conversaciones con cambios de idioma sin seleccionar manualmente el idioma. El WER medio de 3,96 % en contexto completo lo hace adecuado para actas automáticas.
- Subtitulado en directo con streaming: las ventanas de 160, 320 y 640 ms permiten emitir texto formateado conforme llega el audio, útil para subtítulos de baja latencia en plataformas de vídeo o eventos.
- Atención al cliente con transcripción de audio: el modo streaming y el VAD integrado permiten segmentar llamadas y transcribir solo los tramos con voz, reduciendo coste de cómputo.
- Despliegue en hardware Tenstorrent: los pesos empaquetados en tiles bfp8/bfp4 están pensados para aceleradores Wormhole y Blackhole, con 852,3 MB y 469,5 MB respectivamente, lo que facilita la ejecución en dispositivos de borde con memoria limitada.
- Procesado de archivos de audio en lote para investigación lingüística: con 21 idiomas cubiertos, incluidos idiomas de baja representación (bashkir, kirguís, tayiko, turcomano), sirve para construir corpus transcritos de lenguas con pocos recursos.
- Integración en pipelines de transcripción de vídeo/podcast: la salida `e2e` formateada reduce el postprocesado necesario para generar transcripciones legibles con puntuación y mayúsculas.
- Evaluación comparativa de ASR: al ser una exportación cuantizada con informes de paridad (BENCHMARKS.md, quant_report.json), permite medir el impacto de bfp8/bfp4 en hardware Tensix frente a la ejecución en CPU/GPU del modelo original.

## Benchmarks y rendimiento

Resultados de WER (%) del modelo base GigaAM-Multilingual-v2 (776 M) frente a alternativas, en modo `auto` y contexto completo (menor es mejor):

| Idioma | GigaAM (776M) | GigaAM 640 ms | Omni LLM (7B) | Whisper large-v3 (1,55B) | Qwen3-ASR (1,7B) | Rumble-2-Flash (0,5B) | Parakeet Ultra (0,6B) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Media | **3,96** | 5,58 | 14,10 | 44,09 | 59,80 | 52,77 | 55,64 |
| Ruso | **2,30** | 3,38 | 6,75 | 4,81 | 6,05 | 8,12 | 4,83 |
| Inglés | 5,42 | 7,48 | 7,86 | 11,04 | **4,55** | 6,23 | 5,62 |
| Alemán | **3,16** | 4,54 | 4,92 | 4,42 | 4,16 | 5,49 | 3,93 |
| Español | **3,06** | 3,80 | 3,73 | 3,55 | 3,49 | 3,91 | 3,21 |
| Francés | **5,36** | 7,11 | 7,13 | 7,80 | 6,04 | 7,97 | 5,70 |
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

Paridad de pesos de la exportación Tensix frente al checkpoint original (medida en CPU con PyTorch 2.15.0):

| Carpeta | Tamaño | Matrices empaquetadas | PCC mínimo | PCC medio | Rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| bfp8-packed | 852,3 MB | 240 | 0,999964 | 0,999973 | 0,00733 |
| bfp4-packed | 469,5 MB | 240 | 0,991665 | 0,993638 | 0,11260 |

No se han publicado resultados de WER específicos para las versiones cuantizadas bfp8/bfp4 en la información disponible; solo la paridad de pesos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint bfp8 ocupa 852,3 MB y el bfp4 469,5 MB, a lo que se suman embeddings, convoluciones, norms y VAD sin cuantizar. El modelo base de 776 M en fp16 requiere aproximadamente 1,5-2 GB de memoria para pesos.
- GPU recomendadas: no se especifican; el modelo base se ejecuta con Transformers en CUDA (`device="cuda", fp16_encoder=True`). Cualquier GPU con al menos 4 GB de VRAM debería poder cargar el modelo en fp16.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más (por ejemplo RTX 3050, RTX 4060, RTX 4090), aunque no hay datos oficiales de consumo medido.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; para los pesos empaquetados Tensix, la herramienta `tensix-bfp-gptq` (`python -m tensix_bfp.packed verify` y `unpack`) y hardware Tenstorrent (Wormhole, Blackhole). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modo streaming ofrece ventanas de 160, 320 y 640 ms, lo que fija la latencia de emisión de texto formateado.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER medio (%) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| GigaAM-Multilingual-v2 (base) | 776 M | 21 | 3,96 | MIT | Hugging Face |
| GigaAM-Multilingual-v2-Tenstorrent-Tensix (esta ficha) | 776 M | 21 | No disponible (paridad de pesos bfp8/bfp4) | MIT | Hugging Face |
| Whisper large-v3 | 1,55 B | Multilingüe | 44,09 (según tabla del autor) | MIT | OpenAI / Hugging Face |
| Qwen3-ASR | 1,7 B | Multilingüe | 59,80 (según tabla del autor) | No disponible | Hugging Face |
| Parakeet Ultra | 0,6 B | Multilingüe | 55,64 (según tabla del autor) | No disponible | Hugging Face |
| Rumble-2-Flash | 0,5 B | Multilingüe | 52,77 (según tabla del autor) | No disponible | Hugging Face |

La comparativa de WER procede de la model card del modelo base y debe interpretarse con cautela: GigaAM obtiene ventaja especialmente en idiomas de Europa del Este y Asia Central, mientras que Qwen3-ASR supera a GigaAM en inglés (4,55 frente a 5,42).

## Limitaciones y advertencias

- Los resultados de WER publicados corresponden al modelo base sin cuantizar; no hay mediciones de WER para las versiones bfp8 y bfp4. La paridad de pesos no garantiza paridad de transcripción, especialmente en bfp4 (rel-L2 medio de 0,11260).
- El modelo es exclusivamente de ASR: no genera texto libre, no razona, no soporta tool calling ni visión.
- Los idiomas soportados son 21, con cobertura desigual: el WER en turcomano (6,85 %) y francés (5,36 %) es notablemente peor que en ruso (2,30 %) o italiano (2,28 %). El español obtiene 3,06 % en contexto completo y 3,80 % en streaming de 640 ms.
- En streaming el rendimiento se degrada de forma consistente: el WER medio sube de 3,96 % a 5,58 % con ventanas de 640 ms.
- Los pesos empaquetados en tiles están orientados a hardware Tensix; para ejecutarlos en GPU o CPU es necesario desempaquetarlos con `tensix-bfp-gptq`. No hay confirmación de que el formato empaquetado sea directamente consumible por Transformers sin ese paso.
- El proyecto es independiente y no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia MIT: permite uso comercial, pero se debe conservar el aviso de copyright y el archivo NOTICE con la revisión de origen y las modificaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 20 de diciembre de 2026: es una publicación muy reciente y sin validación comunitaria.
- Riesgo de alucinación en transcripciones: como todo ASR, puede producir texto plausible en segmentos con ruido o audio ininteligible; el VAD incluido ayuda a filtrar silencios pero no elimina este riesgo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GigaAM-Multilingual-v2-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Revisión del modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2/tree/c9d7aee4afe99fcc50064ac3ebab35d7db6fbc36
- Repositorio de herramientas tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe de benchmarks del repo: BENCHMARKS.md (en el repositorio de Hugging Face)
- Informe de cuantización: quant_report.json (en el repositorio de Hugging Face)
- Manifiesto: MANIFEST (en el repositorio de Hugging Face)
- Licencia: LICENSE (MIT, en el repositorio de Hugging Face)
- Aviso de origen y modificaciones: NOTICE (en el repositorio de Hugging Face)
