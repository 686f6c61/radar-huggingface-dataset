# SurjoLabs/SurjoTTS-10M

## Resumen
SurjoTTS-10M es un modelo experimental de texto a voz (TTS) en inglés desarrollado por SurjoLabs, publicado en Hugging Face bajo licencia Apache 2.0. Genera audio mono a 24 kHz a partir de texto mediante un planificador acústico de 10,29 millones de parámetros y un decodificador Vocos de 13,53 millones, para un total de 23,82 millones de parámetros. Incorpora tres voces integradas (UK_Charlotte, US_Emma y UK_George) con control de emoción, velocidad y eventos paralingüísticos como risas o suspiros.

El modelo se entrenó íntegramente con voz sintética de narración de libros generada por Ming-3.0-TTS sobre el conjunto de datos SurjoLabs/voice-books-500h-aligned. Su pipeline combina predicción de tiempos de fonemas y prosodia en dos pasadas con generación de espectrogramas mel de 100 bins mediante flow matching en cuatro pasos, seguido de la conversión a forma de onda con el decodificador Vocos. Es relevante por su tamaño reducido y su facilidad para adaptar voces mediante adaptadores LoRA de rango 4 a 64, aunque el propio autor advierte de que es un lanzamiento experimental y no un checkpoint de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Planificador acustico con flow matching y decodificador Vocos (mel 24 kHz) |
| Parametros totales | 10.287.246 (planificador acustico); 23.818.896 incluyendo decodificador Vocos (13.531.650) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limite por clip: 224 tokens de fonema y frontera) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors; codigo personalizado de Transformers |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura en dos etapas. Primero, un planificador acústico de 10,29 millones de parámetros predice en dos pasadas los tiempos de fonemas y la prosodia, y genera un espectrograma mel de 100 bins mediante flow matching con `num_flow_steps=4` y `noise_scale=0.85`. Después, un decodificador Vocos de 24 kHz (13,53 millones de parámetros) convierte el espectrograma mel en forma de onda mono a 24 kHz.

El entrenamiento se realizó exclusivamente con audio sintético de narración de libros procedente del dataset SurjoLabs/voice-books-500h-aligned, generado por el modelo Ming-3.0-TTS. No se indica el número exacto de tokens ni si se emplearon técnicas de RLHF o DPO. El motor de texto a fonemas utiliza CMUdict con respaldo de pronunciación mediante `g2p-en`, y un frontend en inglés expansión de números, monedas, porcentajes, fechas, horas, unidades, rangos, códigos telefónicos, abreviaturas y URLs en palabras habladas antes de la síntesis. El modelo permite entrenar adaptadores de voz (LoRA) de rango 4, 16, 32 y 64 apoyándose en un alineador de fonemas basado en wav2vec.

## Capacidades
- Generación de voz en inglés a 24 kHz con tres voces fijas integradas: `UK_Charlotte` (por defecto), `US_Emma` y `UK_George`.
- Control de emoción por turno de habla: `neutral`, `happy`, `sad`, `angry`, `fearful`, `disgusted` y `surprised`.
- Control de velocidad: `normal`, `slow` y `fast`.
- Eventos paralingüísticos opcionales de apertura: `[Breathing]`, `[Sigh]`, `[Laughter]`, `[Uhm]` y `[Surprise-oh]`, introducidos mediante el argumento `event`.
- Narración multi-turno con distintas voces, emociones y velocidades entre frases dentro de una misma pasada, con pausas configurables (`pause_ms`).
- Generación en streaming mediante `tts.stream(passage)` y por lotes con `tts.batch(...)`.
- Expansión automática en inglés de números, monedas, porcentajes, fechas, horas, unidades, rangos, códigos y abreviaturas antes de sintetizar.
- Adaptación de voz mediante adaptadores LoRA (rangos 4, 16, 32 y 64); no existe clonación de voz a partir de una única grabación de referencia.
- No dispone de capacidades de razonamiento, visión, tool calling, agentes ni audio de entrada.

## Casos de uso
- Audiolibros y narración de ficción: el modelo genera 24 kHz mono con control de emoción y velocidad por frase, lo que permite narrar capítulos con cambios de intención y pausas configurables en una sola pasada.
- Prototipado rápido de asistentes de voz: su tamaño reducido (23,82 millones de parámetros incluyendo decodificador) y su API en Python permiten integrarlo en pruebas de concepto de interfaz voz para aplicaciones en inglés sin infraestructura GPU dedicada.
- Generación de locuciones para vídeo y e-learning: los eventos `[Laughter]`, `[Sigh]` y `[Breathing]` y las siete emociones posibilitan contenido didáctico y de entretenimiento con marcas expresivas básicas por turno.
- Personalización de voz para marcas o personajes: el entrenamiento de adaptadores LoRA (rango 4 a 64) permite crear voces autorizadas a partir de clips de 0,6 a 15 segundos y transcripciones exactas.
- Generación de datos sintéticos de audio: el modelo puede producir audio etiquetado con emoción, velocidad y hablante para aumentar datasets de entrenamiento de clasificadores de emoción o sistemas ASR.
- Pruebas automatizadas de sistemas TTS y de evaluación ASR: el prompt permite sintetizar cadenas controladas (fechas, números, abreviaturas, URLs) para verificar el frontend y periféricos de evaluación WER/UTMOS.
- Agentes dialogantes sin componente de razonamiento: como componente de salida de voz en canalizados multi-turno, gestionando la síntesis frase a frase con pausas y cambios de emoción según la respuesta del sistema.

