# ZDisket/qwen3-tts-pny-vulkan

## Resumen

qwen3-tts-pny-vulkan es un paquete de pesos pre-exportados para inferencia de un modelo de síntesis de voz (text-to-speech) basado en Qwen3-TTS-12Hz-0.6B-Base, afinado por el autor del repositorio (ZDisket). No se trata de un modelo entrenado desde cero, sino de una conversión de pesos a formatos optimizados para dos backends concretos: Vulkan (GPU) y SIMD nativo en CPU (AVX-512 / AVX2). El paquete incluye el Talker, el Code Predictor, el condicionamiento y el decodificador BigVGAN del tokenizador de voz a 12 Hz, con salida a 24 kHz.

El modelo base subyacente es un sistema TTS autorregresivo de la familia Qwen3-TTS con aproximadamente 0,6 mil millones de parámetros, que genera tokens de voz a 12 Hz y los reconstruye mediante un decodificador neuronal. La variante afinada incorpora 44 altavoces (33 MLP, 10 TF2 y un Announcer), condicionamiento por 11 emociones más energía continua mediante AdaRMSNorm, y corresponde al checkpoint de la época 3 (`checkpoint-best`).

Su relevancia es práctica: ofrece pesos listos para ejecutar en hardware heterogéneo sin necesidad de conversión adicional, con una variante FP16 de 1,8 GB y una INT8 de 925 MB, lo que facilita el despliegue en GPU de consumo o incluso en CPU. La información disponible es escasa en cuanto a arquitectura detallada, datos de entrenamiento y benchmarks, por lo que varios apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS autorregresivo basado en Qwen3-TTS-12Hz (Talker + Code Predictor + decodificador BigVGAN) |
| Parámetros totales | ~0,6 mil millones (modelo base Qwen3-TTS-12Hz-0.6B-Base) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (Talker + Code Predictor + Conditioning) e INT8 per-row |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.bin` + `.tsv` propietarios del runtime `qwen3-tts` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El sistema sigue el esquema de Qwen3-TTS a 12 Hz: un componente Talker genera tokens de voz discretos a 12 Hz, un Code Predictor refina la secuencia de códigos y un decodificador BigVGAN (FP32, 410 MB) reconstruye la forma de onda a 24 kHz. El condicionamiento se aplica mediante AdaRMSNorm con 11 emociones discretas más un valor de energía continuo, y la tabla de 44 altavoces está embebida en el tokenizer de texto (BPE). El checkpoint exportado corresponde a la época 3 (`checkpoint-best`) de un ajuste fino sobre Qwen3-TTS-12Hz-0.6B-Base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable de este repositorio no está en el entrenamiento, sino en la exportación: pesos preconvertidos a FP16 e INT8 per-row con metadatos `.tsv` para carga directa en el runtime `qwen3-tts`, con soporte de backend Vulkan y kernels SIMD nativos en CPU (AVX-512 / AVX2).

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto con salida WAV a 24 kHz.
- Selección de altavoz entre 44 voces predefinidas (33 MLP, 10 TF2 y Announcer).
- Condicionamiento emocional con 11 emociones discretas (por ejemplo Happy, Angry).
- Control continuo de energía mediante el parámetro `--energy` (valores como 0.8 o 0.9 en los ejemplos).
- Inferencia en GPU mediante Vulkan y en CPU mediante SIMD nativo (AVX-512 / AVX2), sin requerir Vulkan en este último caso.
- Dos niveles de precisión seleccionables en tiempo de ejecución (`--weights fp16` o `--weights int8`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Generación de locuciones para vídeo y pódcast: el modelo permite elegir entre 44 voces y ajustar emoción y energía, lo que encaja en flujos de producción de audio donde se necesita variación expresiva sin regrabar.
- Audiolibros y narración: la voz Announcer junto con el control de energía permite modular la intensidad narrativa en pasajes concretos.
- Sistemas de anuncios y avisos dinámicos: la variante INT8 en CPU (925 MB) posibilita ejecutar el TTS en servidores sin GPU, generando avisos con emoción configurable (por ejemplo, tono de alerta).
- Prototipado e investigación en TTS: al estar los pesos preexportados, un investigador puede evaluar el modelo base afinado sin pasar por un pipeline de conversión.
- Integración en aplicaciones de escritorio o edge: el backend Vulkan y los kernels AVX2/AVX-512 permiten desplegar síntesis de voz en equipos de consumo sin dependencias de CUDA.
- Pruebas A/B de voces y estilos: la tabla de altavoces embebida y el condicionamiento emocional facilitan comparar variantes de una misma frase con distintos parámetros.
- Generación de diálogos para videojuegos o demos: la combinación de altavoz, emoción y energía permite producir líneas de personaje diferenciadas a partir de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; como referencia, los pesos FP16 ocupan 1,8 GB y los INT8 925 MB, a los que se suman 410 MB del decodificador FP32, por lo que la huella de pesos ronda los 2,2 GB en FP16 y 1,3 GB en INT8, más overhead del runtime.
- GPU recomendadas: no disponible; el backend es Vulkan, por lo que cualquier GPU con soporte Vulkan podría ejecutarlo, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- CPU: requiere AVX2 o AVX-512 para la ruta nativa SIMD; no se indica el rendimiento esperado.
- Cabe en GPU de consumo: probablemente sí por tamaño de pesos, pero no se confirma en la información disponible.
- Opciones de despliegue: runtime propio `qwen3-tts` con `--device` y `--weights`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La licencia no está indicada, por lo que no se puede confirmar el uso comercial; es imprescindible verificar los términos del modelo base Qwen3-TTS antes de producción.
- No se especifican los idiomas soportados; el ejemplo de uso está en inglés y no hay evidencia de cobertura multilingüe.
- Al ser un modelo TTS, existe riesgo de uso indebido para suplantación de voz; no se documentan mecanismos de marca de agua o mitigación.
- El formato de pesos es propietario del runtime `qwen3-tts` (`.bin` + `.tsv`), lo que limita la portabilidad a otras herramientas.
- El repositorio tiene 0 descargas y 1 like, sin validación comunitaria ni benchmarks publicados; la calidad del ajuste fino no está contrastada.
- No hay información sobre sesgos de las 44 voces ni sobre el rango de emociones cubierto más allá de los ejemplos.
- El tamaño del repo (3,3 GB) incluye ambas precisiones y el decodificador; conviene seleccionar solo los ficheros necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/ZDisket/qwen3-tts-pny-vulkan
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
