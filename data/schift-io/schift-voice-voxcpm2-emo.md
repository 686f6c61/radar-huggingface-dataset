# schift-io/schift-voice-voxcpm2-emo

## Resumen

Schift-Voice-VoxCPM2-Emo es un plugin ligero de síntesis de voz expresiva desarrollado por schift-io sobre el modelo base openbmb/VoxCPM2 (2.380 millones de parámetros, 48 kHz). No es un modelo TTS completo, sino un módulo de 9 millones de parámetros en FP32 que se acopla al modelo base congelado para añadir control desacoplado de hablante y emoción en tiempo de ejecución.

Su aportación principal es un formato de empaquetado de voz de altísima compresión (`.svoice` v2, unos 12,9 KB en JSON sin pickle, con verificación SHA-256) que codifica 3 segundos de audio de referencia en latentes continuos del AudioVAE V2 (`[64, 75]`, float16) sin almacenar la forma de onda original. Con ese paquete se puede sintetizar al mismo hablante en coreano, inglés, japonés y chino, aplicando 17 etiquetas de emoción y tono con un deslizador de intensidad en vivo, sin reentrenar el modelo.

Es relevante porque demuestra una vía de personalización y control expresivo de bajo coste computacional (9M parámetros entrenables frente a 2,38B congelados) con licencia Apache 2.0 en ambos componentes, lo que facilita su uso comercial y su integración en pipelines de clonación de voz y agentes conversacionales.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Plugin sobre VoxCPM2 (modelo base TTS con AudioVAE V2); inyector de emoción desacoplado y cabeza clasificadora JEV de 18 clases sobre `dit_hidden` (2048d) |
| Parámetros totales | 9,0M FP32 entrenables en el plugin; modelo base VoxCPM2 de 2,38B congelado al 100% |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (plugin en FP32; latentes de voz en float16) |
| Idiomas soportados | coreano (ko), inglés (en), japonés (ja), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (checkpoint `disentangled_emo_best.pt`, paquete de voz `.svoice` v2 en JSON, archivo de emociones `standard_17.semo`) |

## Arquitectura y entrenamiento

El plugin se compone de dos elementos entrenables sobre el modelo base VoxCPM2 congelado: un inyector de emoción desacoplado que opera sobre los latentes del AudioVAE V2 y una cabeza clasificadora de emociones JEV de 18 clases entrenada conjuntamente sobre la representación `dit_hidden` de 2048 dimensiones. El diseño garantiza que, con `emotion="neutral"` e `intensity=0.0`, el delta residual aplicado al modelo base es idénticamente cero, de modo que el comportamiento neutro coincide con el del VoxCPM2 original.

