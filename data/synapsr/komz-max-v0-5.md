# Synapsr/komz-max-v0.5

## Resumen

Komz Max v0.5 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón (incluidos los cuatro dialectos, con énfasis en gwenedeg/vannetais) y francés, desarrollado por Synapsr dentro de la familia Komz. Se distribuye como un fine-tune de `whisper-large-v3-turbo` convertido a CTranslate2 y empaquetado para su uso directo con `faster-whisper`, lo que permite una integración inmediata en pipelines de transcripción en producción.

El modelo aborda un nicho con poca cobertura de calidad: la transcripción de bretón hablado, una lengua regional con recursos limitados y variación dialectal fuerte. Frente al modelo base de Whisper y a otros fine-tunes públicos, el autor reporta mejoras sustanciales en WER y CER sobre conjuntos de evaluación independientes, tanto en bretón rural como en gwenedeg ciego y en radio francesa bilingüe.

La versión 0.5 se presenta como el "flagship" de la familia en el momento de su publicación, con pesos en FP16 (1,62 GB) e INT8 (819 MB) y licencia MIT, lo que facilita su uso comercial. El propio autor señala que existe una versión posterior (`komz-max-v1`) con mejores métricas, por lo que v0.5 debe considerarse una referencia intermedia dentro de la evolución del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) fine-tuneado desde `whisper-large-v3-turbo`, convertido a CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estándar de Whisper, 30 s por segmento) |
| Tipos de cuantizacion | FP16 (1,62 GB) e INT8 (819 MB) |
| Idiomas soportados | bretón (br, incluidos dialectos gwenedeg/vannetais) y francés (fr) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (compatible con faster-whisper) |
| Modelo base | Synapsr/komz-max-v0.4 |
| Tamano del repositorio | 2,4 GB |
| Libreria | faster-whisper |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo parte de `whisper-large-v3-turbo`, la variante reducida de Whisper large-v3 de OpenAI, y se fine-tunea sobre datos específicos de bretón y francés. La conversión a CTranslate2 permite ejecutar la inferencia con `faster-whisper`, reduciendo el consumo de memoria y aumentando el throughput frente a la implementación original de Whisper.

El autor indica que los manifiestos de entrenamiento de Komz se verificaron con solapamiento cero (0/0) de hablante, episodio, audio y texto respecto a los conjuntos de evaluación, lo que refuerza la validez de las métricas reportadas. No se detallan en la información disponible el número de tokens de audio, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a ASR). Tampoco se documentan innovaciones arquitectónicas propias más allá del fine-tuning y la conversión a CTranslate2.

## Capacidades

- Transcripción de voz a texto en bretón (los cuatro dialectos, con especial atención a gwenedeg/vannetais) y en francés.
- Reconocimiento de audio bilingüe bretón/francés, con evaluación específica sobre radio francesa bilingüe.
- Soporte de decodificación con beam search (`beam=5` en la configuración principal reportada) y `without_timestamps=True`.
- Soporte de prompt inicial para sesgar el reconocimiento hacia una variante dialectal concreta (por ejemplo, `prompt=Gwenedeg` mejora las métricas en el conjunto Vannetais).
- Compatibilidad directa con `faster-whisper` y CTranslate2, lo que permite su uso como reemplazo directo del modelo base.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Transcripción de archivos de radio en bretón: el modelo está evaluado específicamente sobre radio bretona (Selaou-Expert-Clean, Selaou-Gold) con WER en torno al 14 %, lo que lo hace adecuado para digitalizar y buscar contenido de emisoras regionales.
- Subtitulado de contenido audiovisual en bretón: la ventana de 30 s por segmento de Whisper y la salida con marcas de tiempo permiten generar subtítulos sincronizados para vídeo divulgativo o educativo en bretón.
- Archivo y preservación lingüística: con WER del 37,40 % sobre Public Gold (archivos rurales BSDB/CRBC y Lingua Libre), el modelo sirve como primera pasada de transcripción en corpus dialectales que después se revisan manualmente.
- Transcripción de gwenedeg/vannetais con prompt dialectal: el uso de `prompt=Gwenedeg` reduce el WER al 12,50 % en el conjunto ciego Vannetais, lo que lo hace útil para proyectos centrados en esa variante.
- Atención al cliente o servicios públicos bilingües bretón/francés: el modelo transcribe audio en ambos idiomas, adecuado para sistemas de dictado o atención telefónica en regiones donde se usa el bretón.
- Pipeline de ASR en producción con requisitos de memoria ajustados: la variante INT8 (819 MB) permite desplegar el modelo en servidores modestos o incluso en equipos locales con GPU consumer, manteniendo un WER muy cercano al de FP16 (14,42 % frente a 14,09 % en Selaou-Expert-Clean).
- Evaluación comparativa de ASR para lenguas minoritarias: el modelo sirve como referencia pública (licencia MIT) para comparar avances en bretón frente a Whisper base u otros fine-tunes.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). Configuración principal: FP16, beam=5, `without_timestamps=True`.

