# uabbas79/quran-phoneme-w2v-bert

## Resumen

El modelo `uabbas79/quran-phoneme-w2v-bert` es un sistema de reconocimiento automático de fonemas para recitación del Corán (tradición Hafs 'an 'Asim), desarrollado por el usuario uabbas79 y publicado en Hugging Face. Se trata de un ajuste fino de `facebook/w2v-bert-2.0` con cabecera CTC, que transcribe la recitación a una secuencia de 43 símbolos fonémicos que incluyen vocales cortas, longitud vocálica y sukun, sin necesidad de conocer previamente el versículo (ayah) recitado.

El modelo resuelve un problema específico: la verificación automática de la pronunciación y las reglas de tajwid en la recitación coránica. A diferencia de un sistema ASR convencional, no transcribe texto árabe estándar, sino fonemas con marcas de duración y vocales breves, lo que permite detectar desviaciones respecto a las lecturas legales. Incluye además un comprobador opcional de qalqala sobre la letra dal, implementado como un clasificador logístico separado sobre los estados de la capa 20.

Con 605,7 millones de parámetros (aproximadamente 606M), entrada de audio mono a 16 kHz y un fotograma de salida cada 40 ms, el modelo está pensado para aplicaciones de aprendizaje y verificación de recitación. Su licencia MIT y su integración con `transformers` lo hacen accesible para investigación y despliegue comercial, aunque con limitaciones claras en cuanto a cobertura de letras y diversidad de datos de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Wav2Vec2BertForCTC (transformer convolucional + atención, cabecera CTC) |
| Parámetros totales | 605.722.475 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio variable; salida a 25 fotogramas/s) |
| Tipos de cuantización | no disponible en la información proporcionada (pesos safetensors en fp32/fp16) |
| Idiomas soportados | árabe (recitación coránica, Hafs 'an 'Asim) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 7,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/w2v-bert-2.0`, un encoder preentrenado auto-supervisado que combina extractor convolucional de características con atención tipo transformer, y le añade una cabecera CTC para alineamiento secuencial. La entrada es audio mono a 16 kHz y la salida es una secuencia de 43 símbolos fonémicos definidos por el vocabulario de `obadx/muaalem-model-v3_2`, con `[PAD]` como token blank. Las vocales largas se representan como letra madd repetida (por ejemplo `َاا`).

El entrenamiento se organizó en tres etapas incrementales. La etapa 1 usó únicamente recitación de estudio; la etapa 2 continuó el entrenamiento con grabaciones de aplicación (dataset `tarteel-ai/tlog`); la etapa 3 (versión v4) incorporó más recitadores del dataset `fawazahmed0/quran-audio`, entrenamiento para audio con ancho de banda limitado y una nueva normalización de características. La versión actual v4.2.2 mantiene los pesos de v4 y mejora el comprobador de qalqala, que se entrenó con grabaciones de aprendices de la sura al-Ikhlas (192 hablantes en entrenamiento, 96 en test) y, desde v4.2.2, con copias con silencio o ruido tenue añadido y recortado para hacer el chequeo menos dependiente del recorte de la grabación. No se especifica en la información proporcionada el número exacto de tokens de audio ni la composición detallada del dataset.

## Capacidades

- Transcripción fonémica de recitación coránica: genera una cadena de 43 símbolos que incluye vocales cortas, longitud vocálica (madd) y sukun.
- Detección de desviaciones respecto a lecturas legales: con el manifiesto del ayah (`--manifest`), señala palabras recitadas de forma distinta a cualquier lectura legal.
- Eliminación de reinicios del recitador: descarta pasajes de al menos 6 fonemas repetidos inmediatamente, conservando repeticiones que forman parte del texto del ayah (por ejemplo, 24:40).
- Comprobador opcional de qalqala en dal (`--qalqala`): clasificador logístico sobre estados de la capa 20 que estima la probabilidad de qalqala ausente o débil en cada sitio legal.
- Salida en dos formatos: símbolos propios del modelo y tokens fonémicos del Quran Tajweed Benchmark (`tj3`).
- Reconocimiento de habla sin texto previo (modo sin manifiesto) y con texto previo (modo con manifiesto).
- No soporta tool calling, function calling, agentes ni visión; es un modelo puramente de ASR fonémico.

## Casos de uso

- Verificación de recitación en aplicaciones de aprendizaje: el modelo transcribe la recitación a fonemas y, con el manifiesto del ayah, señala palabras que se desvían de las lecturas legales, lo que permite dar retroalimentación automática al estudiante sobre errores de pronunciación y tajwid.
- Detección de qalqala ausente o débil: el comprobador opcional sobre la letra dal permite alertar al recitador de qalqala no realizada, con umbrales ajustables (`fa5`, `fa10`) que equilibran sensibilidad y falsos positivos.
- Evaluación automática de recitadores en plataformas de audio coránico: el modelo puede procesar grabaciones de múltiples recitadores (entrenado con `fawazahmed0/quran-audio`) y generar transcripciones fonémicas para comparar con lecturas de referencia.
- Investigación en fonética árabe y tajwid: la salida de 43 símbolos con vocales breves y longitud vocálica permite estudiar realizaciones fonéticas concretas y comparar entre recitadores o entre aprendices.
- Herramienta de control de calidad en la producción de contenido coránico: verificar que una grabación cumple las reglas de lectura antes de su publicación, usando el modo con manifiesto para localizar discrepancias por palabra.
- Integración en pipelines de análisis de audio con `transformers`: al ser compatible con la librería y con endpoints, puede desplegarse como servicio de transcripción fonémica para aplicaciones web o móviles de enseñanza del Corán.
- Detección de reinicios y repeticiones en grabaciones largas: la lógica de eliminación de reinicios de `inference.py` facilita la limpieza de transcripciones en recitaciones donde el recitador vuelve sobre un pasaje.

## Benchmarks y rendimiento

Los datos disponibles en la model card se refieren a la tasa de error de fonemas (PER) y a la tasa de recitaciones marcadas erróneamente, así como a las métricas del comprobador de qalqala. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por tratarse de un modelo de ASR.

| Versión | PER en test | Recitaciones marcadas erróneamente (umbral 0,3) |
|---|---|---|
| v4.2.2 (actual) | 0,54 % | 1,24 % |
| v4.2.1 | 0,54 % | 1,24 % |
| v4.2 | 0,54 % | 1,24 % |
| v4.1 | 0,61 % | 1,57 % |
| v4 | 0,61 % | 1,57 % |
| v3 | 1,22 % | 2,25 % |
| v2 | 1,22 % | 2,19 % |
| v1 | 1,44 % | 2,58 % |

Comprobador de qalqala en dal (aprendices con hablantes retenidos, sura al-Ikhlas):

| Métrica | Transcripción del modelo (v4.2) | Comprobador v4.2.1 | Comprobador v4.2.2 |
|---|---|---|---|
| AUC (qalqala ausente/débil vs correcta) | 0,72 | 0,868 | 0,886 |
| AUC con silencio/ruido añadido y recortado (media de 3 configuraciones) | no disponible | 0,869 | 0,886 |
| Marcas que cambian al añadir silencio/ruido (media de 6 configuraciones) | no disponible | 16,3 % | 13,4 % |
| Qalqala ausente/débil detectada, umbral por defecto (`fa5`) | no disponible | 47 % con 8,2 % de falsos positivos | 51 % con 7,7 % de falsos positivos |
| Igual con `--qalqala_threshold fa10` | no disponible | 61 % con 14 % de falsos positivos | 73 % con 17 % de falsos positivos |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 606M parámetros, en fp16 requiere aproximadamente 1,2 GB de pesos, más memoria para activaciones y buffers de audio; en fp32, unos 2,4 GB. No se dispone de cifras oficiales de memoria total en la información proporcionada.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM puede ejecutar el modelo en fp16; una RTX 4090, A100 o H100 ofrece margen sobrado y mayor throughput para procesamiento por lotes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 o superiores; incluso GPUs con 4-6 GB deberían ser suficientes en fp16.
- Opciones de despliegue: `transformers` con `Wav2Vec2BertForCTC` (requiere `transformers>=4.46`), script `inference.py` incluido en el repo, y endpoints compatibles según los tags del modelo. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; la salida es de un fotograma cada 40 ms, lo que da una tasa de 25 fotogramas por segundo de audio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uabbas79/quran-phoneme-w2v-bert | 605,7M | no disponible (audio variable) | ASR fonémico coránico + tajwid | MIT | Hugging Face |
| obadx/muaalem-model-v3_2 | no disponible | no disponible | ASR fonémico coránico (referencia de vocabulario) | no disponible | Hugging Face |
| facebook/w2v-bert-2.0 | no disponible en la información | no disponible | ASR multilingüe (modelo base) | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparables de los modelos alternativos en la información proporcionada, por lo que la comparación se limita a parámetros, tarea y licencia.

## Limitaciones y advertencias

- El comprobador de qalqala solo cubre la letra dal, no ق ط ب ج, y solo se entrenó con una sura (al-Ikhlas); una marca debe tratarse como indicio para volver a escuchar, no como veredicto definitivo.
- El modelo transcribe qalqala en dal casi siempre que es legal, haya o no qalqala real, por lo que su transcripción no puede mostrar qalqala ausente; para eso se necesita el clasificador separado.
- El rendimiento del comprobador de qalqala es limitado: con el umbral por defecto detecta el 51 % de qalqala ausente/débil con un 7,7 % de falsos positivos; con `fa10`, el 73 % con un 17 % de falsos positivos.
- Solo se ha entrenado y evaluado con la tradición Hafs 'an 'Asim; no se garantiza su comportamiento con otras lecturas (qira'at).
- El modelo está especializado en árabe coránico; no es un ASR general y no se han publicado evaluaciones en árabe conversacional ni en otros idiomas.
- Riesgo de alucinación fonémica: al ser un modelo CTC entrenado sobre un dominio acotado, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o fuera de dominio.
- La versión v4 requiere su propio `inference.py` porque cambió la normalización de características; usar scripts de versiones anteriores con pesos nuevos puede dar resultados incorrectos.
- No se dispone de información sobre sesgos demográficos, variedad de acentos o robustez ante ruido de fondo más allá de lo indicado en la model card.
- La licencia MIT permite uso comercial, pero el usuario debe verificar las licencias de los datasets de entrenamiento (`obadx/muaalem-annotated-v3`, `tarteel-ai/tlog`, `fawazahmed0/quran-audio`) si redistribuye derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uabbas79/quran-phoneme-w2v-bert
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Vocabulario de referencia: https://huggingface.co/obadx/muaalem-model-v3_2
- Dataset de anotación: https://huggingface.co/datasets/obadx/muaalem-annotated-v3
- Dataset de grabaciones de aplicación: https://huggingface.co/datasets/tarteel-ai/tlog
- Dataset de recitadores: https://huggingface.co/datasets/fawazahmed0/quran-audio
- Quran Tajweed Benchmark: https://huggingface.co/datasets/Quran-Lab/quran-tajweed-benchmark