El formato `.svoice` v2 almacena la identidad del hablante como latentes continuos de `[64, 75]` en float16 extraídos de 3 segundos de audio, sin conservar la forma de onda cruda. La síntesis mantiene la identidad del hablante en los cuatro idiomas soportados (ko, en, ja, zh) a 48 kHz. El control emocional se aplica en tiempo de ejecución mediante un deslizador de intensidad entre 1.0 y 2.0, sin necesidad de reentrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz expresiva a 48 kHz mediante el AudioVAE V2 del modelo base.
- Clonación de voz de mismo hablante a partir de 3 segundos de audio de referencia, empaquetada en un `.svoice` v2 de ~12,9 KB sin almacenar WAV.
- Control de 17 emociones y tonos (neutral, excited, laughs, whispers, angry, sad, entre otras) mediante el archivo `standard_17.semo`.
- Ajuste en vivo de la intensidad emocional con un deslizador (`intensity` de 1.0 a 2.0).
- Síntesis multilingüe cruzada: un mismo paquete `.svoice` v2 preserva la identidad del hablante en coreano, inglés, japonés y chino.
- Clasificación de emociones en 18 clases mediante la cabeza JEV entrenada conjuntamente.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Clonación de voz para audiolibros y narración: con 3 segundos de referencia se genera un `.svoice` v2 de 12,9 KB y se sintetiza texto largo a 48 kHz con control de emoción, adecuado para narrativa con cambios de tono entre escenas.
- Doblaje multilingüe: un mismo paquete de voz permite generar la misma voz en coreano, inglés, japonés y chino, útil para localización de contenido sin regrabar con actores distintos.
- Asistentes de voz y agentes conversacionales: la síntesis a 48 kHz con emociones ajustables en tiempo de ejecución permite respuestas con tono adecuado (neutro, entusiasta, susurro) según el contexto de la conversación.
- Atención al cliente automatizada: el control de tono (por ejemplo, `[neutral]` o `[sad]`) permite adaptar la respuesta al estado emocional detectado en la conversación, manteniendo la identidad de marca con una voz consistente.
- Videojuegos y personajes interactivos: las 17 emociones y el deslizador de intensidad permiten variar la expresividad de un mismo personaje en tiempo real sin reentrenar el modelo.
- Accesibilidad y lectura de texto: conversión de texto a voz natural a 48 kHz con voces personalizadas para usuarios con dificultades de lectura, con tono ajustable según el contenido.
- Generación de contenido para redes y publicidad: producción rápida de locuciones expresivas en varios idiomas con una sola voz de referencia y control fino de la intensidad emocional.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Frecuencia de muestreo de salida | 48.000 Hz (AudioVAE V2) |
| Velocidad de síntesis | RTF 0,264 (3,8x tiempo real) en RTX PRO 6000 con PyTorch eager |
| Parámetros entrenables del plugin | 9,0M FP32 (VoxCPM2 100% congelado) |
| Pérdida de flow matching en validación (`val_diff`) | 0,7271 |
| Precisión de la cabeza JEV de 18 clases en validación | 100,0% |
| Tamaño del paquete `.svoice` v2 | ~12,9 KB (JSON sin pickle + SHA-256) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MOS, WER) en la información disponible.

## Requisitos de hardware

- El plugin añade solo 9,0M parámetros FP32, por lo que el requisito dominante es el modelo base VoxCPM2 de 2,38B.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base y de la cuantización empleada.
- GPU de referencia en las métricas publicadas: RTX PRO 6000, con RTF 0,264 (3,8x tiempo real) en PyTorch eager.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible en la información proporcionada.
- Opciones de despliegue: el quickstart usa un runtime Python propio (`runtime.SchiftVoiceVoxCPM2`) con `soundfile`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0,264 en RTX PRO 6000; no se proporcionan otras cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Schift-Voice-VoxCPM2-Emo (plugin sobre VoxCPM2) | 9,0M entrenables + 2,38B congelados | no disponible | RTF 0,264; 48 kHz; 100% en clasificación JEV 18 clases | Apache 2.0 | Hugging Face (schift-io/schift-voice-voxcpm2-emo) |
| openbmb/VoxCPM2 (modelo base) | 2,38B | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face (openbmb/VoxCPM2) |
| Otros TTS expresivos de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- El plugin no es un modelo TTS autónomo: requiere el modelo base openbmb/VoxCPM2 y su runtime para funcionar.
- La precisión del 100,0% de la cabeza JEV corresponde a validación retenida del autor; no hay evaluación independiente publicada.
- Solo se soportan cuatro idiomas (ko, en, ja, zh); no se documenta cobertura de otros idiomas.
- El formato `.svoice` v2 almacena latentes de voz derivados de audio real; su uso para suplantación de identidad o deepfakes exige controles de consentimiento y cumplimiento normativo.
- No se documentan sesgos conocidos, tasas de alucinación ni comportamiento fuera de los idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base VoxCPM2 también debe cumplir su propia licencia Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni soporte de la comunidad.
- No se documentan integraciones con frameworks de despliegue estándar (vLLM, TGI, Ollama), lo que puede complicar su puesta en producción.

## Enlaces

- Hugging Face: https://huggingface.co/schift-io/schift-voice-voxcpm2-emo
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Muestras de audio: https://huggingface.co/schift-io/schift-voice-voxcpm2-emo/resolve/main/samples/gt_ko_3s.wav (y archivos `d_neutral.wav`, `d_excited.wav`, `d_laughs.wav`, `d_whispers.wav`, `d_angry.wav`, `d_sad.wav`, `d_en_exc.wav`, `d_ja_exc.wav` en la misma ruta)
- No se han encontrado papers, blogs ni repositorios adicionales en la información proporcionada.
