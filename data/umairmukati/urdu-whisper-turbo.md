# umairmukati/urdu-whisper-turbo

## Resumen

Urdu Whisper turbo es un ajuste fino completo de OpenAI Whisper large-v3-turbo especializado en reconocimiento automático de voz (ASR) en urdu. Lo desarrolla el autor independiente umairmukati y resuelve un problema concreto: el modelo base de OpenAI rinde mal en urdu (25,0 % de WER medio en su benchmark), mientras que este ajuste baja esa cifra al 12,4 %. Se publica junto a otros dos modelos de la misma familia, y este es el más preciso de los tres.

El modelo parte de los pesos de `openai/whisper-large-v3-turbo` (MIT) y se ha entrenado sobre 762 horas de audio en urdu procedente de corpus públicos (IndicVoices, UrduSpeech, Kathbath, Common Voice y FLEURS), con ruido de fondo de MUSAN y DEMAND mezclado en parte del material. Mantiene la arquitectura transformer encoder-decoder de Whisper con 809 millones de parámetros totales.

Es relevante ahora porque ofrece dictado en urdu de calidad utilizable en hardware de consumo: el archivo cuantizado a 8 bits ocupa 886 MB y corre a 3,4 veces tiempo real en una CPU de escritorio, lo que lo hace viable en aplicaciones de dictado local como Handy o en whisper.cpp sin GPU. Además incluye una variante "rights-clear" para quien no pueda usar audio derivado de televisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.878.080 (809M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | GGUF Q8_0 (8 bits) y Q5_K_M; safetensors en precision original |
| Idiomas soportados | urdu (ur); conserva cierto rendimiento en ingles (WER 6,4 % en FLEURS en_us) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors, GGUF, ggml-*.bin |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de Whisper large-v3-turbo: un encoder-decoder transformer con atención estándar y procesamiento de audio en ventanas de 30 segundos. El ajuste fino es completo (no LoRA ni adaptadores), partiendo de los pesos MIT de OpenAI. Se entrenó sobre 762 horas de voz en urdu, con mezcla de ruido de fondo (MUSAN, CC BY 4.0; DEMAND, CC BY-SA 3.0) en parte del audio para mejorar la robustez.

Los corpus de entrenamiento son IndicVoices (urdu, CC BY 4.0), UrduSpeech (CC BY 4.0 según sus autores, aunque el audio proviene de televisión y YouTube), Kathbath (urdu, CC0/CC BY 4.0 según la fuente), Common Voice (urdu, CC0) y FLEURS (urdu, CC BY 4.0). La variante `rights-clear/` se entrenó sin UrduSpeech, sobre 661 horas de corpus grabados expresamente y liberados bajo CC0 o CC BY, más 7 horas de FLEURS en inglés para preservar esa capacidad. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Transcripción de voz a texto en urdu con puntuación automática.
- Conservación de palabras en inglés en alfabeto latino dentro del texto urdu (code-switching).
- Manejo de grabaciones largas: probado con audio de unos 100 segundos, con WER de 14,6 % en FLEURS y 12,0 % en CSaLT.
- Robustez ante ruido de fondo moderado (conjunto SVQ con WER de 23,2 %).
- Rendimiento aceptable en inglés (WER 6,4 % en FLEURS en_us), heredado del modelo base.
- Compatibilidad con whisper.cpp (archivos `ggml-*.bin`) y con transcribe.cpp (formato GGUF).
- Integración directa en la aplicación de dictado Handy como modelo personalizado.
- No se documenta soporte de tool calling, agentes ni otras modalidades (visión, audio generation) en la información disponible.

## Casos de uso

- Dictado personal en local: la aplicación Handy carga el archivo Q8_0 (886 MB) y transcribe en tiempo real en CPU sin enviar audio a ningún servidor; adecuado para usuarios que priorizan privacidad.
- Transcripción de reuniones y entrevistas en urdu: con ventanas de audio de hasta 100 segundos y velocidad de 7,5 veces tiempo real en grabaciones largas, permite procesar archivos de audio completos en pocos minutos.
- Subtitulado de contenido audiovisual en urdu: el manejo de code-switching (palabras inglesas en latín) lo hace útil para programas de televisión y pódcast paquistaníes con mezcla de idiomas.
- Atención al cliente en urdu: integrado en un pipeline ASR + LLM, puede transcribir consultas telefónicas o de voz para su procesamiento posterior; el WER de 11,7 % en conversación (CSaLT) es suficiente para alimentar un modelo de lenguaje.
- Investigación en ASR de bajos recursos: el benchmark `urdu-v1` y la comparación con otros modelos públicos sirven como referencia reproducible para evaluar nuevos ajustes en urdu.
- Despliegue en dispositivos sin GPU: al correr a 3,4 veces tiempo real en una CPU AMD Ryzen 9 con 8 hilos, es viable en portátiles y equipos de oficina sin acelerador.
- Aplicaciones de accesibilidad: dictado por voz para personas con movilidad reducida en entornos de habla urdu, funcionando completamente offline.

## Benchmarks y rendimiento

WER en %, menor es mejor, sobre el benchmark `urdu-v1` del repositorio del proyecto:

| Modelo | Media (4 conjuntos) | FLEURS | Common Voice 23 | Kathbath | IndicVoices | SVQ (con ruido) |
|---|---|---|---|---|---|---|
| Este modelo | 12,4 | 14,1 | 13,8 | 11,3 | 10,3 | 23,2 |
| Este modelo, variante rights-clear | 12,6 | 13,9 | 14,6 | 11,3 | 10,5 | 23,3 |
| OpenAI gpt-transcribe (servicio de pago, dic. 2026) | 23,0 | 26,1 | 13,1 | 13,3 | 39,6 | 22,7 |
| urdu-asr/whisper-large-v3-ur | 16,9 | 13,2 | 15,6 | 16,0 | 22,7 | 25,2 |
| Whisper large-v3-turbo original | 25,0 | 22,6 | 27,5 | 21,3 | 28,6 | 36,9 |

Voz conversacional, de radiodifusión y con code-switching de Pakistán:

| Modelo | CSaLT (conversacional) | UrduSpeech (radiodifusión) | UrduSpeech (code-switched) |
|---|---|---|---|
| Este modelo | 11,7 | 13,9 | 15,1 |
| Variante rights-clear | 12,9 | 16,4 | 40,0 |
| urdu-asr/whisper-large-v3-ur | 15,7 | 19,3 | 45,3 |
| Whisper large-v3-turbo original | 19,6 | 24,5 | 52,9 |

Métricas adicionales:

| Métrica | Este modelo | Variante rights-clear |
|---|---|---|
| WER en grabaciones de ~100 s (FLEURS), % | 14,6 | 13,8 |
| WER en conversaciones de ~100 s (CSaLT), % | 12,0 | 13,0 |
| Velocidad en clips cortos (veces tiempo real) | 3,4 | 3,8 |
| Velocidad en grabaciones largas (veces tiempo real) | 7,5 | 8,4 |
| WER en inglés (FLEURS en_us), % | 6,4 | 6,3 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo Q8_0 de 886 MB cabe en memoria RAM de cualquier equipo moderno. En GPU, la huella es inferior a 2 GB en FP16.
- GPU recomendadas: no son necesarias; cualquier GPU con más de 2 GB de VRAM puede acelerar la inferencia, pero el modelo está optimizado para CPU.
- Cabe en cualquier GPU de consumo e incluso en sistemas sin GPU dedicada.
- Opciones de despliegue: whisper.cpp (archivos `ggml-*.bin`), transcribe.cpp (GGUF), Handy (aplicación de dictado), y transformers con safetensors.
- Latencia y throughput: 3,4 veces tiempo real en clips cortos y 7,5 veces tiempo real en grabaciones largas, medidos en una CPU AMD Ryzen 9 9950X3D con 8 hilos y el archivo Q8_0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER medio urdu | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 809M | Ventana de 30 s | 12,4 % | CC BY-SA 4.0 | Hugging Face, GGUF y safetensors |
| urdu-asr/whisper-large-v3-ur | ~809M (estimado, basado en Whisper large-v3) | Ventana de 30 s | 16,9 % | no disponible | Hugging Face |
| Whisper large-v3-turbo original | 809M | Ventana de 30 s | 25,0 % | MIT | Hugging Face, OpenAI |
| OpenAI gpt-transcribe | no disponible (servicio) | no disponible | 23,0 % | servicio propietario | API de pago |

## Limitaciones y advertencias

- La mayor parte del audio de entrenamiento es leído o guiado, y la mayoría de hablantes son de India; el habla conversacional paquistaní es más difícil (CSaLT, 11,7 %, es la medida honesta).
- Los errores más frecuentes se dan en números, nombres propios y palabras poco comunes.
- Sobre silencio o ruido de fondo puede generar texto alucinado: de 2.200 clips sin voz, dos tercios produjeron texto que el motor de Handy conservó. Se recomienda detener la grabación al terminar de hablar.
- La variante rights-clear empeora entre 2 y 5 puntos en habla conversacional y de radiodifusión, y escribe las palabras inglesas en alfabeto urdu en lugar de latino (WER de 40,0 % en el conjunto code-switched).
- La licencia CC BY-SA 4.0 impone compartir igual: las obras derivadas deben distribuirse bajo la misma licencia, lo que puede ser restrictivo para uso comercial propietario.
- El modelo base Whisper puede reproducir sesgos presentes en los datos de entrenamiento; no se documentan evaluaciones de sesgo específicas en la información disponible.
- El conjunto UrduSpeech comparte origen con parte del entrenamiento, por lo que sus resultados están inflados; CSaLT es la referencia independiente.
- No se documenta soporte multilingüe más allá del urdu y el inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umairmukati/urdu-whisper-turbo
- Repositorio del proyecto y benchmark: https://github.com/umairmukati/urdu-asr
- Aplicación Handy: https://handy.computer
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset UrduSpeech: https://huggingface.co/datasets/ASLP-lab/UrduSpeech
- Dataset Kathbath: https://huggingface.co/datasets/ai4bharat/Kathbath
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
