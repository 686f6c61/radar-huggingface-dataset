# willwade/qwen3-tts-gguf

## Resumen

Qwen3-TTS GGUF es una conversión al formato GGUF de la familia de modelos text-to-speech Qwen3-TTS de Alibaba Qwen, publicada por el usuario willwade. El repositorio empaqueta cuatro artefactos: los checkpoints TTS de 0,6B y 1,7B parámetros en precisión f16, una variante de 1,7B orientada a diseño de voz (voice design) y el tokenizador/vocoder de audio a 12 Hz. El objetivo es permitir la inferencia local de un sistema TTS con clonación de voz y diseño de voz sin depender de los pesos originales en safetensors.

La relevancia de esta ficha radica en que traslada un modelo TTS multilingüe de última generación al ecosistema GGUF, lo que habilita su ejecución en runtimes ligeros como qwen3-tts.cpp y en el motor `qwen3-local` de la librería rust-tts-wrapper. Frente a soluciones TTS propietarias en la nube, esta conversión ofrece pesos abiertos bajo licencia Apache-2.0 y despliegue en hardware de consumo.

El modelo base de 0,6B declara 914.643.008 parámetros reales según los safetensors del checkpoint original. La familia cubre diez idiomas (chino, inglés, japonés, coreano, alemán, francés, ruso, español, italiano y portugués) y se distribuye como pesos GGUF listos para el runtime, sin fine-tuning adicional respecto a los checkpoints de Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer TTS con tokenizador de audio a 12 Hz (familia Qwen3-TTS); arquitectura interna detallada no disponible |
| Parámetros totales | 914.643.008 (variante 0,6B); variantes 1,7B y 1,7B VoiceDesign también incluidas |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16 (ficheros publicados); el README menciona q8_0 como alternativa esperada por el runtime |
| Idiomas soportados | zh, en, ja, ko, de, fr, ru, es, it, pt |
| Licencia | Apache-2.0 (pesos); tooling de conversión MIT |
| Formato de pesos | GGUF (safetensors en los checkpoints originales) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de la familia Qwen3-TTS de Alibaba Qwen, con un transformer TTS acoplado a un tokenizador/vocoder de audio a 12 Hz. El repositorio incluye por separado el transformer TTS con su encoder de hablante y el tokenizador de audio, lo que sugiere una separación entre la generación de tokens de audio y su decodificación a forma de onda. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO.

La conversión se realizó con los scripts propios de qwen3-tts.cpp (`convert_tts_to_gguf.py` y `convert_tokenizer_to_gguf.py`) a partir de los checkpoints oficiales, sin fine-tuning posterior. El repositorio publica checksums SHA-256 de cada fichero para verificar la integridad de la conversión. La variante VoiceDesign de 1,7B apunta a una capacidad de diseño de voz a partir de descripciones, aunque la model card no detalla el mecanismo técnico.

## Capacidades

- Síntesis de voz (text-to-speech) en diez idiomas: chino, inglés, japonés, coreano, alemán, francés, ruso, español, italiano y portugués.
- Clonación de voz a partir de muestras de referencia (voice cloning), según las etiquetas del repositorio.
- Diseño de voz (voice design) mediante la variante específica de 1,7B, que permite generar voces a partir de descripciones.
- Generación de audio a 12 Hz mediante el tokenizador/vocoder incluido.
- Dos tamaños de modelo (0,6B y 1,7B) para equilibrar calidad y requisitos de cómputo.
- Integración con el runtime qwen3-tts.cpp y con el motor `qwen3-local` de rust-tts-wrapper.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible (no es un modelo de propósito general).

## Casos de uso

- Audiolibros y narración automatizada: el modelo de 1,7B permite generar narraciones multilingües con voces consistentes, y la variante VoiceDesign facilita crear voces diferenciadas por personaje sin muestras previas.
- Doblaje y localización de contenidos: con soporte para diez idiomas, se puede sintetizar la misma locución en español, inglés, francés o alemán, manteniendo el estilo de voz mediante clonación a partir de una muestra.
- Asistentes de voz locales y privados: al ejecutarse en formato GGUF con runtimes ligeros, permite desplegar TTS en el dispositivo sin enviar texto a servicios en la nube, adecuado para entornos con requisitos de privacidad.
- Accesibilidad y lectores de pantalla: el modelo de 0,6B, con menor coste computacional, puede integrarse en aplicaciones de lectura de texto a voz en tiempo real para usuarios con discapacidad visual.
- Generación de voces para vídeos y pódcast: la clonación de voz permite producir locuciones con una voz de marca coherente a partir de una muestra corta, reduciendo la dependencia de estudios de grabación.
- Pruebas de concepto y prototipado de interfaces conversacionales: el motor `qwen3-local` de rust-tts-wrapper permite integrar el modelo en aplicaciones Rust con una configuración mínima (`modelsDir` apuntando a la carpeta de ficheros GGUF).
- Sistemas de respuesta de voz interactiva (IVR): la baja latencia esperada del modelo de 0,6B en hardware de consumo lo hace apto para respuestas habladas en centralitas telefónicas o chatbots de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero de 0,6B en f16 ocupa 3,6 GB; el de 1,7B en f16 ocupa 3,7 GB; el tokenizador ocupa 325 MB. Para inferencia se necesitan ambos ficheros (modelo + tokenizador), por lo que el mínimo práctico ronda los 4 GB para la variante de 0,6B y los 4,1 GB para la de 1,7B.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cualquier GPU con 6-8 GB de VRAM debería alojar las variantes en f16; una cuantización q8_0 reduciría aún más el requisito.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 6 GB o más de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070), aunque no se confirma en la model card.
- Opciones de despliegue: qwen3-tts.cpp (runtime de referencia) y rust-tts-wrapper con el motor `qwen3-local`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-TTS GGUF (esta ficha) | 0,6B / 1,7B | 10 | Apache-2.0 | GGUF | Conversión comunitaria; runtime qwen3-tts.cpp |
| Qwen3-TTS (original, Alibaba Qwen) | 0,6B / 1,7B | 10 | Apache-2.0 | safetensors | Pesos oficiales; ecosistema de inferencia más amplio |
| Alternativas TTS abiertas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

La comparación con otros modelos TTS abiertos (por ejemplo, de las familias Coqui, Bark o XTTS) no se incluye porque la información proporcionada no contiene sus especificaciones verificadas.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, robustez o calidad perceptual en la información disponible; la calidad de la clonación de voz puede degradarse con muestras de referencia ruidosas o muy cortas.
- Riesgo de uso indebido de la clonación de voz: la licencia Apache-2.0 no impone restricciones de uso, por lo que la responsabilidad ética y legal recae en el desplegador (suplantación de identidad, deepfakes).
- La model card no documenta el contexto máximo ni el comportamiento con textos largos; se desconoce si fragmenta o trunca entradas extensas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una conversión reciente y poco validada por la comunidad.
- El soporte está limitado al runtime qwen3-tts.cpp y a rust-tts-wrapper; no hay integración documentada con llama.cpp, Ollama o vLLM, lo que reduce las opciones de despliegue estándar.
- La variante VoiceDesign solo está disponible en 1,7B; la de 0,6B no ofrece diseño de voz.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene atribuir a Alibaba Qwen los pesos y a los autores de qwen3-tts.cpp la conversión, tal como indica la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/willwade/qwen3-tts-gguf
- Runtime qwen3-tts.cpp: https://github.com/predict-woo/qwen3-tts.cpp
- rust-tts-wrapper: https://github.com/AACTools/rust-tts-wrapper
- Checkpoints originales de Qwen3-TTS: https://huggingface.co/Qwen
- Modelo base 0,6B: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Modelo base 1,7B: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Modelo base 1,7B VoiceDesign: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Tokenizador 12 Hz: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
