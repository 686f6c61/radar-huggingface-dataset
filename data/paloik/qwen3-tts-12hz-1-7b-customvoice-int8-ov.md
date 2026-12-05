# paloik/Qwen3-TTS-12Hz-1.7B-CustomVoice-int8-ov

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice-int8-ov es una conversión a OpenVINO Intermediate Representation (IR) del modelo de síntesis de voz Qwen3-TTS-12Hz-1.7B-CustomVoice, desarrollado originalmente por el equipo Qwen de Alibaba Cloud y adaptado por el usuario paloik. El modelo original es un sistema text-to-speech (TTS) de 1.700 millones de parámetros que transforma texto en audio con soporte para clonación de voz, control de estilo y emoción mediante instrucciones en lenguaje natural. Esta versión concreta aplica una compresión de pesos mixta (INT4/INT8/FP16) mediante NNCF para ejecutarse sobre CPUs Intel, GPUs Intel Arc (integradas y discretas) y procesadores Intel Core Ultra.

La relevancia de esta ficha radica en que la cuantización uniforme de modelos TTS suele degradar la calidad del vocoder, introduciendo artefactos metálicos o robóticos. Esta conversión emplea una estrategia selectiva: el backbone Talker se comprime a INT4 asimétrico (con respaldo INT8), el predictor acústico a INT8 asimétrico, y el vocoder, el codificador de hablante y los embeddings se mantienen en FP16 sin cuantizar. El resultado es un paquete de aproximadamente 2,76 GB de pesos que preserva la fidelidad del audio y la precisión de la clonación de voz.

El modelo soporta diez idiomas (inglés, chino, alemán, japonés, coreano, francés, español, italiano, portugués y ruso), nueve perfiles de hablante predefinidos y control de estilo mediante el parámetro `instruct`. Se distribuye bajo licencia Apache-2.0, lo que permite uso comercial con las debidas atribuciones al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en LLM (Talker backbone + Code Predictor + vocoder), tokenizador de audio Qwen3-TTS-Tokenizer-12Hz |
| Parametros totales | 1.700 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4_ASYM (group_size=128, ratio=0.9) en Talker; INT8_ASYM en Code Predictor; FP16 sin cuantizar en vocoder, encoder y embeddings |
| Idiomas soportados | en, zh, de, ja, ko, fr, es, it, pt, ru (10 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (.xml + .bin); tamano total aproximado de 2,76 GB |
| Modelo base | Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice |
| Pipeline | text-to-speech |
| Libreria | openvino / openvino-genai / optimum-intel |

## Arquitectura y entrenamiento

El modelo original Qwen3-TTS-12Hz-1.7B-CustomVoice sigue una arquitectura de síntesis de voz basada en un backbone tipo LLM (Talker) que genera tokens acústicos a una tasa de 12 Hz, los cuales son decodificados por un vocoder (codec_decoder) para producir la forma de onda final. El sistema incluye un codificador de hablante (speaker encoder) para clonación de voz y un tokenizador de audio integrado (Qwen3-TTS-Tokenizer-12Hz). La variante CustomVoice incorpora nueve perfiles de hablante predefinidos y permite control de estilo y emoción mediante instrucciones en lenguaje natural.

La conversión de paloik no modifica la arquitectura, sino que aplica compresión de pesos selectiva con NNCF. El backbone Talker se cuantiza a INT4 asimétrico con group_size=128 y ratio=0.9, usando el criterio WEIGHT_QUANTIZATION_ERROR y un respaldo INT8 para capas sensibles. El Code Predictor se comprime a INT8 asimétrico por canal. El vocoder, el codificador de hablante, el tokenizador de audio y todos los embeddings se mantienen en FP16 sin cuantizar para preservar la fidelidad de alta frecuencia y la fase de la señal de audio. No se dispone de información sobre los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) en diez idiomas: inglés, chino, alemán, japonés, coreano, francés, español, italiano, portugués y ruso.
- Clonación de voz mediante codificador de hablante dedicado en FP16.
- Nueve perfiles de hablante integrados: Vivian, Serena, Uncle_Fu, Dylan, Eric, Ryan, Aiden, Ono_Anna y Sohee.
- Control de estilo y emoción mediante instrucciones en lenguaje natural (parámetro `instruct`).
- Tokenización de audio integrada a 12 Hz (Qwen3-TTS-Tokenizer-12Hz).
- Ejecución sobre CPUs Intel, GPUs Intel Arc (integradas y discretas) y procesadores Intel Core Ultra mediante OpenVINO.
- Soporte de caché de kernels compilados (`CACHE_DIR`) para arranques casi instantáneos tras la primera ejecución.
- No se dispone de información sobre soporte de tool calling, agentes o razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- **Atención al cliente automatizada:** el modelo puede generar respuestas de voz naturales en español, inglés y otros ocho idiomas, con control de emoción mediante `instruct` para adaptar el tono (empático, formal, neutro) según el contexto de la conversación.
- **Locución y doblaje de contenido multimedia:** con nueve perfiles de hablante y clonación de voz, se puede generar narración para vídeos, audiolibros o pódcast en múltiples idiomas, manteniendo una voz consistente a lo largo de series largas.
- **Accesibilidad y lectura de textos:** integración en aplicaciones de lectura de pantalla o asistentes de accesibilidad que conviertan texto en audio en tiempo real sobre hardware Intel sin GPU dedicada, gracias a la compresión INT4 del backbone.
- **Generación de voces para asistentes virtuales embebidos:** despliegue en dispositivos con Intel Core Ultra o GPUs Arc integradas para asistentes de voz locales, sin dependencia de la nube, con un paquete de pesos de aproximadamente 2,76 GB.
- **Creación de contenido para redes sociales y publicidad:** generación rápida de voces en off en varios idiomas con control de estilo, útil para prototipado de anuncios o vídeos cortos donde se requiere variar el tono y la emoción.
- **Investigación en síntesis de voz y evaluación de cuantización:** el modelo sirve como referencia para estudiar el impacto de la cuantización mixta en la calidad percibida de TTS, comparando la salida INT4/INT8/FP16 frente al modelo original en FP16.
- **Localización de productos de software:** generación de pistas de audio localizadas en diez idiomas para tutoriales, demos o material formativo, usando el mismo perfil de hablante para mantener coherencia de marca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM/RAM estimada:** el paquete de pesos ocupa aproximadamente 2,76 GB en disco; en memoria, la inferencia requiere espacio adicional para activaciones y caché de kernels. Se estima un consumo de memoria en el rango de 3 a 5 GB, aunque no se dispone de cifras oficiales.
- **GPU recomendadas:** Intel Arc discretas (por ejemplo, Arc A770, Arc B580) e integradas (Arc iGPU en procesadores Core Ultra). El modelo está optimizado específicamente para hardware Intel mediante OpenVINO.
- **Compatibilidad con GPU de consumo:** sí, cabe en GPUs Intel Arc de consumo y en iGPUs de procesadores Intel Core Ultra. No está diseñado para GPUs NVIDIA o AMD en esta conversión concreta (requeriría otras herramientas).
- **Opciones de despliegue:** OpenVINO GenAI (`ov_genai.Text2SpeechPipeline`) y Optimum Intel (`OVModelForTextToSpeechSeq2Seq`). Se recomienda configurar `CACHE_DIR` para cachear kernels compilados y `INFERENCE_PRECISION_HINT: f16`.
- **Dispositivos soportados:** `GPU`, `CPU` o `AUTO` como target device en OpenVINO.
- **Latencia y throughput:** no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice-int8-ov (esta ficha) | 1,7 B | 10 | Mixta INT4/INT8/FP16 | Apache-2.0 | Intel CPU/Arc/Core Ultra |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (original) | 1,7 B | 10 | FP16/BF16 | Apache-2.0 | GPU generica (CUDA, etc.) |
| Otras conversiones OpenVINO de TTS | no disponible | no disponible | no disponible | no disponible | Intel |

