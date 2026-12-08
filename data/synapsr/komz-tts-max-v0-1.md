# Synapsr/komz-tts-max-v0.1

## Resumen

Komz-TTS Max v0.1 es un modelo de síntesis de voz (text-to-speech) especializado en bretón, desarrollado por Synapsr como parte de la suite Komz de tecnologías del habla para esta lengua celta. Se construye mediante fine-tuning completo sobre el backbone Qwen3-TTS-12Hz-1.7B-Base de Alibaba, un transformer de 1.928 millones de parámetros que opera con un códec de 24 kHz y 12 Hz de framerate de tokens de audio. El modelo resuelve un problema concreto: la práctica ausencia de sistemas TTS de calidad para bretón, una lengua con escasa representación en los corpus de entrenamiento multilingües.

La propuesta diferencial es doble. Por un lado, ofrece clonación de voz zero-shot con prompts de 3 a 8 segundos, tanto en modo x-vector como en modo ICL (in-context learning), preservando el codificador de hablante del modelo base. Por otro, incorpora control nativo de los cinco dialectos tradicionales bretones (KLTG: Kerneveg, Leoneg, Tregerieg, Gwenedeg y estándar Peurunvan) mediante tokens de idioma dedicados en la configuración. A esto se suma un front-end de normalización textual que convierte fechas, horas, temperaturas y cantidades monetarias al bretón hablado, incluyendo el sistema vigesimal de base 20 propio de la lengua.

El modelo se distribuye con licencia Apache 2.0, lo que facilita su uso comercial, y está pensado para aplicaciones de accesibilidad, preservación lingüística, medios de comunicación en bretón y doblaje. Su relevancia actual radica en que demuestra que un fine-tuning cuidadoso sobre un backbone moderno puede llevar una lengua de bajos recursos a un rendimiento cercano al de lenguas mayoritarias en tareas de TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer TTS basado en Qwen3-TTS-12Hz-1.7B-Base (códec de audio 24 kHz, 12 Hz de framerate de tokens) |
| Parametros totales | 1.928.677.440 (1,93 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo no documenta GGUF ni otras variantes) |
| Idiomas soportados | bretón (br) y francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería qwen-tts) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-TTS-12Hz-1.7B-Base, un sistema TTS de Alibaba que combina un transformer autorregresivo con un códec de audio neuronal que genera waveforms a 24 kHz con tokens a 12 Hz. Synapsr conserva la arquitectura y el codificador de hablante del backbone (`tts_model_type = "base"`), lo que permite mantener las capacidades de clonación zero-shot tanto por x-vector como por ICL.

El entrenamiento se realizó en dos etapas. La primera, un SFT completo (full supervised fine-tuning) sobre 66 horas de audio en bretón y francés, alcanzando el paso 4000. La segunda, denominada "Diamond Studio Polish", refinó el modelo con un pool de 42 hablantes de estudio franceses de dominio público a 24 kHz, lo que habilita la clonación cross-lingual FR→BR: un prompt de voz en francés puede hablar bretón idiomático conservando su timbre exacto. Además, se añadieron tokens de idioma dedicados en `config.json` para cada dialecto bretón (IDs 2080 a 2084) más francés (2061) y modo Auto. El front-end `breton_tts_norm.py` implementa la normalización textual con sistema vigesimal (por ejemplo, 2026 se verbaliza como "daou vil c'hwec'h warn-ugent").

## Capacidades

- Síntesis de voz de alta fidelidad a 24 kHz con calidad de estudio (DNSMOS OVRL 3,35 / BAK 4,14).
- Clonación de voz zero-shot con prompts de 3 a 8 segundos, en modos x-vector e ICL sobre hablantes no vistos (SECS 0,826).
- Clonación cross-lingual francés → bretón: un prompt en francés genera habla en bretón con el timbre original.
- Control nativo de dialectos bretones: estándar Peurunvan, Kerneveg (Cornouailles), Leoneg (León), Tregerieg (Trégor) y Gwenedeg (Vannes).
- Normalización textual específica del bretón: fechas, años, horas, temperaturas, velocidades, porcentajes y cantidades en euros, con sistema vigesimal de base 20.
- Manejo de mutaciones iniciales y trampas fonéticas del bretón (`c'h`, nasales).
- Soporte de prosodia expresiva y diálogo (modo cuento/narración).
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM conversacional).

## Casos de uso

- Accesibilidad para personas con discapacidad visual en Bretaña: lectura de textos, noticias y documentos en bretón con voces naturales y dialectalmente apropiadas, usando el modo Auto o el token dialectal correspondiente.
- Preservación lingüística y archivo sonoro: generación de audiolibros y material didáctico en bretón estándar y en las cinco variantes dialectales, con normalización automática de números y fechas.
- Medios de comunicación y radio comunitaria: producción de boletines meteorológicos, resúmenes de noticias y anuncios con prosodia adecuada y pronunciación correcta de cifras (el sistema base-20 es crítico en este contexto).
- Doblaje y localización de contenido audiovisual: clonación cross-lingual FR→BR permite reutilizar voces de actores franceses para versiones bretonas manteniendo el timbre.
- Interfaces de voz para aplicaciones y asistentes: integración en sistemas de atención telefónica o altavoces inteligentes que necesiten responder en bretón con una voz concreta de marca.
- Educación y aprendizaje de idiomas: generación de ejercicios auditivos con distintos dialectos y comparación de pronunciaciones, útil en escuelas Diwan y programas de revitalización.
- Audiodescripción y señalización: generación de avisos en estaciones, museos o transporte público en bretón, con control de dialecto según la región (por ejemplo, Gwenedeg en Morbihan).

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto Komz Voice Breton Gold Suite v1 (60 frases, voz de estudio no vista en entrenamiento). La evaluación es en bucle cerrado con ASR `Synapsr/komz-pro-v3` para WER/CER, WeSpeaker ResNet34-LM para SECS y DNSMOS P.835. Ningún resultado está verificado de forma independiente (`verified: false`).

