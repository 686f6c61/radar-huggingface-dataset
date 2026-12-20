# QAQ0721/whisper-large-v2-translate-zh-asmr-v1.0-ct2

## Resumen

whisper-large-v2-translate-zh-asmr-v1.0-ct2 es un paquete de pesos de Whisper large-v2 convertidos a CTranslate2 y ajustados mediante LoRA para traduccion directa de voz en japones a subtitulos en chino simplificado. Lo publica el usuario QAQ0721 y deriva del modelo chickenrice0721/whisper-large-v2-translate-zh-v0.2-st, que actua como base no oficial del proyecto.

El modelo no es un directorio completo de Transformers: se distribuye como un unico archivo `model.bin` (3 086 913 037 bytes) pensado para la aplicacion Faster-Whisper-ASMR-Studio, que descarga el resto de configuracion y ficheros de tokenizacion. Su objetivo es la transcripcion y traduccion simultanea de audio japones, con enfasis en contenido ASMR, hacia subtitulos en chino simplificado.

Es relevante porque cubre un nicho poco atendido: la traduccion directa ja->zh con Whisper en formato CTranslate2, un runtime de inferencia optimizado para CPU y GPU que reduce el coste de despliegue frente a PyTorch. La licencia Apache-2.0 permite uso comercial, aunque el autor declara que no lo utiliza comercialmente por decision personal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para reconocimiento y traduccion de voz), convertido a CTranslate2 |
| Parametros totales | no disponible (la arquitectura base Whisper large-v2 tiene aproximadamente 1550 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper, no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (formato CTranslate2; el fichero es `model.bin` de 3,09 GB) |
| Idiomas soportados | japones (ja) como entrada, chino simplificado (zh) como salida |
| Licencia | Apache-2.0 |
| Formato de pesos | CTranslate2 (`model.bin`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Whisper large-v2, un transformer encoder-decoder disenado para tareas de reconocimiento automatico del habla y traduccion de voz. Sobre los pesos de chickenrice0721/whisper-large-v2-translate-zh-v0.2-st se aplico un ajuste fino con LoRA, tras el cual los adaptadores se fusionaron con los pesos base y el resultado se convirtio a CTranslate2. El autor indica que el `model.bin` resultante ya incorpora esos cambios y que no corresponde a los pesos originales del upstream.

No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni hiperparametros del ajuste LoRA. El autor declara explicitamente que no se incluyen muestras de entrenamiento, audio de evaluacion, subtitulos, anotaciones, registros ni configuraciones privadas. Tampoco se detalla ninguna innovacion tecnica adicional mas alla de la fusion LoRA y la conversion a CTranslate2.

## Capacidades

- Traduccion directa de voz en japones a subtitulos en chino simplificado.
- Procesamiento de la primera pista de audio de ficheros de audio o video.
- Generacion de subtitulos en texto plano (no procesa texto incrustado en la imagen).
- Inferencia optimizada mediante CTranslate2, compatible con el ecosistema Faster-Whisper.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio bidireccional.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Traduccion de contenido ASMR japones a subtitulos en chino: el modelo esta ajustado especificamente para este dominio y puede generar subtitulos sincronizados a partir de la pista de audio, integrándose en el flujo de Faster-Whisper-ASMR-Studio.
- Localizacion de videos cortos para plataformas de video: permite obtener subtitulos en chino simplificado de material audiovisual japones sin pasar por una etapa intermedia de transcripcion y traduccion separadas.
- Generacion de subtitulos para archivos de audio de larga duracion: al ejecutarse sobre CTranslate2, la inferencia puede segmentarse por fragmentos y desplegarse en servidores con CPU o GPU moderadas.
- Creacion de archivos de subtitulos para consumo personal o archivo: util para usuarios que quieren entender audio japones sin dominar el idioma, con la advertencia de revisar contenidos importantes.
- Pipeline de postproduccion de audio: integrable en herramientas que extraen la primera pista de audio de un video y aplican el modelo para producir un fichero de subtitulos.
- Prototipado de aplicaciones de traduccion de voz ja->zh: el formato CTranslate2 facilita el despliegue en servicios ligeros y la comparacion con otros modelos Whisper.
- Evaluacion comparativa de modelos Whisper ajustados al dominio ASMR: sirve como punto de referencia para medir el efecto del ajuste LoRA en traduccion ja->zh.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El fichero de pesos ocupa 3 086 913 037 bytes (aproximadamente 3,09 GB), lo que condiciona la VRAM/RAM necesaria para cargarlo.
- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del fichero sugiere un consumo en torno a 3-4 GB en precision del fichero, sin dato confirmado.
- GPU recomendadas: no disponible; al estar en formato CTranslate2 puede ejecutarse en GPU NVIDIA con soporte CUDA y tambien en CPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada; el tamano del fichero es compatible con tarjetas de 8 GB o superiores, pero no hay dato oficial.
- Opciones de despliegue: CTranslate2 y Faster-Whisper; la aplicacion asociada es Faster-Whisper-ASMR-Studio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v2-translate-zh-asmr-v1.0-ct2 | no disponible (base Whisper large-v2) | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face (QAQ0721) |
| chickenrice0721/whisper-large-v2-translate-zh-v0.2-st | no disponible | no disponible | sin benchmarks publicados | no disponible en la ficha | Hugging Face (modelo base) |
| Whisper large-v2 original | aproximadamente 1550 M (dato externo no confirmado) | ventana de audio de 30 s (dato externo no confirmado) | benchmarks publicados por OpenAI (no incluidos aqui) | MIT (dato externo no confirmado) | Hugging Face / OpenAI |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo no es un directorio completo de Transformers: requiere la aplicacion Faster-Whisper-ASMR-Studio u otra que aporte configuracion y tokenizador.
- El nombre del fichero debe mantenerse como `model.bin`; la aplicacion verifica longitud y SHA-256 antes de usarlo.
- Audio de bajo volumen, voces superpuestas o ruido de fondo intenso pueden provocar traducciones erroneas, omisiones o dialogos inexistentes.
- No procesa texto incrustado en la imagen del video.
- El modelo esta orientado a japones como entrada y chino simplificado como salida; no se documenta soporte para otros idiomas.
- El autor no publica datos de entrenamiento, evaluacion ni anotaciones, lo que limita la reproducibilidad y la evaluacion independiente.
- La licencia Apache-2.0 permite uso comercial, pero la redistribucion debe cumplir la clausula 4 (adjuntar licencia, conservar avisos, indicar modificaciones y propagar el NOTICE aplicable).
- La licencia del modelo no otorga derechos sobre los datos de entrenamiento ni sobre material de terceros.
- El software asociado tiene licencia MIT propia, que no se aplica al modelo.
- Riesgo de alucinacion en pasajes ambiguos o con ruido, segun advierte el propio autor.
- No se han publicado benchmarks que permitan estimar la calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QAQ0721/whisper-large-v2-translate-zh-asmr-v1.0-ct2
- Modelo base: https://huggingface.co/chickenrice0721/whisper-large-v2-translate-zh-v0.2-st
- Aplicacion asociada: https://github.com/qwq767/Faster-Whisper-ASMR-Studio
- Licencia: https://huggingface.co/QAQ0721/whisper-large-v2-translate-zh-asmr-v1.0-ct2/blob/main/LICENSE
- Licencia upstream: https://huggingface.co/QAQ0721/whisper-large-v2-translate-zh-asmr-v1.0-ct2/blob/main/Apache-2.0.txt
- NOTICE: https://huggingface.co/QAQ0721/whisper-large-v2-translate-zh-asmr-v1.0-ct2/blob/main/NOTICE
- Sumas SHA-256: https://huggingface.co/QAQ0721/whisper-large-v2-translate-zh-asmr-v1.0-ct2/blob/main/SHA256SUMS.txt
