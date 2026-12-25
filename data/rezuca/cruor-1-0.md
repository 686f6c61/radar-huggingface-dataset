# rezuca/cruor-1.0

## Resumen

Cruor 1.0 es un modelo open-weight de síntesis de voz (text-to-speech) desarrollado por el usuario rezuca mediante ajuste fino supervisado sobre Qwen/Qwen3-TTS-12Hz-1.7B-Base, el modelo base de Qwen con licencia Apache 2.0. Conserva los 10 idiomas integrados del modelo original (inglés, chino, alemán, español, francés, italiano, japonés, coreano, portugués y ruso) y amplía la cobertura con cinco idiomas adicionales entrenados: hindi, bengalí, tamil, telugu y árabe, orientados a hablantes del sur de Asia y Oriente Medio.

El modelo emplea la arquitectura TTS de Qwen3 con un componente `talker` de aproximadamente 1,7B de parámetros y un tokenizador de habla con frecuencia de 12,5 Hz que genera audio a 24 kHz mono. El ajuste se realizó con fine-tuning supervisado "balanceado" sobre una única GPU T4, lo que lo convierte en un ejemplo de adaptación de bajo coste de un modelo TTS multilingüe para regiones y lenguas poco cubiertas.

Su relevancia radica en ofrecer una alternativa Apache 2.0 a modelos comerciales de TTS para 15 idiomas activos, con clonación de voz y capacidad de reservar espacios de identificadores de idioma en el códec para futuros checkpoints compatibles. El repositorio tiene actualmente 0 descargas y 0 likes, lo que indica que es un lanzamiento muy reciente y sin validación de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS tipo `talker` + tokenizador de habla de 12,5 Hz (basado en Qwen3-TTS) |
| Parametros totales | ~1,7B en el `talker` (1.928.677.440 pesos totales segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar; el repo ocupa 8,4 GB) |
| Idiomas soportados | 15 activos: en, hi, bn, ta, te, ar, zh, de, es, fr, it, ja, ko, pt, ru; 60 adicionales reservados sin entrenar (IDs 2204-2264) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (según tags del Hub) |

## Arquitectura y entrenamiento

Cruor 1.0 reutiliza la arquitectura de Qwen3-TTS en su variante 12Hz-1.7B-Base: un componente `talker` autorregresivo que emite tokens de habla a 12,5 Hz, decodificados posteriormente por un codec neural hasta audio de 24 kHz mono. El vocabulario del códec cubre 3072 tokens, con identificadores de idioma dedicados: los 10 idiomas originales usan los IDs 2050-2071 y los cinco nuevos usan 2200, 2201, 2202, 2203 y 2210.

El entrenamiento consistió en ajuste fino supervisado (SFT) "balanceado" sobre el modelo base, ejecutado en una sola GPU NVIDIA T4. Además, el autor preasigna 60 identificadores de idioma adicionales (2204-2264) inicializados con la media de los embeddings de los 10 idiomas originales, pensados para futuros checkpoints de la serie 1.x sin romper la compatibilidad del códec. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se mencionan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz multilingüe en 15 idiomas activos (inglés, chino, alemán, español, francés, italiano, japonés, coreano, portugués, ruso, hindi, bengalí, tamil, telugu y árabe).
- Clonación de voz (etiqueta `voice-cloning` en el Hub).
- Generación de audio a 24 kHz mono con tokenizador a 12,5 Hz.
- Capacidad de extensión a nuevos idiomas: el códec reserva 60 identificadores adicionales para futuros entrenamientos.
- Modelo base disponible para nuevas tareas de ajuste fino sobre el mismo pipeline.
- Pipeline `text-to-speech` nativo en el Hub.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, agentes, visión, audio de entrada o modo de razonamiento explícito.

## Casos de uso