| Configuracion | Composite | WER | CER | SECS | DNSMOS OVRL / BAK |
|---|---|---|---|---|---|
| Baseline preentrenado (Auto) | 69,2 | 30,34 % | 12,23 % | 0,822 | 3,32 / 4,14 |
| Stage 1 Full SFT (66 h, step 4000) | 83,1 | 12,06 % | 4,44 % | 0,821 | 3,27 / 4,03 |
| Stage 2 Diamond Polish (x-vector, t=0,7) | 84,6 | 10,29 % | 3,85 % | 0,817 | 3,27 / 4,06 |
| Stage 2 Diamond Polish + ICL (t=0,45, recomendado) | 86,3 | 11,39 % | 3,99 % | 0,826 | 3,35 / 4,14 |

Desglose por categoría lingüística (WER del baseline frente a Stage 2):

| Categoria (10 frases) | Baseline WER | Stage 2 x-vec | Stage 2 ICL | CER (ICL) | DNSMOS OVRL |
|---|---|---|---|---|---|
| Noticias estándar | 24,8 % | 5,9 % | 7,0 % | 1,5 % | 3,37 |
| Dialectos KLTG | 27,3 % | 6,3 % | 7,0 % | 4,4 % | 3,39 |
| Prosodia y diálogo | 31,1 % | 14,0 % | 10,0 % | 2,4 % | 3,38 |
| Mutaciones iniciales | 26,8 % | 10,1 % | 13,1 % | 3,3 % | 3,33 |
| Trampas fonéticas (`c'h`, nasales) | 41,4 % | 10,5 % | 13,2 % | 3,7 % | 3,26 |
| Números base-20 y unidades | 30,6 % | 14,9 % | 17,9 % | 8,6 % | 3,39 |

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, los 1,93 mil millones de parámetros ocupan aproximadamente 3,9 GB solo en pesos; con overhead del runtime y buffers de audio, se recomienda un mínimo de 6-8 GB de VRAM.
- GPU recomendadas: NVIDIA RTX 4090, RTX 3090, A100 o H100 para producción de alta concurrencia; cualquier GPU consumer con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti) debería poder ejecutar una instancia en FP16.
- Cabe en GPU consumer: sí, en modelos con 8 GB o más en FP16; en cuantización de 8 bits o 4 bits (si se generan variantes) cabría en GPUs de 4-6 GB, aunque el repo no distribuye pesos cuantizados.
- Opciones de despliegue: la librería `qwen-tts` es la vía oficial; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (son runtimes de LLM, no de TTS con códec de audio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Clonacion zero-shot | Dialectos | Licencia |
|---|---|---|---|---|---|
| Komz-TTS Max v0.1 | 1,93 B | br, fr | Sí (x-vector e ICL, 3-8 s) | Sí (5 KLTG) | Apache 2.0 |
| Qwen3-TTS-12Hz-1.7B-Base | ~1,7 B | multilingüe (no detallado) | Sí | No | Apache 2.0 (según modelo base) |
| XTTS-v2 (Coqui) | ~0,5 B | 17 idiomas | Sí (6 s) | No | Coqui Public Model License (no comercial) |
| Bark (Suno) | ~1 B | multilingüe | No (voz fija) | No | MIT |

El backbone Qwen3-TTS sirve como referencia directa: el fine-tuning de Synapsr reduce el WER del 30,34 % al 10-11 % en bretón y añade control dialectal que el modelo base no tiene. Frente a XTTS-v2, Komz-TTS Max ofrece licencia Apache 2.0 (permite uso comercial sin restricciones) y especialización dialectal, aunque XTTS cubre más idiomas. Frente a Bark, la diferencia clave es la clonación zero-shot real y la calidad de estudio medida con DNSMOS.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente; deben tomarse como orientativos.
- El dialecto Gwenedeg (Vannetais) muestra un rendimiento claramente inferior en las demos (WER 65,0 % / CER 64,8 %), lo que sugiere un soporte desigual entre dialectos.
- La categoría de números base-20 y unidades es la más débil (WER 14,9-17,9 %), pese al front-end de normalización.
- El modelo solo cubre bretón y francés; no es multilingüe general.
- Riesgo de alucinación de audio o artefactos en textos fuera de distribución (nombres propios, siglas, jerga técnica).
- Sesgos de hablante: el pool de entrenamiento incluye 42 hablantes de estudio franceses, lo que puede sesgar el timbre y la prosodia hacia voces de estudio y no hacia variedades dialectales naturales.
- La clonación de voz conlleva riesgos éticos y legales (suplantación, deepfakes); aunque la licencia Apache 2.0 permite uso comercial, el despliegue debe incorporar consentimiento y verificación de identidad.
- No se documentan cuantizaciones oficiales ni soporte en runtimes de alto rendimiento como vLLM, lo que limita el throughput en producción a gran escala.
- La longitud de contexto y el comportamiento en textos largos no están documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-tts-max-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- ASR de evaluación (round-trip): https://huggingface.co/Synapsr/komz-pro-v3
- Familia STT Komz: https://huggingface.co/Synapsr/komz-max-v4
- Familia STT Komz (pro): https://huggingface.co/Synapsr/komz-pro-v4
- Familia STT Komz (mini): https://huggingface.co/Synapsr/komz-mini-v4
- Front-end de normalización: `breton_tts_norm.py` (incluido en el repo del modelo)
- Demos de audio: carpeta `demos/` del repo del modelo
