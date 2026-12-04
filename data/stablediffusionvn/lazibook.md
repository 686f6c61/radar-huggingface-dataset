# StableDiffusionVN/lazibook

## Resumen

LaziBook es un repositorio agregador publicado por el usuario StableDiffusionVN que reúne los ficheros de modelos de terceros utilizados por la aplicación LaziBook, una app de texto a voz (TTS) orientada a ejecución en dispositivo (on-device). No se trata de un modelo entrenado por el autor del repositorio, sino de una colección de artefactos empaquetados para su distribución: modelos TTS (VieNeu-TTS v3 en variantes Turbo y Nano), tokenizadores de audio (MOSS Audio Tokenizer Nano), módulos de conversión grafema-fonema (sea-g2p, Phonon 31M), sintetizadores VITS y Matcha-TTS para chino e inglés, y modelos auxiliares de traducción (Hy-MT2 1.8B en GGUF de 1,25 bits) y TTS (Ming 3.0 TTS 0.5B en 4 bits y GGUF q8_0).

El dato de parámetros totales declarado en safetensors (1.791.080.448, es decir, unos 1,79 mil millones) corresponde al conjunto agregado del repositorio, no a un único modelo, ya que cada carpeta aloja pesos de modelos distintos con arquitecturas diferentes. El tamaño total del repositorio es de 3,6 GB y los pesos se distribuyen en formatos ONNX, safetensors y GGUF, lo que refleja el objetivo de despliegue multiplataforma en dispositivos con recursos limitados.

Su relevancia actual radica en que ejemplifica un patrón creciente: aplicaciones móviles que empaquetan pipelines TTS completos (codificador de audio, G2P, sintetizador y traductor) con licencias permisivas (Apache-2.0 y MIT en la mayoría de componentes) para funcionar sin conexión en vietnamita, chino e inglés. La licencia global se declara como "mixed" (other), ya que cada subcarpeta conserva la licencia de su modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: TTS neuronales (VieNeu-TTS v3 Turbo/Nano, Ming 3.0 TTS 0.5B), tokenizador de audio (MOSS Audio Tokenizer Nano), VITS (vits-zh-ll), Matcha-TTS con vocoder Vocos 16 kHz, G2P (sea-g2p, Phonon 31M) y traducción (Hy-MT2 1.8B) |
| Parámetros totales | 1.791.080.448 (agregado del repo en safetensors; no corresponde a un único modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (Ming 3.0 TTS 0.5B), GGUF q8_0 (Ming 3.0 TTS 0.5B), GGUF 1,25 bits (Hy-MT2 1.8B), cuantización de VieNeu-TTS v3 Turbo (nivel no especificado), ONNX (MOSS Audio Tokenizer Nano) |
| Idiomas soportados | vietnamita (vi), chino (zh), inglés (en) |
| Licencia | mixed / other (cada componente conserva su licencia: Apache-2.0, MIT o "see source") |
| Formato de pesos | safetensors, ONNX, GGUF |

## Arquitectura y entrenamiento

El repositorio no documenta un entrenamiento propio: agrupa artefactos de modelos ya entrenados por terceros. La composición técnica es un pipeline modular de TTS. VieNeu-TTS v3 (Turbo y Nano) actúa como sintetizador principal para vietnamita, con una variante Turbo cuantizada y una variante Nano orientada a menor huella. MOSS Audio Tokenizer Nano, en formato ONNX, proporciona la tokenización de audio necesaria para los códecs neuronales. La conversión texto-fonema se cubre con sea-g2p (para lenguas del sudeste asiático) y Phonon 31M para inglés, junto con voces asociadas.

Para chino e inglés se incluyen VITS (vits-zh-ll, procedente de sherpa-onnx) y Matcha-TTS zh-en con vocoder Vocos a 16 kHz, arquitecturas de síntesis no autorregresivas conocidas por su baja latencia. Ming 3.0 TTS 0.5B (de inclusionAI), en 4 bits y GGUF q8_0, añade un sintetizador adicional de 0,5 mil millones de parámetros. Hy-MT2 1.8B de Tencent, en GGUF de 1,25 bits, aporta traducción automática, presumiblemente para normalizar o traducir texto antes de la síntesis. No se dispone de información sobre volúmenes de datos de entrenamiento, composición del dataset ni uso de RLHF/DPO para ninguno de los componentes en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) en vietnamita, chino e inglés mediante varios motores intercambiables.
- Tokenización y decodificación de audio con MOSS Audio Tokenizer Nano (ONNX).
- Conversión grafema-fonema para vietnamita y otras lenguas del sudeste asiático (sea-g2p) e inglés (Phonon 31M).
- Síntesis no autorregresiva de baja latencia con VITS y Matcha-TTS + Vocos.
- Traducción automática con Hy-MT2 1.8B (GGUF de 1,25 bits), útil para pipelines multilingües.
- Ejecución on-device: formatos ONNX y GGUF pensados para inferencia local sin GPU dedicada.
- Soporte de cuantización agresiva (4 bits y 1,25 bits) para reducir huella de memoria.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada en la información disponible.

