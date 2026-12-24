# Petrouil/cohere-transcribe-2.0-nano-greek

## Resumen

Cohere Transcribe 2.0 Nano — Greek Enhanced es un ajuste fino del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicado por el usuario Petrouil en Hugging Face. Mantiene la arquitectura original FastConformer encoder–decoder con unos 456 millones de parámetros, un inventario de 14 idiomas con selección automática de idioma y carga estándar mediante Transformers. El ajuste está orientado a mejorar el reconocimiento del griego sin degradar de forma apreciable el inglés ni el resto de idiomas.

El modelo resuelve la transcripción de audio multilingüe con marcas de tiempo por palabra, modos de transcripción limpia y literal, y la posibilidad de ejecutarse tanto en GPU como en CPU. Su relevancia actual radica en que combina un modelo base compacto con artefactos ONNX cuantizados en INT4 y un grafo experimental W8A8 para despliegue en CPU y NPU, documentados en un repositorio de investigación independiente con informe técnico y preprint.

La versión 1.1.0 (publicada el 17 de diciembre de 2026) mantiene pesos, grafos ONNX INT4, tokenizadores y configuración de generación idénticos byte a byte a la versión 1.0.0, y añade registros de benchmarks verificados junto con la toolkit opcional `cohere_nano_asr` 1.2.0, que incorpora segmentación VAD de formato largo acotada, vocabulario contextual y diagnóstico offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder–decoder (ASR seq2seq) |
| Parametros totales | 455.985.527 (~456 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio con segmentación VAD de formato largo en la toolkit) |
| Tipos de cuantizacion | FP16 (almacenamiento de pesos, ejecución FP32), ONNX INT4, W8A8 (grafo experimental para NPU) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura FastConformer encoder–decoder del checkpoint base CohereLabs/cohere-transcribe-2.0-nano, con 455.985.527 parámetros. Soporta selección automática de idioma, transcripción en modo limpio o literal y marcas de tiempo por palabra (estas últimas requieren `torchaudio`). El repositorio principal expone el checkpoint estándar de Transformers, que se carga sin necesidad de la toolkit opcional.

El ajuste se realizó sobre datos en griego, con conjuntos de evaluación que incluyen STOMA, VoxForge, Common Voice 17, FLEURS y LibriSpeech. La model card detalla tres opciones de despliegue que no corresponden a modelos entrenados por separado: el checkpoint estándar de Transformers, grafos ONNX en INT4 para CPU y un grafo W8A8 experimental para NPU incluido como artefacto solo de grafo en `onnx/w8a8/`. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset del ajuste ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla y transcripción en 14 idiomas con selección automática de idioma.
- Transcripción en modo limpio y modo literal (verbatim).
- Marcas de tiempo por palabra (requiere `torchaudio`).
- Segmentación de audio de formato largo mediante VAD acotada en la toolkit `cohere_nano_asr` 1.2.0.
- Vocabulario contextual para mejorar la transcripción de términos específicos.
- Transcripción por lotes mediante la toolkit opcional.
- Diagnóstico offline e interfaz de línea de comandos (CLI) en la toolkit.
- Ejecución en GPU y en CPU, esta última mediante los grafos ONNX cuantizados que incluye el repositorio.
- No incluye capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso: es un modelo exclusivamente de ASR.

## Casos de uso

- Subtitulado y transcripción de contenido audiovisual en griego: el modelo puede generar transcripciones con marcas de tiempo por palabra, adecuadas para subtítulos sincronizados, en un rango de audio procesado por la segmentación VAD de formato largo de la toolkit.
- Actas y notas de reuniones multilingües: con selección automática de idioma y soporte de 14 idiomas, puede transcribir reuniones donde los participantes alternan entre griego, inglés y otras lenguas europeas sin configurar el idioma manualmente.
- Atención al cliente y call centers: la transcripción por lotes y la ejecución en CPU mediante ONNX INT4 permiten desplegar en servidores sin GPU con coste moderado y licencia Apache 2.0 sin restricciones comerciales.
- Investigación sociolingüística y estudios de campo: los modos limpio y literal permiten conservar disfluencias y expresiones exactas del hablante, útiles para análisis de discurso.
- Sistemas de indexación y búsqueda de audio: las marcas de tiempo por palabra permiten alinear la transcripción con el audio para saltar a fragmentos concretos en grabaciones largas (pódcast, archivos, entrevistas).
- Evaluación de reconocimiento del habla griego en entornos de desarrollo: el autor publica resultados de WER en STOMA, VoxForge, Common Voice 17 y FLEURS, lo que facilita usarlo como referencia para experimentos comparativos.
- Transcripción con vocabulario técnico o de dominio: el vocabulario contextual de la toolkit permite mejorar la detección de nombres propios, acrónimos o terminología especializada.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en el model-index (WER convencional, no verificados de forma independiente, `verified: false`):