- **Locución de voces para mercados de India y Oriente Medio**: cubre hindi, bengalí, tamil, telugu y árabe con un único modelo Apache 2.0, lo que permite generar avisos, noticias o audiolibros en lenguas que los TTS comerciales cubren de forma irregular. Es adecuado porque los cinco idiomas han sido entrenados expresamente.
- **Sistemas de atención al cliente con voz multilingüe**: el modelo genera respuestas habladas para los 15 idiomas activos, lo que facilita desplegar un único checkpoint en centralitas IVR multilingües sin orquestar varios servicios.
- **Clonación de voz para contenido multimedia**: mediante la funcionalidad de clonación de voz (etiqueta del Hub), se puede sintetizar narración personalizada a partir de muestras de la voz del creador para podcasts o vídeos. Conviene verificar los requisitos legales de consentimiento en cada jurisdicción.
- **Accesibilidad y lectura en voz alta**: el modelo convierte textos en audio a 24 kHz mono, utilizable en lectores de pantalla o asistentes de lectura para documentos largos en cualquiera de los 15 idiomas.
- **Generación de audio para datos sintéticos**: los investigadores pueden producir muestras etiquetadas en hindi, bengalí, tamil, telugu o árabe para entrenar otros sistemas de ASR o de identificación de idioma, aprovechando la licencia Apache 2.0 sin restricciones comerciales.
- **Doblaje y localización de vídeo**: permite generar pistas de voz en inglés, español, francés, alemán o japonés a partir de guiones traducidos, manteniendo la voz clonada del hablante original del idioma base.
- **Ajuste fino adicional sobre nuevos idiomas**: la preasignación de IDs 2204-2264 facilita que otros equipos entrenen idiomas adicionales manteniendo la compatibilidad del códec con checkpoints existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas objetivas (MOS, WER por ASR, SIm de clonación) ni comparaciones cuantitativas con modelos de referencia.

## Requisitos de hardware

- **VRAM para inferencia**: no disponible de forma explícita. Como orden de magnitud, el modelo tiene ~1,7B parámetros y el repositorio pesa 8,4 GB, por lo que la inferencia en safetensors requiere del orden de 4-8 GB de VRAM según el pico de memoria del codec y del búfer de audio.
- **GPU recomendadas**: el propio autor entrenó el ajuste en una NVIDIA T4 (16 GB), lo que sugiere que la inferencia cabe en GPU de gama media; también sería viable en A100, H100, L4 o RTX 4090.
- **GPU de consumo**: por el tamaño de parámetros, debería caber en GPUs consumer con 8 GB o más, como RTX 3060/3070/4060/4070, aunque no se han publicado requisitos oficiales.
- **Opciones de despliegue**: el quickstart del autor instala `qwen-tts`, `soundfile`, `torch` y `huggingface_hub`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cruor 1.0 | ~1,7B (talker) | 15 | no disponible | Apache 2.0 | Hugging Face (`rezuca/cruor-1.0`) |
| Qwen3-TTS-12Hz-1.7B-Base | ~1,7B | 10 integrados | no disponible | Apache 2.0 | Hugging Face (`Qwen/Qwen3-TTS-12Hz-1.7B-Base`) |
| Alternativas comerciales de TTS multilingüe | no disponible en la información proporcionada | no disponible en la información proporcionada | no disponible | propietarias | APIs en la nube |
| Alternativas open-weight de TTS multilingüe (p. ej. familia XTTS) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | repositorios de la comunidad |

La comparativa más directamente útil es frente al propio modelo base: Cruor 1.0 mantiene los 10 idiomas de Qwen3-TTS-12Hz-1.7B-Base y añade 5, con la misma licencia Apache 2.0 y una arquitectura compatible. No hay datos públicos de calidad comparada.

## Limitaciones y advertencias

- **Sin evaluación pública**: no se han publicado benchmarks de MOS, inteligibilidad ni similitud de voz, por lo que la calidad real de los idiomas nuevos (hindi, bengalí, tamil, telugu, árabe) no está verificada por terceros.
- **Riesgo de alucinación acústica**: al ser un modelo TTS ajustado sobre un base, no se documenta control de errores de pronunciación ni de saltos de audio; conviene filtrar audios en producción.
- **Sesgos no evaluados**: no se aporta información sobre sesgos de género, acento o prosodia en los 15 idiomas.
- **Cobertura multilingüe parcial**: los 60 identificadores reservados (IDs 2204-2264) no están entrenados, por lo que cualquier idioma fuera de los 15 activos no debe esperarse que funcione.
- **Clonación de voz y uso indebido**: la funcionalidad de clonación requiere consentimiento explícito de la persona cuya voz se utilice; la licencia Apache 2.0 no exime de las obligaciones legales locales sobre deepfakes y suplantación.
- **Baja tracción comunitaria**: 0 descargas y 0 likes en el momento de redactar la ficha, lo que implica ausencia de validación externa y de issues conocidos.
- **Licencia comercial**: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-TTS también es Apache 2.0, por lo que no hay restricciones adicionales conocidas; verificar siempre el contenido de los datos de entrenamiento por derechos de autor de las voces.
- **Requisitos de instalación**: el quickstart depende de `qwen-tts`, un paquete que puede tener requisitos específicos de versiones de `torch` y CUDA; no se documenta la compatibilidad con CPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rezuca/cruor-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Paquete de inferencia `qwen-tts`: no se proporciona URL directa en la información disponible.