## Casos de uso

- Lectura de libros y documentos en voz alta: la app LaziBook usa VieNeu-TTS v3 para convertir texto en audio en vietnamita, con la variante Turbo cuantizada para mantener velocidad en dispositivos móviles.
- Traducción y síntesis combinadas: Hy-MT2 1.8B traduce el texto de origen y el resultado se pasa a Matcha-TTS o VITS para generar audio en chino o inglés, todo localmente.
- Aplicaciones de accesibilidad: conversión de texto a voz sin conexión para personas con discapacidad visual, aprovechando el pipeline on-device y los formatos ONNX/GGUF.
- Aprendizaje de idiomas: reproducción de pronunciación en vietnamita, chino e inglés usando sea-g2p y Phonon para una fonemización correcta antes de la síntesis.
- Asistentes de voz embebidos: integración de Ming 3.0 TTS 0.5B en 4 bits o GGUF q8_0 en dispositivos con poca memoria para respuestas habladas de baja latencia.
- Audiolibros multilingües: generación por lotes de narraciones en varios idiomas combinando los distintos motores TTS del repositorio según el idioma del texto.
- Prototipado de pipelines TTS: investigadores pueden evaluar y comparar VieNeu-TTS, Matcha-TTS y VITS dentro de un mismo paquete con licencias permisivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 3,6 GB; un pipeline TTS activo (VieNeu-TTS Nano o Ming 3.0 TTS 0.5B en 4 bits) puede ejecutarse con menos de 1 GB de memoria, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no se especifican; los formatos ONNX y GGUF permiten inferencia en CPU y en GPUs consumer.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más; los modelos cuantizados a 4 bits y 1,25 bits están diseñados para entornos de bajos recursos.
- Opciones de despliegue: ONNX Runtime (para los artefactos ONNX), llama.cpp u otros runners GGUF (para Ming 3.0 TTS y Hy-MT2), y sherpa-onnx para los modelos VITS y Matcha-TTS.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| LaziBook (agregado) | 1,79 B (total repo) | vi, zh, en | ONNX, safetensors, GGUF | mixed (Apache-2.0/MIT por componente) | Pipeline TTS on-device completo |
| VieNeu-TTS v3 Turbo (componente) | no disponible | vi | cuantizado | Apache-2.0 | TTS vietnamita de baja latencia |
| Ming 3.0 TTS 0.5B (componente) | 0,5 B | no disponible | 4 bits, GGUF q8_0 | MIT | TTS compacto |
| Hy-MT2 1.8B (componente) | 1,8 B | no disponible | GGUF 1,25 bits | Apache-2.0 | Traducción automática |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo único: los 1,79 B de parámetros son un agregado del repositorio y no deben interpretarse como el tamaño de un solo modelo.
- La licencia global es "mixed": el uso comercial requiere revisar la licencia de cada subcarpeta; algunos componentes (VITS Chinese, Matcha-TTS) remiten a "see source" sin licencia explícita.
- Cobertura lingüística limitada a vietnamita, chino e inglés; no hay soporte documentado para castellano.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de calidad de síntesis; el riesgo de pronunciación incorrecta existe en textos con nombres propios o dominios especializados.
- Los formatos cuantizados agresivamente (1,25 bits en Hy-MT2) pueden degradar la calidad de traducción frente a los pesos originales.
- No hay información sobre latencia, throughput ni requisitos mínimos verificados, lo que dificulta garantizar un rendimiento en producción.
- El repositorio tiene 0 likes y fue actualizado recientemente; no hay evidencia de mantenimiento a largo plazo ni de soporte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/StableDiffusionVN/lazibook
- VieNeu-TTS v3 Turbo: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- VieNeu-TTS v3 Nano: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Nano
- MOSS Audio Tokenizer Nano ONNX: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX
- sea-g2p: https://github.com/pnnbao97/sea-g2p
- Phonon 31M English: https://huggingface.co/gradium/phonon-31m-en
- Phonon voices: https://huggingface.co/gradium/phonon-voices
- sherpa-onnx (modelos VITS): https://github.com/k2-fsa/sherpa-onnx
- Matcha-TTS zh-en: https://modelscope.cn/models/dengcunqin/matcha_tts_zh_en_20251010
- Ming 3.0 TTS 0.5B 4-bit: https://huggingface.co/jorgepb96/Ming-3.0-tts-0.5B-4bit
- Ming 3.0 TTS 0.5B (original): https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B
- Hy-MT2 1.8B 1.25-bit GGUF: https://huggingface.co/tencent/Hy-MT2-1.8B-1.25Bit-GGUF
