# publica-ai/Nigeria-multilanguage-tts

## Resumen

Nigeria-multilanguage-tts es un modelo de síntesis de voz (text-to-speech) desarrollado por publica-ai, orientado a cuatro idiomas: inglés, hausa, igbo y yoruba. Se obtiene mediante ajuste fino con LoRA sobre el modelo base k2-fsa/OmniVoice, que emplea un backbone Qwen3-0.6B, y los adaptadores se fusionan en los pesos finales para producir un modelo autónomo de 612.577.288 parámetros (aproximadamente 0,6 mil millones).

El modelo resuelve la generación de voz en idiomas nigerianos con recursos limitados, un ámbito donde los sistemas TTS comerciales suelen tener cobertura escasa. Además de la síntesis directa, incorpora clonación de voz a partir de un clip de referencia de 3 a 8 segundos con su transcripción. Es relevante porque publica métricas de evaluación por idioma (WER tras retranscripción con Whisper) y porque su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

El repositorio ocupa 3,3 GB y se distribuye en formato safetensors compatible con la librería transformers, con pipeline text-to-speech.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3-0.6B con cabecera TTS (OmniVoice), ajuste fino LoRA fusionado en los pesos |
| Parametros totales | 612.577.288 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de uso emplea float16) |
| Idiomas soportados | Inglés (en), hausa (ha), igbo (ig), yoruba (yo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de k2-fsa/OmniVoice, cuyo backbone es Qwen3-0.6B, y se ajusta mediante LoRA con rango 16 y alpha 32, fusionando después los adaptadores en los pesos base para obtener un único modelo independiente. El entrenamiento se realizó durante 20.000 pasos, con una tasa de aprendizaje de 1e-4, decaimiento coseno y precisión bf16, empleando una única GPU A10G durante 8 horas y 30 minutos.

Los datos de entrenamiento comprenden aproximadamente 150 horas de voz en cada uno de los tres idiomas nigerianos (yoruba, igbo y hausa) más inglés, con un total de 487.095 clips de entrenamiento. No se indica en la información disponible si hubo etapas de RLHF o DPO, ni la composición detallada del dataset más allá de los recuentos por idioma.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés, hausa, igbo y yoruba, seleccionando el idioma mediante el parámetro `language` (`English`, `Hausa`, `Igbo`, `Yoruba`).
- Clonación de voz a partir de un clip de referencia de 3 a 8 segundos junto con su transcripción (`ref_audio` y `ref_text`).
- Generación de voz automática sin referencia, aunque en ese modo la voz puede variar entre frases.
- Manejo de texto con caracteres diacríticos y extendidos propios de yoruba (por ejemplo, «Ẹ kú àárọ̀»).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada más allá del clip de referencia para clonación.

## Casos de uso

- Audiolibros y narración en yoruba, igbo y hausa: el modelo permite convertir texto en voz en idiomas con poca cobertura comercial; para yoruba conviene revisar la calidad por su mayor WER (0,51).
- Atención al cliente en inglés nigeriano: la síntesis en inglés obtiene el mejor resultado (WER 0,06) y puede integrarse en respuestas de voz automatizadas.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de contenidos en los cuatro idiomas soportados desde un pipeline de texto a audio.
- Locución de anuncios y avisos públicos en varios idiomas: la clonación de voz permite mantener una voz consistente a partir de un clip de referencia de 3 a 8 segundos con su transcripción.
- Doblaje y localización de vídeo: generación de pistas de voz en hausa, igbo o yoruba para contenidos formativos o divulgativos.
- Prototipado de asistentes de voz para mercados nigerianos: el modelo cabe en una GPU de consumo en float16 (unos 1,2 GB de pesos), lo que facilita pruebas locales antes de escalar.
- Generación de datos sintéticos de voz para entrenar sistemas de reconocimiento de habla en idiomas nigerianos de bajos recursos.

## Benchmarks y rendimiento

La evaluación se realizó retranscribiendo cada clip de prueba con Whisper y comparándolo con el texto objetivo (WER, menor es mejor), sobre 40 clips de prueba (10 por idioma, de 2 a 39 segundos). Además, un equipo de tres personas valoró el audio de cada idioma.

| Idioma | WER | Valoración auditiva |
|---|---|---|
| Inglés | 0,06 | Excelente |
| Hausa | 0,18 | Excelente |
| Igbo | 0,18 | Muy bueno |
| Yoruba | 0,51 | Bueno, necesita más entrenamiento |

No se han publicado comparaciones con el modelo base OmniVoice ni con otros sistemas TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en float16 para los pesos (612,6 millones de parámetros); hay que sumar la memoria del runtime y del codificador de referencia en modo clonación.
- GPU recomendadas: el entrenamiento se hizo en una A10G; para inferencia son suficientes GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2-4 GB de VRAM libre en float16.
- Opciones de despliegue: paquete OmniVoice (instalado desde el repositorio k2-fsa/OmniVoice) con `OmniVoice.from_pretrained` y `device_map="cuda"`, `dtype=torch.float16`. No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Resultado publicado |
|---|---|---|---|---|---|
| Nigeria-multilanguage-tts | 612,6 M | No disponible | en, ha, ig, yo | Apache 2.0 | WER 0,06-0,51 según idioma |
| k2-fsa/OmniVoice (base) | No disponible | No disponible | No disponible | Apache 2.0 (según la model card) | No disponible |
| Otros TTS multilingües | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible no incluye datos de otros modelos TTS comparables; la única referencia directa es el modelo base k2-fsa/OmniVoice, sin métricas publicadas en esta ficha.

## Limitaciones y advertencias

- El yoruba es el idioma más débil (WER 0,51) y el propio autor indica que necesita más entrenamiento.
- Las métricas provienen de una prueba pequeña (10 clips por idioma) e incluyen los errores propios de Whisper en la retranscripción.
- No se ha medido la mejora frente al modelo base OmniVoice, por lo que no hay evidencia cuantitativa del efecto del ajuste fino.
- Sin clip de referencia, la voz puede cambiar de una frase a otra, lo que afecta a la consistencia en producciones largas.
- La clonación de voz plantea riesgos de suplantación y uso indebido; conviene aplicar controles de consentimiento y trazabilidad en producción.
- No hay información sobre sesgos demográficos o acústicos específicos del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, igual que el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/publica-ai/Nigeria-multilanguage-tts
- Modelo base: https://huggingface.co/k2-fsa/OmniVoice
- Repositorio del paquete OmniVoice: https://github.com/k2-fsa/OmniVoice
