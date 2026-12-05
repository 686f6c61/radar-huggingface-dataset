# Tree-AI-lab/tts-accent-ivoirien-noushi-franco-bete

## Resumen

El modelo `tts-accent-ivoirien-noushi-franco-bete` es un sistema de síntesis de voz (text-to-speech) desarrollado por Tree-AI-lab, un fine-tuning del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base de Alibaba. Está especializado en la reproducción de acentos y variantes del francés hablado en Costa de Marfil, concretamente el nouchi (jerga urbana marfileña) y el franco-beté (variante regional asociada al pueblo beté). El modelo resuelve un problema concreto: la escasez de sistemas TTS que reproduzcan fielmente las particularidades fonéticas, prosódicas y léxicas del francés de África Occidental, que difiere notablemente del francés metropolitano que dominan los modelos comerciales.

El modelo parte de una arquitectura TTS de 1.700 millones de parámetros con una frecuencia de muestreo de tokenización de 12 Hz, heredada del base de Qwen. El repositorio ocupa 48,5 GB, lo que sugiere la inclusión de pesos en precisión completa (probablemente fp32 o múltiples checkpoints), y se distribuye bajo la licencia propietaria `kouman-license-1.0`. El acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia radica en la cobertura de una lengua y una variante dialectal escasamente representadas en los sistemas TTS open source, con aplicaciones directas en accesibilidad, medios de comunicación locales, educación y preservación lingüística. Con 249 descargas y 1 like en el momento de la ficha, se trata de un modelo de nicho con una comunidad todavía incipiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS basada en transformer (derivada de Qwen3-TTS-12Hz), no disponible el detalle exacto |
| Parámetros totales | 1.700 millones (1.7B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | francés (fr), con acento marfileño: nouchi y franco-beté |
| Licencia | kouman-license-1.0 (propietaria, "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Qwen/Qwen3-TTS-12Hz-1.7B-Base, un sistema de síntesis de voz de la familia Qwen3-TTS. La denominación "12Hz" hace referencia a la frecuencia de tokenización temporal del códec de audio empleado por el modelo base, que opera a 12 tokens por segundo de audio. La arquitectura subyacente es un transformer de 1.700 millones de parámetros adaptado a la generación de tokens de audio, aunque la información disponible no detalla la composición exacta de capas, cabezas de atención ni el códec vocacional concreto.

En cuanto al entrenamiento, no se han publicado en la información disponible el número de tokens de audio utilizados, la composición del dataset (horas de audio, hablantes, dominios) ni si se aplicaron técnicas de RLHF o DPO. El fine-tuning se orienta específicamente a la adaptación acústica y prosódica al acento marfileño, lo que implica que el corpus de ajuste debió de contener muestras de habla en nouchi y franco-beté. No se dispone de detalles sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de las inherentes al modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) en francés con acento marfileño, específicamente en las variantes nouchi y franco-beté.
- Generación de audio a partir de texto con fidelidad fonética adaptada a las particularidades del francés de Costa de Marfil.
- Reproducción de prosodia y entonación regionales, diferenciándose del francés metropolitano estándar.
- Capacidad multilingüe limitada: el tag de idioma es únicamente `fr`; no se documenta soporte para otras lenguas.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje conversacional, sino un TTS).
- No se documentan capacidades de visión, audio de entrada ni modo thinking.

## Casos de uso

