# yaegerknight/vaani-kannada-tts

## Resumen

Vaani Kannada TTS es un modelo de síntesis de voz (text-to-speech) para kannada desarrollado desde cero por el usuario yaegerknight. Se trata de un modelo de lenguaje de audio con arquitectura tipo GPT y patrón de retardo (delay-pattern codec LM, al estilo MusicGen) de aproximadamente 95 millones de parámetros que traduce fonemas del kannada (IPA generado con espeak-ng `kn`) a tokens de EnCodec de 24 kHz con 4 codebooks y 3 kbps. El modelo se entrenó sobre unas 105 horas de habla de campo transcrita procedente del conjunto de datos Vaani (ARTPARK, IISc y Google).

El modelo resuelve el problema de generar voz sintética en kannada a partir de texto, un idioma con recursos limitados en el ecosistema TTS. Su relevancia radica en que es un experimento reproducible y documentado de entrenamiento desde cero sobre datos reales de campo, con métricas de error de carácter (CER) publicadas y comparadas contra líneas base. El propio autor lo describe explícitamente como una prueba de concepto de investigación y aprendizaje, no como un sistema TTS de producción.

El repositorio ocupa 0,4 GB e incluye pesos, código de modelo, tokenizador y mapa de hablantes. La licencia es CC-BY-4.0 y el único idioma soportado es el kannada (`kn`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-style delay-pattern codec LM (estilo MusicGen) |
| Parámetros totales | ~95M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en `model.pt` con bf16 en entrenamiento) |
| Idiomas soportados | kannada (`kn`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `model.pt` (PyTorch, pesos + config, sin optimizador) |

## Arquitectura y entrenamiento

El modelo es un LM autorregresivo de audio con arquitectura transformer tipo GPT y patrón de retardo (delay pattern), siguiendo el diseño de MusicGen. La entrada son fonemas del kannada convertidos a IPA mediante espeak-ng `kn` y codificados con un tokenizador de caracteres; la salida son tokens de EnCodec de 24 kHz con 4 codebooks a 3 kbps, que se decodifican posteriormente a audio. El modelo incorpora condicionamiento de hablante, aunque débil, ya que el 74 % de los clips de Vaani carecen de identificador de hablante y en inferencia se usa el hablante 0 según `speaker_map.json` (ordenado por número de clips).

El entrenamiento se realizó durante 100 000 pasos con batch de 32, optimizador AdamW con learning rate 3e-4 y decaimiento coseno, precisión bf16, sobre una única GPU A100-80GB durante aproximadamente 4,5 horas. Se añadió un token EOS tras cada clip, se excluyó el padding de la pérdida y los fonemas se rellenaron por la izquierda hasta el máximo del batch. Los datos provienen de unas 105 horas de habla de campo transcrita del conjunto Vaani. El autor documenta que escalar a ~300M parámetros u 8 codebooks no mejoró los resultados con este volumen de datos.

## Capacidades

- Síntesis de voz en kannada a partir de texto, mediante conversión previa a fonemas IPA con espeak-ng.
- Generación de audio a 24 kHz y 3 kbps con EnCodec de 4 codebooks.
- Condicionamiento de hablante (limitado: la mayoría de clips no tienen identificador).
- Muestreo configurable con temperatura 0,9 y top-k 50 (ajustados por barrido de 3 semillas).
- No dispone de tool calling, function calling ni capacidades de agente.
- No soporta visión, audio de entrada ni modo de razonamiento.
- Capacidad multilingüe nula: solo kannada; las entradas en inglés se tradujeron con NLLB-200 (CC-BY-NC) en la demo, fuera del modelo.

## Casos de uso

- Investigación en TTS de bajos recursos: sirve como base reproducible para estudiar el entrenamiento desde cero de LMs de audio sobre idiomas con pocos datos, gracias a su código y métricas publicadas.
- Generación de voz para pruebas de accesibilidad en kannada: permite prototipar lectores de pantalla o interfaces de voz en entornos de desarrollo, asumiendo que no es un sistema de producción.
- Experimentación académica con EnCodec y delay-pattern LMs: el modelo permite analizar el efecto del número de codebooks, el padding y el tamaño del modelo en la calidad de síntesis.
- Evaluación de pipelines ASR-TTS: al publicar CER medido con `vasista22/whisper-kannada-medium`, facilita montar ciclos de evaluación TTS-ASR para investigación en métricas automáticas.
- Demostración y docencia: la demo pública con transcripciones ASR sin filtrar permite ilustrar las limitaciones reales de un TTS incipiente en un curso o taller.
- Generación de datos sintéticos para aumento de corpus: con supervisión humana, podría usarse para crear muestras de voz en kannada destinadas a experimentos de ASR, dado su coste computacional bajo (una A100 durante 4,5 h de entrenamiento).

## Benchmarks y rendimiento

Resultados de CER sobre 100 clips reservados de 3–8 s de distritos no pertenecientes a Bangalore, transcritos con `vasista22/whisper-kannada-medium`, espacios ignorados y media de 3 semillas de muestreo:

| Modelo | CER |
|---|---|
| Grabaciones reales vía EnCodec, 8 codebooks | 0,444 |
| Grabaciones reales vía EnCodec, 4 codebooks | 0,591 |
| **este modelo (v4)** | **0,529** |
| v3 (texto rellenado por la derecha, mismos datos) | 0,674 |
| v2 (12 h solo Bangalore, errores de padding/EOS) | 1,32 |

El autor advierte que el hecho de que v4 supere la línea base de audio real con 4 codebooks se debe a que el ASR encuentra más fácil una voz sintética limpia que grabaciones de campo ruidosas, no a que suene mejor que personas reales. Además, el propio ASR pierde inicios de audio: anteponer 0,5 s de silencio reduce su tasa de fallo en grabaciones reales de 0,45 a 0,25, por lo que estos CER son pesimistas para todas las filas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~95M parámetros en bf16 los pesos ocupan aproximadamente 0,2 GB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento se realizó en una A100-80GB, pero la inferencia es mucho más ligera.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, dado el reducido tamaño del modelo.
- Opciones de despliegue: carga directa con PyTorch mediante `model.py` y `DelayAudioLM`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el formato `model.pt` y la arquitectura personalizada no son compatibles de serie con esos motores).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (kannada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vaani Kannada TTS (este) | ~95M | no disponible | 0,529 | CC-BY-4.0 | Hugging Face |
| Vaani Kannada TTS v3 | ~95M (misma base) | no disponible | 0,674 | CC-BY-4.0 | no disponible como repo independiente |
| Vaani Kannada TTS v2 | no disponible | no disponible | 1,32 | CC-BY-4.0 | no disponible como repo independiente |
| Alternativas TTS multilingües comerciales/open source para kannada | no disponible | no disponible | no disponible | varía | no disponible |

No se dispone en la información proporcionada de comparaciones con otros modelos TTS de kannada de terceros; las únicas referencias son las versiones previas del propio autor y las líneas base de audio real codificado con EnCodec.

## Limitaciones y advertencias

- El autor lo define como prueba de concepto de investigación, no como TTS de producción.
- Es obligatorio rellenar por la izquierda los fonemas hasta 192 con PAD (id 0) en inferencia: sin padding se pierden las primeras palabras (0,60 de caracteres perdidos por el ASR frente a 0,15–0,17 con padding; salidas de menos de 1 s en el 7–10 % de los casos frente al 0 %).
- Incluso con padding, a veces se pierden inicios de frase: en frases de traducción automática se pierde 0,21–0,27 de caracteres en el primer cuarto frente a 0,06–0,08 en el último; las grabaciones reales no muestran esta brecha.
- El dominio de entrenamiento es habla espontánea de campo; la salida de traducción automática formal queda fuera de dominio.
- Condicionamiento de hablante débil: el 74 % de los clips de Vaani no tienen identificador y en inferencia se usa el hablante 0.
- El ASR de evaluación pierde inicios de audio, por lo que los CER publicados son pesimistas.
- Escalar a ~300M parámetros u 8 codebooks no ayudó con este volumen de datos (300M con 4 codebooks: 0,776 frente a 0,767 de 100M en el mismo ajuste).
- Solo soporta kannada; no hay capacidades multilingües.
- Riesgo de alucinación y artefactos de audio inherente a un LM de codecs entrenado con datos limitados.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero los datos de entrenamiento (Vaani, CC-BY-4.0) y la demo (traducción con NLLB-200, CC-BY-NC) imponen condiciones adicionales que conviene revisar antes de un uso comercial.
- No se documentan sesgos específicos más allá de la limitación de condicionamiento de hablante y la distribución geográfica de los datos (originalmente solo Bangalore en v2).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yaegerknight/vaani-kannada-tts
- Demo (Space): https://huggingface.co/spaces/yaegerknight/vaani-kannada-tts-demo
- Dataset de tokens EnCodec: https://huggingface.co/datasets/yaegerknight/vaani-kannada-encodec-tokens
- Dataset Vaani (ARTPARK-IISc): https://huggingface.co/datasets/ARTPARK-IISc/Vaani
- EnCodec (Facebook Research): https://github.com/facebookresearch/encodec
- Modelo ASR de evaluación: `vasista22/whisper-kannada-medium` (no se proporciona URL directa en la información disponible)
