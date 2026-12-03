# Scrappy-Doo/Qwen3-TTS-12Hz-1.7B-VoiceDesign

## Resumen

Qwen3-TTS-12Hz-1.7B-VoiceDesign es un modelo de síntesis de voz (text-to-speech) de la familia Qwen3-TTS, desarrollada por el equipo Qwen de Alibaba. Esta variante concreta, publicada por el usuario Scrappy-Doo en Hugging Face, corresponde a la especialización "VoiceDesign", orientada al diseño y control de voces mediante instrucciones en lenguaje natural. El modelo resuelve el problema de generar habla humana de alta calidad a partir de texto, permitiendo además controlar timbre, emoción y prosodia a través de prompts descriptivos.

La arquitectura se basa en un modelo de lenguaje autorregresivo con múltiples codebooks discretos (discrete multi-codebook LM) que opera sobre representaciones acústicas generadas por el tokenizador propio Qwen3-TTS-Tokenizer-12Hz, lo que permite una compresión acústica eficiente y un modelado semántico de alta dimensionalidad. El modelo cuenta con aproximadamente 1.917 millones de parámetros (1,7B) y un tamaño de repositorio de 4,5 GB en formato safetensors.

Su relevancia actual radica en la combinación de baja latencia en generación por streaming (hasta 97 ms de latencia extremo a extremo), soporte para 10 idiomas principales (incluido el español) y control de voz mediante lenguaje natural, lo que lo sitúa como una alternativa open source (licencia Apache 2.0) frente a soluciones propietarias de TTS de alta calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Discrete multi-codebook LM autorregresivo sobre tokenizador acústico Qwen3-TTS-Tokenizer-12Hz |
| Parámetros totales | 1.916.676.352 (≈1,7B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | Chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano (más perfiles dialectales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura end-to-end de tipo discrete multi-codebook language model, que evita los cuellos de botella de información típicos de pipelines TTS tradicionales (texto → fonemas → mel → vocoder). En su lugar, el texto se mapea directamente a tokens acústicos discretos generados por el tokenizador Qwen3-TTS-Tokenizer-12Hz, que combina compresión acústica eficiente con modelado semántico de alta dimensionalidad. La generación se realiza de forma autorregresiva sobre múltiples codebooks, lo que permite síntesis por streaming con latencias de hasta 97 ms extremo a extremo.

La model card no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se indica que el modelo soporta control por instrucciones en lenguaje natural para timbre, emoción y prosodia, lo que sugiere un entrenamiento supervisado con pares instrucción-audio. La variante VoiceDesign está específicamente orientada a la creación de voces nuevas a partir de descripciones textuales, a diferencia de las variantes CustomVoice (clonación con hablante de referencia) y Base (síntesis zero-shot). El informe técnico asociado es arXiv:2601.15621.

## Capacidades

- Generación de voz a partir de texto con calidad humana en 10 idiomas, incluido el español.
- Diseño de voz mediante instrucciones en lenguaje natural: descripción de timbre, edad, género percibido, emoción y prosodia.
- Control de emoción y estilo (por ejemplo, "en tono enfadado", "susurrando", "con acento neutro").
- Generación por streaming con latencia extremo a extremo de hasta 97 ms.
- Soporte de perfiles dialectales además de los 10 idiomas principales.
- Clonación de voz zero-shot (capacidad de la familia Qwen3-TTS; la variante VoiceDesign se centra en el diseño por instrucciones).
- Integración mediante el paquete Python `qwen-tts` con `Qwen3TTSModel.from_pretrained` y aceleración FlashAttention 2.
- No se documenta soporte de tool calling, agentes ni visión; es un modelo exclusivamente de audio.

## Casos de uso

- **Audiolibros y narración automatizada**: el modelo permite generar narraciones con control de emoción y prosodia mediante instrucciones, lo que facilita producir voces consistentes para personajes distintos sin necesidad de grabaciones humanas.
- **Atención al cliente con voz sintética**: integrado en un pipeline de IVR o asistente telefónico, el modelo puede sintetizar respuestas en español con baja latencia (hasta 97 ms en streaming), adecuado para conversaciones en tiempo real.
- **Doblaje y localización de contenido**: con soporte para 10 idiomas y perfiles dialectales, permite generar pistas de voz en distintos idiomas a partir de un mismo guion, agilizando la localización de vídeos y cursos.
- **Creación de voces para videojuegos**: la variante VoiceDesign permite definir voces de personajes mediante descripciones textuales, iterando rápidamente sobre timbre y carácter sin depender de actores de doblaje en fases de prototipado.
- **Accesibilidad y lectores de pantalla**: síntesis de voz natural para aplicaciones de lectura de texto, con control de velocidad y emoción para mejorar la experiencia de usuarios con discapacidad visual.
- **Generación de contenido para podcasts y marketing**: producción de locuciones publicitarias o fragmentos de podcast con estilos emocionales ajustables por prompt, reduciendo costes de producción de audio.
- **Prototipado de asistentes conversacionales por voz**: gracias a su licencia Apache 2.0 y al paquete `qwen-tts`, se puede desplegar en entornos de desarrollo para evaluar la calidad de voz antes de invertir en soluciones propietarias.

## Benchmarks y rendimiento

La model card reporta resultados de generación de voz zero-shot en el conjunto de test Seed-TTS (Word Error Rate, menor es mejor):

| Modelo | test-zh | test-en |
|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base | 0,77 | 1,24 |

No se han publicado en la información disponible resultados para la variante VoiceDesign ni comparativas con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB en bfloat16 para los 1,7B parámetros, más overhead del tokenizador y del runtime de audio.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues de producción con streaming y concurrencia; RTX 4090 o RTX 3090 para desarrollo y pruebas.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores) en bfloat16.
- Opciones de despliegue: paquete oficial `qwen-tts` (PyPI) con `device_map` y FlashAttention 2; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: latencia extremo a extremo de hasta 97 ms en modo streaming según la model card; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Control por instrucciones | Streaming de baja latencia |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-VoiceDesign | ≈1,7B | 10 | Apache 2.0 | Sí | Sí (97 ms) |
| Qwen3-TTS-12Hz-1.7B-Base | ≈1,7B | 10 | Apache 2.0 | No documentado | Sí (97 ms) |
| Qwen3-TTS-12Hz-1.7B-CustomVoice | ≈1,7B | 10 | Apache 2.0 | Sí (voz de referencia) | Sí (97 ms) |

No se dispone en la información proporcionada de datos comparativos con modelos TTS de otros fabricantes (por ejemplo, ElevenLabs, XTTS o Bark) en cuanto a parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No se documentan sesgos específicos del modelo; al ser un TTS multilingüe, puede reflejar sesgos de los datos de entrenamiento en cuanto a acentos, géneros o edades percibidas.
- Riesgo de alucinación acústica: en textos ambiguos o muy largos puede generar prosodia incorrecta, pausas extrañas o pronunciaciones erróneas, especialmente en idiomas con menos datos.
- La longitud de contexto no está documentada, lo que limita la planificación de entradas largas sin pruebas empíricas.
- Aunque la licencia es Apache 2.0, el uso comercial de voces sintetizadas puede estar sujeto a normativas de etiquetado de contenido generado por IA en la UE (Reglamento de IA) y a la legislación sobre suplantación de identidad.
- La clonación de voz (capacidad de la familia) plantea riesgos de deepfakes; se recomienda implementar consentimiento explícito y marcas de agua en producción.
- El modelo ha sido republicado por un usuario tercero (Scrappy-Doo) con solo 35 descargas y 0 likes; conviene verificar la integridad de los pesos frente al repositorio oficial de Qwen.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware con poca VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Scrappy-Doo/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Colección oficial Qwen3-TTS en Hugging Face: https://huggingface.co/collections/Qwen/qwen3-tts
- ModelScope: https://modelscope.cn/collections/Qwen/Qwen3-TTS
- Blog: https://qwen.ai/blog?id=qwen3tts-0115
- Paper: https://huggingface.co/papers/2601.15621
- GitHub: https://github.com/QwenLM/Qwen3-TTS
