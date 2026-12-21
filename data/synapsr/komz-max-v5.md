# Synapsr/komz-max-v5

## Resumen

Komz Max v0.5 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón (incluyendo sus cuatro dialectos, con atención particular al gwenedeg o vannetais) y en francés, desarrollado por Synapsr. Se distribuye como un fine-tune de `whisper-large-v3-turbo` de OpenAI, convertido al formato CTranslate2 para su uso con la librería `faster-whisper`. El modelo parte del checkpoint previo `Synapsr/komz-max-v0.4` y está pensado como reemplazo directo en pipelines existentes de `faster-whisper`.

El problema que aborda es la baja cobertura y precisión de los sistemas ASR generalistas en lenguas de bajos recursos como el bretón, especialmente en variantes dialectales poco representadas en los corpus de entrenamiento habituales. Komz Max v0.5 ofrece transcripción bilingüe bretón-francés con soporte explícito de prompts de dialecto (por ejemplo, `Gwenedeg`), lo que permite mejorar la precisión en vannetais sin reentrenar el modelo.

Con un tamaño de repositorio de 2,4 GB y variantes cuantizadas en FP16 (1,62 GB) e INT8 (819 MB), el modelo es desplegable en hardware modesto. La licencia MIT facilita su integración en productos comerciales. No obstante, el propio autor marca esta versión como archivada y recomienda migrar a `Synapsr/komz-max-v1.1` para nuevos proyectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) fine-tuneado desde `whisper-large-v3-turbo`, convertido a CTranslate2 |
| Parametros totales | no disponible (hereda la arquitectura de `whisper-large-v3-turbo`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, 30 s por segmento) |
| Tipos de cuantizacion | FP16 (1,62 GB) e INT8 (819 MB) |
| Idiomas soportados | bretón (`br`, incluidos los cuatro dialectos y gwenedeg/vannetais) y francés (`fr`) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (compatible con `faster-whisper`) |
| Modelo base | `Synapsr/komz-max-v0.4` (fine-tune de `whisper-large-v3-turbo`) |
| Libreria | `faster-whisper` |
| Tamano del repositorio | 2,4 GB |
| Pipeline | `automatic-speech-recognition` |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Whisper de OpenAI, en concreto en la variante `whisper-large-v3-turbo`, un encoder-decoder transformer diseñado para transcripción y traducción de voz. Sobre ese checkpoint se ha realizado un fine-tune específico para bretón y francés, partiendo de la versión previa `Synapsr/komz-max-v0.4`. Los pesos resultantes se han convertido a CTranslate2 para aprovechar las optimizaciones de inferencia de `faster-whisper` (cuantización INT8, decodificación con beam search y soporte de prompts de texto).

