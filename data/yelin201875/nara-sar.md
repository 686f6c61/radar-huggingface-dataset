# yelin201875/nara-sar

## Resumen

Nara SAR es un modelo de reconocimiento automático del habla (ASR) para birmano, inglés y habla mixta, desarrollado por Nara y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un ajuste fino (fine-tune) del modelo `facebook/omniASR-CTC-300M` de Meta, del que hereda la arquitectura acústica y al que se añade un decodificador CTC con un modelo de lenguaje de caracteres bilingüe y restricciones estructurales específicas del birmano.

El modelo resuelve el problema de la transcripción de voz en birmano, un idioma con relativamente pocos recursos ASR abiertos, y lo hace con un enfoque pensado para inferencia offline en CPU. Con 325.549.321 parámetros totales y un grafo ONNX INT8 de aproximadamente 366 MB, está diseñado para ejecutarse en dispositivos sin GPU, lo que lo hace relevante para aplicaciones de escritorio, móviles o entornos con recursos limitados.

La relevancia actual del modelo radica en su combinación de licencia permisiva, soporte bilingüe birmano-inglés y despliegue offline sin dependencia de servicios en la nube. No obstante, el propio autor advierte que no se han publicado evaluaciones independientes en conjuntos de validación reservados, por lo que las afirmaciones de calidad deben tratarse con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CTC sobre encoder acústico (base `facebook/omniASR-CTC-300M`), con decodificador de prefijos beam search y LM de caracteres |
| Parámetros totales | 325.549.321 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; procesa fragmentos secuenciales de aproximadamente 8-10 segundos |
| Tipos de cuantización | INT8 (ONNX MatMul, convoluciones en FP32) y FP32 |
| Idiomas soportados | birmano (my), inglés (en), habla mixta |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (INT8 y FP32), checkpoint Torch |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `omniASR-CTC-300M` de Meta, un encoder acústico con salida CTC (Connectionist Temporal Classification). Sobre esta base, Nara ha realizado un ajuste fino correspondiente al checkpoint bilingüe "run3, step 6000". La entrada es audio mono a 16 kHz, normalizado a media cero y varianza unitaria con epsilon `1e-5` por fragmento.

La decodificación final no es un simple argmax codicioso: utiliza CTC prefix beam search con beam 16, top-k 10, alpha 0,6, beta 0, blank ID 0, un modelo de lenguaje de caracteres bilingüe de 6-gramas (aproximadamente 84 MB) y restricciones estructurales de sílabas birmanas. El runner procesa fragmentos secuenciales de unos 8-10 segundos, prefiriendo puntos de corte silenciosos, y está pensado para transcripción de audio completo, no para streaming. No se proporcionan detalles sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el repositorio no contiene datasets de entrenamiento ni un pipeline completo de reproducción.

## Capacidades

- Reconocimiento automático del habla en birmano e inglés, incluyendo habla mixta entre ambos idiomas.
- Inferencia offline en CPU mediante ONNX INT8 o FP32, sin contacto con servicios externos.
- Decodificación con beam search y modelo de lenguaje de caracteres bilingüe.
- Aplicación de restricciones estructurales de sílabas birmanas durante la decodificación.
- Salida estructurada en JSON mediante la opción `--json` del runner.
- Procesamiento de audio de hasta 30 minutos y 256 MiB por archivo en el ejemplo incluido.
- Acepta formatos WAV PCM/float y otros legibles por SoundFile/libsflac (por ejemplo FLAC).
- No soporta timestamps ni diarización de hablantes.
- No dispone de integración automática con `pipeline()` de Transformers en esta versión.

## Casos de uso