## Benchmarks y rendimiento
Evaluación local del inglés, generada con 2.241 clips con `UK_Charlotte` a cuatro pasos de flow y `noise_scale=0.85`, analizada con los scripts de Open TTS Leaderboard (no es una presentación oficial al leaderboard). WER más bajo indica mejor transcripción y UTMOS estima la calidad perceptual en una escala de cinco puntos.

| Dataset | Clips | WER ↓ | UTMOS ↑ |
|---|---:|---:|---:|
| MiniMax | 100 | 0,11 % | 4,373 |
| Seed-TTS | 1.088 | 0,87 % | 4,400 |
| CV3-Eval | 500 | 1,36 % | 4,377 |
| ZTTS2 Mini Clean | 53 | 1,57 % | 4,344 |
| Gradium Hard | 500 | 4,77 % | 4,419 |
| Media ponderada equivalente | 2.241 | 1,74 % | 4,383 |

No se han publicado evaluaciones humanas, ni métricas de similitud de hablante o de precisión emocional; las cifras corresponden a una única voz integrada.

## Requisitos de hardware
- Inferencia con PyTorch en CPU o GPU NVIDIA; el modelo no requiere GPU por su tamaño (23,82 millones de parámetros incluido el decodificador).
- VRAM estimada: por debajo de 1 GB en pesos en BF16 para el modelo completo; Disponible para cualquier GPU consumer, incluso integradas, y también en CPU.
- GPU recomendadas: no se han publicado recomendaciones oficiales; para entrenamiento de adaptadores se exige una GPU CUDA con soporte BF16 (por ejemplo RTX 30xx/40xx, A100 o H100).
- Despliegue: cargando el paquete desde el directorio local con `SurjoTTS.from_pretrained(Path.cwd())` y la librería Transformers (probado con 5.13.1 y 5.27.0), con Python 3.10 o superior. No se documentan exportaciones a GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; la generación tarda `num_flow_steps=4` pasos de flow por clip y descarga las pesas fijadas de Vocos en la primera ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / limite | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SurjoTTS-10M | 10,29 M (23,82 M con decodificador) | 224 tokens de fonema y frontera por clip | WER medio 1,74 %; UTMOS 4,383 en evaluación local | Apache 2.0 | Hugging Face (SurjoLabs/SurjoTTS-10M) |
| Ming-3.0-TTS (0.5B) | 0,5 B (modelo generador del dataset) | No disponible | No disponible | No disponible | Hugging Face (inclusionAI/Ming-3.0-tts-0.5B) |
| Vocos mel 24 kHz | 13,53 M | No aplica (decodificador mel a onda) | No disponible | No disponible | Hugging Face (charactr/vocos-mel-24khz) |

No se dispone de datos de benchmarks publicados para los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias
- Es un lanzamiento experimental; el autor indica explícitamente que no es un checkpoint de producción y recomienda escuchar las salidas antes de usarlo en una aplicación.
- Solo soporta inglés; no cubre otros idiomas.
- El entrenamiento se realizó únicamente con voz sintética de narración de libros generada por Ming-3.0-TTS, lo que puede limitar la cobertura de estilos, acentos y dominios.
- Las etiquetas de emoción describen la interpretación solicitada; la emoción entregada puede diferir de la etiqueta.
- No hay evaluación humana y las métricas de WER y UTMOS se obtuvieron solo con la voz `UK_Charlotte`; no miden similitud de hablante ni precisión emocional.
- No es posible clonar una voz a partir de una sola grabación de referencia: se requiere entrenar un adaptador con clips de 0,6 a 15 segundos y transcripciones precisas.
- El wrapper de Python carga código personalizado de Transformers del propio repositorio; el autor recomienda revisar el código antes de ejecutarlo.
- Los clips deben respetar el límite de 224 tokens de fonema y frontera; las palabras fuera de CMUdict necesitan `g2p-en` o una pronunciación explícita.
- No se han publicado datos de cuantización, así que no hay rutas de despliegue comprimido verificadas.
- Riesgo de alucinación o de pronunciación errónea en texto no preparado para el frontend en inglés (abreviaturas poco comunes o dominios técnicos).
- La licencia Apache 2.0 permite uso comercial, pero las voces adaptadas deben entrenarse solo con grabaciones cuya adaptación esté autorizada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SurjoLabs/SurjoTTS-10M
- Dataset de entrenamiento: https://huggingface.co/datasets/SurjoLabs/voice-books-500h-aligned
- Modelo generador del audio sintético (Ming-3.0-TTS): https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B
- Decodificador Vocos 24 kHz: https://huggingface.co/charactr/vocos-mel-24khz
- Scripts de evaluación Open TTS Leaderboard: https://github.com/huggingface/open-tts-leaderboard/tree/0e95671b2a3fc57a45ce157331cdd8bbcfc069b9
- Alineador de fonemas para entrenamiento de adaptadores: https://huggingface.co/nrshoudi/speech_ocean_wav2vec_mdd