- **Locución para medios de comunicación locales**: el modelo puede generar voces en off para radios y televisiones de Costa de Marfil que emiten en nouchi o franco-beté, manteniendo la naturalidad acentual que los TTS comerciales no reproducen.
- **Accesibilidad para hablantes de variantes regionales**: conversión de texto a voz para personas con discapacidad visual que comprenden mejor el francés marfileño que el metropolitano, mejorando la comprensión auditiva.
- **Doblaje y subtitulado de contenido audiovisual**: generación de pistas de audio en nouchi para vídeos educativos, documentales o contenido de entretenimiento dirigido al público marfileño.
- **Educación y alfabetización**: creación de materiales audio en franco-beté para escuelas rurales donde esta variante es la lengua de instrucción oral, facilitando el aprendizaje de la lectura.
- **Preservación lingüística**: documentación y reproducción sintética de variantes del francés de África Occidental que corren riesgo de diluirse frente al francés estándar en medios digitales.
- **Asistentes de voz para atención al cliente**: integración en sistemas IVR o chatbots de voz de empresas marfileñas que quieran dirigirse a sus usuarios en su variante lingüística habitual, aumentando la cercanía y la tasa de comprensión.
- **Producción de audiolibros y pódcast**: generación de narraciones en nouchi para contenido de ficción o divulgación dirigido a audiencias jóvenes urbanas de Abiyán y otras ciudades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 1.700 millones de parámetros, en fp16 se requieren aproximadamente 3,4 GB solo para los pesos; en fp32, unos 6,8 GB. El repositorio de 48,5 GB sugiere que incluye pesos en precisión completa y posiblemente checkpoints adicionales, por lo que el espacio en disco necesario para la descarga completa es de al menos 48,5 GB.
- **GPU recomendadas**: una GPU consumer como la RTX 4090 (24 GB) o la RTX 3090 (24 GB) es suficiente para inferencia en fp16. Para fp32 se recomienda una A100 (40/80 GB) o H100, aunque no es estrictamente necesario.
- **Cabe en GPU consumer**: sí, en tarjetas con al menos 8 GB de VRAM en fp16 (RTX 3060 Ti, RTX 4060, etc.), siempre que se carguen los pesos en precisión reducida.
- **Opciones de despliegue**: no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible. Al ser un modelo TTS con arquitectura Qwen3-TTS, es probable que requiera el stack de inferencia propio de Qwen3-TTS, pero este dato no está confirmado.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Tree-AI-lab/tts-accent-ivoirien-noushi-franco-bete | 1.7B | no disponible | fr (nouchi, franco-beté) | kouman-license-1.0 | Gated |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1.7B | no disponible | multilingüe (no detallado) | no disponible | Público (presumiblemente) |
| Otros TTS open source para francés africano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas específicas de TTS para francés de África Occidental. El modelo base Qwen3-TTS-1.7B es la referencia directa, pero no se detallan sus métricas ni su licencia exacta en la información proporcionada.

## Limitaciones y advertencias

- **Acceso restringido**: el modelo es gated; es necesario aceptar las condiciones en Hugging Face y posiblemente solicitar aprobación al autor antes de descargarlo.
- **Licencia propietaria**: la `kouman-license-1.0` no es una licencia open source estándar; es imprescindible revisar sus términos antes de cualquier uso comercial, ya que puede imponer restricciones de atribución, redistribución o uso.
- **Idioma único**: solo se documenta francés; no hay soporte para otras lenguas, lo que limita su uso en contextos multilingües.
- **Riesgo de alucinación acústica**: como todo TTS, puede generar pronunciaciones incorrectas o prosodia artificial en palabras del nouchi no vistas durante el entrenamiento, especialmente en jerga muy reciente o préstamos de otras lenguas.
- **Sesgos de hablante**: el corpus de fine-tuning puede sobrerrepresentar ciertos registros (urbano, masculino, adulto) y producir voces menos naturales para otros perfiles.
- **Contexto y longitud de entrada**: no se ha publicado la longitud máxima de texto de entrada; textos largos pueden requerir segmentación manual.
- **Caveat para producción**: al ser un modelo de nicho con pocas descargas y sin benchmarks publicados, se recomienda una evaluación exhaustiva con muestras reales del dominio objetivo antes de desplegarlo en producción.
- **Tamaño del repositorio**: 48,5 GB pueden ser un inconveniente para entornos con almacenamiento limitado o para despliegues en edge.

## Enlaces

- [Hugging Face: Tree-AI-lab/tts-accent-ivoirien-noushi-franco-bete](https://huggingface.co/Tree-AI-lab/tts-accent-ivoirien-noushi-franco-bete)
- [Modelo base: Qwen/Qwen3-TTS-12Hz-1.7B-Base](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base)
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