- Transcripción de reuniones y entrevistas en birmano: el modelo procesa audio completo en fragmentos de 8-10 segundos con contexto suficiente para frases conversacionales, y el decodificador con LM mejora la coherencia del texto resultante.
- Subtitulado de contenido audiovisual birmano-inglés: al soportar habla mixta, es adecuado para vídeos donde se alternan ambos idiomas, aunque requiere revisión humana por posibles errores en nombres y números.
- Aplicaciones de escritorio offline: el grafo ONNX INT8 de unos 366 MB permite integrar transcripción local en herramientas sin conexión, sin enviar audio a la nube.
- Asistentes de voz en dispositivos móviles: el autor menciona pruebas en Android con distintos recuentos de hilos, lo que indica viabilidad en entornos móviles con CPU.
- Archivado y búsqueda de audio histórico: la transcripción por lotes de grabaciones largas (hasta 30 minutos por archivo en el ejemplo) facilita indexar y buscar contenido hablado.
- Investigación lingüística del birmano: las restricciones estructurales de sílabas y el LM de caracteres permiten estudiar la salida del sistema en contextos académicos, siempre con validación manual.
- Prototipado de pipelines ASR en CPU: al no requerir GPU, sirve para entornos de desarrollo y CI donde no hay aceleradores disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se reporta ninguna evaluación independiente en conjuntos reservados, y que las comprobaciones de conversión funcional y las pruebas de tiempo no constituyen benchmarks de precisión. No se ofrecen cifras de CER/WER ni comparaciones con otros sistemas.

## Requisitos de hardware

- VRAM estimada: no aplica para el backend ONNX en CPU; para el checkpoint Torch completo, aproximadamente 1,3 GB de pesos en FP32 (sin contar overhead de ejecución).
- GPU recomendadas: no disponibles; el modelo está diseñado para CPU. No se documentan requisitos de GPU.
- Cabe en GPU de consumo: no se especifica, pero al ser un modelo de 325 M de parámetros, cabría en GPUs de consumo si se adaptara la inferencia, aunque no es el objetivo declarado.
- Opciones de despliegue: runner propio `transcribe.py` con backends ONNX (INT8/FP32) y Torch; no hay integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras concretas; el autor menciona pruebas de humo de tiempo y que el número de hilos de CPU puede afectar tanto al rendimiento como a las predicciones. El valor por defecto es de dos hilos, configurable con `--threads`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nara SAR | 325,5 M | fragmentos de 8-10 s | my, en | Apache-2.0 | safetensors, ONNX, Torch |
| facebook/omniASR-CTC-300M | no disponible | no disponible | no disponible | no disponible | no disponible |
| Whisper (variantes) | no disponible en la información | no disponible | multilingüe | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a la relación de fine-tune con `facebook/omniASR-CTC-300M` y a la existencia de alternativas ASR como Whisper, sin cifras verificables.

## Limitaciones y advertencias

- No se han publicado evaluaciones independientes en conjuntos reservados; no hay garantía de precisión ni comparación con otros sistemas ASR.
- Pueden producirse errores, omisiones y palabras alucinadas, especialmente en nombres, números, inglés con acento y habla mixta.
- La cuantización INT8, los kernels de CPU, el número de hilos y los límites de fragmento pueden alterar las predicciones; el autor documenta un caso en el que cambió una palabra en inglés al variar los hilos en Android.
- No se garantiza la ortografía legal del birmano en todas las salidas; la puerta estructural es solo una parte de la decodificación beam.
- El modelo no es de streaming: está pensado para transcripción de audio completo.
- No devuelve timestamps ni diarización.
- No hay integración con `pipeline()` de Transformers; es necesario usar el runner proporcionado.
- La licencia Apache-2.0 exige cumplir las secciones 4(a)-4(d): incluir la licencia, conservar avisos y atribución, marcar archivos modificados y reproducir la atribución del NOTICE. No se debe implicar que un producto derivado es una versión oficial de Nara.
- El repositorio no contiene datasets de entrenamiento ni un pipeline completo de reproducción, lo que limita la reproducibilidad.
- No se han evaluado de forma exhaustiva grabaciones, acentos, condiciones de ruido ni dispositivos fuera del pequeño conjunto de prueba local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yelin201875/nara-sar
- Modelo base: https://huggingface.co/facebook/omniASR-CTC-300M
- Sitio del autor: https://naraaudio.app
- ATTRIBUTION.md: https://huggingface.co/yelin201875/nara-sar/blob/main/ATTRIBUTION.md
- BRANDING.md: https://huggingface.co/yelin201875/nara-sar/blob/main/BRANDING.md
- VALIDATION.md: https://huggingface.co/yelin201875/nara-sar/blob/main/VALIDATION.md
