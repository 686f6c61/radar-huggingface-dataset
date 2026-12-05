# pnnbao-ump/VieNeu-TTS-v2-Turbo-GGUF

## Resumen

VieNeu-TTS v2 Turbo GGUF es la edición cuantizada y optimizada para CPU del sistema de síntesis de voz vietnamita VieNeu-TTS, desarrollado por pnnbao-ump. Se trata de un sistema TTS de dos etapas: un backbone transformer de 111,6 millones de parámetros que predice tokens de códec de audio de forma autorregresiva, seguido de un códec neuronal VQ-VAE en formato ONNX que reconstruye la forma de onda a 24 kHz. El modelo está empaquetado en GGUF para su uso con llama-cpp-python, lo que permite inferencia en tiempo real o superior sobre hardware de consumo sin GPU.

Su relevancia actual reside en dos factores: por un lado, ofrece síntesis bilingüe vietnamita-inglés con conmutación de código natural mediante el conversor grafema-fonema sea-g2p, sin necesidad de etiquetar manualmente los límites de idioma; por otro, su diseño orientado a CPU lo hace desplegable en portátiles, dispositivos edge y máquinas tipo Raspberry Pi. El modelo fue entrenado con más de 20.000 horas de audio combinado en vietnamita e inglés.

Nota importante: el autor ha marcado esta versión como obsoleta y recomienda migrar a VieNeu-TTS v3 Turbo (audio a 48 kHz, clonación de voz instantánea y ejecución en tiempo real sobre CPU). Esta ficha documenta la versión v2 según la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS de dos etapas: backbone transformer autorregresivo (GGUF) + códec neuronal VQ-VAE (ONNX) |
| Parámetros totales | 111.597.824 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF con múltiples niveles de cuantización (niveles concretos no especificados) |
| Idiomas soportados | vietnamita (vi), inglés (en); conmutación de código vi-en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (backbone) + ONNX (códec) |
| Frecuencia de muestreo de salida | 24 kHz |
| Tamaño del repositorio | 0,2 GB |
| Backend de inferencia | llama-cpp-python (CPU; aceleración Metal opcional en macOS) |

## Arquitectura y entrenamiento

El sistema consta de dos componentes secuenciales. El primero es un backbone transformer condicionado por tokens de texto y embeddings de hablante, que predice de forma autorregresiva tokens discretos de códec de audio. El segundo es un códec neuronal basado en VQ-VAE (VieNeu-Codec) que decodifica esa secuencia de tokens en una forma de onda de 24 kHz. La capa de conversión texto-fonema recae en sea-g2p, que convierte grafemas de idioma mixto en fonemas antes de que el backbone procese la entrada, habilitando la conmutación de código vi-en sin preetiquetado de idioma.

El entrenamiento se realizó sobre más de 20.000 horas de audio combinado en vietnamita e inglés, con datos provenientes de pnnbao-ump/vietnamese-audio-corpus, pnnbao-ump/VieNeu-TTS-1000h, amphion/Emilia-Dataset y facebook/multilingual_librispeech. La información disponible no detalla la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. El modelo incorpora marcado de agua de audio (watermarking) imperceptible en la salida para trazabilidad de contenido generado por IA, y soporta clonación de voz zero-shot con 3-5 segundos de audio de referencia (sin texto de referencia en la versión Turbo v2).

## Capacidades

- Síntesis de voz bilingüe vietnamita-inglés con conmutación de código natural dentro de una misma frase.
- Clonación de voz zero-shot a partir de 3-5 segundos de audio de referencia (formatos .wav, .mp3, .flac), sin necesidad de texto de referencia.
- Voces predefinidas (preset voices) seleccionables mediante SDK, con descripción e identificador.
- Salida de audio a 24 kHz apta para aplicaciones de producción.
- Inferencia completamente offline sobre CPU (x86_64 y ARM64), sin dependencia de GPU.
- Marcado de agua de audio imperceptible para trazabilidad de contenido.
- Integración mediante SDK de Python (`vieneu`) y interfaz web Gradio (`vieneu-web`).
- Aceleración opcional por Metal en macOS.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni procesamiento de visión o audio de entrada más allá de la referencia de voz.

## Casos de uso

