# quackpit/cutastic-models

## Resumen

Cutastic models es un repositorio de empaquetado que redistribuye el modelo de reconocimiento automático del habla Whisper large-v3-turbo de OpenAI, convertido a Core ML por Argmax para su uso con WhisperKit. El repositorio está publicado por el usuario quackpit y no introduce ningún entrenamiento ni ajuste propio: se limita a ofrecer los artefactos ya convertidos en un archivo con extensión `.aar` (`whisper-large-v3-turbo-1.aar`), con su hash SHA-256 documentado.

El interés práctico del repositorio es la distribución de un modelo de transcripción de alta calidad en formato Core ML, pensado para ejecutarse de forma local en dispositivos Apple (iOS, macOS) mediante WhisperKit y el runtime de Core ML, sin depender de servicios en la nube. Al estar basado en Whisper large-v3-turbo, hereda la arquitectura encoder-decoder de Whisper y la variante "turbo", que reduce el número de capas del decoder para acelerar la inferencia manteniendo una precisión cercana al large-v3 completo.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamaño aproximado de 0,5 GB y licencia MIT. Su relevancia es limitada fuera del ecosistema Apple/WhisperKit, ya que no aporta mejoras sobre los artefactos originales de Argmax.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | no disponible (el modelo base Whisper large-v3-turbo ronda los 809 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper, no confirmada en la ficha) |
| Tipos de cuantizacion | no disponible (formato Core ML; no se detallan variantes de cuantizacion en la informacion) |
| Idiomas soportados | no disponible (Whisper es multilingue, pero la ficha no lista idiomas) |
| Licencia | MIT |
| Formato de pesos | Core ML empaquetado en archivo `.aar` (whisperkit) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3-turbo de OpenAI, un transformer encoder-decoder para reconocimiento automático del habla. La variante turbo recorta el decoder respecto a large-v3 (de 32 a 4 capas de decoder según la documentación pública de OpenAI, dato no incluido en la información proporcionada) para reducir la latencia de inferencia. Argmax realizó la conversión a Core ML para WhisperKit, y quackpit redistribuye ese artefacto convertido.

No se ha realizado ningún entrenamiento adicional ni fine-tuning en este repositorio: la model card indica explícitamente que se trata de una conversión de los modelos originales y que ni OpenAI ni Argmax respaldan ni apoyan Cutastic. No se documentan datos de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO) en la información disponible.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en local sobre dispositivos Apple.
- Ejecución mediante WhisperKit y Core ML, sin conexión a red.
- Capacidad multilingüe heredada de Whisper (idiomas concretos no disponibles en la ficha).
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de ASR ni modo de razonamiento.
- No se documentan tareas de traducción, diarización ni detección de hablantes en la información proporcionada.

## Casos de uso

- Transcripción local en apps iOS/macOS: integrar el archivo Core ML en una app Swift con WhisperKit para convertir voz en texto sin enviar audio a servidores, útil por privacidad y por funcionamiento offline.
- Subtitulado de vídeo en dispositivos Apple: procesar pistas de audio localmente para generar subtítulos, aprovechando la conversión Core ML para acelerar la inferencia en chip Apple Silicon.
- Dictado por voz en herramientas de productividad: usar el modelo como motor ASR embebido en editores o notas en macOS/iOS.
- Procesamiento de reuniones y notas de voz: transcribir grabaciones almacenadas localmente en el dispositivo sin coste de API.
- Accesibilidad: convertir voz en texto para usuarios con discapacidad auditiva en apps nativas de Apple.
- Prototipado de pipelines ASR en Swift: servir como artefacto listo para pruebas con WhisperKit antes de decidir si se usa el repositorio oficial de Argmax.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: aproximadamente 0,5 GB, lo que da una idea del espacio en disco necesario para el artefacto Core ML.
- Ejecución prevista en dispositivos Apple con Core ML (iPhone, iPad, Mac con Apple Silicon); no se documentan requisitos mínimos de RAM ni de versión de sistema.
- No se documenta compatibilidad con GPU NVIDIA, CUDA, vLLM, llama.cpp, Ollama ni TGI; el formato Core ML está orientado al ecosistema Apple.
- No se proporcionan datos de latencia ni throughput.
- VRAM estimada: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| quackpit/cutastic-models (Whisper large-v3-turbo Core ML) | no disponible | no disponible | MIT | Hugging Face, 0 descargas |
| argmaxinc/whisperkit-coreml | no disponible | no disponible | MIT (según la ficha) | Hugging Face, repositorio oficial de Argmax |
| openai/whisper-large-v3-turbo | no disponible | no disponible | MIT | Hugging Face, repositorio oficial de OpenAI |

La diferencia principal frente a los dos modelos base es que Cutastic es una redistribución de los artefactos de Argmax sin cambios documentados; para uso en producción conviene acudir directamente a los repositorios oficiales.

## Limitaciones y advertencias

- Repositorio sin tracción: 0 descargas y 0 likes, sin evidencia de mantenimiento ni de uso en producción.
- Es una redistribución: no aporta mejoras ni correcciones sobre los artefactos originales de Argmax.
- La model card aclara que OpenAI y Argmax no respaldan ni apoyan Cutastic; la responsabilidad de uso recae en quien lo descarga.
- Licencia MIT heredada, con avisos de copyright de OpenAI (2022) y Argmax (2024); el uso comercial está permitido según la licencia, pero conviene verificar los términos de los modelos base.
- Formato Core ML: no es directamente utilizable en entornos Linux/GPU NVIDIA sin conversión adicional.
- No se documentan idiomas soportados, cuantizaciones ni requisitos de hardware en la información proporcionada.
- Riesgo de alucinación propio de Whisper en audio con ruido, silencios o idiomas poco representados (caveat general del modelo base, no documentado en esta ficha).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/quackpit/cutastic-models
- Modelo base OpenAI Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Conversión oficial de Argmax para WhisperKit: https://huggingface.co/argmaxinc/whisperkit-coreml
- Repositorio WhisperKit (Argmax): https://github.com/argmaxinc/argmax-oss-swift