La model card menciona el uso de prompts de dialecto (por ejemplo, `prompt=Gwenedeg`) como mecanismo para condicionar la decodificación hacia el vannetais, lo que mejora el WER en ese dialecto (12,50 % con prompt frente a 13,28 % por defecto en el conjunto Selaou-Vannetais-Eval). El autor también referencia una versión posterior (`komz-max-v1`) entrenada desde el Whisper vanilla con "0 % CV22 contamination" y una técnica denominada "Calm-Whisper" orientada a reducir alucinaciones, lo que sugiere que en v0.5 las alucinaciones en audio difícil eran un problema conocido. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Transcripción automática de voz (ASR) en bretón y francés, con soporte de los cuatro dialectos del bretón y énfasis en gwenedeg/vannetais.
- Reconocimiento bilingüe bretón-francés, útil en contextos de radio y medios donde ambos idiomas se alternan.
- Condicionamiento mediante prompts de texto (por ejemplo, `Gwenedeg`) para sesgar la decodificación hacia un dialecto concreto.
- Decodificación con beam search (beam=5 en las configuraciones de referencia) y supresión de timestamps (`without_timestamps=True`).
- Ejecución en FP16 e INT8 mediante `faster-whisper` / CTranslate2, con impacto mínimo en precisión al cuantizar (diferencias de décimas de punto en WER).
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de archivos de radio en bretón: el modelo está evaluado específicamente sobre conjuntos de radio bretona (Selaou-Expert-Clean, Selaou-Gold, Selaou-Vannetais-Eval) y obtiene WER en torno al 12-14 %, lo que lo hace adecuado para digitalizar y archivar emisiones históricas y actuales de radios bretonas.
- Subtitulado de contenido audiovisual bilingüe bretón-francés: gracias a su soporte de ambos idiomas y a la supresión de timestamps, puede integrarse en pipelines de generación de subtítulos para televisiones y plataformas regionales.
- Archivado y búsqueda de patrimonio oral: la combinación de INT8 (819 MB) y licencia MIT permite desplegar el modelo en servidores modestos para transcribir corpus orales (entrevistas, cuentos, testimonios) y hacerlos indexables.
- Aplicaciones de accesibilidad para hablantes de bretón: transcripción en tiempo casi real de conversaciones o clases en bretón, con la posibilidad de usar prompts de dialecto para adaptarse a hablantes de vannetais.
- Investigación lingüística y dialectología: el modelo permite transcribir corpus dialectales y comparar variantes (gwenedeg frente a otras) usando el mismo checkpoint con distintos prompts, facilitando estudios de variación.
- Integración en asistentes de voz locales para comunidades bretonas: al ser un modelo pequeño y cuantizable, puede ejecutarse en hardware de consumo para prototipos de asistentes o kioscos de información en bretón y francés.
- Evaluación comparativa de ASR en lenguas de bajos recursos: sirve como referencia pública (licencia MIT, benchmarks declarados) para investigaciones sobre ASR en bretón.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor en el `model-index` de la model card (no verificados de forma independiente). Todos usan beam=5 y `without_timestamps=True` salvo indicación.

| Conjunto de evaluacion | Configuracion | WER (%) | CER (%) |
|---|---|---|---|
| Selaou-Expert-Clean Breton Radio Test (365 segs) | FP16 | 14,09 | 7,58 |
| Selaou-Expert-Clean Breton Radio Test (365 segs) | INT8 | 14,42 | 7,76 |
| Selaou-Gold v1 Breton Radio Test (410 segs) | FP16 | 14,11 | 7,54 |
| Selaou-Gold v1 Breton Radio Test (410 segs) | INT8 | 14,42 | 7,72 |
| Selaou-Vannetais-Eval Blind Gwenedeg (559 segs) | FP16, prompt=Gwenedeg | 12,50 | 4,42 |
| Selaou-Vannetais-Eval Blind Gwenedeg (559 segs) | FP16, default | 13,28 | 4,64 |
| Selaou-Vannetais-Eval Blind Gwenedeg (559 segs) | INT8, prompt=Gwenedeg | 12,62 | 4,50 |
| Public Gold Breton Dev (2.725 segs) | FP16 | 37,40 | 20,09 |
| Public Gold Breton Dev (2.725 segs) | INT8 | 37,48 | 20,23 |
| Public Gold Breton Dev (600 segs, paridad v4) | FP16 | 39,15 | no disponible |
| Mozilla Common Voice 22.0 Breton Test (2.865 segs) | FP16 | 5,55 | 1,34 |
| Mozilla Common Voice 22.0 Breton Test (2.865 segs) | INT8, beam=5 | 5,37 | no disponible |
| Mozilla Common Voice 22.0 Breton Test (2.865 segs) | INT8, beam=1 | 4,75 | no disponible |
| French Radio 20 Blind Bilingual Test (20 segs) | FP16 | 11,28 | 5,32 |
| French Radio 20 Blind Bilingual Test (20 segs) | INT8 | 11,47 | 5,29 |

