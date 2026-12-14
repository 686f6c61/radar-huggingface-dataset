# oruk/oruk-fourier-2b-v2

## Resumen

Oruk Fourier 2B v2 es un modelo de reconocimiento automático del habla (ASR) desarrollado por Oruk, obtenido mediante ajuste fino de Cohere Transcribe 2.0. Está diseñado para transcribir audio grabado en inglés —con foco en reuniones, conversaciones y llamadas financieras— ofreciendo dos modos de salida: texto literal (*verbatim*, que conserva muletillas y repeticiones) y texto limpio (*clean*, con prosa editada). El modelo integra además una cabeza de alineamiento de palabras que permite obtener marcas temporales de inicio y fin en segundos.

La arquitectura combina un codificador FastConformer de 48 capas con un decodificador autorregresivo de 8 capas y una cabeza de alineamiento, sumando 2.147.146.103 parámetros (contando pesos compartidos una sola vez). La entrada es audio mono a 16 kHz y la decodificación se realiza en una única pasada voraz, sin modelo de lenguaje externo ni reranker. El repositorio ocupa unos 8,6 GB y se distribuye en un formato de dos ficheros safetensors que requiere un cargador propio (`fourier.py`) para sustituir 814 parámetros en memoria.

Su relevancia radica en que ofrece transcripción con marcas temporales de palabra y control del estilo de salida (literal frente a limpio) en un modelo de 2B parámetros, con licencia Apache 2.0 y ejecución offline tras la descarga. El ajuste fino se centró en inglés; el procesador acepta 14 idiomas, aunque el autor advierte de que los demás necesitan evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador FastConformer de 48 capas, decodificador autorregresivo de 8 capas y cabeza de alineamiento de palabras |
| Parametros totales | 2.147.146.103 (pesos compartidos contados una vez) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (audio mono a 16 kHz, dividido en fragmentos solapados) |
| Tipos de cuantizacion | BF16 en GPU CUDA compatible; FP32 en CPU; FP32 en los pesos entrenados de Oruk |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos ficheros: `base/model.safetensors` en BF16 y `oruk/fourier.safetensors` en FP32) |

## Arquitectura y entrenamiento

El modelo parte de Cohere Transcribe 2.0 (revisión `48365bd792a8542f8a833ee468c261106a9dc80d`) y conserva su arquitectura: un codificador FastConformer de 48 capas que procesa audio mono a 16 kHz, un decodificador autorregresivo de 8 capas que genera texto puntuado y una cabeza de alineamiento de palabras que produce marcas temporales. La decodificación es voraz en una sola pasada, sin modelo de lenguaje externo ni reranker.

Oruk realizó ajuste fino sobre los pesos del modelo base. El repositorio distribuye los pesos originales en BF16 junto con 814 parámetros entrenados en FP32 que se inyectan como reemplazos absolutos (no como deltas) mediante el cargador `fourier.py`, que verifica los digests SHA-256 y comprueba el *weight tying* del decodificador. El entrenamiento se centró en inglés (reuniones, conversación y llamadas financieras). No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Transcripción de voz a texto con puntuación, en modo literal (*verbatim*) o limpio (*clean*).
- Detección automática del idioma si no se especifica; el procesador acepta árabe, chino, neerlandés, inglés, francés, alemán, griego, italiano, japonés, coreano, polaco, portugués, español y vietnamita.
- Marcas temporales de inicio y fin de palabra en segundos, mediante `torchaudio.functional.forced_align` y la opción `--timestamps`.
- Salida en JSON con fragmentos (`chunks`), además de campos `unaligned_words` y `alignment_error` para revisar la calidad del alineamiento.
- Ejecución offline desde ficheros locales tras la descarga.
- Inferencia en GPU CUDA con BF16 o en CPU con FP32.
- No incluye diarización de hablantes ni identificación de quién habla.

## Casos de uso

- Transcripción de reuniones en inglés: el modelo está ajustado para reuniones y produce texto puntuado con opción de marcas temporales, útil para actas con referencias de tiempo.
- Análisis de llamadas financieras: el ajuste fino cubre llamadas financieras en inglés, lo que permite transcribir conversaciones con clientes y revisar nombres, cifras y afirmaciones relevantes.
- Generación de subtítulos: las marcas de inicio y fin de palabra en segundos permiten construir subtítulos, revisando antes `unaligned_words` y `alignment_error`.
- Investigación cualitativa sobre conversaciones: el modo literal conserva muletillas, arranques falsos y repeticiones, lo que resulta adecuado para estudios lingüísticos o de interacción.
- Limpieza de transcripciones para publicación: el modo limpio elimina esos detalles y entrega prosa editada, útil para informes o documentación.
- Pipelines de evaluación ASR: al soportar 14 idiomas en el procesador y decodificación voraz sin modelo externo, sirve como referencia reproducible en experimentos comparativos.
- Procesamiento por lotes offline: el cargador permite cargar el modelo una vez y reutilizarlo sobre múltiples grabaciones, adecuado para entornos sin conexión.