| Conjunto de evaluación | Segmentos | WER FP16 | CER FP16 | WER INT8 | CER INT8 |
|---|---|---|---|---|---|
| Selaou-Expert-Clean Breton Radio Test | 365 | 14,09 % | 7,58 % | 14,42 % | 7,76 % |
| Selaou-Gold v1 Breton Radio Test | 410 | 14,11 % | 7,54 % | 14,42 % | 7,72 % |
| Selaou-Vannetais-Eval Blind Gwenedeg (prompt=Gwenedeg) | 559 | 12,50 % | 4,42 % | 12,62 % | 4,50 % |
| Selaou-Vannetais-Eval Blind Gwenedeg (default) | 559 | 13,28 % | 4,64 % | no disponible | no disponible |
| Public Gold Breton Dev (Full) | 2.725 | 37,40 % | 20,09 % | 37,48 % | 20,23 % |
| Public Gold Breton Dev (600 segs, paridad v4) | 600 | 39,15 % | 20,11 % | no disponible | no disponible |
| Mozilla Common Voice 22.0 Breton Test (Full) | 2.865 | 5,55 % | 1,34 % | 5,37 % (beam=5) / 4,75 % (beam=1) | no disponible |
| French Radio 20 Blind Bilingual Test | 20 | 11,28 % | 5,32 % | 11,47 % | 5,29 % |

El autor reporta además que, en el corte de 600 segmentos de Public Gold, v0.5 mejora a Komz Max v0.4 (46,03 % WER) en 6,88 puntos y a `Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton` (52,21 % WER / 29,79 % CER) en aproximadamente 13–15 puntos de WER y 9,7 puntos de CER. También advierte de un caveat sobre Common Voice 22.0 (posible contaminación en el conjunto de test) que debe tenerse en cuenta al interpretar el 5,55 % de WER.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,6 GB en FP16 y 0,8 GB en INT8 para los pesos, más overhead de inferencia; en la práctica, menos de 3 GB en FP16 y menos de 2 GB en INT8 para audio de 30 s.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y similares. También es viable en CPU con CTranslate2, aunque con mayor latencia.
- Cabe en GPU consumer: sí, en modelos como GTX 1660, RTX 2060, RTX 3050 o superiores, especialmente en INT8.
- Opciones de despliegue: `faster-whisper` (recomendado, es la librería declarada), CTranslate2 directamente, y servidores compatibles con faster-whisper (por ejemplo, contenedores de inferencia propios). No se menciona soporte nativo para vLLM, Ollama o TGI, que no están orientados a ASR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER Public Gold | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Komz Max v0.5 | no disponible (Whisper large-v3-turbo) | 30 s por segmento | 37,40 % | MIT | Hugging Face |
| Komz Max v0.4 | no disponible (Whisper large-v3-turbo) | 30 s por segmento | 46,03 % (600 segs) | MIT (según repo base) | Hugging Face |
| Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton | no disponible (Whisper large-v3-turbo) | 30 s por segmento | 52,21 % | no disponible | Hugging Face |
| Komz Max v1 | no disponible (Whisper large-v3-turbo) | 30 s por segmento | 33,84 % | no disponible | Hugging Face |

Los datos de v0.4 y del modelo de Bretagne provienen de la propia model card de v0.5; los de v1 provienen del aviso de nueva versión incluido en la misma model card. No se dispone de comparativas con Whisper large-v3-turbo original en los conjuntos de evaluación del autor.

## Limitaciones y advertencias

- Las métricas de benchmarks están declaradas por el autor y marcadas como no verificadas (`verified: false`); conviene validarlas en el dominio de uso concreto.
- El autor advierte de un caveat de contaminación en Mozilla Common Voice 22.0, por lo que el WER de 5,55 % debe interpretarse con cautela.
- El WER sobre Public Gold (37,40 %) es notablemente alto en comparación con los conjuntos de radio (≈14 %), lo que indica que el rendimiento depende fuertemente del dominio y del dialecto.
- El modelo está especializado en bretón y francés; no se garantiza un rendimiento aceptable en otros idiomas.
- No se documentan sesgos específicos, pero al ser un fine-tune de Whisper hereda los sesgos y errores del modelo base.
- Riesgo de alucinación en segmentos de audio con ruido, silencios largos o habla solapada, comportamiento típico de Whisper.
- La licencia MIT permite uso comercial, pero el modelo base (Whisper) tiene su propia licencia que conviene revisar antes de redistribuir.
- Existe una versión posterior (`komz-max-v1`) con mejores métricas; v0.5 puede quedar obsoleta para nuevos despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/komz-max-v0.5
- Modelo base: https://huggingface.co/Synapsr/komz-max-v0.4
- Versión posterior: https://huggingface.co/Synapsr/komz-max-v1
- Proyecto Komz: https://komz.synapsr.io
- faster-whisper (repositorio): https://github.com/SYSTRAN/faster-whisper
- Modelo comparado de Bretagne: https://huggingface.co/Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton
