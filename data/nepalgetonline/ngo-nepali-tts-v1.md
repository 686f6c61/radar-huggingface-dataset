# nepalgetonline/ngo-nepali-tts-v1

## Resumen

ngo-nepali-tts-v1 es un modelo de síntesis de voz (text-to-speech) especializado en nepalí, desarrollado por Nepal Get Online como un ajuste fino del modelo base Qwen/Qwen3-TTS-12Hz-0.6B-Base. Resuelve un problema concreto: el modelo base carece de token de idioma nativo para nepalí y presenta deriva de acento y errores de pronunciación sobre texto en devanagari, incluso cuando se le proporciona una referencia de audio en contexto. El ajuste fino reduce el error de carácter (CER) en bucle cerrado más de un 70 % en habla puramente nepalí.

El modelo se distribuye como un checkpoint independiente de tipo CustomVoice con dos voces de estudio integradas (nepal_female y nepal_male), que no requieren ningún WAV de referencia en inferencia. El speaker_encoder se ha eliminado intencionadamente de los pesos exportados para impedir la clonación de voz sin consentimiento. Cuenta con 905,8 millones de parámetros en formato safetensors (bf16), una salida de audio mono a 24 kHz y una licencia Apache-2.0 que permite uso comercial sin restricciones adicionales.

Es relevante porque cubre un hueco poco atendido en TTS open source: voces nepalíes de calidad con licencia limpia, entrenadas exclusivamente sobre datos CC-BY-4.0 y CC0-1.0, sin dependencia de corpus con EULA restrictivas ni datos NC/SA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (Talker + Code Predictor, tokenizador de voz de 12 Hz con 16 codebooks) |
| Parámetros totales | 905.788.672 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | nepalí (ne), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1,69 GiB modelo + 650,7 MiB tokenizador de voz; 2,32 GiB total) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-TTS del checkpoint base Qwen/Qwen3-TTS-12Hz-0.6B-Base, un sistema de dos componentes formado por un Talker (generador de tokens de habla) y un Code Predictor, sobre un tokenizador de voz de 12 Hz con 16 codebooks que produce audio mono a 24 kHz. El ajuste fino se aplicó sobre Talker y Code Predictor con objetivos causales alineados, lo que permite al modelo aprender la fonología del nepalí sin reentrenar desde cero.

El entrenamiento utilizó 15.779 muestras de entrenamiento (21,96 horas) y 2.050 de validación (2,854 horas), procedentes exclusivamente de ai4bharat/Rasa (CC-BY-4.0, descartando los subconjuntos WIKI, NEWS y BOOK) y fsicoli/common_voice_22_0 (CC0-1.0). No se emplearon OpenSLR-43/54/143, IIT-M IndicTTS (EULA) ni datos con licencias NC o SA. El speaker_encoder se eliminó del export final, de modo que el modelo solo puede sintetizar con las dos voces integradas y no admite clonación a partir de audio de referencia.

## Capacidades

- Síntesis de voz en nepalí (devanagari) con dos voces integradas: nepal_female (ID 3000) y nepal_male (ID 3001).
- Síntesis de texto con mezcla de código inglés/nepalí (nombres de marca, términos técnicos), evaluada en 10 de las 50 frases del benchmark.
- Inferencia sin audio de referencia: no requiere WAV de referencia ni prompt de voz en contexto.
- Salida de audio mono a 24 kHz en formato PCM.
- Control de voz mediante identificador de altavoz integrado (custom_voice).
- No soporta clonación de voz por diseño (speaker_encoder eliminado).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente; es un modelo exclusivamente TTS.
- Capacidad multilingüe limitada a nepalí e inglés.

## Casos de uso

- Atención al cliente automatizada en nepalí: el modelo genera respuestas habladas con las voces nepal_female o nepal_male para sistemas IVR y asistentes telefónicos dirigidos a usuarios nepalíes, sin necesidad de grabar ni mantener voces de referencia.
- Audiolibros y contenido editorial en nepalí: conversión de texto en devanagari a audio a 24 kHz para publicaciones, artículos y material educativo, con dos voces disponibles para narración.
- Anuncios y avisos públicos: generación de mensajes de servicio (transporte, hostelería, comercio) con pronunciación correcta de topónimos y cifras, como se muestra en las muestras de Pokhara y precios en rupias.
- Localización de productos digitales: sustitución de voces TTS genéricas por voz nepalí nativa en aplicaciones móviles, lectores de pantalla y asistentes de voz para el mercado de Nepal.
- Accesibilidad: lectura en voz alta de contenido web y documentos para usuarios con discapacidad visual que empleen nepalí como lengua principal.
- Integración en pipelines de medios: generación por lotes de pistas de voz para vídeos, pódcast y materiales de formación, con salida WAV sin pérdida y control determinista mediante semillas fijas.
- Evaluación y prototipado de sistemas de voz: el checkpoint sirve como referencia de TTS nepalí con licencia Apache-2.0 para comparar con otros sistemas en tareas de ASR en bucle cerrado.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con el ASR nepalgetonline/ngo-nepali-asr-v2 en bucle cerrado (CER y WER):

| Benchmark | nepal_male | nepal_female | Base ICL (zero-shot) | Base x-vector |
|---|---|---|---|---|
| 40 frases nepalí puro, CER | 2,43 % | 2,73 % | 9,13 % | no disponible |
| 50 frases completas, CER | 5,03 % | 5,10 % | 11,04 % | 11,35 % |
| 50 frases completas, WER | 16,42 % | 17,48 % | 36,03 % | 36,89 % |
| Clips limpios a 24 kHz | 50/50 | 50/50 | no disponible | no disponible |

Reducción relativa del CER en nepalí puro: −73,4 % (nepal_male) y −70,0 % (nepal_female) frente al base con ICL. Todos los intervalos de confianza bootstrap al 95 % por pares quedan estrictamente por debajo de cero. No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2,3 GiB solo para pesos, más memoria para activaciones y decodificación de audio; en la práctica, entre 4 y 6 GiB.
- GPU recomendadas: cualquier GPU con al menos 8 GiB de VRAM; A100, H100, RTX 4090, RTX 3090 y RTX 4080 son suficientes con holgura.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GiB), RTX 4060 Ti (16 GiB), RTX 4070 y superiores; también en GPUs de 8 GiB con margen ajustado.
- Opciones de despliegue: el modelo requiere el runtime de Qwen3-TTS; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible. El pipeline de Hugging Face es text-to-speech.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Voz integrada sin referencia | Clonación de voz |
|---|---|---|---|---|---|
| ngo-nepali-tts-v1 | 905,8 M | ne, en | Apache-2.0 | Sí (2 voces) | No (speaker_encoder eliminado) |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | 0,6 B | multilingüe (sin token nativo nepalí) | Apache-2.0 | No (requiere ICL o x-vector) | Sí |
| Alternativas TTS nepalíes open weight | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo sintetiza con las dos voces integradas; no admite clonación ni voces personalizadas, por decisión de diseño.
- El rendimiento cae en frases con mezcla de código inglés/nepalí: el CER sube de 2,43-2,73 % en nepalí puro a 5,03-5,10 % en el conjunto completo de 50 frases, y el WER a 16-17 %.
- Los benchmarks se han evaluado con un ASR del mismo autor (ngo-nepali-asr-v2), lo que introduce un posible sesgo de circularidad en la medición.
- El corpus de entrenamiento es reducido (21,96 horas); la cobertura de dominios, acentos regionales y estilos prosódicos es limitada.
- Riesgo de alucinación acústica y de pronunciación incorrecta en nombres propios, siglas y términos técnicos no vistos en entrenamiento.
- No se documentan sesgos de género, edad o dialecto más allá de las dos voces disponibles; la voz masculina y femenina son las únicas opciones.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre el cumplimiento normativo en jurisdicciones concretas.
- El modelo no es un LLM: no genera texto, no razona y no soporta tool calling; cualquier integración conversacional requiere un LLM externo.
- No se especifica la longitud máxima de texto de entrada ni el contexto del tokenizador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nepalgetonline/ngo-nepali-tts-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- ASR de evaluación: https://huggingface.co/nepalgetonline/ngo-nepali-asr-v2
- Perfil del autor en Hugging Face: https://huggingface.co/nepalgetonline
- Sitio web del autor: https://nepalgetonline.com
- Dataset ai4bharat/Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Dataset fsicoli/common_voice_22_0: https://huggingface.co/datasets/fsicoli/common_voice_22_0