- Audiolibros y narración automatizada en vietnamita: el modelo sintetiza texto largo con voces predefinidas o clonadas, y su ejecución en CPU permite procesar por lotes en servidores sin GPU dedicada.
- Atención al cliente con respuestas de voz: integrable en sistemas IVR o asistentes telefónicos que necesiten respuestas en vietnamita e inglés mezclados, gracias a la conmutación de código sin etiquetado previo.
- Accesibilidad y lectura de pantalla en dispositivos de gama baja: al funcionar en máquinas tipo Raspberry Pi, puede desplegarse en quioscos, terminales de punto de venta o dispositivos de asistencia sin hardware especializado.
- Localización de contenido multimedia: generación de pistas de voz en vietnamita para vídeos, tutoriales y material formativo, con clonación de voz para mantener la identidad del narrador original.
- Anuncios y avisos en transporte público: síntesis en tiempo real sobre hardware empotrado para mensajes bilingües en estaciones y aeropuertos.
- Prototipado rápido de aplicaciones de voz: el SDK `pip install vieneu` y la interfaz web permiten validar ideas de producto TTS en local antes de invertir en infraestructura.
- Investigación en TTS de bajo consumo: base reproducible (licencia Apache 2.0) para experimentos de cuantización GGUF y decodificación de códecs neuronales en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para inferencia en CPU. El backbone GGUF ocupa una fracción del repositorio de 0,2 GB, por lo que la RAM necesaria es modesta (no se especifica cifra exacta).
- GPU recomendadas: no requeridas. La model card indica explícitamente dependencia cero de GPU.
- Compatibilidad con GPU de consumo: irrelevante para el diseño; el modelo prioriza CPU. En macOS se ofrece aceleración Metal opcional mediante llama-cpp-python.
- Plataformas soportadas: x86_64 y ARM64, incluyendo portátiles, dispositivos edge y máquinas tipo Raspberry Pi.
- Opciones de despliegue: llama-cpp-python como backend de inferencia, SDK `vieneu` (con índice extra para binarios precompilados de CPU y Metal), interfaz web Gradio (`vieneu-web`) e integración con ONNX Runtime para el códec.
- Latencia y throughput: la model card afirma inferencia en tiempo real o superior sobre una CPU estándar, pero no se proporcionan cifras concretas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| VieNeu-TTS v2 Turbo GGUF | 111,6 M | no disponible | vi, en | Apache 2.0 | TTS en CPU, bilingüe vi-en |
| VieNeu-TTS v3 Turbo | no disponible | no disponible | vi, en | no disponible | Sucesor recomendado por el autor; 48 kHz, clonación instantánea, tiempo real en CPU |
| Alternativas TTS multilingües de gran escala | no disponible | no disponible | varios | variable | No se dispone de datos comparativos en la información proporcionada |

La información disponible no incluye benchmarks ni especificaciones de modelos competidores que permitan una comparación cuantitativa rigurosa. La comparación más relevante es interna a la familia: el propio autor desaconseja v2 en favor de v3 Turbo.

## Limitaciones y advertencias

- Modelo obsoleto: el autor lo marca como deprecated y sin mantenimiento; recomienda migrar a VieNeu-TTS v3 Turbo.
- Cobertura lingüística limitada a vietnamita e inglés; no se documenta soporte de otros idiomas.
- Riesgo de alucinación y artefactos de pronunciación en texto ambiguo, nombres propios o mezclas de idioma no contempladas por sea-g2p; no se han publicado métricas de calidad (MOS, WER) en la información disponible.
- Sesgos potenciales derivados del corpus de entrenamiento (hablantes, acentos y condiciones de grabación de los datasets citados); no se documentan análisis de sesgo.
- Clonación de voz: aunque la licencia Apache 2.0 permite uso comercial, la clonación de voces de terceros exige consentimiento explícito y puede estar sujeta a normativa de protección de datos y derechos de imagen; el marcado de agua ayuda a la trazabilidad pero no sustituye la verificación de consentimiento.
- No se especifican la longitud de contexto ni los límites de texto por inferencia; conviene trocear entradas largas.
- La cuantización GGUF puede degradar la calidad acústica respecto a los pesos originales; no se publican comparativas de calidad por nivel de cuantización.
- Dependencia de llama-cpp-python: la compilación puede requerir binarios precompilados según plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v2-Turbo-GGUF
- Sucesor recomendado (v3 Turbo): https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- Repositorio GitHub: https://github.com/pnnbao97/VieNeu-TTS
- Conversor grafema-fonema sea-g2p: https://github.com/pnnbao97/sea-g2p
- Códec neuronal VieNeu-Codec: https://huggingface.co/pnnbao-ump
- Comunidad Discord: https://discord.gg/yJt8kzjzWZ
- Binarios precompilados de llama-cpp-python para CPU: https://pnnbao97.github.io/llama-cpp-python-v0.3.16/cpu/
- Binarios de llama-cpp-python con Metal: https://abetlen.github.io/llama-cpp-python/whl/metal/
- Dataset pnnbao-ump/vietnamese-audio-corpus: https://huggingface.co/datasets/pnnbao-ump/vietnamese-audio-corpus
- Dataset pnnbao-ump/VieNeu-TTS-1000h: https://huggingface.co/datasets/pnnbao-ump/VieNeu-TTS-1000h
- Dataset amphion/Emilia-Dataset: https://huggingface.co/datasets/amphion/Emilia-Dataset
- Dataset facebook/multilingual_librispeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
