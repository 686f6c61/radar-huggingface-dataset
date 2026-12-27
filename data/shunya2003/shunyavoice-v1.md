# Shunya2003/ShunyaVoice-v1

## Resumen

ShunyaVoice-v1 es un sistema de síntesis de voz (text-to-speech) de código abierto desarrollado por Shunya2003, orientado a la generación de habla expresiva y multilingüe en hindi, marathi e inglés. Es un modelo pequeño, de unos 86 MB, diseñado para ejecutarse en CPU sin necesidad de GPU, lo que lo hace accesible en entornos con recursos limitados y en portátiles convencionales.

El sistema combina tres componentes: un modelo de flujo (flow matching) que convierte texto en espectrograma mel (AcousticFlowV1, 29,6M de parámetros), un vocoder basado en Vocos que genera audio a 24 kHz (Vocos37V5, 11,3M de parámetros) y un modelo de prosodia que modela melodía y ritmo (ProsodyFlowV1, 2,2M de parámetros). Su rasgo diferencial es el control emocional in-line mediante etiquetas de emoción y estilo (por ejemplo, cambio de tristeza a euforia en una misma frase).

Su relevancia radica en ofrecer una alternativa ligera, permisiva (Apache 2.0) y con soporte para lenguas índicas poco cubiertas por los sistemas TTS comerciales, entrenada desde cero en Google Colab. No obstante, la calidad es desigual y el propio autor advierte de artefactos robóticos y errores en nombres propios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sistema TTS en tres etapas: flow matching (texto a mel) + Vocos (mel a audio) + modelo de prosodia |
| Parámetros totales | Aproximadamente 43,1M (29,6M + 11,3M + 2,2M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos nativos en PyTorch float) |
| Idiomas soportados | Hindi (hi), marathi (mr), inglés (en) |
| Licencia | Apache 2.0 (con nota sobre el uso comercial de MMS_FA) |
| Formato de pesos | PyTorch (`voice.pt`, `vocoder.pt`, `melody.pt`) |

## Arquitectura y entrenamiento

ShunyaVoice-v1 sigue un pipeline de tres modelos independientes. AcousticFlowV1 (29,6M parámetros) transforma la secuencia de texto en un espectrograma mel mediante flow matching. Vocos37V5 (11,3M parámetros) es un vocoder que reconstruye la señal de audio a 24 kHz a partir del espectrograma. ProsodyFlowV1 (2,2M parámetros) decide la melodía y el ritmo de la locución. El control emocional se implementa mediante etiquetas textuales insertadas en la propia frase que prevalecen hasta la siguiente etiqueta, permitiendo cambios de emoción en mitad de una línea.

El entrenamiento se realizó desde cero, principalmente en Google Colab. Los datos en inglés proceden de HiFi-TTS, LibriTTS-R, VCTK (CC BY 4.0) y CREMA-D (ODbL 1.0). Los datos en hindi y marathi provienen del dataset Rasa de AI4Bharat (CC BY 4.0). El alineamiento temporal de los clips en hindi y marathi se obtuvo con el alineador MMS_FA de Meta (CC BY-NC 4.0). No se menciona en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz expresiva en hindi, marathi e inglés.
- Control emocional in-line mediante etiquetas: `[neutral]`, `[happy]`, `[excited]`, `[sad]`, `[tearful]`, `[angry]`, `[fearful]`, `[disgusted]`, `[surprised]`, `[worried]`, `[tender]`, `[thoughtful]`, `[curious]`, `[confident]`, `[embarrassed]`, `[nervous]`.
- Modificadores de intensidad: `[very happy]`, `[slightly sad]`, entre otros.
- Modificadores de estilo de locución: `[whisper]`, `[slow]`, `[fast]`, `[soft]`, `[loud]`, `[stammering]` y `[normal]` para volver al estilo base.
- Control de pausas y respiraciones: `[breath]`, `[pause]`.
- Cambio de voz dentro del texto: `[male]`, `[female]`.
- Dos voces predefinidas por idioma (femenina y masculina).
- Inferencia en modo rápido opcional (`--fast`), que acelera la generación a costa de calidad.
- Funcionamiento íntegro en CPU sin GPU.

## Casos de uso