La comparativa se limita al modelo original y a esta conversión, ya que no se dispone de información sobre otras alternativas TTS comparables en la documentación proporcionada.

## Limitaciones y advertencias

- **Riesgo de uso indebido de clonación de voz:** el modelo permite clonar voces; es imprescindible obtener permiso explícito de la persona cuya voz se clona y cumplir la legislación sobre medios sintéticos.
- **Sesgos:** no se dispone de información sobre sesgos específicos del modelo original ni de esta conversión.
- **Alucinación en TTS:** aunque el concepto de alucinación es menos directo que en LLM de texto, el modelo puede producir prosodia incorrecta, pronunciación errónea o artefactos en textos fuera de distribución o con caracteres especiales.
- **Cobertura idiomática:** aunque se listan diez idiomas, la calidad puede variar entre ellos; no se dispone de métricas por idioma.
- **Restricciones de licencia:** Apache-2.0 permite uso comercial, pero deben conservarse las atribuciones al modelo original de Qwen Team (Alibaba Cloud) y a esta conversión.
- **Dependencia de hardware Intel:** esta conversión está optimizada para OpenVINO y hardware Intel; en GPUs NVIDIA o AMD requeriría otras herramientas de despliegue.
- **Contexto:** no se dispone de información sobre la longitud máxima de texto de entrada soportada.
- **Caveat de producción:** la cuantización INT4 del backbone puede introducir degradaciones sutiles en la naturalidad de la voz frente al modelo original en FP16; se recomienda evaluar la calidad perceptual antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/paloik/Qwen3-TTS-12Hz-1.7B-CustomVoice-int8-ov
- Modelo original: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Repositorio oficial de Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
- OpenVINO GenAI: no disponible en la información proporcionada
- Optimum Intel: no disponible en la información proporcionada