Nota: el autor advierte de un caveat específico sobre Common Voice 22.0 (posible contaminación del conjunto de test), por lo que los resultados de 5,55 % WER deben interpretarse con cautela. La model card también indica que la versión posterior `komz-max-v1.1` mejora estos números (Selaou 12,55 %, Public Gold 33,29 %, Vannetais 10,30 % y 9 veces menos alucinaciones RAW).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6-2 GB en FP16 y en torno a 0,8-1 GB en INT8, más el overhead de `faster-whisper` y del buffer de audio.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, así como en A100, H100 o L4 para despliegues de mayor volumen.
- Cabe en GPU de consumo: sí, en práctica totalidad de GPUs modernas con 4 GB o más; también puede ejecutarse en CPU con cuantización INT8, a mayor latencia.
- Opciones de despliegue: `faster-whisper` (librería nativa), CTranslate2, servidores compatibles con la API de Whisper (por ejemplo, `faster-whisper-server`), y despliegues en contenedores. No está pensado para vLLM, llama.cpp ni Ollama, que no soportan modelos ASR Whisper en CTranslate2.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del hardware y de la duración del audio. El uso de INT8 reduce el consumo de memoria y puede aumentar el throughput con una pérdida mínima de precisión (décimas de punto en WER).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Komz Max v0.5 | no disponible (base `whisper-large-v3-turbo`) | segmentos de 30 s | bretón (4 dialectos) y francés | MIT | Hugging Face (`Synapsr/komz-max-v5`) |
| Komz Max v1.1 | no disponible (base `whisper-large-v3-turbo`) | segmentos de 30 s | bretón y francés | MIT | Hugging Face (`Synapsr/komz-max-v1.1`) |
| Whisper large-v3-turbo (OpenAI) | 809 M (turbo) | segmentos de 30 s | multilingüe (incluye bretón con cobertura limitada) | MIT | Hugging Face / OpenAI |
| Whisper large-v3 (OpenAI) | 1.550 M | segmentos de 30 s | multilingüe | MIT | Hugging Face / OpenAI |

Komz Max v0.5 se diferencia de los Whisper genéricos por su especialización en bretón y en el dialecto gwenedeg, con WER en torno al 12-14 % en conjuntos de radio bretona. Frente a su versión posterior `komz-max-v1.1`, v0.5 es inferior en precisión y en tasa de alucinaciones, pero se mantiene publicada para reproducibilidad. Frente a `whisper-large-v3-turbo` sin fine-tune, no se dispone en la información proporcionada de una comparativa directa de WER en bretón.

## Limitaciones y advertencias

- Versión archivada: el autor recomienda explícitamente usar `Synapsr/komz-max-v1.1` para nuevos proyectos; v0.5 se conserva solo por reproducibilidad.
- Alucinaciones: la model card de la versión posterior menciona una reducción de 9 veces en alucinaciones RAW respecto a versiones anteriores, lo que implica que v0.5 presenta una tasa de alucinaciones relevante en audio difícil o con ruido.
- Caveat de Common Voice 22.0: el propio autor advierte de posible contaminación en el conjunto de test, por lo que el WER de 5,55 % no debe tomarse como una medida limpia de generalización.
- Rendimiento desigual entre conjuntos: el WER en Public Gold Breton Dev (37,40 %) es muy superior al de los conjuntos de radio (12-14 %), lo que indica sensibilidad a la distribución del audio (dominios, calidad de grabación, hablantes).
- Cobertura lingüística limitada: solo bretón y francés; no está destinado a otros idiomas ni a traducción de voz a texto en inglés.
- Dependencia de prompts de dialecto: la mejora en gwenedeg requiere pasar el prompt adecuado; sin él, el WER empeora (13,28 % frente a 12,50 %).
- Riesgo de sesgo de dominio: el entrenamiento se centra en radio y corpus específicos (BSDB/CRBC, Lingua Libre), por lo que el rendimiento en otros dominios (conversación espontánea, telefonía, audio de baja calidad) no está garantizado.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo base Whisper también es MIT, por lo que no hay obligaciones adicionales de atribución más allá de las habituales de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-max-v5
- Versión recomendada: https://huggingface.co/Synapsr/komz-max-v1.1
- Versión v1: https://huggingface.co/Synapsr/komz-max-v1
- Modelo base: https://huggingface.co/Synapsr/komz-max-v0.4
- Colección Komz: https://huggingface.co/collections/Synapsr/komz-breton-speech-to-text-6b12d00fc342c49b1d325f03
- Sitio del proyecto: https://komz.synapsr.io
- Repositorio faster-whisper: https://github.com/SYSTRAN/faster-whisper