## Benchmarks y rendimiento

Resultados de desarrollo en inglés medidos por Oruk antes del empaquetado (selección automática de idioma y decodificación voraz; WER normalizado al estilo Open ASR):

| Conjunto de desarrollo | Clips | Modo | Palabras de referencia | WER ↓ |
|---|---:|---|---:|---:|
| AMI | 1.500 | Verbatim | 15.544 | 7,894 % |
| GigaSpeech | 5.688 | Verbatim | 131.358 | 6,876 % |
| SPGISpeech validation | 39.304 | Clean | 968.532 | 1,709 % |
| VoxPopuli | 1.000 | Verbatim | 24.987 | 6,063 % |
| EDACC | 6.575 | Verbatim | 143.584 | 12,857 % |
| Svarah | 6.656 | Verbatim | 69.702 | 5,529 % |
| Noise-augmented LibriSpeech | 1.000 | Verbatim | 19.135 | 2,346 % |

Advertencia del autor: estos conjuntos influyeron en la selección del modelo, incluyen subconjuntos muestreados y no constituyen una puntuación de leaderboard ni una estimación independiente de generalización. Además, la inferencia completa de extremo a extremo con el cargador empaquetado aún no se había verificado en el momento de la publicación.

## Requisitos de hardware

- Tamaño del repositorio: unos 8,61 GB en dos ficheros safetensors.
- VRAM estimada para inferencia: no disponible de forma explícita; con 2,15B parámetros en BF16 el peso ronda los 4,3 GB, más memoria para activaciones y fragmentos de audio.
- GPU recomendadas: no disponible; el cargador selecciona BF16 automáticamente en GPU CUDA compatible.
- Ejecución en CPU: soportada con FP32, pero requiere memoria adicional según el autor.
- Despliegue: el modelo no puede pasarse directamente a `from_pretrained` de Transformers por su diseño de dos ficheros; debe usarse el cargador `fourier.py` incluido. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de memoria: el ejemplo procesa todos los fragmentos a la vez, por lo que los ficheros largos pueden agotar la VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Oruk Fourier 2B v2 | 2,15B | No disponible | Apache 2.0 | Hugging Face (repo `oruk/oruk-fourier-2b-v2`) |
| Cohere Transcribe 2.0 | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face (`CohereLabs/cohere-transcribe-2.0`) |
| Oruk Fourier 2B (original) | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face (`oruk/oruk-fourier-2b`) |

El autor indica que la generación v2 usa una arquitectura distinta de la del Fourier 2B original y que debe emplearse el procesador y tokenizador de v2. No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Hablantes solapados y asentimientos breves pueden provocar palabras omitidas; una comprobación conversacional detectó una repetición no soportada adicional respecto a un modelo anterior.
- El procesador divide grabaciones largas en fragmentos solapados; conviene verificar palabras y marcas temporales en las uniones.
- El ejemplo procesa todos los fragmentos a la vez, con riesgo de agotar la VRAM en ficheros largos.
- No realiza identificación de hablantes: solo transcribe audio grabado.
- Las estimaciones temporales pueden faltar o ser inexactas, especialmente con voz de fondo.
- El ajuste fino se centró en inglés; los otros 13 idiomas del procesador necesitan evaluación independiente.
- Los resultados de desarrollo no constituyen una estimación independiente de generalización y la inferencia completa con el cargador empaquetado no estaba verificada.
- Riesgo de alucinación y sesgos: no se documentan de forma específica en la información disponible; el autor recomienda revisar nombres, números y afirmaciones consecuentes contra la grabación.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oruk/oruk-fourier-2b-v2
- Modelo base Cohere Transcribe 2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/48365bd792a8542f8a833ee468c261106a9dc80d
- Fourier 2B original: https://huggingface.co/oruk/oruk-fourier-2b
- Cargador incluido en el repositorio: `fourier.py`
- Recuento de desarrollo: `development.csv` (incluido en el repositorio)
