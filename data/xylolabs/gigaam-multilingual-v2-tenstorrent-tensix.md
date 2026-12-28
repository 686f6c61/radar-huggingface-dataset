# Xylolabs/GigaAM-Multilingual-v2-Tenstorrent-Tensix

## Resumen

GigaAM-Multilingual-v2-Tenstorrent-Tensix es una version cuantizada del modelo de reconocimiento automatico del habla (ASR) ai-sage/GigaAM-Multilingual-v2, publicada por Xylolabs el 20 de diciembre de 2026. El modelo base es un encoder Conformer de 776 millones de parametros con dos cabezas RNN-T (una para transcripcion sin formato y otra para transcripcion con formato end-to-end), disenado para reconocimiento de voz multilingue en 21 idiomas con soporte de inferencia en contexto completo y en streaming (ventanas de 160 ms, 320 ms y 640 ms).

La contribucion concreta de esta variante es el empaquetado de pesos para la arquitectura Tensix de Tenstorrent en dos formatos de cuantizacion por bloques: `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4), repartidos en 240 matrices lineales alineadas a tiles. Las embeddings, convoluciones depthwise, normalizaciones, sesgos y el detector de actividad de voz (`vad.safetensors`) permanecen sin cuantizar.

Es relevante porque permite ejecutar un modelo ASR multilingue de ~776M de parametros en hardware de Tenstorrent (Wormhole y Blackhole) con ocupacion de disco reducida (852,3 MB en bfp8 y 469,5 MB en bfp4) manteniendo una fidelidad de pesos muy alta respecto al checkpoint original (PCC medio de 0,999973 en bfp8). Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc., publicado bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) con dos cabezas RNN-T |
| Parametros totales | 776M (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; soporta streaming en ventanas de 160 ms, 320 ms y 640 ms, ademas de inferencia en contexto completo |
| Tipos de cuantizacion | `bfloat8_b` (bfp8, 8 bits por bloque) y `bfloat4_b` (bfp4, 4,5 bits por tile empaquetado); embeddings, convoluciones depthwise, normas y sesgos sin cuantizar |
| Idiomas soportados | 21 idiomas: ruso, ingles, aleman, espanol, frances, italiano, neerlandes, polaco, portugues, rumano, azerbaiyano, baskir, bielorruso, armenio, georgiano, kirguis, kazajo, tayiko, turcomano, tatar y uzbeko |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado en carpetas `bfp8-packed/` y `bfp4-packed/`, descomprimible a BF16 con `tensix-bfp-gptq`) |

Tamanos del repositorio por variante:

| Carpeta | Tamano | Matrices empaquetadas | PCC minimo de pesos | PCC medio de pesos | Rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| bfp8-packed | 852,3 MB | 240 | 0,999964 | 0,999973 | 0,00733 |
| bfp4-packed | 469,5 MB | 240 | 0,991665 | 0,993638 | 0,11260 |

Tamano total del repositorio en Hugging Face: 1,3 GB. Pesos medidos en espacio de pesos sobre CPU (PyTorch 2.15.0) frente al checkpoint upstream (revision `c9d7aee4afe9`).

## Arquitectura y entrenamiento

El modelo base utiliza una arquitectura Conformer, un huerfano mixto que combina bloques de atencion global con modulos convolucionales para capturar dependencias locales en el audio. Sobre el encoder se sitian dos cabezas RNN-T independientes: una genera transcripciones sin formato ("raw") y otra transcripciones formateadas end-to-end ("e2e"), por lo que no se necesita un modelo de puntuacion o postprocesado externo. Opcionalmente admite condicionamiento por idioma, con etiquetas de idioma especificas o modo `auto`.

El entrenamiento del modelo base consistio en una fase de preentrenamiento auto-supervisada sobre 10 millones de horas de audio sin etiquetar, seguida de una fase supervisada con 155.000 horas de habla etiquetada en los 21 idiomas cubiertos. El modelo emplea tokenizadores SentencePiece emparejados para cada una de las dos cabezas RNN-T. La variante de Tenstorrent no modifica el entrenamiento: solo reempaqueta y cuantiza los pesos lineales del encoder Conformer y de las cabezas RNN-T (240 matrices), alineadas a tiles de la arquitectura Tensix, dejando intactos embeddings, convoluciones depthwise, normas y sesgos.

Documentacion adicional por subsistema e informes de cuantizacion RTN se incluyen en `BENCHMARKS.md`, `quant_report.json` y `MANIFEST` dentro del repositorio.

## Capacidades

- Reconocimiento automatico del habla en 21 idiomas con modo de idioma explicito o `auto`.
- Dos cabezas RNN-T para transcripcion sin formato (raw) y con formato (e2e), sin postprocesado externo.
- Inferencia en contexto completo y en streaming con latencias de ventana de 160 ms, 320 ms y 640 ms.
- Condicionamiento opcional por idioma, util para mezclas de idiomas o para forzar el idioma activo.
- Detector de actividad de voz (VAD) incluido en `vad.safetensors` para segmentacion previa.
- Exportacion cuantizada en dos precisiones para hardware Tensix: bfp8 (alta fidelidad) y bfp4 (menor huella).
- Compatibilidad con la libreria `transformers` mediante `AutoModel.from_pretrained` y llamada `transcribe`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni vision; es un modelo estrictamente ASR.

## Casos de uso

- Transcripcion de reuniones y llamadas multilingues: el modo de streaming con ventana de 640 ms y el condicionamiento por idioma permiten transcribir conversaciones que cambian de idioma entre turnos, con transcripciones formateadas directamente gracias a la cabeza RNN-T `e2e`.
- Subtitulado y transcripcion en tiempo real: las ventanas de 160 y 320 ms, junto con el VAD incluido, hacen viable alimentar un pipeline de streaming en un chip Tensix para generar subtitulos casi en tiempo real de audio entrante.
- Atencion al cliente y voicebots: el modelo produce transcripciones formateadas sin postprocesado, reduciendo la complejidad del pipeline que las envia posteriormente a un clasificador o LLM.
- Procesamiento batch de archivos de audio en el edge: la cuantizacion bfp4 (469,5 MB) reduce la huella de memoria, permitiendo desplegar el modelo en dispositivos con almacen o DRAM limitados sin sacrificar demasiada precision (PCC medio 0,9936).
- Investigacion en ASR para idiomas con pocos recursos: los resultados publicados del modelo base muestran WERs muy bajos en lenguas como baskir, bielorruso, armenio, georgiano, kazajo y uzbeko, donde otros sistemas multilingues fallan con tasas superiores al 80 %.
- Evaluacion de hardware Tenstorrent frente a GPU: la disponibilidad de dos precisiones validadas en espacio de pesos permite medir el equilibrio entre fidelidad numerica y throughput en silicio Tensix.
- Transcripcion de contenido audiovisual para indexacion y busqueda: alimentar un indice de busqueda textual a partir de audio en 21 idiomas con una sola pasada.

## Benchmarks y rendimiento

Metrica WER (%) en el modelo base (GigaAM-Multilingual-v2, 776M). Menor es mejor. Modo `auto` de idioma en inferencia en contexto completo y en streaming de 640 ms.

| Idioma | GigaAM (776M) | GigaAM (776M, 640 ms) | Omni LLM (7B) | Whisper large-v3 (1,55B) | Qwen3-ASR (1,7B) | Rumble-2-Flash (0,5B) | Parakeet Ultra (0,6B) |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| Media | **3,96** | 5,58 | 14,10 | 44,09 | 59,80 | 52,77 | 55,64 |
| Ruso | **2,30** | 3,38 | 6,75 | 4,81 | 6,05 | 8,12 | 4,83 |
| Ingles | 5,42 | 7,48 | 7,86 | 11,04 | **4,55** | 6,23 | 5,62 |
| Aleman | **3,16** | 4,54 | 4,92 | 4,42 | 4,16 | 5,49 | 3,93 |
| Espanol | **3,06** | 3,80 | 3,73 | 3,55 | 3,49 | 3,91 | 3,21 |
| Frances | **5,36** | 7,11 | 7,13 | 7,80 | 6,04 | 7,97 | 5,70 |
| Italiano | **2,28** | 3,13 | 3,38 | 3,68 | 3,54 | 3,80 | 2,65 |
| Neerlandes | **2,72** | 4,23 | 4,63 | 4,54 | 5,64 | 5,00 | 4,69 |
| Polaco | **3,40** | 5,25 | 6,04 | 5,51 | 12,92 | 6,56 | 3,69 |
| Portugues | **4,32** | 5,75 | 6,09 | 5,24 | 5,49 | 5,43 | 5,75 |
| Rumano | **4,90** | 7,28 | 17,20 | 16,73 | 45,62 | 12,25 | 14,76 |
| Azerbaiyano | **5,31** | 8,14 | 24,85 | 26,58 | 80,15 | 17,64 | 100,51 |
| Baskir | **2,74** | 4,58 | 12,83 | 96,49 | 107,49 | 108,88 | 101,80 |
| Bielorruso | **2,50** | 3,71 | 7,25 | 74,02 | 85,09 | 15,58 | 81,70 |
| Armenio | **3,06** | 3,96 | 7,97 | 47,86 | 114,44 | 122,29 | 105,97 |
| Georgiano | **4,52** | 6,04 | 10,34 | 68,64 | 127,93 | 136,58 | 113,51 |
| Kirguis | **4,32** | 5,71 | 17,51 | 87,32 | 107,44 | 107,04 | 103,25 |
| Kazajo | **3,95** | 5,75 | 14,20 | 35,82 | 105,95 | 107,72 | 101,27 |
| Tayiko | **4,98** | 6,05 | 29,82 | 111,82 | 106,55 | 106,69 | 102,65 |
| Turcomano | **6,85** | 10,18 | 30,97 | 108,65 | 108,65 | 106,96 | 101,98 |
| Tatar | **4,31** | 6,08 | 50,72 | 96,66 | 106,94 | 107,15 | 103,49 |
| Uzbeko | **3,70** | 5,08 | 21,82 | 104,79 | 107,61 | 106,88 | 97,57 |

No se han publicado resultados de benchmarks de WER especificos para la version cuantizada bfp8 o bfp4; unicamente se proporcionan metricas de paridad en espacio de pesos (PCC y rel-L2) frente al checkpoint original, mostradas en la seccion de especificaciones tecnicas.

## Requisitos de hardware

- VRAM o DRAM estimada: en bfp8 ~852 MB de pesos mas activaciones; en bfp4 ~470 MB mas activaciones. El checkpoint original en BF16 requiere aproximadamente 1,55 GB de pesos (776M de parametros a 2 bytes).
- GPU recomendadas: no aplica directamente, ya que los pesos estan empaquetados para Tensix (Tenstorrent Wormhole y Blackhole). La verificacion y el desempaquetado a BF16 se pueden hacer en CPU con `tensix-bfp-gptq`; una vez desempaquetados, el modelo puede ejecutarse en GPUs consumer (por ejemplo RTX 4090) si el runtime del modelo base lo permite.
- Cabe en GPU consumer: si, tras desempaquetar a BF16 e importarlo en un framework compatible con el modelo base (por ejemplo, `transformers`).
- Opciones de despliegue: `tensix-bfp-gptq` (verificacion y desempaquetado), flujo de despliegue Tensix descrito en la guia de Xylolabs Model Zoo, y libreria `transformers` para el modelo base desempaquetado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El modelo base soporta modos de streaming de 160, 320 y 640 ms, pero no se han publicado cifras de RTF o latencia medidos en hardware Tensix.

## Comparativa con modelos similares

Comparativa centrada en el modelo base (GigaAM-Multilingual-v2, 776M) frente a alternativas de ASR multilingue. Los datos de WER son los publicados por ai-sage en la model card.

| Modelo | Parametros | Contexto | WER medio (%) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| GigaAM-Multilingual-v2 (base) | 776M | Ctx completo o streaming 160/320/640 ms | 3,96 | MIT | Hugging Face (ai-sage) |
| GigaAM-Multilingual-v2-Tenstorrent-Tensix (esta ficha) | 776M | Igual que el base | No disponible (paridad en pesos bfp8 PCC 0,99997; bfp4 PCC 0,99364) | MIT | Hugging Face (Xylolabs) |
| Whisper large-v3 | 1,55B | 30 s por ventana (contexto fijo) | 44,09 | MIT (codigo) / pesos con restricciones MIT-like | OpenAI, Hugging Face |
| Qwen3-ASR | 1,7B | No disponible | 59,80 | No disponible en esta ficha | Hugging Face |
| Parakeet Ultra | 0,6B | No disponible | 55,64 | No disponible en esta ficha | NVIDIA, Hugging Face |
| Rumble-2-Flash | 0,5B | No disponible | 52,77 | No disponible en esta ficha | Hugging Face |

En la comparativa publicada, GigaAM-Multilingual-v2 es el mejor en WER medio (3,96 % en contexto completo y 5,58 % en streaming de 640 ms) y en 20 de los 21 idiomas, con la excepcion del ingles, donde Qwen3-ASR (4,55 %) y Whisper large-v3 (11,04 %) le superan en el primer caso.

## Limitaciones y advertencias

- Alucinacion y errores de transcripcion: como cualquier modelo ASR, puede producir transcripciones plausibles pero incorrectas en audio ruidoso, con acentos no representados o en dominios especializados.
- Sesgos: no se han documentado sesgos especificos del modelo en la informacion proporcionada; el rendimiento depende de la composicion del corpus de entrenamiento (155.000 horas de habla supervisada en 21 idiomas), no publicada en detalle.
- Cobertura linguistica: solo los 21 idiomas listados. En el benchmark, varios idiomas muestran WER cercano o superior al 80 % en modelos de la competencia, lo que sugiere que fuera de esos 21 idiomas el modelo no esta soportado.
- Cuantizacion: bfp8 mantiene una fidelidad de pesos muy alta (rel-L2 0,00733), pero bfp4 degrada mas (rel-L2 0,11260, PCC minimo 0,991665). No se han publicado resultados end-to-end de WER para ninguna de las dos variantes, por lo que conviene validar en el caso de uso real, especialmente con bfp4.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base incorpora tokenizadores SentencePiece emparejados y pesos del proyecto ai-sage; debe revisarse el NOTICE del repositorio para conocer las modificaciones aplicadas.
- Dependencia de hardware: el formato empaquetado es especifico de Tensix. Para usarlo en otra plataforma es obligatorio desempaquetar a BF16 con `tensix-bfp-gptq`; no hay conversion directa a GGUF ni a formatos de vLLM, llama.cpp u Ollama documentada.
- Marcas registradas: Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc. Este proyecto no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- Repositorio muy reciente: publicacion el 20 de diciembre de 2026, sin descargas ni likes registrados, lo que implica poca validacion comunitaria y ausencia de issues o discusiones conocidas.
- El modelo no es un LLM: no soporta generacion de texto libre, razonamiento, tool calling ni agentes. Su unica funcion es ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/GigaAM-Multilingual-v2-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Revision exacta del modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2/tree/c9d7aee4afe99fcc50064ac3ebab35d7db6fbc36
- Herramienta de verificacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion en Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/gigaam-multilingual-v2-tenstorrent-tensix/
- Logotipo del proyecto (repositorio del autor): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