| Dataset | Split | WER | N.º de enunciados |
|---|---|---|---|
| STOMA Greek test | test | 5,43 % | 1.478 (hablantes del dominio) |
| VoxForge Greek test | test | 9,99 % | 674 |
| Common Voice 17 Greek | test | 10,77 % | 1.701 |
| FLEURS Greek | test | 7,56 % | 650 |
| LibriSpeech test-clean | test | 2,37 % | 2.620 |
| LibriSpeech test-other | test | 4,41 % | 2.939 |

No se han publicado resultados de benchmarks adicionales (p. ej. comparativas con el modelo base en los mismos conjuntos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en FP16 para los ~456 M de parámetros; considerablemente menos con los grafos ONNX INT4 (no se da cifra exacta en la información disponible).
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM para FP16; modelos como RTX 3060, RTX 4090, A100 o H100 son suficientes y el modelo aprovecha mejor el hardware en lotes grandes.
- Cabe en GPU consumer: sí, el modelo completo cabe en GPU de gama baja y entrada (RTX 3050, RTX 3060, etc.) en FP16.
- Ejecución en CPU: por diseñado, mediante los grafos ONNX INT4 que incluye el repositorio; la ejecución FP32 estándar también es posible.
- Opciones de despliegue: Transformers (inferencia estándar), ONNX Runtime (grafos INT4 y W8A8), toolkit `cohere_nano_asr` 1.2.0 (con CLI y diagnóstico offline). No hay mención de soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano — Greek Enhanced (este) | ~456 M | 14 | Apache 2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano (base) | ~456 M | 14 | Apache 2.0 (según la información disponible del campo de licencia del ajuste) | Hugging Face |
| Open AI Whisper small | ~244 M | ~99 | MIT | GitHub / HF |
| Whisper large-v3 | ~1,55 B | ~99 | MIT | GitHub / HF |

El ajuste de Petrouil comparte arquitectura y tamaño con el modelo base, del que se distingue por el entrenamiento adicional en griego y los artefactos cuantizados ONNX. Frente a Whisper small, su tamaño es casi el doble, pero ofrece marcas de tiempo por palabra y selección automática de idioma nativas. No hay datos comparativos de WER con estos modelos en la información proporcionada, por lo que no se pueden extraer conclusiones de rendimiento relativo más allá de los benchmarks del propio modelo.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran con `verified: false`: no han sido verificados de forma independiente.
- Los conjuntos griegos utilizados (STOMA con hablantes del dominio) pueden no representar la diversidad de acentos, ruido de fondo o entornos reales de producción.
- El modelo está ajustado específicamente en griego; su rendimiento en los 13 idiomas restantes se mantiene "en líneas generales" según la model card, pero puede haberse degradado ligeramente en algunos de ellos.
- Riesgo de alucinación y errores en audio ruidoso, con ausencia de garantías de calidad sobre dominios no vistos.
- El grafo W8A8 incluido en `onnx/w8a8/` es un artefacto experimental solo de grafo; los artefactos compilados para NPU y el material privado del estudio no se distribuyen.
- La toolkit `cohere_nano_asr` y las funcionalidades asociadas (VAD, vocabulario contextual, CLI) son opcionales y se versionan por separado del checkpoint.
- El repositorio del estudio (cohere-nano-quantization-research) se versiona de forma independiente y su versión actual es v1.3.1, sin que ello implique cambios en los pesos o en los grafos INT4.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos de los datasets de entrenamiento citados (STOMA, FLEURS, Common Voice 17, LibriSpeech) si se redistribuye el modelo.
- No se dispone de información sobre latencia, throughput ni consumo de memoria medidos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Petrouil/cohere-transcribe-2.0-nano-greek
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de investigación: https://github.com/PetrouilFan/cohere-nano-quantization-research
- Preprint: https://github.com/PetrouilFan/cohere-nano-quantization-research/releases/download/v1.3.1/cohere_nano_preprint.pdf
- Material suplementario: https://github.com/PetrouilFan/cohere-nano-quantization-research/releases/download/v1.3.1/cohere_nano_supplementary.pdf
- Informe técnico: https://github.com/PetrouilFan/cohere-nano-quantization-research/blob/v1.3.1/paper/technical_report.pdf
- Artículo de ingeniería: https://github.com/PetrouilFan/cohere-nano-quantization-research/blob/v1.3.1/docs/ENGINEERING_ARTICLE.md
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
