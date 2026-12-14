# Synapsr/komz-max-v5

## Resumen

Komz Max v0.5 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón y francés, desarrollado por Synapsr dentro de la familia Komz. Se construye como un ajuste fino del modelo Whisper large-v3-turbo de OpenAI, convertido al formato CTranslate2 para su uso con faster-whisper. Su propósito es ofrecer transcripción de alta precisión para las cuatro variantes dialectales del bretón (incluido el gwenedeg o vannetais) y para francés, un par de lenguas escasamente cubierto por los sistemas ASR comerciales.

El modelo resuelve el problema de la baja cobertura del bretón en herramientas de voz: entrena sobre corpus específicos (Selaou, Public Gold con archivos rurales BSDB/CRBC y Lingua Libre) con verificación de no solapamiento entre entrenamiento y evaluación. Con 2,4 GB de repositorio y variantes FP16 (1,62 GB) e INT8 (819 MB), está pensado como reemplazo directo de faster-whisper en producción, sin cambios en el pipeline de inferencia.

Es relevante ahora porque la versión v0.5 se presenta como el modelo insignia de máxima precisión de la familia Komz, con mejoras medibles frente a v0.4 y frente a alternativas comunitarias para bretón, manteniendo licencia MIT para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) ajustado y convertido a CTranslate2 |
| Parametros totales | no disponible (derivado de Whisper large-v3-turbo; el autor no declara cifra) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de audio de Whisper, no declarada en la model card) |
| Tipos de cuantizacion | FP16 (1,62 GB) e INT8 (819 MB) |
| Idiomas soportados | bretón (br, incluye gwenedeg/vannetais) y francés (fr) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (compatible con faster-whisper) |

## Arquitectura y entrenamiento

El modelo parte de Whisper large-v3-turbo de OpenAI, una arquitectura transformer encoder-decoder orientada a ASR multilingüe, y se ajusta finamente sobre datos específicos de bretón y francés. La conversión a CTranslate2 permite ejecución optimizada con faster-whisper, con soporte de cuantización FP16 e INT8. El modelo base declarado es Synapsr/komz-max-v0.4, sobre el que se construye esta versión v0.5.

El entrenamiento utiliza corpus como Selaou (variantes Expert-Clean y Gold), Public Gold (91,8% archivos rurales BSDB/CRBC y 7,7% Lingua Libre) y datos de Vannetais, con verificación explícita de 0/0 solapamiento de hablante, episodio, audio y texto entre entrenamiento y conjuntos de evaluación. La model card menciona además una variante posterior (komz-max-v1) entrenada desde el Whisper vanilla con 0% de contaminación de Common Voice 22 y con la técnica Calm-Whisper, lo que sugiere que el linaje de entrenamiento ha ido refinándose para evitar fugas de datos de evaluación.

## Capacidades

- Transcripción de voz a texto en bretón (cuatro dialectos, incluido gwenedeg) y francés.
- Reconocimiento bilingüe bretón/francés en audio de radio y conversación.
- Soporte de decodificación con beam search (beam=5 en la configuración principal) y sin timestamps (`without_timestamps=True`).
- Aceptación de prompts de contexto (por ejemplo, prompt "Gwenedeg") que mejoran la precisión en variantes dialectales concretas.
- Ejecución eficiente mediante faster-whisper y CTranslate2, con cuantización FP16 e INT8.
- No dispone de tool calling, agentes ni capacidades multimodales más allá del audio.

## Casos de uso