- Generación de audiolibros expresivos en hindi y marathi: el modelo permite alternar emociones a lo largo de un párrafo (por ejemplo, pasar de tristeza a alegría en una frase), lo que resulta útil en narración de ficción y contenidos para público de lenguas índicas.
- Atención al cliente en India: se pueden construir respuestas de voz en hindi, marathi e inglés con tono controlado (neutro, empático, seguro), ejecutadas en servidores CPU sin necesidad de aceleradores dedicados.
- Accesibilidad y lectores de pantalla: con 86 MB y ejecución en CPU, el modelo puede integrarse en aplicaciones de escritorio para leer contenido en inglés, hindi y marathi con variaciones emocionales y cambios de ritmo.
- E-learning e idiomas: los modificadores de velocidad (`[slow]`, `[fast]`) y respiración (`[breath]`, `[pause]`) permiten producir material didáctico con pronunciación pausada en hindi o marathi para estudiantes.
- Prototipado de asistentes conversacionales: el control de género vocal (`[male]`, `[female]`) dentro del texto permite añadir voces distintas en una misma conversación sin recargar el modelo.
- Generación de avisos y locuciones dinámicas: en aplicaciones de noticias o alertas, el modelo puede narrar mensajes cortos en inglés con tono neutro o urgente según el contexto, usando la opción `--fast` cuando la latencia importe más que la calidad.
- Doblaje de contenido breve: un desarrollador puede generar voces de narración para vídeos o demos internas en los tres idiomas soportados sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para ejecutarse en CPU. El peso total de los archivos ronda los 86 MB.
- GPU recomendadas: no disponibles; el autor indica explícitamente que funciona en CPU y en el entorno gratuito de Google Colab.
- Cabe en cualquier equipo con memoria RAM suficiente para cargar los tres modelos PyTorch (del orden de cientos de MB incluyendo el entorno).
- Opciones de despliegue: script propio `shunya.py` del repositorio GitHub y cuaderno de Colab; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; existe un modo `--fast` que reduce el tiempo de generación a costa de calidad.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada. Como referencia cualitativa, los sistemas TTS multilingües de tamaño comparable presentes en el ecosistema abierto (por ejemplo, modelos de la familia VITS o Piper) suelen ofrecer únicamente control de voz por identificador, mientras que ShunyaVoice-v1 incorpora etiquetas emocionales in-line. No obstante, no constan medidas objetivas que permitan establecer una comparación cuantitativa.

| Aspecto | ShunyaVoice-v1 | VITS (referencia) | Piper (referencia) |
|---|---|---|---|
| Tamaño | ~86 MB | no disponible | no disponible |
| Idiomas | en, hi, mr | variable | variable |
| Control emocional in-line | Sí (etiquetas) | No habitual | No habitual |
| Licencia | Apache 2.0 | variable | MIT |
| Ejecución en CPU | Sí | Sí | Sí |

## Limitaciones y advertencias

- La calidad es irregular: el propio autor indica que algunas frases suenan robóticas.
- Los nombres propios y neologismos (por ejemplo, "ChatGPT") pueden pronunciarse mal.
- No es capaz de reír, llorar ni cantar.
- Algunas emociones (`[worried]`, `[embarrassed]`, entre otras) se obtienen como mezcla de emociones básicas, con menor fidelidad.
- La alineación temporal para hindi y marathi se realizó con MMS_FA, distribuido bajo CC BY-NC 4.0 (no comercial); aunque ese modelo no se incluye en los pesos, su uso indirecto en el entrenamiento debe revisarse antes de emplear ShunyaVoice-v1 en productos comerciales.
- La licencia Apache 2.0 del modelo no elimina la advertencia anterior: es necesario evaluar el impacto del uso de MMS_FA en producción comercial.
- No hay datos sobre métricas objetivas de calidad (MOS, UTMOS, WER) en la información disponible.
- El modelo tiene muy poca difusión actualmente (0 descargas, 0 likes en Hugging Face), lo que implica escasa validación por parte de la comunidad.
- No se especifica el número de pasos de inferencia ni la latencia en CPU, por lo que la planificación de producción requerirá medición propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shunya2003/ShunyaVoice-v1
- Repositorio GitHub: https://github.com/Shunya2003/Shunya-audio
- Cuaderno de demostración en Colab: https://colab.research.google.com/github/Shunya2003/Shunya-audio/blob/main/demo_colab.ipynb
- HiFi-TTS: https://www.openslr.org/109/
- LibriTTS-R: https://www.openslr.org/141/
- VCTK: https://datashare.ed.ac.uk/handle/10283/3443
- CREMA-D: https://github.com/CheyneyComputerScience/CREMA-D
- Dataset Rasa (AI4Bharat): https://huggingface.co/datasets/ai4bharat/Rasa
- MMS_FA (torchaudio): https://docs.pytorch.org/audio/2.8.0/generated/torchaudio.pipelines.MMS_FA.html