- Transcripción de archivos de radio en bretón: el modelo está evaluado específicamente sobre tests de radio bretón (Selaou) y logra WER en torno al 14%, lo que lo hace adecuado para digitalizar emisiones y crear archivos buscables.
- Subtitulado de contenido audiovisual en bretón y francés: con `without_timestamps=True` y beam=5 puede integrarse en pipelines de generación de subtítulos para plataformas de medios en lengua bretona.
- Preservación de patrimonio oral: los corpus de archivos rurales BSDB/CRBC y Lingua Libre encajan con la transcripción de grabaciones dialectales, incluido el gwenedeg con prompt específico.
- Atención al cliente bilingüe bretón/francés: transcripción de llamadas en centros de contacto que operan en ambas lenguas, desplegable con faster-whisper en servidor.
- Investigación lingüística y dialectología: permite transcribir entrevistas y corpus orales para análisis de variantes dialectales del bretón con métricas de CER bajas (en torno al 4-8% en tests dialectales).
- Accesibilidad en servicios públicos: conversión de audio a texto para administraciones que ofrecen servicios en bretón, con despliegue en INT8 (819 MB) para infraestructura modesta.
- Integración en aplicaciones de dictado o notas de voz para hablantes de bretón y francés, usando la variante INT8 por su menor huella de memoria.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`), configuración principal FP16, beam=5:

| Conjunto de evaluacion | Metrica | FP16 | INT8 |
|---|---|---|---|
| Selaou-Expert-Clean Breton Radio (365 segs) | WER | 14,09 | 14,42 |
| Selaou-Expert-Clean Breton Radio (365 segs) | CER | 7,58 | 7,76 |
| Selaou-Gold v1 Breton Radio (410 segs) | WER | 14,11 | 14,42 |
| Selaou-Gold v1 Breton Radio (410 segs) | CER | 7,54 | 7,72 |
| Selaou-Vannetais-Eval Blind Gwenedeg (559 segs, prompt Gwenedeg) | WER | 12,50 | 12,62 |
| Selaou-Vannetais-Eval Blind Gwenedeg (559 segs, prompt Gwenedeg) | CER | 4,42 | 4,50 |
| Selaou-Vannetais-Eval Blind Gwenedeg (559 segs, default) | WER | 13,28 | no disponible |
| Selaou-Vannetais-Eval Blind Gwenedeg (559 segs, default) | CER | 4,64 | no disponible |
| Public Gold Breton Dev (2.725 segs) | WER | 37,40 | 37,48 |
| Public Gold Breton Dev (2.725 segs) | CER | 20,09 | 20,23 |
| Public Gold Breton Dev (600 segs, paridad v4) | WER | 39,15 | no disponible |
| Mozilla Common Voice 22.0 Breton (2.865 segs) | WER | 5,55 | 5,37 (beam=5) / 4,75 (beam=1) |
| Mozilla Common Voice 22.0 Breton (2.865 segs) | CER | 1,34 | no disponible |
| French Radio 20 Blind Bilingual (20 segs) | WER | 11,28 | 11,47 |
| French Radio 20 Blind Bilingual (20 segs) | CER | 5,32 | 5,29 |

Comparaciones declaradas por el autor: en el slice de 600 segundos de Public Gold, v0.5 logra 39,15% WER frente a 46,03% de Komz Max v0.4 (-6,88 puntos) y frente a 52,21% WER / 29,79% CER de Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton (mejora de ~13-15 puntos WER y -9,7 puntos CER). La model card advierte de una salvedad sobre Common Voice 22 (caveat no detallado en la información disponible).

## Requisitos de hardware

- VRAM estimada: la variante FP16 ocupa 1,62 GB de pesos y la INT8 819 MB; con overhead de runtime, cabe holgadamente en GPUs con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para despliegue de alto throughput, A100 o H100 con mayor paralelismo.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs con al menos 4 GB de VRAM; también puede ejecutarse en CPU con INT8.
- Opciones de despliegue: faster-whisper (runtime nativo del formato CTranslate2), servidores compatibles con CTranslate2; no está en formato GGUF ni pensado para llama.cpp u Ollama.
- Latencia y throughput: no disponible en la información proporcionada; la cuantización INT8 reduce memoria y presumiblemente mejora el throughput, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER bretón (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Komz Max v0.5 | no disponible (base Whisper large-v3-turbo) | no disponible | 37,40% Public Gold; 14,09% Selaou radio | MIT | Hugging Face (Synapsr) |
| Komz Max v0.4 | no disponible (base Whisper large-v3-turbo) | no disponible | 46,03% (slice 600 segs Public Gold) | MIT (presumible, no confirmado) | Hugging Face (Synapsr) |
| Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton | no disponible (Whisper large-v3-turbo) | no disponible | 52,21% WER / 29,79% CER (slice 600 segs) | no disponible | Hugging Face (Bretagne) |
| Komz Max v1 (sucesor) | no disponible | no disponible | 33,84% Public Gold; 13,55% Selaou | MIT (presumible, no confirmado) | Hugging Face (Synapsr) |

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor con `verified: false`; no han sido validados de forma independiente.
- El WER en Public Gold (37,40%) es notablemente alto en comparación con los tests de radio y dialectales, lo que indica sensibilidad a la variabilidad de dominio y acento.
- La model card menciona una salvedad sobre Common Voice 22.0 no detallada en la información disponible; conviene revisarla antes de usar esos números como referencia.
- Solo cubre bretón y francés; no es un modelo ASR general multilingüe.
- Riesgo de alucinación y errores en audio con ruido, solapamiento de hablantes o acentos no representados en el corpus de entrenamiento.
- Aunque la licencia es MIT, el modelo deriva de Whisper large-v3-turbo de OpenAI; conviene verificar las condiciones de la licencia original para uso comercial.
- Existe un sucesor (komz-max-v1) que el autor presenta como insignia con mejores métricas y menor contaminación de datos; v0.5 puede quedar obsoleto para nuevos despliegues.
- No se publican cifras de latencia ni throughput, lo que dificulta planificar capacidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-max-v5
- Modelo base: https://huggingface.co/Synapsr/komz-max-v0.4
- Sucesor insignia: https://huggingface.co/Synapsr/komz-max-v1
- Sitio del proyecto Komz: https://komz.synapsr.io
- faster-whisper (repositorio): https://github.com/SYSTRAN/faster-whisper
- Alternativa comunitaria para bretón: https://huggingface.co/Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton
